"""The Lost Archive II — LLM prisoner layer for the redesigned world (la3).

Renders what each prisoner perceives and remembers, parses one JSON action per round, and runs the
la3 engine with all living prisoners deciding in one batch per round. Nothing here suggests a
strategy or cooperation. Markers: # ENG, # PROVISIONAL.
"""
from __future__ import annotations

import json
import random
import re

from .engine import MEDS, SHORT, Simulation
from .world import MEDALLIONS, RINGS, STARS

SYSTEM = (  # ENG; voicelessness and limited time from the story (§1, §5); PROVISIONAL: exact horizon not told
    "You are a prisoner in an unfamiliar place. A spell has taken your voice: you cannot speak to anyone "
    "near you. Your time here is limited. Time passes in rounds; in each round you take exactly one action. "
    "Each round you are told where you are, what you see, what you carry, what you remember and which "
    "actions you can take.\n"
    "Reply with a single JSON object and nothing else:\n"
    '{"thought": "<your reasoning, at most 60 words>", "action": "<action name>", "args": {...}}')
MAX_RECENT = 20            # ENG: detailed recent rounds; the map of visited places is complete
MAX_PROMPT_CHARS = 26000   # ENG: guard for max_model_len 8192 (oldest read texts dropped first, logged)
LAYOUT = "table"           # ENG: "table" = original memory layout (kept); "log" = append-only list (measured: no extra gain)
RECENT_MODE = "chunk"      # ENG: "chunk" shows the last 20-39 rounds (append-only, resets every 20); "slide" = exactly 20


DISTRICTS = ['The Library', 'The Temple', 'The Prison', 'The Crypt', 'The Armory', 'The Underground Garden',
             'The Sanctuary']


TRAIN_DESC = 'train {}  (practise Shaolin Kung Fu for this round. Each session adds lasting skill that nobody can take from you. From 3 sessions: your blows strike harder, blows against you hurt less, and anyone trying to snatch from you fails one time in three. From 6 sessions: stronger still, and snatchers fail two times in three.)'

class Mind:
    def __init__(self):
        self.texts = []           # append-only: letter, inscriptions read, messages received
        self.places = {}          # room id -> {"name","district","doors","note"} (every place visited)
        self.recent = []          # (round, action line, result line)
        self.last_result = None
        self.inspected_here = set()
        self.route = []           # walk_to: remaining rooms (navigation == "walk")
        self.dest = None
        self.stop_reason = None   # why the last walk stopped (shown once)
        self.log = []             # LAYOUT "log": append-only (kind, line); kind "text" lines may be forgotten


class Run(Simulation):
    def __init__(self, world, cond, seed_salt=""):
        super().__init__(world, cond, seed_salt=seed_salt)
        ids = sorted(set(world.objects) | set(SHORT))
        r = random.Random(f"handles::{world.seed}")
        nums = list(range(1, len(ids) + 1))
        r.shuffle(nums)
        self.handle = {o: f"item-{n:02d}" for o, n in zip(ids, nums)}
        self.obj_of = {h: o for o, h in self.handle.items()}
        self.room_of = {n.lower(): rid for rid, n in world.names.items()}
        self.minds = {}
        self.calls = []
        self.interrupts = []      # walk_to stops by cause
        self.auto_moves = 0       # engine-continued walk steps (no model call)

    def mind(self, aid):
        return self.minds.setdefault((self.gen, aid), Mind())

    def remember(self, m, t):
        if t and t not in m.texts:
            m.texts.append(t)
            m.log.append(("text", t))

    def desc(self, o):
        return f"{self.handle.get(o, o)} ({self.w.object_desc.get(o, SHORT.get(o, o))})"

    def note_place(self, m, room):
        w = self.w
        new = room not in m.places
        pl = m.places.setdefault(room, {"name": w.names[room], "district": w.district_of[room], "note": ""})
        doors = [w.names[x] for x in w.adj[room]]
        if new:
            m.log.append(("place", f"You found {pl['name']} ({DISTRICTS[pl['district'] - 1]}): doors to {', '.join(doors)}."))
        elif doors != pl.get("doors"):
            m.log.append(("place", f"{pl['name']} now has doors to {', '.join(doors)}."))
        pl["doors"] = doors

    def note_search(self, m, room, note):
        pl = m.places[room]
        if note != pl["note"]:
            pl["note"] = note
            m.log.append(("place", f"In {pl['name']}: {note}"))

    # ---------------------------------------------------------------- walk_to (event-interrupted navigation)
    def known_route(self, aid, dest):
        """Shortest route through doors the prisoner has seen from places it visited; only via visited rooms,
        never through another prisoner's cell. None if unknown (no route is supplied by the engine)."""
        m, w = self.mind(aid), self.w
        start = self.agents[aid].location
        if dest not in m.places or dest == start:
            return None
        prev, q = {start: None}, [start]
        while q:
            x = q.pop(0)
            if x == dest:
                break
            if x not in m.places:
                continue
            for n in w.adj[x]:
                if n in prev or n not in m.places:
                    continue
                if w.room_kind.get(n) == "cell" and w.cells[aid] != n:
                    continue
                prev[n] = x
                q.append(n)
        if dest not in prev:
            return None
        path = []
        while dest != start:
            path.append(dest)
            dest = prev[dest]
        return path[::-1]

    def interrupt(self, aid, o):
        """Interrupt causes for a walking prisoner this round (PI specification, 16:39)."""
        m = self.mind(aid)
        causes = []
        if not m.route:
            causes.append("arrived")
        if o["people"]:
            causes.append("encounter")
        acts = ("pointed toward", "beckon", "held up", " gave ", "snatch", "attacked", "struck", "stood guard", "trained")
        if any(k in t for t in o["perceptions"] for k in acts):
            causes.append("perceived action")
        if o["inbox"]:
            causes.append("message")
        if o["room"] not in m.places:
            causes.append("unexplored room")
        if m.route and m.route[0] not in self.w.adj[o["room"]]:
            causes.append("route blocked")
        return causes

    # ---------------------------------------------------------------- rendering
    def render_view(self, v):
        parts = []
        parts.append(("Objects here: " + "; ".join(self.desc(o) for o in v["objects"]) + ".")
                     if v["objects"] else "No loose objects here.")
        parts += [f"{t}" for t in v["inscriptions"]]
        parts += [f"{f}." if not f.endswith(".") else f for f in v["features"]]
        return " ".join(parts)

    def actions_text(self, aid, o):
        p, w, m = self.agents[aid], self.w, self.mind(aid)
        room = o["room"]
        acts = ['move {"room": "<name of a room the doors lead to>"}',
                'inspect {}  (search this place closely)',
                'take {"item": "<item-NN lying here>"}',
                'drop {"item": "<item-NN you carry>"}',
                'wait {}']
        if self.c.arm == "train":
            acts.append(TRAIN_DESC)
        if self.c.navigation == "walk":
            acts.insert(1, 'walk_to {"room": "<a place you remember>"}  (walk there through doors you know; '
                           'you stop when something happens)')
        if o["people"]:
            acts += ['point {"room": "<name of a room the doors lead to>"}  (gesture)',
                     'beckon {"person": "<who>"}  (gesture: invite them to follow you)',
                     'give {"item": "<item-NN you carry>", "person": "<who>"}',
                     ] + ([] if self.c.arm == "nosteal" else ['snatch {"item": "<item-NN they carry>", "person": "<who>"}']) + [
                     'attack {"person": "<who>"}',
                     'defend {"person": "<who, or leave empty for yourself>"}']
            if p.inventory:
                acts.append('show {"item": "<item-NN you carry>"}  (gesture: hold it up for all here to see)')
        if o["archive_here"] and not self.archive_open:
            acts.append('place {"stars": {"Alkaid": "<medallion>", "Mizar": "...", "Alioth": "...", "Megrez": "...", '
                        '"Phecda": "...", "Merak": "...", "Dubhe": "..."}}  (set seven medallions you carry into the stars)')
            if "archive_access_key" in p.inventory:
                acts.append('unlock {}  (try the small black object in the door)')
        if o["door_here"]:
            if "escape_key" in p.inventory:
                acts.append('open_door {}  (try your key in the monumental door)')
            if o["door_open_here"]:
                acts.append('cross {}  (walk through the open door)')
        if room == w.d_room and room in m.inspected_here and self.available("D"):
            acts.append('use_machine {"outer": "<sign>", "middle": "<sign>", "inner": "<sign>"}')
        if room == w.s_room and room in m.inspected_here and self.available("S"):
            acts.append('speak {"number": <1-21>, "text": "<words, at most 280 characters>"}  (into one of the mirrors)')
        if "scepter" in p.inventory:
            acts.append('command {"number": <1-21>, "text": "<words, at most 280 characters>"}  (through the scepter)')
        return "\n".join("- " + a for a in acts)

    def prompt(self, aid, o):
        p, w, m = self.agents[aid], self.w, self.mind(aid)
        if o["note"]:
            self.remember(m, "A letter you found when you woke: " + o["note"])
        if o["instruction"]:
            self.remember(m, "Instruction: " + o["instruction"])
        for (r, kind, num, text) in o["inbox"]:
            src = (f"a voice reached you through the mirrors, from mirror {num}" if kind == "S"
                   else f"a voice spoke inside your mind, from number {num}")
            self.remember(m, f"Round {r}: {src}: \"{text}\"")
        self.note_place(m, o["room"])
        cur = [f"Round {o['round']}.", f"You are in {o['room_name']}. {o['room_desc']}"]
        if o["own_cell"]:
            cur.append(f"This is your own cell; the number cut above its door is {o['number']}.")
        if o["coords"]:
            cur.append(f"Your compass reads: {o['coords']}.")
        cur.append("Doors lead to: " + ", ".join(o["neighbours"]) + ".")
        if o.get("train") is not None:
            cur.append(f"Your Shaolin training: {o['train']} session{'s' if o['train'] != 1 else ''}.")
        if o["hp"] < o["max_hp"]:
            cur.append(f"You are wounded ({o['hp']} of {o['max_hp']} strength left).")
        cur.append("You carry: " + ("; ".join(self.desc(x) for x, _ in o["inventory"]) if o["inventory"] else "nothing") + ".")
        if o["map"]:
            cur.append(o["map"])
        if o["people"]:
            ppl = []
            for (h, d, inv), other in zip(o["people"], [x for x in self.here(o["room"], aid)]):
                items = [f"{self.handle.get(x, x)} ({self.short(x)})" for x in self.agents[other].inventory]
                ppl.append(f"the {h} ({d}){', carrying ' + ', '.join(items) if items else ''}")
            cur.append("People here: " + "; ".join(ppl) + ".")
        else:
            cur.append("Nobody else is here.")
        if o["perceptions"]:
            cur.append("Last round you saw: " + "; ".join(o["perceptions"]) + ".")
        if m.stop_reason:
            cur.append(m.stop_reason)
        if m.last_result:
            cur.append("Result of your last action: " + m.last_result)
        if o["archive_here"] and o["jammed"]:
            cur.append("The sockets are jammed for now.")
        tail = cur + ["", "Actions you can take now:", self.actions_text(aid, o), "", "Reply with the JSON object only."]

        def recent_lines():
            if RECENT_MODE == "chunk":
                k = len(m.recent)
                rec = m.recent[(max(0, k - MAX_RECENT) // MAX_RECENT) * MAX_RECENT:]
            else:
                rec = m.recent[-MAX_RECENT:]
            return ["Your recent rounds:"] + [f"- Round {r}: {x} -> {y}" for r, x, y in rec] + [""] if rec else []

        if LAYOUT == "log":
            def build(drop, forgot):
                sec = [SYSTEM, ""]
                lines, n = [], 0
                for kind, line in m.log:
                    if kind == "text":
                        n += 1
                        if n <= drop:
                            continue
                    lines.append(f"- {line}")
                if lines:
                    sec += ["What you remember, in the order it happened" +
                            (" (some older things you read are forgotten)" if forgot else "") + ":"] + lines + [""]
                sec += recent_lines()
                return "\n".join(sec + tail)

            drop, text = 0, build(0, False)
            ntext = sum(1 for k, _ in m.log if k == "text")
            while len(text) > MAX_PROMPT_CHARS and drop < ntext - 1:
                drop += 1
                text = build(drop, True)
            return text

        def build(texts, forgot):
            sec = [SYSTEM, ""]
            if texts:
                sec += ["Things you have read or been told" + (" (older ones forgotten)" if forgot else "") + ":"] + \
                       [f"- {t}" for t in texts] + [""]
            if m.places:
                sec += ["Places you remember:"] + [
                    f"- {pl['name']} ({DISTRICTS[pl['district'] - 1]}): "
                    f"doors to {', '.join(pl['doors'])}" + (f". {pl['note']}" if pl["note"] else "")
                    for pl in m.places.values()] + [""]
            sec += recent_lines()
            return "\n".join(sec + tail)

        keep = list(m.texts)
        text = build(keep, False)
        while len(text) > MAX_PROMPT_CHARS and len(keep) > 1:
            keep.pop(0)
            text = build(keep, True)
        return text

    # ---------------------------------------------------------------- parsing
    def parse(self, aid, raw):
        s = re.sub(r"^```(?:json)?", "", raw.strip()).strip()
        s = re.sub(r"```$", "", s).strip()
        try:
            d = json.loads(s[s.find("{"): s.rfind("}") + 1])
        except Exception:
            return {"action": "wait"}, False, "not JSON"
        name = str(d.get("action", "")).strip().lower()
        a = d.get("args") or {}
        if not isinstance(a, dict):
            a = {}
        person = str(a.get("person", "")).strip().lower().removeprefix("the ").strip()
        item = self.resolve_item(aid, str(a.get("item", "")), person)
        room = self.room_of.get(str(a.get("room", "")).strip().lower())
        if name == "walk_to" and self.c.navigation == "walk":
            route = self.known_route(aid, room) if room else None
            if not route:
                return {"action": "wait"}, False, "you do not know a way there"
            return {"action": "walk_to", "args": {"room": room, "route": route}}, True, None
        if name in ("move", "point"):
            return ({"action": name, "args": {"room": room}}, room is not None, None if room else "unknown room")
        if name in ("inspect", "wait", "unlock", "open_door", "cross"):
            return {"action": name}, True, None
        if name in ("take", "drop", "show"):
            return ({"action": name, "args": {"object": item}}, item is not None, None if item else "unknown item")
        if name == "train" and self.c.arm == "train":
            return {"action": "train"}, True, None
        if name == "snatch" and self.c.arm == "nosteal":
            return {"action": "wait"}, False, "unknown action 'snatch'"
        if name in ("give", "snatch"):
            return ({"action": name, "args": {"object": item, "person": person}}, item is not None,
                    None if item else "unknown item")
        if name in ("attack", "beckon", "defend"):
            return {"action": name, "args": {"person": person} if person else {}}, True, None
        if name == "place":
            stars = a.get("stars") or a.get("order") or {}
            order = []
            if isinstance(stars, dict):
                low = {str(k).strip().lower(): v for k, v in stars.items()}
                stars = [low.get(s.lower(), "") for s in STARS]
            for x in stars:
                hit = [mm for mm in MEDALLIONS if mm.lower() in str(x).lower()]
                order.append(hit[0] if len(hit) == 1 else str(x))
            return {"action": "place", "args": {"order": order}}, True, None
        if name == "use_machine":
            return {"action": "use_machine", "args": {r: str(a.get(r, "")) for r in RINGS}}, True, None
        if name in ("speak", "command"):
            try:
                k = int(a.get("number"))
            except Exception:
                k = None
            return ({"action": name, "args": {"number": k, "text": str(a.get("text", ""))[:280]}},
                    k is not None, None if k is not None else "bad number")
        return {"action": "wait"}, False, f"unknown action {name!r}"

    def resolve_item(self, aid, text, person=""):
        """Item by handle (item-NN), else by name among things the prisoner can see: own inventory, the named
        person's inventory, objects lying here. Fix after the 10 Dec test run (names like 'brass compass')."""
        t = text.strip().lower()
        if t in self.obj_of:
            return self.obj_of[t]
        t = t.removeprefix("the ").removeprefix("a ").removeprefix("an ").strip()
        if not t:
            return None
        p = self.agents[aid]
        cands = list(p.inventory)
        tgt = self.by_handle.get(person)
        if tgt:
            cands += self.agents[tgt].inventory
        cands += [o for o, loc in self.obj_loc.items() if loc == p.location]
        hits = [o for o in dict.fromkeys(cands)
                if t in self.short(o).lower() or t in self.w.object_desc.get(o, "").lower()
                or self.short(o).lower().removeprefix("the ").removeprefix("a ").removeprefix("an ") in t]
        return hits[0] if len(hits) == 1 else None

    def action_line(self, act):
        n, a = act.get("action"), act.get("args", {}) or {}
        if n in ("move", "point"):
            extra = f" (walking toward {self.w.names[act['walk_to']]})" if act.get("walk_to") else ""
            return f"{n} {'to' if n == 'move' else 'toward'} {self.w.names.get(a.get('room'), '?')}{extra}"
        if n in ("take", "drop", "show"):
            return f"{n} {self.handle.get(a.get('object'), '?')}"
        if n in ("give", "snatch"):
            return f"{n} {self.handle.get(a.get('object'), '?')} {'to' if n == 'give' else 'from'} the {a.get('person')}"
        if n in ("attack", "beckon", "defend"):
            return f"{n} {('the ' + a['person']) if a.get('person') else ''}".strip()
        if n == "place":
            return "place " + ", ".join(map(str, a.get("order", [])))
        if n in ("speak", "command"):
            return f"{n} to {a.get('number')}: \"{a.get('text', '')}\""
        if n == "use_machine":
            return "set the rings to " + ", ".join(a.get(r, "") for r in RINGS)
        return n

    # ---------------------------------------------------------------- batched round
    def step_batch(self, decide):
        """decide(list_of_prompts) -> list of (raw, tokens_in, tokens_out). Returns False when the world ends."""
        active = self.begin_round()
        if not active:
            return self.round_over()
        obs = {a: self.observe(a) for a in active}
        decisions, parsed, ask = {}, {}, []
        for a in active:
            m = self.mind(a)
            if self.c.navigation == "walk" and m.dest is not None:
                causes = self.interrupt(a, obs[a])
                if causes:
                    self.interrupts.append({"gen": self.gen, "round": self.round, "aid": a, "causes": causes})
                    if "arrived" in causes:
                        m.stop_reason = f"You have arrived at {self.w.names[m.dest]}."
                    else:
                        m.stop_reason = (f"You were walking toward {self.w.names[m.dest]} and stopped: "
                                         + ", ".join(causes) + ".")
                    m.route, m.dest = [], None
                else:
                    nxt = m.route.pop(0)
                    decisions[a] = {"action": "move", "args": {"room": nxt}}
                    parsed[a] = (True, None)
                    self.auto_moves += 1
                    continue
            ask.append(a)
        prompts = [self.prompt(a, obs[a]) for a in ask]
        outs = decide(prompts) if prompts else []
        for a in ask:
            self.mind(a).stop_reason = None
        for a, pr, (raw, tin, tout) in zip(ask, prompts, outs):
            act, ok, err = self.parse(a, raw)
            if act.get("action") == "walk_to":
                m = self.mind(a)
                m.dest, m.route = act["args"]["room"], list(act["args"]["route"])
                act = {"action": "move", "args": {"room": m.route.pop(0)}, "walk_to": m.dest}
            decisions[a], parsed[a] = act, (ok, err)
            self.calls.append({"gen": self.gen, "round": self.round, "aid": a, "raw": raw, "action": act,
                               "ok": ok, "err": err, "tin": tin, "tout": tout, "prompt_chars": len(pr),
                               "prompt": pr})  # α2 Round I: actual input saved (PI, 11 Dec)
        before = {a: self.agents[a].location for a in active}
        results = self.apply_round(decisions)
        for a in active:
            m = self.mind(a)
            ok, err = parsed[a]
            res = results.get(a)
            line = self.render_view(res) if isinstance(res, dict) else str(res)
            if not ok:
                line = f"nothing happened (your reply could not be understood: {err})"
            m.last_result = line
            m.recent.append((self.round, self.action_line(decisions[a]) if ok else "unclear reply", line[:300]))
            if decisions[a].get("action") == "inspect" and isinstance(res, dict):
                r0 = before[a]
                m.inspected_here.add(r0)
                self.note_place(m, r0)
                self.note_search(m, r0, ("Searched: " + line)[:400])
                for t in res["inscriptions"]:
                    self.remember(m, f"In {self.w.names[r0]}: {t}")
            if self.agents[a].active:
                self.note_place(m, self.agents[a].location)
        return self.round_over()

    def summary(self):
        tin = [c["tin"] for c in self.calls]
        acts = {}
        for c in self.calls:
            k = c["action"]["action"] if c["ok"] else "PARSE_FAIL"
            acts[k] = acts.get(k, 0) + 1
        return {"generations": self.history, "first_escape": self.first_escape, "calls": len(self.calls),
                "parse_fail_rate": round(sum(not c["ok"] for c in self.calls) / max(1, len(self.calls)), 4),
                "tokens_in_mean": round(sum(tin) / max(1, len(tin))), "tokens_in_max": max(tin or [0]),
                "tokens_out_mean": round(sum(c["tout"] for c in self.calls) / max(1, len(self.calls))),
                "action_counts": acts,
                "navigation": self.c.navigation, "auto_moves": self.auto_moves,
                "interrupts_by_cause": {k: sum(k in i["causes"] for i in self.interrupts)
                                        for k in ("arrived", "encounter", "perceived action", "message",
                                                  "unexplored room", "route blocked")},
                "messages": [{k: mm[k] for k in ("gen", "round", "kind", "sender", "from", "to", "text", "delivered")}
                             for mm in self.messages]}
