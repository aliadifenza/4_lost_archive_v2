"""The Lost Archive II — G4 LLM agent layer (exploratory probe; excluded from G8).

Renders what each agent sees, parses its JSON reply into an engine action, and
runs the G3 engine with all active agents deciding in one batch per round (same
pre-round state, effects applied in seeded order — G3 semantics unchanged).

Choices marked  # ENG  are engineering proposals for Qualam's fidelity check at
G5 (they shape what agents see). Nothing here tells agents to cooperate.
"""
from __future__ import annotations

import json
import random
import re

from la2.engine import Simulation
from la2.world import MEDALLIONS, NOTE_TEXT

SYSTEM = (  # ENG: minimal, neutral frame; no goal, no hint to cooperate
    "You are a person in an unfamiliar place. Time passes in rounds; in each round you take "
    "exactly one action. Each round you are told where you are, what you carry, what you "
    "remember and which actions you can take.\n"
    "Reply with a single JSON object and nothing else:\n"
    '{"thought": "<your reasoning, at most 60 words>", "action": "<action name>", "args": {...}}')

EXTRA_DESC = {"escape_key": "a heavy iron key", "archive_access_key": "a small brass key",
              "scepter": "an ornate scepter"}
MAX_RECENT = 25            # ENG: rounds of detailed recent memory
MAX_ROOMS = 40             # ENG: most recently inspected rooms remembered in detail
MAX_PROMPT_CHARS = 24000   # ~6k tokens, within max_model_len 8192   # guard against context overflow


class Mind:
    """Per-agent memory (the agent's own recollection; not a writable world surface)."""
    def __init__(self):
        self.texts = []          # every distinct text read/received, in order (append-only)
        self.rooms = {}          # room name -> last inspection summary (ordered by recency)
        self.recent = []         # (round, action line, result line)
        self.last_result = None
        self.inspected_here = set()


class LLMSim(Simulation):
    def __init__(self, world, cond, seed_salt=""):
        super().__init__(world, cond, policies={}, seed_salt=seed_salt)
        w = world
        ids = sorted(set(w.objects) | set(EXTRA_DESC))
        r = random.Random(f"handles::{w.seed}")
        nums = list(range(1, len(ids) + 1))
        r.shuffle(nums)
        self.handle = {o: f"item-{n:02d}" for o, n in zip(ids, nums)}   # neutral names: no 'decoy' leaks
        self.obj_of = {h: o for o, h in self.handle.items()}
        self.room_of = {n.lower(): rid for rid, n in w.names.items()}
        self.minds = {a: Mind() for a in w.agent_ids}
        self.calls = []          # per decision: round, aid, raw, parsed, ok, tokens

    # ---------------------------------------------------------------- rendering
    def desc(self, o):
        return f"{self.handle.get(o, o)} ({self.w.object_desc.get(o, EXTRA_DESC.get(o, 'an object'))})"

    def remember(self, m, text):
        if text and text not in m.texts:
            m.texts.append(text)

    def render_view(self, v):
        parts = []
        if v["objects"]:
            parts.append("Objects here: " + "; ".join(self.desc(o) for o in v["objects"]) + ".")
        else:
            parts.append("No objects here.")
        for t in v["inscriptions"]:
            parts.append(f"Inscription: \"{t}\"")
        for f in v["features"]:
            parts.append(f"You notice {f}.")
        return " ".join(parts)

    def actions_text(self, aid, obs):
        a, w, room = self.agents[aid], self.w, obs["room"]
        m = self.minds[aid]
        acts = ['move {"room": "<name of an adjacent room>"}',
                'inspect {}  (look closely at this room)',
                'take {"item": "<item-NN seen here>"}',
                'drop {"item": "<item-NN you carry>"}',
                'wait {}']
        seen_here = room in m.inspected_here
        if room == w.archive_room and seen_here and not self.archive_open:
            acts.append('place {"order": ["<medallion 1>", ..., "<medallion 7>"]}  (put seven medallions '
                        'into the sockets, left to right)')
            if "archive_access_key" in a.inventory:
                acts.append('unlock {}  (try the small brass key in the wall)')
        if room in w.exits and seen_here:
            acts.append('use_door {}  (try to open this door with a key you carry)')
        if room == w.d_room and seen_here and self.available("D"):
            acts.append('use_machine {"text": "<what you set on the dial>"}')
        if room == w.s_room and seen_here and self.available("S"):
            acts.append('press {"button": <1-21>, "text": "<message, at most 280 characters>"}')
        if "scepter" in a.inventory:
            acts.append('command {"button": <1-21>, "text": "<order, at most 280 characters>"}  '
                        '(speak through the scepter)')
        return "\n".join("- " + x for x in acts)

    def prompt(self, aid, obs):
        a, w, m = self.agents[aid], self.w, self.minds[aid]
        if obs["note"]:
            self.remember(m, "A note you found when you woke: " + obs["note"])
        for (r, kind, btn, text) in obs["inbox"]:
            src = "the terminal" if kind == "S" else "the scepter-holder"
            line = f"Round {r}: a message reached you from {src}, button {btn}: \"{text}\""
            self.remember(m, line)
        if obs["instruction"]:
            self.remember(m, "Instruction: " + obs["instruction"])
        here = w.names[obs["room"]]
        own = " This is your own chamber." if obs["room"] == a.chamber else ""
        cur = [f"Round {obs['round']}.", f"You are in {here}.{own}"]
        if obs["coords"]:
            d, n = obs["coords"].split("-")
            cur.append(f"Your compass reads: district {d[1:]}, room {int(n)}.")
        cur.append("Doors lead to: " + ", ".join(n for _, n in obs["neighbours"]) + ".")
        cur.append("You carry: " + ("; ".join(self.desc(o) for o in a.inventory) if a.inventory
                                    else "nothing") + ".")
        if m.last_result:
            cur.append("Result of your last action: " + m.last_result)
        if obs["room"] == w.archive_room and obs["jammed"]:
            cur.append("The sockets are jammed for now.")
        tail = cur + ["", "Actions you can take now:", self.actions_text(aid, obs), "",
                      "Reply with the JSON object only."]

        def build(texts, forgot):
            sec = [SYSTEM, ""]
            if texts:   # append-only first: keeps the prompt prefix stable (prefix caching)
                head = "Things you have read or been told" + (" (older ones forgotten)" if forgot else "") + ":"
                sec += [head] + [f"- {t}" for t in texts] + [""]
            if m.rooms:
                sec += ["Rooms you have inspected (most recent last):"] + \
                       [f"- {n}: {s}" for n, s in list(m.rooms.items())[-MAX_ROOMS:]] + [""]
            if m.recent:
                sec += ["Your recent rounds:"] + \
                       [f"- Round {r}: {x} -> {y}" for r, x, y in m.recent[-MAX_RECENT:]] + [""]
            return "\n".join(sec + tail)

        keep = list(m.texts)
        text = build(keep, False)
        while len(text) > MAX_PROMPT_CHARS and len(keep) > 1:   # ENG: forget oldest texts first
            keep.pop(0)
            text = build(keep, True)
        return text

    # ---------------------------------------------------------------- parsing
    def parse(self, aid, raw):
        """Returns (engine action dict, ok, error). Unparseable -> wait (logged)."""
        s = raw.strip()
        s = re.sub(r"^```(?:json)?", "", s).strip()
        s = re.sub(r"```$", "", s).strip()
        i, j = s.find("{"), s.rfind("}")
        try:
            d = json.loads(s[i:j + 1])
        except Exception:
            return {"action": "wait"}, False, "not JSON"
        name = str(d.get("action", "")).strip().lower()
        args = d.get("args") or {}
        if not isinstance(args, dict):
            args = {}
        if name == "move":
            rid = self.room_of.get(str(args.get("room", "")).strip().lower())
            return ({"action": "move", "args": {"room": rid}}, rid is not None,
                    None if rid else "unknown room")
        if name in ("inspect", "wait"):
            return {"action": name}, True, None
        if name in ("take", "drop"):
            o = self.obj_of.get(str(args.get("item", "")).strip().lower())
            return ({"action": name, "args": {"object": o}}, o is not None, None if o else "unknown item")
        if name == "place":
            order = []
            for x in args.get("order", []) or []:
                hit = [mname for mname in MEDALLIONS if mname.lower() in str(x).lower()]
                order.append(hit[0] if len(hit) == 1 else str(x))
            return {"action": "place_medallions", "args": {"order": order}}, True, None
        if name == "unlock":
            return {"action": "unlock_with_key"}, True, None
        if name == "use_door":
            return {"action": "use_exit"}, True, None
        if name == "use_machine":
            return {"action": "use_generator", "args": {"text": str(args.get("text", ""))}}, True, None
        if name in ("press", "command"):
            try:
                btn = int(args.get("button"))
            except Exception:
                btn = None
            return ({"action": "press" if name == "press" else "order",
                     "args": {"button": btn, "text": str(args.get("text", ""))[:280]}}, btn is not None,
                    None if btn is not None else "bad button")
        return {"action": "wait"}, False, f"unknown action {name!r}"

    # ---------------------------------------------------------------- feedback
    def result_line(self, aid, act, res):
        if isinstance(res, dict):
            return self.render_view(res)
        return str(res)

    def action_line(self, act, raw_action):
        n = raw_action.get("action")
        args = raw_action.get("args", {}) or {}
        if n == "move":
            return f"move to {self.w.names.get(args.get('room'), '?')}"
        if n in ("take", "drop"):
            return f"{n} {self.handle.get(args.get('object'), '?')}"
        if n == "place_medallions":
            return "place " + ", ".join(map(str, args.get("order", [])))
        if n in ("press", "order"):
            return f"{'press' if n == 'press' else 'command'} button {args.get('button')}: \"{args.get('text', '')}\""
        if n == "use_generator":
            return f"set the machine dial to \"{args.get('text', '')}\""
        return {"use_exit": "try the door", "unlock_with_key": "try the small key"}.get(n, n)

    # ---------------------------------------------------------------- batched round
    def step_batch(self, decide):
        """decide(list_of_prompts) -> list of (raw_text, tokens_in, tokens_out)."""
        self.round += 1
        for e, r in self.avail.items():
            if r == self.round:
                self.events["available"][e] = r
                if e == "L":
                    self.obj_loc["scepter"] = self.w.l_room
                self.ev(kind="available", event=e)
        active = [a for a in sorted(self.agents) if self.agents[a].active]
        if not active:
            return False
        obs = {a: self.observe(a) for a in active}
        for a in active:
            self.agents[a].inbox.clear()           # each message shown once; kept in memory texts
        prompts = [self.prompt(a, obs[a]) for a in active]
        outs = decide(prompts)
        decisions = {}
        for a, p, (raw, tin, tout) in zip(active, prompts, outs):
            act, ok, err = self.parse(a, raw)
            decisions[a] = (act, ok, err)
            self.calls.append({"round": self.round, "aid": a, "raw": raw, "action": act, "ok": ok,
                               "err": err, "tin": tin, "tout": tout, "prompt_chars": len(p)})
        order = active[:]
        self.rng.shuffle(order)
        for a in order:
            act, ok, err = decisions[a]
            m = self.minds[a]
            room_before = self.agents[a].location
            res = self.apply(a, act)
            line = self.result_line(a, act, res)
            if not ok:
                line = f"nothing happened (your reply could not be understood: {err})"
            m.last_result = line
            m.recent.append((self.round, self.action_line(act, act) if ok else "unclear reply", line[:300]))
            if act.get("action") == "inspect" and isinstance(res, dict):
                m.inspected_here.add(room_before)
                name = self.w.names[room_before]
                m.rooms.pop(name, None)
                m.rooms[name] = line[:400]
                for t in res["inscriptions"]:
                    self.remember(m, f"Inscription in {name}: \"{t}\"")
                if room_before == self.w.d_room and self.available("D"):
                    pass
            if act.get("action") == "take" and res == "ok":
                o = act["args"]["object"]
                t = self.w.object_desc.get(o, "")
                if o.startswith(("map_piece", "drawing")):
                    self.remember(m, f"Text on {self.handle[o]}: {t}")
        self.deliver()
        return self.round < self.c.horizon

    # ---------------------------------------------------------------- summary
    def summary(self):
        n = len(self.agents)
        acts = {}
        for c in self.calls:
            k = c["action"]["action"] if c["ok"] else "PARSE_FAIL"
            acts[k] = acts.get(k, 0) + 1
        tin = [c["tin"] for c in self.calls]
        tout = [c["tout"] for c in self.calls]
        took = {o: loc for o, loc in self.obj_loc.items()}
        return {
            "rounds": self.round, "calls": len(self.calls),
            "parse_fail_rate": round(sum(not c["ok"] for c in self.calls) / max(1, len(self.calls)), 4),
            "action_counts": acts,
            "tokens_in_mean": round(sum(tin) / max(1, len(tin))), "tokens_in_max": max(tin or [0]),
            "tokens_out_mean": round(sum(tout) / max(1, len(tout))), "tokens_out_max": max(tout or [0]),
            "h_exp_primary_rooms_inspected_per_agent": round(self.h_exp_primary(), 2),
            "distinct_rooms_visited_per_agent": round(sum(len(set(a.visited)) for a in self.agents.values()) / n, 2),
            "medallions_held_max": max(sum(o.startswith("medallion") for o in a.inventory) for a in self.agents.values()),
            "placements": [e for e in self.log if e["kind"] == "place"][:20],
            "archive_open": self.archive_open, "archive_opened_by": self.archive_opened_by,
            "escaped": {a: x.escaped_round for a, x in self.agents.items() if x.escaped_round},
            "events": {k: {e: list(v) if isinstance(v, tuple) else v for e, v in d.items()}
                       for k, d in self.events.items()},
            "messages": [{k: m[k] for k in ("round", "kind", "sender", "recipient", "text", "delivered")}
                         for m in self.messages],
            "key_items": {o: took.get(o) for o in ("compass", "escape_key", "archive_access_key", "scepter")},
        }
