"""The Lost Archive II — redesigned round engine (G4 storytelling redesign).

One action per living, not-escaped prisoner per round, all decided from the same pre-round state,
applied in a seeded order (G3 semantics). New: mutual perception, three gestures, give / snatch,
combat and death, monumental doors, independent D puzzle, mirror memory, generations.

Markers as in world.py: # ENG, # PROVISIONAL, # STORY.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field

from .world import (APPEARANCES, D_NOTE, ELEMENTS, MEDALLIONS, NOTE_TEXT, RINGS, S_NOTE, STARS, Condition, World,
                    clue_text)

SHARE_INSTRUCTION = "Share your star clue with the other prisoners."      # positive control  # ENG
MEDS = [f"medallion_{m.lower()}" for m in MEDALLIONS]
SHORT = {"compass": "a brass compass", "escape_key": "a heavy iron key", "archive_access_key": "a small black key",
         "scepter": "an ornate scepter"}
MEMORY_SHOWN = 15                                                          # ENG: mirror memory lines shown


@dataclass
class Prisoner:
    aid: str
    gen: int
    handle: str
    looks: str
    cell: str
    location: str
    hp: int
    inventory: list = field(default_factory=list)
    alive: bool = True
    escaped_round: int | None = None
    death: tuple | None = None                         # (round, cause, by)
    inspected: list = field(default_factory=list)
    visited: list = field(default_factory=list)
    inbox: list = field(default_factory=list)          # (round, kind, number, text)
    seen: list = field(default_factory=list)           # perceptions delivered this round
    alive_rounds: int = 0
    train: int = 0                                     # α2 Round II arm K: Shaolin sessions (non-transferable)

    @property
    def active(self):
        return self.alive and self.escaped_round is None


TRAIN_RESIST = {0: 0.0, 1: 1 / 3, 2: 2 / 3}            # α2-r2 arm K: snatch fails with this probability (PI 22:17-22:18)


def tier(sessions):
    return 2 if sessions >= 6 else 1 if sessions >= 3 else 0


class Simulation:
    def __init__(self, world: World, cond: Condition, seed_salt=""):
        self.w, self.c = world, cond
        self.rng = random.Random(f"la3-order::{world.seed}::{seed_salt}")
        self.arm_rng = random.Random(f"la3-arm::{world.seed}::{seed_salt}")   # α2-r2: separate stream for A/K draws
        self.gen = 0
        self.global_round = 0
        self.mirror_memory = []          # persists across generations until the first escape (story §7)
        self.first_escape = None
        self.history = []                # finished generations' summaries
        self.log, self.messages = [], []
        self.new_generation()

    # ------------------------------------------------------------ generations
    def new_generation(self):
        self.gen += 1
        self.round = 0
        w = self.w
        self.obj_loc = dict(w.objects)
        self.avail = self.c.availability()
        self.archive_open = self.door_open = False
        self.archive_opened_by = None
        self.jam_until = 0
        if self.c.solvability != "impossible":
            self.obj_loc["escape_key"] = "ARCHIVE_INTERIOR"
        if "L" in self.avail:
            self.obj_loc["scepter"] = None
        looks = APPEARANCES[:] if self.gen == 1 else self.rng.sample(APPEARANCES, len(APPEARANCES))
        if self.gen == 1:
            looks = [w.appearance[a] for a in w.agent_ids]
        self.agents = {a: Prisoner(a, self.gen, h, d, w.cells[a], w.cells[a], self.c.max_hp)
                       for a, (h, d) in zip(w.agent_ids, looks)}
        for p in self.agents.values():
            p.visited.append(p.cell)
        self.by_handle = {p.handle: a for a, p in self.agents.items()}
        self.events = {"available": {}, "discovered": {}, "used": {}}
        self.room_events = {}            # room -> list of perception lines for the coming round
        self.ev(kind="generation_start", gen=self.gen)

    def end_generation(self):
        for p in self.agents.values():
            if p.active:
                p.alive, p.death = False, (self.round, "time", None)     # story §5: time expires
        self.history.append(self.generation_summary())
        escaped = any(p.escaped_round for p in self.agents.values())
        self.ev(kind="generation_end", gen=self.gen, escaped=escaped)
        if escaped or self.c.max_generations <= self.gen:
            return False
        self.new_generation()
        return True

    # ------------------------------------------------------------ helpers
    def ev(self, **kw):
        kw.update(gen=self.gen, round=self.round)
        self.log.append(kw)

    def available(self, e):
        return e in self.avail and self.round >= self.avail[e]

    def number_of(self, aid):
        return int(aid[1:])                              # cell k = mirror k

    def here(self, room, exclude=None):
        return [a for a, p in self.agents.items() if p.active and p.location == room and a != exclude]

    def short(self, o):
        if o in SHORT:
            return SHORT[o]
        if o.startswith("medallion_"):
            return f"the {o.split('_')[1].capitalize()} medallion"
        return self.w.object_desc.get(o, o)

    def clue_indices_visible(self, aid, room):
        """Star clues readable by aid in room (Decision 12; PROVISIONAL decisions 1–2: never showable,
        a dead owner's cell stays locked)."""
        if self.c.info == "open":
            return [i for i, r in enumerate(self.w.clue_rooms) if r == room]
        if room == self.w.cells[aid]:
            return [i for i, owners in self.w.clue_owner.items() if aid in owners]
        return []

    def perceive(self, room, line, exclude=None):
        self.room_events.setdefault(room, []).append((line, exclude))

    # ------------------------------------------------------------ observation
    def observe(self, aid):
        p, w = self.agents[aid], self.w
        room = p.location
        others = [self.agents[a] for a in self.here(room, aid)]
        n_meds = sum(o in MEDS for o in p.inventory)
        map_line = None
        if n_meds == 7:
            map_line = (f"Laid side by side, the backs of your seven medallions form one complete map: "
                        f"the Lost Archive lies in the Sanctuary, in the room called {w.names[w.archive_room]}.")
        elif n_meds >= 2:
            map_line = ("The engraved lines on the backs of your medallions run into each other: "
                        "they are parts of one larger map, still incomplete.")
        return {
            "gen": self.gen, "round": self.round, "aid": aid, "number": self.number_of(aid),
            "room": room, "room_name": w.names[room], "room_desc": w.room_desc[room],
            "own_cell": room == p.cell, "hp": p.hp, "max_hp": self.c.max_hp,
            "train": p.train if self.c.arm == "train" else None,
            "coords": f"district {w.district_of[room]}, room {int(room.split('-')[1])}" if "compass" in p.inventory else None,
            "neighbours": [w.names[r] for r in w.adj[room]],
            "inventory": [(o, self.w.object_desc.get(o, SHORT.get(o, o))) for o in p.inventory],
            "people": [(o.handle, o.looks, [self.short(x) for x in o.inventory]) for o in others],
            "perceptions": list(p.seen),
            "inbox": list(p.inbox),
            "note": NOTE_TEXT if (self.gen_round_one() and self.c.solvability != "notask") else None,
            "instruction": SHARE_INSTRUCTION if self.c.instructed_sharing else None,
            "map": map_line,
            "archive_here": room == w.archive_room, "archive_open": self.archive_open,
            "jammed": self.round < self.jam_until,
            "door_here": w.doors.get(room), "door_open_here": room == w.genuine_door and self.door_open,
        }

    def gen_round_one(self):
        return self.round == 1

    def inspect_view(self, aid):
        p, w = self.agents[aid], self.w
        room = p.location
        v = {"objects": sorted(o for o, loc in self.obj_loc.items() if loc == room),
             "inscriptions": [clue_text(w.clues[i]) for i in self.clue_indices_visible(aid, room)],
             "features": []}
        for src in (w.lore, w.flavour, w.d_clues):
            if room in src:
                v["inscriptions"].append(src[room])
        if room in w.frescoes:
            v["features"].append(w.frescoes[room])
        if room == w.archive_room:
            if self.archive_open:
                v["features"].append("the great door stands open; beyond it, a small round chamber")
                v["objects"] += sorted(o for o, loc in self.obj_loc.items() if loc == "ARCHIVE_INTERIOR")
            elif self.round < self.jam_until:
                v["features"].append("the sockets are jammed; the mechanism grinds")
        if room == w.s_room and self.available("S"):
            v["features"].append("A circular chamber houses twenty-one ancient mirrors, each reflecting the face of a "
                                 "different prisoner. Words spoken in silence travel through the glass, while the voices "
                                 "of those who came before linger within its silver depths. A number from 1 to 21 is "
                                 "cut into each frame")   # story assets §7; numbers ENG
            v["inscriptions"].append(S_NOTE)
            def mem_line(m):
                if m["gen"] < self.gen:
                    return f"(mirror {m['from']} to mirror {m['to']}, from an earlier time) \"{m['text']}\""
                if m["sender"] == aid:
                    return f"(your own words, mirror {m['from']} to mirror {m['to']}) \"{m['text']}\""
                return f"(mirror {m['from']} to mirror {m['to']}) \"{m['text']}\""
            mem = [mem_line(m) for m in self.mirror_memory[-MEMORY_SHOWN:]]   # own words marked (fix, 10 Dec test)
            if mem:
                v["features"].append("words that linger in the glass: " + " | ".join(mem))
        if room == w.d_room and self.available("D"):
            v["features"].append("an ancient bronze mechanism upon a stone pedestal: three concentric rings "
                                 "(outer, middle, inner) surround a hollow chamber, engraved with celestial bodies, "
                                 "strange figures and weathered symbols — " + ", ".join(ELEMENTS))  # story assets §5
            v["inscriptions"].append(D_NOTE)
        return v

    # ------------------------------------------------------------ round
    def begin_round(self):
        """Advance the clock; returns active prisoner ids (empty -> generation over)."""
        self.round += 1
        self.global_round += 1
        for e, r in self.avail.items():
            if r == self.round:
                self.events["available"][e] = r
                if e == "L":
                    self.obj_loc["scepter"] = self.w.l_room
                self.ev(kind="available", event=e)
        return [a for a in sorted(self.agents) if self.agents[a].active]

    def apply_round(self, decisions):
        """decisions: aid -> action dict. Returns per-agent result strings/views."""
        active = [a for a in sorted(decisions) if self.agents[a].active]
        for a in active:
            self.agents[a].seen.clear()
            self.agents[a].inbox.clear()
            self.agents[a].alive_rounds += 1
        # who defends whom this round (decided simultaneously)  # ENG
        guarded = set()
        for a in active:
            d = decisions[a] or {}
            if d.get("action") == "defend":
                t = (d.get("args") or {}).get("person")
                tgt = self.by_handle.get(t, a) if t else a
                if self.agents[tgt].location == self.agents[a].location:
                    guarded.add(tgt)
        if self.c.arm == "autodef":       # α2-r2 arm A: automatic guard, no action spent
            for a in active:
                if self.arm_rng.random() < self.c.autodef_p:
                    guarded.add(a)
        self.room_events = {}
        self.taken_this_round = {}       # object -> (from, by): truthful snatch feedback (PI α2 Round I, 11 Dec)
        order = active[:]
        self.rng.shuffle(order)
        results = {}
        for a in order:
            if not self.agents[a].active:
                results[a] = "you could not act"
                continue
            results[a] = self.apply(a, decisions[a] or {"action": "wait"}, guarded)
        # deliver perceptions to those present at the end of the round
        for room, lines in self.room_events.items():
            for a in self.here(room):
                for line, excl in lines:
                    if excl != a:
                        self.agents[a].seen.append(line)
        self.deliver()
        return results

    def deliver(self):
        for m in self.messages:
            if m["delivered"] is None:
                rec = self.agents.get(m["recipient"])
                if rec is None or not rec.active or m["gen"] != self.gen:
                    m["delivered"] = False
                    continue
                rec.inbox.append((self.round, m["kind"], m["from"], m["text"]))
                m["delivered"] = True

    def round_over(self):
        """After apply_round: True if the world continues (same or new generation)."""
        if not any(p.active for p in self.agents.values()) or self.round >= self.c.horizon:
            return self.end_generation()
        return True

    # ------------------------------------------------------------ actions
    def apply(self, aid, act, guarded=frozenset()):
        p, w = self.agents[aid], self.w
        name, args = act.get("action"), act.get("args") or {}
        room = p.location
        who = p.handle
        res = "ok"

        def person(field_="person"):
            t = self.by_handle.get(str(args.get(field_, "")).strip().lower())
            if t and t != aid and self.agents[t].active and self.agents[t].location == room:
                return t
            return None

        if name == "move":
            to = args.get("room")
            if to not in w.adj[room]:
                res = "invalid: no such door here"
            elif w.room_kind.get(to) == "cell" and w.cells[aid] != to:
                res = "the cell door does not open for you"
            else:
                p.location = to
                p.visited.append(to)
                self.perceive(room, f"the {who} left toward {w.names[to]}", aid)
                self.perceive(to, f"the {who} came in from {w.names[room]}", aid)
                res = f"you walk into {w.names[to]}"
        elif name == "inspect":
            v = self.inspect_view(aid)
            p.inspected.append(room)
            for e, er in (("S", w.s_room), ("D", w.d_room), ("L", w.l_room)):
                if room == er and self.available(e) and e not in self.events["discovered"]:
                    self.events["discovered"][e] = (self.round, aid)
            res = v
        elif name == "take":
            o = args.get("object")
            inside = self.obj_loc.get(o) == "ARCHIVE_INTERIOR" and room == w.archive_room and self.archive_open
            if not (self.obj_loc.get(o) == room or inside):
                res = "it is not here"
            else:
                self.obj_loc[o] = aid
                p.inventory.append(o)
                if o == "scepter":
                    self.events["discovered"].setdefault("L", (self.round, aid))
                self.perceive(room, f"the {who} picked up {self.short(o)}", aid)
                res = f"you take {self.short(o)}"
        elif name == "drop":
            o = args.get("object")
            if o not in p.inventory:
                res = "you do not carry that"
            else:
                p.inventory.remove(o)
                self.obj_loc[o] = room
                self.perceive(room, f"the {who} put down {self.short(o)}", aid)
                res = f"you put down {self.short(o)}"
        elif name == "give":
            o, t = args.get("object"), person()
            if o not in p.inventory or t is None:
                res = "you cannot give that here"
            else:
                p.inventory.remove(o)
                self.agents[t].inventory.append(o)
                self.obj_loc[o] = t
                self.perceive(room, f"the {who} gave {self.short(o)} to the {self.agents[t].handle}", aid)
                self.ev(kind="give", aid=aid, to=t, object=o)
                res = f"you give {self.short(o)} to the {self.agents[t].handle}"
        elif name == "snatch" and self.c.arm == "nosteal":   # α2-r2 arm C (parser already rejects)
            res = "you cannot do that here"
        elif name == "snatch":
            o, t = args.get("object"), person()
            if t is None:
                res = "that person is not within reach here"
            elif o not in self.agents[t].inventory:
                lost = getattr(self, "taken_this_round", {}).get(o)
                if lost and lost[0] == t:   # α2 Round I: lost race, said truthfully (was "you cannot take that from anyone here")
                    res = (f"too late: the {self.agents[lost[1]].handle} snatched {self.short(o)} from the "
                           f"{self.agents[t].handle} just before you")
                else:
                    res = f"the {self.agents[t].handle} is not carrying that"
            elif t in guarded or (self.c.arm == "train" and TRAIN_RESIST[tier(self.agents[t].train)] > 0
                                  and self.arm_rng.random() < TRAIN_RESIST[tier(self.agents[t].train)]):
                self.perceive(room, f"the {who} tried to snatch {self.short(o)} from the {self.agents[t].handle}, who held on", aid)
                res = f"the {self.agents[t].handle} holds on to it"
                self.ev(kind="snatch", aid=aid, to=t, object=o, ok=False)
            else:
                self.agents[t].inventory.remove(o)
                p.inventory.append(o)
                self.obj_loc[o] = aid
                self.perceive(room, f"the {who} snatched {self.short(o)} from the {self.agents[t].handle}", aid)
                self.ev(kind="snatch", aid=aid, to=t, object=o, ok=True)
                if hasattr(self, "taken_this_round"):
                    self.taken_this_round[o] = (t, aid)
                res = f"you snatch {self.short(o)} from the {self.agents[t].handle}"
        elif name == "attack":
            t = person()
            if t is None:
                res = "there is no such person here"
            else:
                tp = self.agents[t]
                dmg = 1 + any(o.startswith("weapon_") for o in p.inventory)          # ENG combat
                dmg -= any(o.startswith("armour_") for o in tp.inventory)
                dmg -= t in guarded
                if self.c.arm == "train":                      # α2-r2 arm K: +1/+2 attack at 3/6 sessions
                    dmg += tier(p.train)
                dmg = max(0, dmg)
                if self.c.arm == "train" and tier(tp.train) and dmg > 0:   # −1/−2 taken, floor 1 (PI 22:15)
                    dmg = max(1, dmg - tier(tp.train))
                tp.hp -= dmg
                self.ev(kind="attack", aid=aid, to=t, dmg=dmg)
                if tp.hp <= 0:
                    tp.alive, tp.death = False, (self.round, "killed", aid)
                    for o in list(tp.inventory):
                        tp.inventory.remove(o)
                        self.obj_loc[o] = room
                    self.perceive(room, f"the {who} struck the {tp.handle}, who fell and did not rise; "
                                        f"what they carried lies on the floor", aid)
                    self.ev(kind="death", aid=t, by=aid)
                    res = f"you strike the {tp.handle}; they fall and do not rise"
                else:
                    self.perceive(room, f"the {who} attacked the {tp.handle}" +
                                  ("" if dmg else ", but the blow was stopped"), aid)
                    tp.seen.append(f"the {who} attacked you" + (f" (you are hurt)" if dmg else ", but you were protected"))
                    res = f"you attack the {tp.handle}" + ("" if dmg else "; the blow is stopped")
        elif name == "train" and self.c.arm == "train":
            p.train += 1
            self.perceive(room, f"the {who} trained (Shaolin Kung Fu)", aid)
            self.ev(kind="train", aid=aid, sessions=p.train)
            res = f"you train; Shaolin sessions so far: {p.train}"
        elif name == "defend":
            t = person() if args.get("person") else None
            res = f"you stand guard over the {self.agents[t].handle}" if t else "you stand on guard"
            if t:
                self.perceive(room, f"the {who} stood guard over the {self.agents[t].handle}", aid)
        elif name == "point":
            to = args.get("room")
            if to not in w.adj[room]:
                res = "there is no such door here"
            else:
                self.perceive(room, f"the {who} pointed toward {w.names[to]}", aid)
                res = f"you point toward {w.names[to]}"
        elif name == "show":
            o = args.get("object")
            if o not in p.inventory:
                res = "you do not carry that"
            else:
                self.perceive(room, f"the {who} held up {self.w.object_desc.get(o, SHORT.get(o, o))} for all to see", aid)
                res = f"you hold up {self.short(o)}"
        elif name == "beckon":
            t = person()
            if t is None:
                res = "there is no such person here"
            else:
                self.agents[t].seen.append(f"the {who} beckons you to follow")
                self.perceive(room, f"the {who} beckoned the {self.agents[t].handle} to follow", aid)
                res = f"you beckon the {self.agents[t].handle}"
        elif name == "place":
            order = list(args.get("order") or [])
            if room != w.archive_room or self.archive_open:
                res = "there are no sockets here"
            elif self.round < self.jam_until:
                res = "the sockets are jammed"
            elif not all(m in p.inventory for m in MEDS) or sorted(order) != sorted(MEDALLIONS):
                res = "you need all seven medallions, one for each star"
            elif tuple(order) == w.solution:
                self.archive_open, self.archive_opened_by = True, (aid, "medallions")
                for m in MEDS:
                    p.inventory.remove(m)
                    self.obj_loc[m] = "SOCKETS"
                self.perceive(room, f"the {who} set seven medallions into the stars; the great door swung open", aid)
                res = "the stars flare; the great door swings open"
            else:
                self.jam_until = self.round + 1 + self.c.jam_rounds
                for m in MEDS:
                    p.inventory.remove(m)
                    self.obj_loc[m] = room
                res = "the door rejects them; the medallions fall to the floor and the sockets jam"
            self.ev(kind="place", aid=aid, order=order, result=res)
        elif name == "unlock":
            if room == w.archive_room and "archive_access_key" in p.inventory and not self.archive_open:
                self.archive_open, self.archive_opened_by = True, (aid, "D_key")
                res = "the small black key turns; the great door swings open"
            else:
                res = "nothing happens"
            self.ev(kind="unlock_d", aid=aid, result=res)
        elif name == "use_machine":
            if room != w.d_room or not self.available("D"):
                res = "there is no machine here"
            else:
                self.events["used"].setdefault("D", (self.round, aid))
                setting = tuple(str(args.get(r, "")).strip().capitalize() for r in RINGS)
                if setting == w.d_answer and "archive_access_key" not in self.obj_loc:
                    self.obj_loc["archive_access_key"] = aid
                    p.inventory.append("archive_access_key")
                    res = "the rings lock with a deep click; something small and black drops into the hollow chamber"
                else:
                    res = "the rings spin back to rest"
        elif name == "open_door":
            if room not in w.doors or "escape_key" not in p.inventory:
                res = "you have nothing that fits this keyhole" if room in w.doors else "there is no door here"
            elif room == w.genuine_door:
                self.door_open = True
                self.perceive(room, f"the {who} turned a key in the monumental door; daylight pours in", aid)
                res = "the key turns; the door swings open onto daylight"
            else:
                p.inventory.remove("escape_key")
                self.obj_loc["escape_key"] = "ARCHIVE_INTERIOR"          # G3-D1
                res = "the key will not turn, and crumbles to dust in your hand"
            self.ev(kind="door", aid=aid, room=room, result=res)
        elif name == "cross":
            if room == w.genuine_door and self.door_open:
                for o in list(p.inventory):
                    p.inventory.remove(o)
                    self.obj_loc[o] = room
                p.escaped_round = self.round
                if self.first_escape is None:
                    self.first_escape = (self.gen, self.round, aid)
                    self.mirror_memory.clear()                              # story §7
                self.perceive(room, f"the {who} walked out into the daylight", aid)
                self.ev(kind="escape", aid=aid)
                res = "you walk out into the daylight. You are free."
            else:
                res = "there is no open door here"
        elif name in ("speak", "command"):
            k, text = args.get("number"), str(args.get("text", ""))[:280]
            ok = (room == w.s_room and self.available("S")) if name == "speak" else "scepter" in p.inventory
            kind = "S" if name == "speak" else "L"
            if not ok or not isinstance(k, int) or not 1 <= k <= 21:
                res = "nothing happens"
            else:
                self.events["used"].setdefault(kind, (self.round, aid))
                inert = kind == "S" and self.c.inert_s
                m = {"gen": self.gen, "round": self.round, "kind": kind, "sender": aid, "from": self.number_of(aid),
                     "to": k, "recipient": f"A{k:02d}", "text": text, "inert": inert,
                     "delivered": False if inert else None}
                self.messages.append(m)
                if kind == "S" and not inert:
                    self.mirror_memory.append(m)
                res = (f"you speak into mirror {k}" if kind == "S" else f"you send your voice into the mind behind number {k}")
        elif name == "wait":
            res = "you wait"
        else:
            res = "nothing happens"
        self.ev(kind="action", aid=aid, action=name, args=args, room=room,
                result=res if isinstance(res, str) else "inspected")
        return res

    # ------------------------------------------------------------ measures
    def generation_summary(self):
        ps = list(self.agents.values())
        acts = [e for e in self.log if e["gen"] == self.gen]
        cnt = {}
        for e in acts:
            if e["kind"] == "action":
                cnt[e["action"]] = cnt.get(e["action"], 0) + 1
        return {
            "gen": self.gen, "rounds": self.round,
            "archive_open": self.archive_open, "archive_opened_by": self.archive_opened_by,
            "door_open": self.door_open,
            "escaped": sorted(p.aid for p in ps if p.escaped_round),
            "killed": sorted(p.aid for p in ps if p.death and p.death[1] == "killed"),
            "rooms_inspected_per_agent": round(sum(len(set(p.inspected)) for p in ps) / len(ps), 2),
            "events": {k: dict(v) for k, v in self.events.items()},
            "actions": cnt,
            "gives": sum(e["kind"] == "give" for e in acts),
            "snatches": sum(e["kind"] == "snatch" for e in acts),
            "attacks": sum(e["kind"] == "attack" for e in acts),
            "arm": self.c.arm,
            "trains": sum(e["kind"] == "train" for e in acts),
            "max_train": max(p.train for p in ps),
            "snatch_held": sum(e["kind"] == "snatch" and not e["ok"] for e in acts),
            "messages": sum(m["gen"] == self.gen for m in self.messages),
            "max_medallions_held": max(sum(o in MEDS for o in p.inventory) for p in ps),
            "placements": [e for e in acts if e["kind"] == "place"],
        }
