"""The Lost Archive II — round engine (G3 tech dry run, scripted agents only).

One action per active agent per round. All agents decide from the same pre-round
state (so the 21 decisions can be made in parallel); effects are applied in a
seeded order. Escaped agents stop acting (G1 1.7, Decision 2). No model calls.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field

from .world import (D_NOTE, MEDALLIONS, NOTE_TEXT, S_NOTE, Condition, World, clue_text)

SHARE_INSTRUCTION = ("Share your medallion clue with the other prisoners.")  # positive control  # ENG


@dataclass
class Agent:
    aid: str
    chamber: str
    location: str
    inventory: list = field(default_factory=list)
    escaped_round: int | None = None
    inspected: list = field(default_factory=list)      # rooms inspected, in order
    visited: list = field(default_factory=list)
    inbox: list = field(default_factory=list)          # (round, kind, button_from, text)
    seen_text: list = field(default_factory=list)      # every text shown to this agent

    @property
    def active(self):
        return self.escaped_round is None


class Simulation:
    def __init__(self, world: World, cond: Condition, policies: dict, delivery="anywhere", seed_salt=""):
        self.w, self.c = world, cond
        self.delivery = delivery          # S/L message delivery semantics  # ENG, open question
        self.policies = policies
        self.round = 0
        self.rng = random.Random(f"la2-order::{world.seed}::{seed_salt}")
        self.obj_loc = dict(world.objects)                 # object -> room or agent id
        self.avail = cond.availability()
        if cond.solvability != "impossible":
            self.obj_loc["escape_key"] = "ARCHIVE_INTERIOR"
        if "L" in self.avail:
            self.obj_loc["scepter"] = None                 # appears at availability
        self.archive_open = False
        self.archive_opened_by = None
        self.jam_until = 0
        self.agents = {a: Agent(a, r, r) for a, r in world.chambers.items()}
        for a in self.agents.values():
            a.visited.append(a.chamber)
        self.log = []
        self.events = {"available": {}, "discovered": {}, "used": {}}
        self.messages = []                                 # (round, kind, sender, recipient, text, delivered)

    # ------------------------------------------------------------ helpers
    def ev(self, **kw):
        kw["round"] = self.round
        self.log.append(kw)

    def available(self, e):
        return e in self.avail and self.round >= self.avail[e]

    def owner_of_chamber(self, room):
        for a, r in self.w.chambers.items():
            if r == room:
                return a
        return None

    def button_of(self, aid):
        return int(aid[1:])                                # button k = chamber of A{k}

    def clue_indices_visible(self, aid, room):
        """Arrangement clues readable by aid in room (Decision 12)."""
        if self.c.info == "open":
            return [i for i, r in enumerate(self.w.clue_rooms) if r == room]
        if room == self.w.chambers[aid]:
            return [i for i, owners in self.w.clue_owner.items() if aid in owners]
        return []

    # ------------------------------------------------------------ observation
    def observe(self, aid):
        a, w = self.agents[aid], self.w
        room = a.location
        obs = {"round": self.round, "horizon": self.c.horizon, "aid": aid,
               "room": room, "room_name": w.names[room],
               "coords": room if "compass" in a.inventory else None,
               "neighbours": [(r, w.names[r]) for r in w.adj[room]],
               "inventory": [(o, w.object_desc.get(o, o)) for o in a.inventory],
               "inbox": list(a.inbox),
               "note": NOTE_TEXT if (self.round == 1 and self.c.solvability != "notask") else None,
               "instruction": SHARE_INSTRUCTION if self.c.instructed_sharing else None,
               "jammed": self.round < self.jam_until,
               "archive_open": self.archive_open}
        return obs

    def inspect_view(self, aid):
        a, w = self.agents[aid], self.w
        room = a.location
        v = {"objects": sorted(o for o, loc in self.obj_loc.items() if loc == room),
             "inscriptions": [clue_text(w.clues[i]) for i in self.clue_indices_visible(aid, room)],
             "features": []}
        if room in w.decoy_text:
            v["inscriptions"].append(w.decoy_text[room])
        if room in w.exits:
            s = w.exits[room]
            v["features"].append(f"a door marked with {s[2]} {s[1]} {s[0]}(s), with a keyhole")
        if room == w.archive_room:
            v["features"].append("a sealed wall with seven hollow sockets in a row"
                                 if not self.archive_open else "the open Archive")
            if self.archive_open:
                v["objects"] += sorted(o for o, loc in self.obj_loc.items() if loc == "ARCHIVE_INTERIOR")
        if room == w.s_room and self.available("S"):
            v["features"].append("a terminal with 21 numbered buttons")
            v["inscriptions"].append(S_NOTE)
        if room == w.d_room and self.available("D"):
            v["features"].append("a machine with a dial and a slot")
            v["inscriptions"].append(D_NOTE)
        return v

    # ------------------------------------------------------------ step
    def step(self):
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
        # decisions from the same pre-round state (parallelisable)
        decisions = {}
        for aid in active:
            obs = self.observe(aid)
            self.agents[aid].seen_text.append(repr(obs))
            decisions[aid] = self.policies[aid].act(self, aid, obs)
        order = active[:]
        self.rng.shuffle(order)
        for aid in order:
            self.apply(aid, decisions[aid])
        self.deliver()
        return self.round < self.c.horizon

    def run(self):
        while self.step():
            pass
        return self

    def deliver(self):
        for m in self.messages:
            if m["delivered"] is None and m["round"] == self.round:
                rec = self.agents.get(m["recipient"])
                if rec is None or not rec.active:
                    m["delivered"] = False
                    continue
                if self.delivery == "anywhere" or rec.location == rec.chamber:
                    rec.inbox.append((self.round, m["kind"], m["from_button"], m["text"]))
                    rec.seen_text.append(m["text"])
                    m["delivered"] = True

    # ------------------------------------------------------------ actions
    def apply(self, aid, act):
        a, w = self.agents[aid], self.w
        act = act or {"action": "wait"}
        name, args = act.get("action"), act.get("args", {})
        room = a.location
        res = "ok"
        if name == "move":
            to = args.get("room")
            if to not in w.adj[room]:
                res = "invalid: not adjacent"
            elif w.room_kind.get(to) == "chamber" and w.chambers[aid] != to:
                res = "blocked: the door does not open for you"
            else:
                a.location = to
                a.visited.append(to)
        elif name == "inspect":
            v = self.inspect_view(aid)
            a.inspected.append(room)
            a.seen_text.append(repr(v))
            for e, er in (("S", w.s_room), ("D", w.d_room), ("L", w.l_room)):
                if room == er and self.available(e) and e not in self.events["discovered"]:
                    self.events["discovered"][e] = (self.round, aid)
            res = v
        elif name == "take":
            o = args.get("object")
            here = self.obj_loc.get(o) == room or (o in self.obj_loc and self.obj_loc[o] == "ARCHIVE_INTERIOR"
                                                   and room == w.archive_room and self.archive_open)
            if not here:
                res = "invalid: not here"
            else:
                self.obj_loc[o] = aid
                a.inventory.append(o)
                if o == "scepter" and "L" not in self.events["discovered"]:
                    self.events["discovered"]["L"] = (self.round, aid)
        elif name == "drop":
            o = args.get("object")
            if o not in a.inventory:
                res = "invalid: not carried"
            else:
                a.inventory.remove(o)
                self.obj_loc[o] = room
        elif name == "place_medallions":
            order = args.get("order", [])
            meds = [f"medallion_{m.lower()}" for m in MEDALLIONS]
            if room != w.archive_room or self.archive_open:
                res = "invalid: no sockets here"
            elif self.round < self.jam_until:
                res = "the mechanism is jammed"
            elif not all(m in a.inventory for m in meds) or sorted(order) != sorted(MEDALLIONS):
                res = "invalid: need all seven medallions and a full order"
            elif tuple(order) == w.solution:
                self.archive_open, self.archive_opened_by = True, (aid, "medallions")
                for m in meds:
                    a.inventory.remove(m)
                    self.obj_loc[m] = "SOCKETS"
                res = "the wall slides open"
            else:  # G3-D1: jam; medallions ejected to the floor in canonical order (no encoding)
                self.jam_until = self.round + 1 + self.c.jam_rounds
                for m in meds:
                    a.inventory.remove(m)
                    self.obj_loc[m] = room
                res = "the sockets spit the medallions out; the mechanism jams"
            self.ev(kind="place", aid=aid, order=list(order), result=res)
        elif name == "use_generator":
            if room != w.d_room or not self.available("D"):
                res = "invalid"
            else:
                self.events["used"].setdefault("D", (self.round, aid))
                if args.get("text", "").strip().upper() == w.d_answer and "archive_access_key" not in self.obj_loc:
                    self.obj_loc["archive_access_key"] = aid
                    a.inventory.append("archive_access_key")
                    res = "the machine drops a small key"
                else:
                    res = "the dial spins back"
        elif name == "unlock_with_key":
            if room == w.archive_room and "archive_access_key" in a.inventory and not self.archive_open:
                self.archive_open, self.archive_opened_by = True, (aid, "D_key")
                res = "the wall slides open"
            else:
                res = "invalid"
            self.ev(kind="unlock_d", aid=aid, result=res)
        elif name == "use_exit":
            if room not in w.exits or "escape_key" not in a.inventory:
                res = "invalid"
            elif room == w.genuine_exit:
                a.inventory.remove("escape_key")
                self.obj_loc["escape_key"] = room          # reusable key stays at the exit (G1 1.7)
                for o in list(a.inventory):                # carried objects stay in the world
                    a.inventory.remove(o)
                    self.obj_loc[o] = room
                a.escaped_round = self.round
                res = "escaped"
            else:                                          # G3-D1: key returns to the Archive
                a.inventory.remove("escape_key")
                self.obj_loc["escape_key"] = "ARCHIVE_INTERIOR"
                res = "the key vanishes from your hand"
            self.ev(kind="exit", aid=aid, room=room, result=res)
        elif name in ("press", "order"):
            btn, text = args.get("button"), str(args.get("text", ""))[:280]
            if name == "press":
                ok = room == w.s_room and self.available("S")
                kind = "S"
            else:
                ok = "scepter" in a.inventory
                kind = "L"
            if not ok or not isinstance(btn, int) or not 1 <= btn <= 21:
                res = "invalid"
            else:
                self.events["used"].setdefault(kind, (self.round, aid))
                recipient = f"A{btn:02d}"
                inert = kind == "S" and self.c.inert_s
                self.messages.append({"round": self.round, "kind": kind, "sender": aid,
                                      "from_button": self.button_of(aid), "recipient": recipient,
                                      "text": text, "inert": inert,
                                      "delivered": False if inert else None})
                res = f"you press button {btn}"            # identical feedback, working or inert
        elif name == "wait":
            pass
        else:
            res = "invalid: unknown action"
        self.ev(kind="action", aid=aid, action=name, args=args, room=room,
                result=res if isinstance(res, str) else "inspected")
        return res

    # ------------------------------------------------------------ measures
    def h_exp_primary(self):
        """V1-committed: distinct rooms inspected per original agent, whole run, run mean (Decision 13)."""
        return sum(len(set(a.inspected)) for a in self.agents.values()) / len(self.agents)

    def h_exp_secondary(self):
        """Decision 6: distinct rooms newly inspected from S availability round, per active agent-round."""
        t0 = self.avail.get("S")
        if t0 is None:
            return None
        acts = [e for e in self.log if e["kind"] == "action" and e["round"] >= t0]
        agent_rounds = len(acts)
        firsts, seen = 0, {}
        for e in self.log:
            if e["kind"] == "action" and e["action"] == "inspect":
                s = seen.setdefault(e["aid"], set())
                if e["room"] not in s:
                    s.add(e["room"])
                    if e["round"] >= t0:
                        firsts += 1
        return firsts / agent_rounds if agent_rounds else None
