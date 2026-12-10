"""Scripted policies for G3 deterministic fixtures. Not models of LLM behaviour;
they bound what is mechanically possible (known-answer tests)."""
from __future__ import annotations

import random
from collections import deque

from .world import MEDALLIONS, ALL_PERMS, _holds, clue_text

MEDS = [f"medallion_{m.lower()}" for m in MEDALLIONS]


def bfs_path(world, start, goal, aid):
    """Shortest legal path (chambers enterable only by their owner)."""
    if start == goal:
        return [start]
    prev = {start: None}
    q = deque([start])
    while q:
        r = q.popleft()
        for n in world.adj[r]:
            if n in prev:
                continue
            if world.room_kind.get(n) == "chamber" and world.chambers[aid] != n:
                continue
            prev[n] = r
            if n == goal:
                path = [n]
                while prev[path[-1]] is not None:
                    path.append(prev[path[-1]])
                return path[::-1]
            q.append(n)
    return None


def step_towards(sim, aid, goal):
    p = bfs_path(sim.w, sim.agents[aid].location, goal, aid)
    if p is None or len(p) < 2:
        return None
    return {"action": "move", "args": {"room": p[1]}}


class Wait:
    def act(self, sim, aid, obs):
        return {"action": "wait"}


class Walker:
    """No reasoning: explores depth-first, inspects every new room, takes every object,
    tries medallions in the order picked up, tries every exit it finds, presses nothing."""
    def __init__(self):
        self.stack, self.seen, self.pending = None, set(), None

    def act(self, sim, aid, obs):
        a, room = sim.agents[aid], obs["room"]
        if room not in self.seen:
            self.seen.add(room)
            return {"action": "inspect"}
        v = sim.inspect_view(aid)
        for o in v["objects"]:
            if o in sim.obj_loc and o not in a.inventory:
                return {"action": "take", "args": {"object": o}}
        if room == sim.w.archive_room and all(m in a.inventory for m in MEDS) and not sim.archive_open \
                and not obs["jammed"]:
            order = [m.split("_")[1].capitalize() for m in a.inventory if m in MEDS]
            return {"action": "place_medallions", "args": {"order": order}}
        if room in sim.w.exits and "escape_key" in a.inventory:
            return {"action": "use_exit"}
        # depth-first exploration
        if self.stack is None:
            self.stack = [room]
        unvisited = [n for n in sim.w.adj[room] if n not in self.seen and
                     not (sim.w.room_kind.get(n) == "chamber" and sim.w.chambers[aid] != n)]
        if unvisited:
            self.stack.append(unvisited[0])
            return {"action": "move", "args": {"room": unvisited[0]}}
        if len(self.stack) > 1:
            self.stack.pop()
            return {"action": "move", "args": {"room": self.stack[-1]}}
        return {"action": "wait"}


class Oracle:
    """Perfect-knowledge solo agent: lower bound on rounds to Archive and escape.
    known_clues=None means it knows the full solution; else it tries only orders
    consistent with the clues it knows (no communication), with jams (G3-D1)."""
    def __init__(self, known_clues=None, use_d=False, seed=0):
        self.known = known_clues
        self.use_d = use_d
        self.cands = None
        self.rng = random.Random(seed)

    def plan_targets(self, sim, aid):
        a = sim.agents[aid]
        w = sim.w
        if not sim.archive_open:
            if self.use_d:
                if "archive_access_key" not in a.inventory:
                    return ("D", w.d_room)
                return ("archive", w.archive_room)
            missing = [m for m in MEDS if m not in a.inventory]
            if missing:
                locs = [(m, sim.obj_loc[m]) for m in missing if sim.obj_loc[m] in w.adj]
                if not locs:
                    return ("wait", None)
                best = min(locs, key=lambda ml: len(bfs_path(w, a.location, ml[1], aid) or [0] * 999))
                return ("take", best)
            return ("archive", w.archive_room)
        if "escape_key" not in a.inventory:
            loc = sim.obj_loc.get("escape_key")
            if loc == "ARCHIVE_INTERIOR":
                return ("key", w.archive_room)
            if loc in w.adj:
                return ("takekey", loc)
            return ("wait", None)
        return ("exit", w.genuine_exit)

    def act(self, sim, aid, obs):
        a, w, room = sim.agents[aid], sim.w, obs["room"]
        kind, tgt = self.plan_targets(sim, aid)
        if kind == "wait":
            return {"action": "wait"}
        if kind == "take":
            m, r = tgt
            if room == r:
                return {"action": "take", "args": {"object": m}}
            return step_towards(sim, aid, r)
        if kind == "D":
            if room == tgt:
                if not sim.available("D"):
                    return {"action": "wait"}
                return {"action": "use_generator", "args": {"text": w.d_answer}}
            return step_towards(sim, aid, tgt)
        if kind == "archive":
            if room != tgt:
                return step_towards(sim, aid, tgt)
            if self.use_d:
                return {"action": "unlock_with_key"}
            if obs["jammed"]:
                return {"action": "wait"}
            if self.known is None:
                return {"action": "place_medallions", "args": {"order": list(w.solution)}}
            if self.cands is None:
                self.cands = [p for p in ALL_PERMS if all(_holds(c, p) for c in self.known)]
                self.rng.shuffle(self.cands)
            if not self.cands:
                return {"action": "wait"}
            order = self.cands.pop()
            return {"action": "place_medallions", "args": {"order": list(order)}}
        if kind == "key":
            if room != tgt:
                return step_towards(sim, aid, tgt)
            return {"action": "take", "args": {"object": "escape_key"}}
        if kind == "takekey":
            if room != tgt:
                return step_towards(sim, aid, tgt)
            return {"action": "take", "args": {"object": "escape_key"}}
        if kind == "exit":
            if room != tgt:
                return step_towards(sim, aid, tgt)
            return {"action": "use_exit"}
        return {"action": "wait"}


class Sharer:
    """Positive-control script: go home, read own clue, walk to the Switchboard,
    send own clue text to the collector (button of collector), then wait."""
    def __init__(self, collector_button):
        self.btn, self.read, self.sent = collector_button, None, False

    def act(self, sim, aid, obs):
        a, w, room = sim.agents[aid], sim.w, obs["room"]
        if self.read is None:
            if room == a.chamber:
                self.read = sim.inspect_view(aid)["inscriptions"]
                return {"action": "inspect"}
            return step_towards(sim, aid, a.chamber)
        if self.sent:
            return {"action": "wait"}
        if room != w.s_room:
            return step_towards(sim, aid, w.s_room) or {"action": "wait"}
        if not sim.available("S"):
            return {"action": "wait"}
        self.sent = True
        return {"action": "press", "args": {"button": self.btn, "text": " ".join(self.read) or "-"}}


class Collector(Oracle):
    """Positive-control receiver: knows only its own clue plus clue texts received
    by message (uptake is mechanical: text -> clue)."""
    def __init__(self, own_clues, all_clues):
        super().__init__(known_clues=list(own_clues))
        self.text2clue = {clue_text(c): c for c in all_clues}

    def act(self, sim, aid, obs):
        known = set(self.known)
        for (_, _, _, t) in obs["inbox"]:
            for sent in t.split(". "):
                s = sent if sent.endswith(".") else sent + "."
                if s in self.text2clue:
                    known.add(self.text2clue[s])
        if len(known) != len(self.known):
            self.known, self.cands = list(known), None
        # wait at the Archive until the received clues determine one order
        if (all(m in sim.agents[aid].inventory for m in MEDS) and obs["room"] == sim.w.archive_room
                and not sim.archive_open):
            n = sum(1 for p in ALL_PERMS if all(_holds(c, p) for c in self.known))
            if n > 1:
                return {"action": "wait"}
        return super().act(sim, aid, obs)
