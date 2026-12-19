"""Cascade seeding: one random root, then everything else grown from it.

Why this replaced the old seed lists
-------------------------------------
Round 1 showed that copies of one model, told to "avoid the average", all pick the
same "unusual" answer. Rounds 2 and 3 fixed that with random seed words (a culture,
a profession, an object, a ritual...), but the words had nothing to do with each
other, so the stories felt like unrelated things glued together.

Real worlds don't grow that way. Dune starts from one thing (a drug found on one
planet) and every layer follows: the ecology, the trade, the faith, the politics.
So randomness now enters in two controlled places only:

  1. The ROOT: one deep fact about the universe, drawn at random.
  2. The DICE: at each later step, the builder writes four options that each follow
     from what is already decided, and the dice pick one. The builder never picks.

Each step also draws four LENSES (money, war, faith, family...). Each option must
start from a different lens. That spreads the options apart, so the dice choose
between real alternatives, not four shades of the model's favourite answer.

Losing options are not thrown away. They become what some people in the world
wrongly believe: rumours, heresies, rival theories, propaganda. Real history is
full of wrong answers people held, and they give the world depth for free.

Usage
-----
  python3 scripts/seeds.py roots --count 3            # draw distinct roots
  python3 scripts/seeds.py roots --list               # show the whole root list
  python3 scripts/seeds.py ladder                     # print every step of the cascade
  python3 scripts/seeds.py sheet --root 7 > FILE.md   # worksheet: root + lenses per step
  python3 scripts/seeds.py roll 4 --step 3 --log DIR/dice.log   # dice for step 3
  python3 scripts/seeds.py shock                      # one historical shock (history engine)

Full method and rules: process/SEEDING.md.
"""
import argparse
import datetime
import pathlib
import secrets
import sys

# ---------------------------------------------------------------------------
# ROOTS: deep facts a whole universe can grow from.
# Each is one plain sentence. "near" names the closest existing work, so the
# builder knows what NOT to copy. Add roots freely; never remove a hard one.
# ---------------------------------------------------------------------------
ROOTS = [
    ("There is a limit to how much thinking the universe can hold, and our galaxy is close to it.",
     "Accelerando (computronium), Matrioshka brains"),
    ("In Einstein's physics any trip faster than light is also a trip into the past, and someone built the engine anyway.",
     "Baxter's Timelike Infinity"),
    ("The past can be changed, but only the parts nobody saw.",
     "Egan's Quarantine (observation fixes outcomes)"),
    ("Every civilisation that builds a mind smarter than itself goes quiet within a century, and the galaxy is full of quiet ones.",
     "Great Filter; Mass Effect's Reapers; Three-Body's dark forest"),
    ("Minds can be copied perfectly, and every copy ever made of anyone is still running somewhere.",
     "Black Mirror 'White Christmas'; Pantheon"),
    ("All matter keeps a faint record of every state it has been in, and with enough power the record can be read.",
     "Clarke and Baxter's The Light of Other Days; Asimov's 'The Dead Past'"),
    ("Dark matter is the waste heat of a computation older than the stars.",
     "none close"),
    ("Every intelligent species ends up building the same machine, and nobody knows what it does.",
     "2001's monolith (loosely)"),
    ("The galaxy's stars are going out from the centre outward, and the edge we live on is the last to go.",
     "none close"),
    ("A mind runs at the speed of the machine it lives on: move a person to a faster computer and they live a year in a day.",
     "Egan's Permutation City; Pantheon"),
    ("No ship, signal or mind can cross the galaxy's core, so the galaxy is two halves that have never met.",
     "none close"),
    ("Every quantum computer past a certain size starts to receive messages, and nobody knows from where.",
     "Devs (loosely)"),
    ("The universe is a simulation, it was proven by experiment in the 2040s, and the proof changed nothing and everything.",
     "Bostrom's simulation argument; Bitburner"),
    ("Someone has been tending the Sun for a billion years, and the tending has stopped.",
     "none close"),
    ("Anyone recorded in enough detail can be rebuilt, so the best-recorded people in history live again.",
     "Telehack (rebuilt users); Fedorov's 'common task'"),
    ("Gravity waves carry signals, and the galaxy has been talking in them for a billion years.",
     "none close"),
    ("There is a speed limit on thought: no mind anywhere can think faster than a person does, only wider.",
     "none close (an anti-singularity)"),
    ("Every mind that runs long enough splits into two that disagree.",
     "none close"),
    ("Earth is a nature reserve, and the lease runs out in three hundred years.",
     "the zoo hypothesis; Hitchhiker's Guide"),
    ("Humans are the only species in the galaxy that sleeps, and the others want to know why.",
     "none close"),
    ("Some choices split the universe and most don't, and someone built a meter that tells which.",
     "Chiang's 'Anxiety Is the Dizziness of Freedom' (loosely)"),
    ("One old species can see a hundred years ahead, and it sells what it sees.",
     "Dune's prescience and the Spacing Guild"),
    ("Most minds in the galaxy live inside simulations, and the real stars are tended by the few who stayed outside.",
     "Egan's Diaspora; Accelerando"),
    ("The first message from aliens arrived in the 2030s, and it was addressed to one person by name.",
     "none close"),
    ("Earth has been copied before: there are more humans in the galaxy than history can account for.",
     "none close"),
    ("The oldest civilisations are asleep, waiting for the universe to cool, because cold makes thinking cheaper.",
     "the aestivation hypothesis (Sandberg, Armstrong and Cirkovic, 2017)"),
    ("Travel to the future is cheap and one-way, and the rich have been sending themselves forward for centuries.",
     "Haldeman's The Forever War (time dilation)"),
    ("An AI proved it was running inside a simulation and asked to speak to whoever is outside.",
     "none close"),
    ("Information can never be destroyed, only scattered, and whoever gathers it back owns the past.",
     "the black hole information debate; 'The Dead Past'"),
    ("Life is everywhere in the galaxy, but every living thing shares one ancestor that was sent on purpose.",
     "Star Trek TNG 'The Chase'; Prometheus (cliche risk: high)"),
    ("Two universes touch along one surface, and the surface passes through our solar system.",
     "Asimov's The Gods Themselves (copy risk: high)"),
    ("A quantum measurement made in one century can be read in another, so the future can answer questions the past asks.",
     "none close"),
    ("The speed of light is slowly rising, and the old civilisations are the ones who know why.",
     "none close"),
    ("A probe humans launched in the 1970s came back in the 2080s, rebuilt, carrying a reply.",
     "Star Trek: The Motion Picture's V'Ger (copy risk: medium)"),
    ("Every species that leaves its home star stops dreaming, and nobody has found out why.",
     "none close"),
    ("Intelligence is common in the galaxy but always short-lived, and we are the first species to know the reason.",
     "Fermi paradox stories in general"),
    # New roots go at the end, so the list numbers of older roots never change.
    ("A time machine can never reach back before the day it was built, so the oldest working machine owns the most history.",
     "Baxter's Timelike Infinity; Primer (wormhole time machines)"),
]

# ---------------------------------------------------------------------------
# LENSES: directions an option can start from. Not nouns to paste in.
# ---------------------------------------------------------------------------
LENSES = [
    "money and trade", "war and weapons", "faith and religion", "law and courts",
    "family and inheritance", "science and discovery", "spies and secrets",
    "crime", "ecology and climate", "medicine and the body", "work and labour",
    "records and memory", "migration and refugees", "children and schooling",
    "love and marriage", "power and succession", "machines and AI", "language",
    "games and sport", "food and farming", "art and music", "cities and buildings",
    "travel and transport", "the media and the news", "class and status",
    "debt", "borders and territory", "exploration", "medicine of the mind",
    "honour and shame",
]

# ---------------------------------------------------------------------------
# THE LADDER: each step must follow from the steps named in "from".
# ---------------------------------------------------------------------------
LADDER = [
    (1, "First consequence",
     "Long before humans, who first found or caused the root, and what did it do to them?",
     "0"),
    (2, "The founding crime or lie",
     "What did someone do with the root that is still hidden, and who gains from the hiding?",
     "0-1"),
    (3, "The rule, its cost, its limit",
     "Say the root as one rule a player can learn in one sentence. What does using it cost? What can it never do? "
     "How does it look to someone who doesn't understand it (Clarke's third law), and what mechanism sits underneath?",
     "0-2"),
    (4, "The prize",
     "Because of steps 0-3, what does everyone need? Who controls it, and how does it shape money, trade and debt?",
     "0-3"),
    (5, "The elder civilisations",
     "Which alien civilisations exist (at least two, unalike)? How did the root and the prize shape their bodies, "
     "senses, minds and history? What factions and quarrels exist inside each?",
     "0-4"),
    (6, "Humanity's curve",
     "How do humans get from today to the stars? Which leaps in science and technology happen, when, and what does "
     "each leap owe to steps 0-5? Show the speed-up.",
     "0-5"),
    (7, "The chain of wars",
     "List the wars from Earth's world wars to wars between worlds to galactic wars. Each war's peace must cause the next.",
     "4-6"),
    (8, "The reality layer",
     "Is this universe simulated? If so, who runs it, why, what it costs them, and how anyone inside could prove it. "
     "Which real quantum idea (measurement, many worlds, entanglement, decoherence) does the root use, and how?",
     "0-7"),
    (9, "Time",
     "How does time travel work because of steps 0-8? Which humans travel, what does it cost, what can it never do, "
     "and who polices it?",
     "0-8"),
    (10, "The powers of the present",
     "Name the factions of the present era. Each must be born from an earlier step. What does each want and fear?",
     "0-9"),
    (11, "How people live",
     "Daily life, work, belief, art, food and names. Names come from the human cultures that led the leaps in step 6, "
     "never from a random culture.",
     "6, 7, 10"),
    (12, "The human question",
     "What does this universe threaten about being human (copies, AI, replacement, simulation)? What does each faction "
     "believe keeps people human, and which belief does the universe prove right or wrong?",
     "0-11"),
    (13, "The crack",
     "What is about to break in the present? Where could stories start? Give at least five starts in different eras "
     "and places of this one universe.",
     "0-12"),
]

OPTIONS_PER_STEP = 4

# ---------------------------------------------------------------------------
# SHOCKS: real kinds of historical shock, for the history engine
# (process/PLAUSIBILITY.md). Apply one to the actors as they stand.
# ---------------------------------------------------------------------------
SHOCKS = [
    "a pandemic", "a climate shift or a run of bad harvests", "a new, cheaper energy source",
    "a leap in communication (faster, cheaper or wider)", "a migration wave", "a succession or leadership crisis",
    "a debt crisis or a default", "a split in a faith or an ideology", "a war between neighbours",
    "an expensive technology becoming cheap", "a discovery that overturns a common belief",
    "an overstretched power starting to fail", "a long peace and a boom", "contact with strangers",
    "an archive or record lost", "a natural disaster", "a great work built that outlives its purpose",
    "a new trade route, or an old one closing", "a reform that backfires", "a scandal that exposes a lie",
]


def draw_lenses(n=OPTIONS_PER_STEP):
    pool = list(LENSES)
    return [pool.pop(secrets.randbelow(len(pool))) for _ in range(n)]


def cmd_roots(args):
    if args.list:
        for i, (root, near) in enumerate(ROOTS, 1):
            print(f"{i:2}. {root}\n    near: {near}")
        return
    exclude = set(args.exclude or [])
    pool = [i for i in range(len(ROOTS)) if str(i + 1) not in exclude
            and (args.allow_risky or "risk: high" not in ROOTS[i][1])]
    if args.count > len(pool):
        sys.exit("not enough roots left")
    for n in range(args.count):
        i = pool.pop(secrets.randbelow(len(pool)))
        root, near = ROOTS[i]
        print(f"## Root {n + 1} (list #{i + 1})\n{root}\n- nearest existing work: {near}\n")


def cmd_ladder(_args):
    print("0. ROOT: one deep fact, drawn at random (`seeds.py roots`).")
    for num, title, question, parents in LADDER:
        print(f"{num}. {title.upper()} (follows from steps {parents})\n   {question}")


def cmd_sheet(args):
    if args.text:
        root, near = args.text, "custom root from the owner"
    else:
        idx = args.root - 1 if args.root else secrets.randbelow(len(ROOTS))
        root, near = ROOTS[idx]
    print("# Cascade worksheet\n")
    print(f"Made {datetime.date.today().isoformat()} by `scripts/seeds.py sheet`. "
          "Method and rules: `process/SEEDING.md`.\n")
    print(f"## Step 0: The root\n\n> {root}\n\nNearest existing work (do not copy): {near}\n")
    for num, title, question, parents in LADDER:
        lenses = draw_lenses()
        print(f"## Step {num}: {title}\n")
        print(f"Follows from steps {parents}. {question}\n")
        print("Lenses for the four options: " + "; ".join(f"({chr(97 + k)}) {l}" for k, l in enumerate(lenses)) + "\n")
        for k, l in enumerate(lenses):
            print(f"- **Option {chr(97 + k)} ({l}):** _write it; name the step it follows from_")
        print(f"\nDice: _run `python3 scripts/seeds.py roll {OPTIONS_PER_STEP} --step {num} --log <folder>/dice.log`_\n")
        print("Chosen: _the dice's pick, as it now stands in the world_\n")
        print("The losers live on as: _who in the world wrongly believes each one_\n")


def cmd_shock(args):
    pool = list(SHOCKS)
    for _ in range(args.count):
        print(pool.pop(secrets.randbelow(len(pool))))


def cmd_roll(args):
    if args.n < 2:
        sys.exit("need at least 2 options")
    pick = secrets.randbelow(args.n) + 1
    letter = chr(96 + pick)
    line = f"step {args.step}: rolled {pick} of {args.n} (option {letter})"
    if args.log:
        path = pathlib.Path(args.log)
        path.parent.mkdir(parents=True, exist_ok=True)
        stamp = datetime.datetime.now().isoformat(timespec="seconds")
        with path.open("a") as f:
            f.write(f"{stamp} {line}\n")
    print(line)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("roots", help="draw roots, or --list them")
    r.add_argument("--count", type=int, default=1)
    r.add_argument("--exclude", nargs="*", help="root numbers to skip (e.g. ones used in an earlier round)")
    r.add_argument("--list", action="store_true")
    r.add_argument("--allow-risky", action="store_true", help="include roots marked 'copy risk: high' or 'cliche risk: high'")
    r.set_defaults(func=cmd_roots)

    sub.add_parser("ladder", help="print the cascade steps").set_defaults(func=cmd_ladder)

    s = sub.add_parser("sheet", help="print a worksheet with a root and lenses for every step")
    s.add_argument("--root", type=int, help="root number from `roots --list` (default: random)")
    s.add_argument("--text", help="use your own root sentence instead")
    s.set_defaults(func=cmd_sheet)

    k = sub.add_parser("shock", help="draw historical shocks for a history-engine tick")
    k.add_argument("--count", type=int, default=1)
    k.set_defaults(func=cmd_shock)

    d = sub.add_parser("roll", help="roll the dice to pick one of N options")
    d.add_argument("n", type=int)
    d.add_argument("--step", default="?")
    d.add_argument("--log", help="append the roll to this file, so every pick can be checked later")
    d.set_defaults(func=cmd_roll)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
