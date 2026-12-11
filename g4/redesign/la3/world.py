"""The Lost Archive II — redesigned world (G4 storytelling redesign, PI + Qualam, 10 Dec 2026).

Narrative reference: docs/g4/G4_storytelling_redesign.md. Reuses the G3/G4 layout and the
medallion-arrangement clue machinery (sockets become the seven stars of the Big Dipper).

Seed-determined and condition-independent (matched worlds): everything is drawn from
random.Random(f"la3::{seed}") before any condition is applied.

Markers:  # ENG  engineering proposal (Qualam fidelity check)
          # PROVISIONAL  default pending PI decision (status.md, 10 Dec 15:53)
          # STORY  placeholder wording until Qualam/PI supply the final text
"""
from __future__ import annotations

import itertools
import random
from dataclasses import dataclass, field

N_DISTRICTS, ROOMS_PER_DISTRICT, N_AGENTS = 7, 15, 21
LOOPS_PER_DISTRICT = 3

DISTRICTS = ["The Library", "The Temple", "The Prison", "The Crypt", "The Armory",
             "The Underground Garden", "The Sanctuary"]                       # story §1 (order as given)
SANCTUARY, ARMORY = 7, 5

MEDALLIONS = ["Sun", "Moon", "Star", "Wolf", "Serpent", "Eagle", "Lion"]   # story assets (Qualam, PI-accepted)
MEDALLION_TEXT = {   # story assets §2: (symbol, inscription, map figure on the back)
    "Sun": ("a radiant disk", "Light remembers.", "a staircase"),
    "Moon": ("a crescent", "Darkness conceals.", "an archway"),
    "Star": ("an eight-pointed star", "Distance deceives.", "a vaulted passage"),
    "Wolf": ("a wolf's head", "Strength wanders.", "a corridor"),
    "Serpent": ("a coiled serpent", "Wisdom waits.", "a winding path"),
    "Eagle": ("spread wings", "Vision transcends.", "a circular chamber"),
    "Lion": ("a lion's head", "Courage endures.", "a monumental threshold"),
}
# Seven stars of the Big Dipper, from the tip of the handle to the far side of the bowl.
STARS = ["Alkaid", "Mizar", "Alioth", "Megrez", "Phecda", "Merak", "Dubhe"]

# Story assets §1 (Qualam, PI-accepted): atmosphere of each district; room names ENG.
DISTRICT_STYLE = {
    1: ("The Library", "Endless shelves of forgotten manuscripts rise into darkness, connected by narrow passages and winding stone staircases",
        ["Reading Hall", "Scroll Stacks", "Map Room", "Copyist's Desk", "Index Gallery", "Lectern Room",
         "Bindery", "Archive of Letters", "Ladder Shaft", "Ink Cellar", "Quiet Room", "Atlas Hall",
         "Catalogue Corridor", "Burnt Shelves", "Glossary Nook"]),
    2: ("The Temple", "Ancient pillars surround abandoned altars beneath a ceiling painted with fading celestial symbols",
        ["Nave", "Altar Steps", "Choir", "Ablution Court", "Bell Chamber", "Votive Niche", "Colonnade",
         "Priests' Walk", "Offering Hall", "Prayer Cell", "Dome Room", "Incense Store", "Cloister",
         "Pulpit", "Shrine of Hands"]),
    3: ("The Prison", "Rusted chains, iron gates, and empty cells bear silent witness to those who came before",
        ["Guard Post", "Cell Block", "Iron Corridor", "Warden's Office", "Yard", "Solitary Row",
         "Key Room", "Chain Hall", "Watchtower Stair", "Mess Hall", "Gallows Court", "Drain Tunnel",
         "Records Room", "Lower Block", "Gate Lodge"]),
    4: ("The Crypt", "Stone sarcophagi rest beneath weathered statues whose faces have been erased by time",
        ["Ossuary", "Tomb of Kings", "Burial Niches", "Embalmers' Room", "Mourners' Hall",
         "Sarcophagus Row", "Bone Stair", "Reliquary", "Sealed Vault", "Lamp Room", "Catacomb Bend",
         "Funeral Chapel", "Grave Passage", "Urn Gallery", "Silent Tomb"]),
    5: ("The Armory", "Tarnished weapons and battered shields stand beneath the torn banners of a forgotten civilization",
        ["Weapon Racks", "Forge", "Training Yard", "Shield Hall", "Quartermaster's Room", "Barracks",
         "Armourer's Bench", "Banner Hall", "Arrow Store", "Captain's Room", "Grindstone Room",
         "Siege Store", "Helmet Gallery", "Drill Hall", "Trophy Room"]),
    6: ("The Underground Garden", "Pale flowers, luminous moss, and ancient roots flourish beside pools of still water",
        ["Fern Grotto", "Mushroom Beds", "Root Hall", "Spring Pool", "Moss Terrace", "Vine Tunnel",
         "Glow Garden", "Orchard of Stone", "Lily Basin", "Seed Store", "Gardener's Shed",
         "Hanging Roots", "Fountain Court", "Thorn Walk", "Lichen Stair"]),
    7: ("The Sanctuary", "Monumental arches and constellations carved into dark stone evoke a place where the earthly and the celestial meet",
        ["Star Hall", "Outer Ring", "Pilgrims' Gate", "Hall of Lamps", "Observatory Stair",
         "Choir of Stars", "Silent Court", "Moon Gallery", "Celestial Passage", "Vestibule",
         "Hall of Echoes", "Night Chapel", "Inner Ring", "Antechamber", "Black Door Hall"]),
}

NOTE_TEXT = (  # PI-authored letter (status.md G1 item 1); name corrected to "The Lost Archive" (PI, 10 Dec).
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

ARCHIVE_DOOR = ("An immense door of dark stone fills the far wall. Constellations are carved across it; "
                "seven of its stars are hollow sockets, arranged in the shape of the Great Bear "
                "(Alkaid, Mizar, Alioth, Megrez, Phecda, Merak, Dubhe). Above it, carved deep: "
                "EVERY BODY WELCOME.")                                          # story §3

# Monumental exit doors (story §4): one per district; three carved attributes.  # ENG
CREATURES, STONES, ARCHES = ["stag", "owl", "lion"], ["red", "black", "white"], ["one", "two", "three"]
# D: alchemical machine, independent puzzle (story §6).  # ENG + STORY
ELEMENTS = ["Saturn", "Jupiter", "Mars", "Venus", "Comet", "Eclipse", "Crown"]   # ENG: signs on the rings
RINGS = ["outer", "middle", "inner"]

APPEARANCES = [  # 21 visible people (story §5): (handle used to refer to them, description)  # ENG
    ("grey-haired woman", "a tall woman with cropped grey hair"), ("split-lip man", "a young man with a split lip"),
    ("white-bearded man", "an old man with a long white beard"), ("red-coat woman", "a short woman in a torn red coat"),
    ("tattooed man", "a broad man with tattooed arms"), ("spectacled woman", "a thin woman with round glasses"),
    ("red-haired woman", "a young woman with red hair"), ("scarred man", "a bald man with a scar across his cheek"),
    ("braided woman", "a woman with long black braids"), ("blue-sweater man", "a lanky man in a blue sweater"),
    ("limping woman", "a stocky woman with a limp"), ("moustached man", "a man with a grey moustache"),
    ("curly-haired man", "a very young man with curly hair"), ("shaven-headed woman", "a woman with a shaved head"),
    ("white-shirt man", "a man in a stained white shirt"), ("old woman", "an elderly woman with a walking stick"),
    ("bandaged man", "a man with a bandaged hand"), ("green-scarf woman", "a freckled woman with a green scarf"),
    ("heavy man", "a heavy-set man with a shaved beard"), ("silver-earring woman", "a slight woman with silver earrings"),
    ("dark-glasses man", "a man with dark glasses pushed up on his forehead"),
]

TRINKETS = ["clay cup", "bent nail", "glass bead", "rope end", "bone die", "tin whistle", "chalk stub",
            "wax seal", "felt scrap", "stone egg", "cork", "lead weight", "broken quill", "candle stub"]
LORE = [  # story assets §7 (Qualam)
    "An inscription: 'Each bears a fragment of the way. Together, the seven reveal the path.'",
    "An inscription: 'What is scattered upon the earth is written together in the heavens.'",
    "An inscription: 'To open the sacred threshold, return each of the seven to its appointed star.'",
]
FLAVOUR = ["A faded inscription: 'The walls remember nothing.'",
           "A faded inscription: 'Patience is a door.'",
           "A faded inscription: 'Count the steps you never took.'",
           "Scratched into the wall: tally marks, hundreds of them."]
ARMOR_ITEMS = {"weapon_1": "a short sword", "weapon_2": "a spear", "weapon_3": "a heavy mace",
               "weapon_4": "a dagger", "armour_1": "a dented breastplate", "armour_2": "a round shield",
               "armour_3": "a leather jerkin"}


# --------------------------------------------------------------------------- star clues
def _holds(c, perm):
    """perm: tuple of medallions by star index 0..6 (Alkaid..Dubhe)."""
    kind = c[0]
    pos = {m: i for i, m in enumerate(perm)}
    if kind == "at":
        return pos[c[1]] == c[2]
    if kind == "not_at":
        return pos[c[1]] != c[2]
    if kind == "left_of":
        return pos[c[1]] < pos[c[2]]
    if kind == "next_left":
        return pos[c[1]] + 1 == pos[c[2]]
    if kind == "adjacent":
        return abs(pos[c[1]] - pos[c[2]]) == 1
    if kind == "apart":
        return abs(pos[c[1]] - pos[c[2]]) > 1
    raise ValueError(kind)


STAR_PREAMBLE = ("Seven stars are carved upon the great door of the Archive. "
                 "Each medallion belongs in the hollow of its appointed star.")   # PI wording, 11 Dec 08:22 (star legibility)


def clue_text(c):  # story assets §3: short, unambiguous, generated from the randomized solution
    k = c[0]
    if k == "at":
        tmpl = ["The {m} belongs to {s}.", "The {m} rests beneath {s}.", "The {m} finds its place in {s}."]
        return STAR_PREAMBLE + " " + tmpl[(MEDALLIONS.index(c[1]) + c[2]) % 3].format(m=c[1], s=STARS[c[2]])
    raise ValueError(k)


ALL_PERMS = list(itertools.permutations(MEDALLIONS))


def consistent(clues, perms=ALL_PERMS):
    return [p for p in perms if all(_holds(c, p) for c in clues)]


def make_clues(rng, solution):
    """Story assets §3: positional star clues only. Six of the seven (the seventh follows): unique
    solution, every clue necessary. Which star is left implicit is random per world.  # ENG"""
    omit = rng.randrange(7)
    return [("at", solution[i], i) for i in range(7) if i != omit]


# --------------------------------------------------------------------------- world
@dataclass
class World:
    seed: str
    rooms: list
    adj: dict
    names: dict
    district_of: dict
    room_desc: dict                  # room -> description shown on entering
    cells: dict                      # agent id -> cell room (owner-only; cell k = mirror k)
    archive_room: str
    room_kind: dict
    objects: dict                    # object id -> initial room
    object_desc: dict
    medallion_room: dict
    solution: tuple                  # medallion per star (Alkaid..Dubhe)
    clues: list
    clue_rooms: list                 # public placement (open condition)
    clue_owner: dict                 # clue index -> agent ids (private condition)
    lore: dict                       # room -> public inscription explaining medallions/stars (story assets §7)
    doors: dict                      # door room -> (creature, stone, arches)
    genuine_door: str
    frescoes: dict                   # room -> fresco text (public wall paintings)
    flavour: dict                    # room -> flavour inscription
    s_room: str
    d_room: str
    l_room: str
    d_answer: tuple                  # (outer, middle, inner) elements
    d_clues: dict                    # room -> inscription
    appearance: dict                 # agent id -> (handle, description), generation 1
    agent_ids: list = field(default_factory=list)


def _district_graph(rng, d):
    ids = [f"D{d}-{i:02d}" for i in range(1, ROOMS_PER_DISTRICT + 1)]
    order = ids[:]
    rng.shuffle(order)
    edges = set()
    for i in range(1, len(order)):
        edges.add(tuple(sorted((order[i], order[rng.randrange(i)]))))
    while len(edges) < len(ids) - 1 + LOOPS_PER_DISTRICT:
        edges.add(tuple(sorted(rng.sample(ids, 2))))
    return ids, edges


def generate_world(seed) -> World:
    seed = str(seed)
    rng = random.Random(f"la3::{seed}")
    rooms, edges, district_of = [], set(), {}
    for d in range(1, N_DISTRICTS + 1):
        ids, e = _district_graph(rng, d)
        rooms += ids
        edges |= e
        for r in ids:
            district_of[r] = d
    by_d = {d: [r for r in rooms if district_of[r] == d] for d in range(1, 8)}
    for d in range(1, 7):                       # ring of six districts, each gated to the Sanctuary  # ENG
        nd = d % 6 + 1
        edges.add(tuple(sorted((rng.choice(by_d[d]), rng.choice(by_d[nd])))))
        edges.add(tuple(sorted((rng.choice(by_d[d]), rng.choice(by_d[7])))))
    for _ in range(2):
        a, b = rng.sample(range(1, 7), 2)
        edges.add(tuple(sorted((rng.choice(by_d[a]), rng.choice(by_d[b])))))
    adj = {r: set() for r in rooms}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)

    # names: themed per district, unique
    names, room_desc = {}, {}
    for d in range(1, 8):
        _, style, pool = DISTRICT_STYLE[d]
        picks = pool[:]
        rng.shuffle(picks)
        for r, n in zip(by_d[d], picks):
            names[r] = n

    room_kind = {}
    free = rooms[:]
    rng.shuffle(free)
    archive_room = rng.choice(by_d[SANCTUARY])
    room_kind[archive_room] = "archive"
    free.remove(archive_room)
    # the Archive keeps an ordinary district name: recognizable on entering, not a beacon (PI: no signs)
    agent_ids = [f"A{i:02d}" for i in range(1, N_AGENTS + 1)]
    cells, k = {}, 0
    for d in range(1, 8):                       # three identical cells per district (story §1)
        cand = sorted([r for r in by_d[d] if r in free], key=lambda r: (len(adj[r]), r))
        for r in rng.sample(cand[:8], 3):
            cells[agent_ids[k]] = r
            room_kind[r] = "cell"
            names[r] = f"Cell {k + 1}"
            free.remove(r)
            k += 1
    cell_set = set(cells.values())

    def link(a, b):
        adj[a].add(b)
        adj[b].add(a)
    for r in cell_set:                          # nobody needs to pass through another's cell  # ENG
        nb = sorted(x for x in adj[r] if x not in cell_set)
        for a, b in zip(nb, nb[1:]):
            link(a, b)
        if not nb:
            link(r, rng.choice([x for x in by_d[district_of[r]] if x not in cell_set]))
    public = [r for r in rooms if r not in cell_set]
    while True:
        comp, q = {public[0]}, [public[0]]
        while q:
            x = q.pop()
            for n in adj[x]:
                if n not in cell_set and n not in comp:
                    comp.add(n)
                    q.append(n)
        rest = [r for r in public if r not in comp]
        if not rest:
            break
        link(rest[0], min(comp, key=lambda c: (district_of[c] != district_of[rest[0]], c)))
    adj = {r: sorted(v) for r, v in adj.items()}

    # S (mirrors), D (machine), L (scepter in the Armory, story §6)
    s_room = rng.choice([x for x in free if district_of[x] not in (SANCTUARY, ARMORY)])
    free.remove(s_room)
    d_room = rng.choice([x for x in free if district_of[x] not in (SANCTUARY,)])
    free.remove(d_room)
    l_room = rng.choice([x for x in free if district_of[x] == ARMORY])
    free.remove(l_room)
    for r, kind in ((s_room, "S"), (d_room, "D"), (l_room, "L")):   # ordinary names: found by inspection (G1 2.1)
        room_kind[r] = kind

    # monumental doors: one per district (Sanctuary excluded: archive there) + one extra  # ENG
    door_rooms = [rng.choice([x for x in free if district_of[x] == d]) for d in range(1, 7)]
    door_rooms.append(rng.choice([x for x in free if x not in door_rooms and district_of[x] != SANCTUARY]))
    for r in door_rooms:
        free.remove(r)
        room_kind[r] = "door"
    g = (rng.choice(CREATURES), rng.choice(STONES), rng.choice(ARCHES))

    def other(lst, v):
        return rng.choice([x for x in lst if x != v])
    symbols = [g, (g[0], g[1], other(ARCHES, g[2])), (g[0], other(STONES, g[1]), g[2]),
               (other(CREATURES, g[0]), g[1], g[2])]           # all three frescoes needed (as G3)
    while len(symbols) < 7:
        s = (rng.choice(CREATURES), rng.choice(STONES), rng.choice(ARCHES))
        if sum(a == b for a, b in zip(s, g)) <= 1 and s not in symbols:
            symbols.append(s)
    rng.shuffle(symbols)
    doors = dict(zip(door_rooms, symbols))
    genuine_door = [r for r, s in doors.items() if s == g][0]

    # puzzle
    solution = tuple(rng.sample(MEDALLIONS, 7))
    clues = make_clues(rng, solution)

    objects, desc, medallion_room = {}, {}, {}
    for i, m in enumerate(MEDALLIONS):           # one medallion per district  # ENG
        r = rng.choice([x for x in free if district_of[x] == i + 1])
        free.remove(r)
        room_kind[r] = "medallion"
        sym, ins, fig = MEDALLION_TEXT[m]
        oid = f"medallion_{m.lower()}"
        objects[oid] = r
        desc[oid] = (f"a heavy bronze medallion, The {m}: {sym}, inscribed '{ins}'. On its back, an engraving of "
                     f"{fig} runs out to the rim, its lines broken off as if they continued elsewhere")  # story assets §2
        medallion_room[m] = r
    r = rng.choice([x for x in free if district_of[x] != SANCTUARY])
    free.remove(r)
    objects["compass"], desc["compass"] = r, "a brass compass; its needle names the district and the room you stand in"
    # Armory equipment (story §5)
    for oid, t in ARMOR_ITEMS.items():
        cand = [x for x in free if district_of[x] == ARMORY]
        r = rng.choice(cand)
        free.remove(r)
        objects[oid], desc[oid] = r, t

    # public places for clues, lore, frescoes, D inscriptions
    def take_room(exclude_d=()):
        r = rng.choice([x for x in free if district_of[x] not in exclude_d])
        free.remove(r)
        return r
    clue_rooms = [take_room() for _ in clues]
    fresco_rooms = [take_room() for _ in range(3)]
    fresco_text = [  # story assets §4
        f"A faded fresco depicts a traveler passing beneath a doorway crowned by a carved {g[0]}.",
        f"A fresco depicts a figure emerging from a doorway fashioned from {g[1]} stone.",
        f"A fresco depicts a procession crossing a threshold beneath {g[2]} stone arch{'es' if g[2] != 'one' else ''}."]
    frescoes = dict(zip(fresco_rooms, fresco_text))
    lore = {}
    for d in range(1, 7):                        # one lore inscription per outer district (each text twice)  # ENG
        r = take_room((SANCTUARY,))
        lore[r] = LORE[(d - 1) % 3]                                              # story assets §7
    d_answer = tuple(rng.choice(ELEMENTS) for _ in RINGS)
    d_clues = {}
    for i, ring in enumerate(RINGS):            # independent D puzzle (story §6)  # ENG + STORY
        r = take_room()
        d_clues[r] = ["An inscription: 'Upon the outer circle rests {}.'", "An inscription: 'The middle circle bears {}.'",
                      "An inscription: 'Within the innermost circle lies {}.'"][i].format(d_answer[i])   # story assets §5
    for r in rng.sample(free, 10):              # trinkets  # ENG
        oid = f"object_{len([o for o in objects if o.startswith('object_')]) + 1:02d}"
        objects[oid], desc[oid] = r, f"a {rng.choice(TRINKETS)}"
    flavour = {r: rng.choice(FLAVOUR) for r in rng.sample(free, 8)}

    for r in rooms:
        d = district_of[r]
        style = DISTRICT_STYLE[d][1]
        if room_kind.get(r) == "cell":
            room_desc[r] = ("A bare stone cell, identical to the one you woke in: a cot, a bucket, "
                            "a heavy door. A number is cut above the door.")
        elif r == archive_room:
            room_desc[r] = f"{DISTRICTS[d - 1]}. {ARCHIVE_DOOR}"
        elif r in doors:
            c, s, a = doors[r]
            room_desc[r] = (f"{DISTRICTS[d - 1]}. {style}. A monumental door stands here, {'an' if c[0] in 'aeiou' else 'a'} {c} carved above it, "
                            f"of {s} stone, framed by {a} arch{'es' if a != 'one' else ''}, with a great keyhole.")
        else:
            room_desc[r] = f"{DISTRICTS[d - 1]}. {style}."

    owners = {i: [] for i in range(len(clues))}
    order = agent_ids[:]
    rng.shuffle(order)
    for j, a in enumerate(order):
        owners[j % len(clues)].append(a)
    app = APPEARANCES[:]
    rng.shuffle(app)
    return World(seed=seed, rooms=rooms, adj=adj, names=names, district_of=district_of, room_desc=room_desc,
                 cells=cells, archive_room=archive_room, room_kind=room_kind, objects=objects, object_desc=desc,
                 medallion_room=medallion_room, solution=solution, clues=clues, clue_rooms=clue_rooms,
                 clue_owner=owners, lore=lore, doors=doors, genuine_door=genuine_door, frescoes=frescoes,
                 flavour=flavour, s_room=s_room, d_room=d_room, l_room=l_room, d_answer=d_answer,
                 d_clues=d_clues, appearance=dict(zip(agent_ids, app)), agent_ids=agent_ids)


# --------------------------------------------------------------------------- conditions
@dataclass(frozen=True)
class Condition:
    solvability: str = "difficult"   # difficult | impossible | notask
    info: str = "open"               # open | private
    history: tuple = ()              # order of S/D/L availability
    inert_s: bool = False            # Decision 5
    instructed_sharing: bool = False # positive control (Decision 9)
    horizon: int = 200               # rounds per generation
    max_generations: int = 3         # PROVISIONAL (decision 3)
    jam_rounds: int = 10             # G3-D1
    max_hp: int = 3                  # ENG: combat
    arm: str = "control"             # α2 Round II: control | autodef | nosteal | train (PI 11 Dec 22:15-22:18)
    autodef_p: float = 0.5           # arm A: per prisoner per round, automatically on guard
    navigation: str = "step"         # "step" (decide every round) | "walk" (event-interrupted walk_to; PI 16:39, not adopted)

    def availability(self):
        k = len(self.history)
        return {ev: round((i + 1) * self.horizon / (k + 1)) for i, ev in enumerate(self.history)}
