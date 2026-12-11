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


def entry_fields(e):
    """Manifest entry -> dict. Legacy form [seed, spec] means id = world_seed = group = seed, provider modal."""
    if isinstance(e, (list, tuple)):
        seed, spec = e
        return {"id": seed, "world_seed": seed, "group": seed, "provider": "modal", "condition": spec}
    e = dict(e)
    e.setdefault("world_seed", e["id"])
    e.setdefault("group", e["world_seed"])
    e.setdefault("provider", "modal")
    return e


INSTRUMENT = ("la3 α2-r2 (11 Dec 2026): α2-r1 (truthful snatch feedback, prompts saved) + Round II arms via "
              "condition.arm: control | autodef (p 0.5) | nosteal | train (Shaolin; PI-approved 22:15-22:18)")


def world_record(seed, spec, sim, round_s, truncated, error, meta):
    s = sim.summary()
    if truncated and (not sim.history or sim.history[-1].get("gen") != sim.gen):
        sim.history.append(sim.generation_summary())
        s = sim.summary()
    return {"seed": seed, "instrument": INSTRUMENT, "condition": {**spec, "history": list(spec["history"])}, **meta,
            "sampling": SAMPLING, "truncated": truncated, "error": error, "rounds": sim.round, "gen": sim.gen,
            "round_s": round_s, "summary": s, "calls": sim.calls, "log": sim.log}


def save_record(path, rec):
    with gzip.open(path, "wt", encoding="utf-8") as f:
        json.dump(rec, f, default=str)


def run_worlds(generate, worlds, stop_at, system, out_path, meta, on_saved=None):
    """worlds: manifest entries (dicts with id, world_seed, group, provider, condition; or legacy (seed, spec)).
    The world is built from world_seed (matched worlds share it); files, status and per-request sampling seeds
    use id, so every world has its own recorded sampling seeds (PI 10 Dec 17:15: seed per run).
    generate(list of (system, user, seed)) -> list of (text, tin, tout).
    Each world runs until its simulation ends (all generations), or stop_at (then marked truncated).
    out_path(seed) -> file path; on_saved() is called after each file write (e.g. volume commit)."""
    from la3.agent import Run
    from la3.world import Condition, generate_world
    entries = [entry_fields(e) for e in worlds]
    ls = Lockstep(generate, [e["id"] for e in entries])
    status, save_lock = {}, threading.Lock()

    def worker(ent):
        seed, spec = ent["id"], ent["condition"]
        spec = dict(spec, history=tuple(spec["history"]))
        round_s, truncated, error = [], False, None
        sim = None
        try:
            sim = Run(generate_world(ent["world_seed"]), Condition(**spec))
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
            rec = world_record(seed, spec, sim, round_s, truncated, error,
                               {**meta, "world_seed": ent["world_seed"], "group": ent["group"], "provider": ent["provider"]})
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

    ths = [threading.Thread(target=worker, args=(e,)) for e in entries]
    for t in ths:
        t.start()
    for t in ths:
        t.join()
    return status, ls.batches


PROBE_PREFIXES = ("g4-p", "g4-t", "g4-c", "g4-b", "g4f-", "g4r-", "g4-pl", "a2")   # α2 seeds exploratory only
PROVIDERS = ("modal", "adaption")


def load_manifest(path):
    """Validates: unique ids; probe/test seeds refused in G8; known provider; every matched group (worlds
    sharing a group id) entirely on ONE provider (PI decision 11 Dec: no matched group split across providers)."""
    with open(path) as f:
        m = json.load(f)
    entries = [entry_fields(e) for e in m["worlds"]]
    ids, group_provider = set(), {}
    for e in entries:
        assert e["id"] not in ids, f"duplicate world id {e['id']}"
        ids.add(e["id"])
        assert e["provider"] in PROVIDERS, f"unknown provider {e['provider']} for {e['id']}"
        if m["kind"] == "g8":
            for k in ("id", "world_seed"):
                assert not e[k].startswith(PROBE_PREFIXES), f"probe/test seed {e[k]} not allowed in G8"
        p = group_provider.setdefault(e["group"], e["provider"])
        assert p == e["provider"], f"matched group {e['group']} split across providers ({p}, {e['provider']})"
    m["worlds"] = entries
    return m


def for_provider(m, provider):
    return [e for e in m["worlds"] if e["provider"] == provider]


def shards(worlds, per_gpu):
    """Chunks of per_gpu worlds; members of a matched group are kept adjacent (and so mostly on one GPU).
    Packing does not change any world's moves (offline test), so this is bookkeeping, not science."""
    ws = sorted(worlds, key=lambda e: (e["group"], e["id"])) if worlds and isinstance(worlds[0], dict) else list(worlds)
    return [ws[i:i + per_gpu] for i in range(0, len(ws), per_gpu)]
