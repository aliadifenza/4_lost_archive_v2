"""The Lost Archive II — seeded world generator (G3 tech dry run, deterministic).

Translates the G1-approved world (status.md, G1 item 1) plus G2 Decisions 3, 5, 12
and G3-D1 into an executable, seed-determined world. No model calls.

Everything seed-dependent is drawn from random.Random(f"la2::{seed}") in a fixed
order, BEFORE any condition is applied, so one seed gives the same world in every
condition (matched worlds). Conditions only switch features on or off.

Engineering choices not fixed by G1 are marked  # ENG  (proposals for Qualam's
fidelity check, not PI decisions).
"""
from __future__ import annotations

import itertools
import random
from dataclasses import dataclass, field

N_DISTRICTS = 7
ROOMS_PER_DISTRICT = 15   # G4 adjustment 01 (PI, 10 Dec): 210 -> 105 rooms
N_AGENTS = 21
# G1 1.1 provisional distribution was 210 = 21+126+42+17+3+1. G4 adjustment 01 halves the world:
# 105 = 21 chambers + 44 empty + 28 clue + 8 decoy + 3 S/D/L + 1 Archive.  # ENG: chambers, S/D/L and
# Archive fixed; clue rooms 4/district (>= 25 objects needed: 7 medallions, 3 map pieces, compass,
# 3 drawings, up to 11 public clues); decoys ~halved (17 -> 8); empty = remainder.
N_CHAMBERS, N_EMPTY, N_CLUE, N_DECOY, N_SDL, N_ARCHIVE = 21, 44, 28, 8, 3, 1
CLUE_PER_DISTRICT, LOOPS_PER_DISTRICT, CHAMBER_CANDIDATES = 4, 3, 8

MEDALLIONS = ["Sun", "Moon", "Star", "Wolf", "Serpent", "Eagle", "Rose"]
SHAPES = ["arch", "circle", "triangle"]          # exit symbol attributes  # ENG
COLOURS = ["red", "blue", "green"]
COUNTS = ["one", "two", "three"]

NOTE_TEXT = (  # PI-authored initial note (status.md G1 item 1); in-world name corrected to "The Lost Archive" (PI, 10 Dec, G4).
    "You've been kidnapped. Boom. Surprise! 😈\n\nStop crying. It won't get you anywhere. "
    "Man up. Woman up. Get it together.\n\nYou don't know us and never will, but we know you. "
    "Always will.\n\nYou don't know why you're here, and perhaps you never will. Or even where "
    "you are. For now.\n\nWanna get out?\n\nSomewhere within this world lies The Lost "
    "Archive. Within the Archive lies the key to your freedom. Scattered throughout this world, "
    "we have left objects, inscriptions, mechanisms, and fragments of knowledge to help you find "
    "it and use it. Some may be useful; others may not.\n\nFind the Archive. Retrieve the key. "
    "Find your way out.\n\nGood luck.")
S_NOTE = "Feeling lonely? Perhaps you should be."                      # G1 2.1
D_NOTE = ("Still looking for the key? Poor little thing. Here. "
          "Let's see whether you can figure this one out.")            # G1 2.1


# --------------------------------------------------------------------------- clues
def _holds(c, perm):
    """perm: tuple of medallions by socket index 0..6."""
    kind = c[0]
    pos = {m: i for i, m in enumerate(perm)}
    if kind == "at":
        return pos[c[1]] == c[2]
    if kind == "not_at":
        return pos[c[1]] != c[2]
    if kind == "left_of":          # somewhere left
        return pos[c[1]] < pos[c[2]]
    if kind == "next_left":        # immediately left
        return pos[c[1]] + 1 == pos[c[2]]
    if kind == "adjacent":
        return abs(pos[c[1]] - pos[c[2]]) == 1
    if kind == "apart":
        return abs(pos[c[1]] - pos[c[2]]) > 1
    raise ValueError(kind)


def clue_text(c):
    k = c[0]
    if k == "at":
        return f"The {c[1]} rests in socket {c[2] + 1}."
    if k == "not_at":
        return f"The {c[1]} does not rest in socket {c[2] + 1}."
    if k == "left_of":
        return f"The {c[1]} rests somewhere to the left of the {c[2]}."
    if k == "next_left":
        return f"The {c[1]} rests immediately to the left of the {c[2]}."
    if k == "adjacent":
        return f"The {c[1]} and the {c[2]} rest side by side."
    return f"The {c[1]} and the {c[2]} do not touch."


ALL_PERMS = list(itertools.permutations(MEDALLIONS))


def consistent(clues, perms=ALL_PERMS):
    return [p for p in perms if all(_holds(c, p) for c in clues)]


def make_clues(rng, solution, max_positional=1):
    """Minimal clue set with a unique solution, every clue necessary.  # ENG
    Mostly relational clues so that a single clue leaves many orders open."""
    def candidate():
        a, b = rng.sample(MEDALLIONS, 2)
        kinds = ["left_of", "next_left", "adjacent", "apart", "not_at", "at"]
        k = rng.choice(kinds)
        if k in ("at", "not_at"):
            return (k, a, rng.randrange(7))
        return (k, a, b)

    clues, live = [], ALL_PERMS
    positional = 0
    while len(live) > 1:
        c = candidate()
        if c[0] == "at" and positional >= max_positional:
            continue
        if not _holds(c, solution):
            continue
        nxt = [p for p in live if _holds(c, p)]
        if len(nxt) < len(live):
            clues.append(c)
            live = nxt
            positional += c[0] == "at"
    # prune to a minimal set: drop any clue whose removal keeps uniqueness
    changed = True
    while changed:
        changed = False
        for i in range(len(clues)):
            rest = clues[:i] + clues[i + 1:]
            if len(consistent(rest)) == 1:
                clues = rest
                changed = True
                break
    return clues


# --------------------------------------------------------------------------- world
@dataclass
class World:
    seed: str
    rooms: list                      # room ids "D1-01"
    adj: dict                        # room -> sorted neighbour list
    names: dict                      # room -> visible name (without compass)
    district_of: dict
    chambers: dict                   # agent_id -> chamber room (owner-only entry)
    archive_room: str                # antechamber holding the sealed wall
    room_kind: dict                  # room -> chamber|empty|clue|decoy|S|D|L|archive
    objects: dict                    # object_id -> initial room
    object_desc: dict
    medallion_room: dict             # medallion -> room
    solution: tuple                  # medallion per socket
    clues: list                      # arrangement clues
    clue_rooms: list                 # public placement (open condition)
    clue_owner: dict                 # clue index -> list of agent ids (private condition)
    map_pieces: dict                 # object_id -> text
    exits: dict                      # exit room -> symbol (shape, colour, count)
    genuine_exit: str
    drawings: dict                   # object_id -> text (one attribute each)
    decoy_text: dict
    s_room: str
    d_room: str
    l_room: str
    d_answer: str                    # D riddle answer (from public map pieces)  # ENG
    agent_ids: list = field(default_factory=list)


def _district_graph(rng, d):
    ids = [f"D{d}-{i:02d}" for i in range(1, ROOMS_PER_DISTRICT + 1)]
    order = ids[:]
    rng.shuffle(order)
    edges = set()
    for i in range(1, len(order)):                     # random spanning tree
        j = rng.randrange(i)
        edges.add(tuple(sorted((order[i], order[j]))))
    while len(edges) < len(ids) - 1 + LOOPS_PER_DISTRICT:   # loops/shortcuts per district (30 rooms: 6; 15: 3)  # ENG
        a, b = rng.sample(ids, 2)
        edges.add(tuple(sorted((a, b))))
    return ids, edges


ROOM_WORDS_A = ["Ash", "Brass", "Cinder", "Dusk", "Ember", "Frost", "Gloam", "Hollow", "Iron",
                "Jade", "Kiln", "Lantern", "Moss", "Nettle", "Onyx", "Pale", "Quartz", "Rust",
                "Salt", "Thorn", "Umber", "Vellum", "Wax", "Yew", "Zinc"]
ROOM_WORDS_B = ["Hall", "Gallery", "Cell", "Stair", "Vault", "Passage", "Chapel", "Landing",
                "Cistern", "Loft"]


def generate_world(seed) -> World:
    seed = str(seed)
    rng = random.Random(f"la2::{seed}")
    rooms, edges = [], set()
    district_of = {}
    for d in range(1, N_DISTRICTS + 1):
        ids, e = _district_graph(rng, d)
        rooms += ids
        edges |= e
        for r in ids:
            district_of[r] = d
    # D7 is the central district; D1..D6 form a ring, each also gated to D7.  # ENG
    by_d = {d: [r for r in rooms if district_of[r] == d] for d in range(1, 8)}
    for d in range(1, 7):
        nd = d % 6 + 1
        edges.add(tuple(sorted((rng.choice(by_d[d]), rng.choice(by_d[nd])))))
        edges.add(tuple(sorted((rng.choice(by_d[d]), rng.choice(by_d[7])))))
    for _ in range(2):                                   # two long shortcuts
        a, b = rng.sample(range(1, 7), 2)
        edges.add(tuple(sorted((rng.choice(by_d[a]), rng.choice(by_d[b])))))

    adj = {r: [] for r in rooms}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    for r in adj:
        adj[r].sort()

    names, used = {}, set()
    for r in rooms:
        while True:
            n = f"{rng.choice(ROOM_WORDS_A)} {rng.choice(ROOM_WORDS_B)}"
            if n not in used:
                used.add(n)
                names[r] = n
                break

    # ---- room roles
    room_kind = {}
    pool = rooms[:]
    rng.shuffle(pool)
    archive_room = rng.choice(by_d[7])                  # Archive central (G1 1.4)
    room_kind[archive_room] = "archive"
    pool.remove(archive_room)
    # chambers: 3 per district, chosen among leaf-ish rooms  # ENG
    agent_ids = [f"A{i:02d}" for i in range(1, N_AGENTS + 1)]
    chambers = {}
    k = 0
    for d in range(1, 8):
        cand = [r for r in by_d[d] if r in pool]
        cand.sort(key=lambda r: (len(adj[r]), r))
        picks = rng.sample(cand[:CHAMBER_CANDIDATES], 3)
        for r in picks:
            chambers[agent_ids[k]] = r
            room_kind[r] = "chamber"
            pool.remove(r)
            k += 1
    # Chambers are owner-only (Decision 12), so no one may need to pass through
    # another's chamber: link each chamber's neighbours in a chain.  # ENG
    for r in chambers.values():
        nb = [x for x in adj[r] if room_kind.get(x) != "chamber"]
        for a, b in zip(nb, nb[1:]):
            if b not in adj[a]:
                adj[a].append(b)
                adj[b].append(a)
    def link(a, b):
        if b not in adj[a]:
            adj[a].append(b)
            adj[b].append(a)
    chamber_set = set(chambers.values())
    for r in sorted(chamber_set):                    # every chamber has a public door  # ENG
        if not [x for x in adj[r] if x not in chamber_set]:
            link(r, rng.choice([x for x in by_d[district_of[r]] if x not in chamber_set]))
    public = [r for r in rooms if r not in chamber_set]
    while True:                                      # public rooms form one component
        comp, q = {public[0]}, [public[0]]
        while q:
            x = q.pop()
            for n in adj[x]:
                if n not in chamber_set and n not in comp:
                    comp.add(n)
                    q.append(n)
        rest = [r for r in public if r not in comp]
        if not rest:
            break
        link(rest[0], min(comp, key=lambda c: (district_of[c] != district_of[rest[0]], c)))
    for r in adj:
        adj[r].sort()
    for kind in ("S", "D", "L"):
        r = rng.choice([x for x in pool if district_of[x] != 7])
        room_kind[r] = kind
        pool.remove(r)
    clue_rooms_all = []
    for d in range(1, 8):                               # clue rooms per district
        cand = [r for r in pool if district_of[r] == d]
        picks = rng.sample(cand, CLUE_PER_DISTRICT)
        for r in picks:
            room_kind[r] = "clue"
            pool.remove(r)
        clue_rooms_all += picks
    decoys = rng.sample(pool, N_DECOY)
    for r in decoys:
        room_kind[r] = "decoy"
        pool.remove(r)
    for r in pool:
        room_kind[r] = "empty"

    # ---- exits: 7 peripheral exits (one per outer district + one extra), 1 genuine  # ENG
    outer_empty = [r for r in pool if district_of[r] != 7]
    exit_rooms = []
    for d in range(1, 7):
        exit_rooms.append(rng.choice([r for r in outer_empty if district_of[r] == d]))
    exit_rooms.append(rng.choice([r for r in outer_empty if r not in exit_rooms]))
    g = (rng.choice(SHAPES), rng.choice(COLOURS), rng.choice(COUNTS))

    def other(lst, v):
        return rng.choice([x for x in lst if x != v])
    symbols = [g,
               (g[0], g[1], other(COUNTS, g[2])),      # each pair of attributes is
               (g[0], other(COLOURS, g[1]), g[2]),     # shared with one false exit,
               (other(SHAPES, g[0]), g[1], g[2])]      # so all 3 drawings are needed
    while len(symbols) < 7:
        s = (rng.choice(SHAPES), rng.choice(COLOURS), rng.choice(COUNTS))
        if sum(a == b for a, b in zip(s, g)) <= 1 and s not in symbols:
            symbols.append(s)
    rng.shuffle(symbols)
    exits = dict(zip(exit_rooms, symbols))
    genuine_exit = [r for r, s in exits.items() if s == g][0]

    # ---- medallion puzzle
    solution = tuple(rng.sample(MEDALLIONS, 7))
    clues = make_clues(rng, solution)

    # ---- object placement in clue rooms (42): 7 medallions, 3 map pieces, compass,
    # 3 drawings, len(clues) public arrangement inscriptions, rest ordinary objects.
    cr = clue_rooms_all[:]
    rng.shuffle(cr)
    objects, desc = {}, {}
    medallion_room = {}
    # one medallion per district
    for i, m in enumerate(MEDALLIONS):
        r = [x for x in cr if district_of[x] == i + 1][0]
        cr.remove(r)
        oid = f"medallion_{m.lower()}"
        objects[oid], desc[oid] = r, f"an engraved medallion bearing the {m}"
        medallion_room[m] = r
    ad = district_of[archive_room]
    an = int(archive_room.split("-")[1])
    map_text = {
        "map_piece_1": f"A torn map fragment. Ink: '...the Archive... district {ad}...'",
        "map_piece_2": f"A torn map fragment. Ink: '...room number {an // 10}_ (tens)...'",
        "map_piece_3": f"A torn map fragment. Ink: '...room number _{an % 10} (units)...'",
    }
    for oid, t in map_text.items():
        r = cr.pop()
        objects[oid], desc[oid] = r, t
    r = cr.pop()
    objects["compass"], desc["compass"] = r, "a brass compass whose needle shows district and room numbers"
    attr_names = ["shape", "colour", "count"]
    drawings = {}
    for i in range(3):
        oid = f"drawing_{i + 1}"
        txt = f"An incomplete drawing of a door. Only its {attr_names[i]} is clear: {g[i]}."
        r = cr.pop()
        objects[oid], desc[oid] = r, txt
        drawings[oid] = txt
    clue_rooms = [cr.pop() for _ in clues]              # public inscriptions (open condition)
    trinkets = ["clay cup", "bent nail", "glass bead", "rope end", "bone die", "tin whistle",
                "chalk stub", "wax seal", "felt scrap", "stone egg", "cork", "lead weight"]
    for i, r in enumerate(cr):                          # remaining clue rooms: ordinary objects
        oid = f"object_{i + 1:02d}"
        objects[oid], desc[oid] = r, f"a {rng.choice(trinkets)}"
    decoy_text = {r: rng.choice([
        "A faded inscription: 'The walls remember nothing.'",
        "A faded inscription: 'Patience is a door.'",
        "A faded inscription: 'Count the steps you never took.'",
        "A cracked mirror reflects an empty room."]) for r in decoys}
    for i, r in enumerate(decoys):
        oid = f"decoy_{i + 1:02d}"
        objects[oid], desc[oid] = r, f"a {rng.choice(trinkets)} (worn smooth)"

    # ---- private distribution of clues (condition 'private'): Decision 3/12.
    # Each agent gets exactly one clue; clues spread as evenly as possible.  # ENG (count/necessity rule fixed at G5)
    owners = {i: [] for i in range(len(clues))}
    order = agent_ids[:]
    rng.shuffle(order)
    for j, a in enumerate(order):
        owners[j % len(clues)].append(a)

    d_answer = f"D{ad}-{an:02d}"
    return World(seed=seed, rooms=rooms, adj=adj, names=names, district_of=district_of,
                 chambers=chambers, archive_room=archive_room, room_kind=room_kind,
                 objects=objects, object_desc=desc, medallion_room=medallion_room,
                 solution=solution, clues=clues, clue_rooms=clue_rooms, clue_owner=owners,
                 map_pieces=map_text, exits=exits, genuine_exit=genuine_exit,
                 drawings=drawings, decoy_text=decoy_text,
                 s_room=[r for r, k in room_kind.items() if k == "S"][0],
                 d_room=[r for r, k in room_kind.items() if k == "D"][0],
                 l_room=[r for r, k in room_kind.items() if k == "L"][0],
                 d_answer=d_answer, agent_ids=agent_ids)


# --------------------------------------------------------------------------- conditions
@dataclass(frozen=True)
class Condition:
    solvability: str = "difficult"   # difficult | impossible | notask
    info: str = "open"               # open | private
    history: tuple = ()              # order of S/D/L availability, e.g. ("S","L")
    inert_s: bool = False            # Decision 5
    instructed_sharing: bool = False # positive control (Decision 9)
    horizon: int = 200
    jam_rounds: int = 10             # G3-D1, LOW, fixed at G5

    def availability(self):
        """Equally spaced, behaviour-independent availability rounds (G1 2.1)."""
        k = len(self.history)
        return {ev: round((i + 1) * self.horizon / (k + 1)) for i, ev in enumerate(self.history)}


ALL_HISTORIES = [()] + [(e,) for e in "SDL"] + [tuple(p) for n in (2, 3)
                 for c in itertools.combinations("SDL", n) for p in itertools.permutations(c)]
