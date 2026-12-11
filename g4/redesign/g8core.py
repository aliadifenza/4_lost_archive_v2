"""The Lost Archive II — G8 runner core (pure Python, no GPU; tested offline with a fake generate).

Packs several independent worlds onto one model engine in round lockstep (pattern from run_pack_bench.py,
offline-verified: a packed world makes identical moves to the same world run alone). Adds what G8 needs:
  * manifests: list of (seed, condition) — the confirmatory matrix is chosen by the PI, not here;
  * sampling = PI decision 10 Dec 17:15 (T 1.0, top_p 0.95, top_k 64), one recorded seed per request;
  * per-world raw record (every call with its request seed, the full engine log, summaries), written as soon
    as that world ends, so a crash or a stop never loses finished worlds;
  * per-batch timing with token counts (diagnoses the batch-time growth seen in the pack bench);
  * resume: worlds whose record already exists are skipped.
Nothing a prisoner sees, remembers or can do is changed by this file.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import threading
import time

SAMPLING = dict(temperature=1.0, top_p=0.95, top_k=64, max_tokens=200)   # PI 10 Dec 17:15


def req_seed(world_seed, gen, rnd, i):
    h = hashlib.sha256(f"{world_seed}|{gen}|{rnd}|{i}".encode()).hexdigest()
    return int(h[:8], 16)


class Lockstep:
    """Round barrier across worlds (see run_pack_bench.py). Records per batch:
    (n_prompts, seconds, tokens_in_sum, tokens_in_max, tokens_out_max, tokens_out_sum)."""

    def __init__(self, generate, worlds):
        self.generate = generate
        self.cv = threading.Condition()
        self.live = set(worlds)
        self.cycle_of = {w: 0 for w in worlds}
        self.pending, self.ready = {}, {}
        self.cur = 0
        self.batches = []
        self.failed = None

    def _report(self, w, reqs):
        c = self.cycle_of[w]
        self.cycle_of[w] += 1
        self.pending.setdefault(c, {})[w] = reqs
        self._flush()
        return c

    def decide(self, w, reqs):
        with self.cv:
            c = self._report(w, reqs)
            while (c, w) not in self.ready:
                if self.failed:
                    raise RuntimeError(f"engine failed: {self.failed}")
                self.cv.wait()
            return self.ready.pop((c, w))

    def skip(self, w):
        with self.cv:
            self._report(w, None)

    def retire(self, w):
        with self.cv:
            self.live.discard(w)
            self._flush()

    def _flush(self):
        while self.live and self.live <= set(self.pending.get(self.cur, {})):
            got = self.pending.pop(self.cur)
            order = sorted(w for w, r in got.items() if r)
            flat = [r for w in order for r in got[w]]
            if flat:
                t0 = time.time()
                try:
                    outs = self.generate(flat)
                except Exception as e:  # noqa: BLE001 — engine down: release every waiting world
                    self.failed = repr(e)[:300]
                    self.cv.notify_all()
                    raise
                tin = [o[1] for o in outs]
                tout = [o[2] for o in outs]
                self.batches.append((len(flat), round(time.time() - t0, 2), sum(tin), max(tin), max(tout), sum(tout)))
                k = 0
                for w in order:
                    n = len(got[w])
                    self.ready[(self.cur, w)] = outs[k:k + n]
                    k += n
            self.cur += 1
            self.cv.notify_all()


def world_record(seed, spec, sim, round_s, truncated, error, meta):
    s = sim.summary()
    if truncated and (not sim.history or sim.history[-1].get("gen") != sim.gen):
        sim.history.append(sim.generation_summary())
        s = sim.summary()
    return {"seed": seed, "condition": {**spec, "history": list(spec["history"])}, **meta,
            "sampling": SAMPLING, "truncated": truncated, "error": error, "rounds": sim.round, "gen": sim.gen,
            "round_s": round_s, "summary": s, "calls": sim.calls, "log": sim.log}


def save_record(path, rec):
    with gzip.open(path, "wt", encoding="utf-8") as f:
        json.dump(rec, f, default=str)


def run_worlds(generate, worlds, stop_at, system, out_path, meta, on_saved=None):
    """worlds: list of (seed, spec). generate(list of (system, user, seed)) -> list of (text, tin, tout).
    Each world runs until its simulation ends (all generations), or stop_at (then marked truncated).
    out_path(seed) -> file path; on_saved() is called after each file write (e.g. volume commit)."""
    from la3.agent import Run
    from la3.world import Condition, generate_world
    ls = Lockstep(generate, [s for s, _ in worlds])
    status, save_lock = {}, threading.Lock()

    def worker(seed, spec):
        spec = dict(spec, history=tuple(spec["history"]))
        round_s, truncated, error = [], False, None
        sim = None
        try:
            sim = Run(generate_world(seed), Condition(**spec))
            asked = [0]

            def decide(prompts):
                reqs = [(system, p[len(system):].lstrip(), req_seed(seed, sim.gen, sim.round, i))
                        for i, p in enumerate(prompts)]
                asked[0] = len(reqs)
                outs = ls.decide(seed, reqs)
                asked.append([r[2] for r in reqs])
                return outs
            while True:
                if time.time() >= stop_at:
                    truncated = True
                    break
                r0 = time.time()
                asked[:] = [0]
                cont = sim.step_batch(decide)
                if asked[0] == 0:
                    ls.skip(seed)
                else:   # tag the calls just appended with their request seeds
                    for c, sd in zip(sim.calls[-asked[0]:], asked[1]):
                        c["req_seed"] = sd
                round_s.append(round(time.time() - r0, 2))
                if not cont:
                    break
        except Exception as e:  # noqa: BLE001 — record; the other worlds go on
            error = repr(e)[:800]
        finally:
            ls.retire(seed)
        if sim is not None:
            rec = world_record(seed, spec, sim, round_s, truncated, error, meta)
            with save_lock:
                save_record(out_path(seed), rec)
                if on_saved:
                    on_saved()
            s = rec["summary"]
            status[seed] = {"rounds": sim.round, "gen": sim.gen, "truncated": truncated, "error": error,
                            "first_escape": s["first_escape"], "calls": s["calls"],
                            "parse_fail": s["parse_fail_rate"], "tok_in": s["tokens_in_mean"],
                            "tok_out": s["tokens_out_mean"], "messages": len(s["messages"]),
                            "generations": [{k: g.get(k) for k in ("gen", "rounds", "archive_open", "archive_opened_by",
                                                                  "door_open", "escaped", "killed", "gives", "snatches",
                                                                  "attacks", "messages", "max_medallions_held",
                                                                  "rooms_inspected_per_agent")}
                                            for g in s["generations"]]}
        else:
            status[seed] = {"error": error}

    ths = [threading.Thread(target=worker, args=(s, sp)) for s, sp in worlds]
    for t in ths:
        t.start()
    for t in ths:
        t.join()
    return status, ls.batches


def load_manifest(path):
    with open(path) as f:
        m = json.load(f)
    seen = set()
    for seed, spec in m["worlds"]:
        assert seed not in seen, f"duplicate seed {seed}"
        seen.add(seed)
        assert not seed.startswith(("g4-p", "g4-t", "g4-c", "g4-b", "g4f-", "g4r-", "g4-pl")) or m["kind"] != "g8", \
            f"probe/test seed {seed} not allowed in G8"
    return m


def shards(worlds, per_gpu):
    return [worlds[i:i + per_gpu] for i in range(0, len(worlds), per_gpu)]
