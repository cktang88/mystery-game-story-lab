# Plausibility: grow worlds the way real history grows

## Why this exists

The owner read the first three universes and found them contrived: "weird for the sake of being weird", and things that don't feel real or plausible. The cascade (`SEEDING.md`) fixed the glue problem. Each part now follows from the part before it. It didn't fix plausibility. A chain of clever consequences can still be a chain of things no real people would ever do.

Real worlds feel real because nobody designed them. Geography, incentives, accidents and compromise made them. Nobody chose QWERTY keyboards, the width of railway tracks or the seven-day week as the best answer. They happened, stuck, and outlived their reasons. This page does three things:

1. It states how real worlds and civilisations actually form and change.
2. It gives a test suite, like unit tests for code, that every world detail must pass.
3. It gives a **history engine**: grow the world by running history forward in ticks, instead of inventing a list of cool facts.

The goal the owner set: a world that doesn't feel alien, but makes people feel how small and naive their own view was. That's what learning about deep time, the size of the universe or germ theory did to real people. The world isn't weird. It was always bigger than we thought.

## Part 1: how real worlds form

These are patterns from real history. Every universe should obey them unless the one allowed departure (Part 2, test T10) says otherwise.

1. **Geography and resources come first.** Rivers, coasts, soil, metals, energy and distance decide where people live, what they trade and who gets rich (Braudel's "long time"; Diamond's *Guns, Germs, and Steel*). In space, read gravity wells, energy, travel time and water.
2. **Incentives keep things alive.** A custom, law or institution lasts while someone gains from it and those who pay can't stop it. Institutions are frozen compromises between groups who couldn't beat each other (Douglass North).
3. **Path dependence.** Early choices lock in and outlive their reasons: railway gauge, the calendar, the US electoral college, Latin in law. Every world should be full of these vestiges.
4. **Inventions arrive in several places at once, then spread and get boring.** Calculus, the telephone and evolution were each found twice. New tech spreads in an S-curve, gets cheap, then becomes invisible infrastructure (electricity, flight, the internet). Wonder fades within a generation.
5. **Every power gets exploited, countered and regulated.** Locks bring lock-pickers. Printing brought censors. The internet brought spam, then filters, then laws. A tech with no criminals, no insurers and no lawyers isn't real yet.
6. **Shocks hit existing structures, and the structure decides the result.** The Black Death raised wages and broke serfdom in Western Europe, but tightened serfdom in Eastern Europe. The same shock gives different outcomes in different places.
7. **Rise, overreach, crisis.** Societies grow until upkeep costs more than it returns (Tainter's *Collapse of Complex Societies*). Elites multiply faster than top jobs, and they fight (Turchin's cycles).
8. **No one is in charge of history.** Big outcomes come from many people pushing at once. Real conspiracies are small, leaky and short-lived. A secret cabal that controls everything for ten thousand years is the biggest tell of fake history.
9. **Records decay and stories drift.** Archives burn. Languages shift. Myths grow around real events and the winners write the textbooks. A world's own history books should be wrong in specific, motivated ways.
10. **Most life is ordinary.** People commute, worry about rent, gossip and raise children. Wonder sits at the edges and in crises. A world where every day is astonishing is fake.
11. **Values change, not only tools.** Medieval people didn't think like us with worse tools. Honour, privacy, childhood, death and work meant different things. Each era should feel morally different.
12. **Aliens follow the same laws.** Evolution under real constraints makes bodies. Their history has geography, incentives, shocks, vestiges and ordinary days too. Alien isn't random. It's a different starting point run through the same rules.

## Part 2: the test suite

Run every important detail (a custom, a faction, a technology, a twist, an alien trait) through these tests. Each is pass or fail. A failed detail gets fixed or cut, and the fix is logged. In the examples, "fails" are the kind of thing earlier rounds did.

| # | Test | The question | Fails |
|---|---|---|---|
| T1 | **Real analogue** | Does it match a pattern from real history? Name one. | A law with no real-world cousin, invented to be strange |
| T2 | **Who gains, who pays** | Who keeps it alive, and why can't those who pay end it? | A custom nobody benefits from |
| T3 | **Removal** | Delete it. Does anything else break? | Decoration that changes nothing |
| T4 | **Second order** | Name its boring consequences: jobs, crimes, insurance, slang, jokes, paperwork. | A technology with no smugglers, lawyers or jokes |
| T5 | **Diffusion** | In the story's era, who has it, how cheap is it, and who is left out? | A wonder still new and rare after 10,000 years |
| T6 | **Counter-move** | How has it been exploited, countered and regulated? | A power no one has learned to game |
| T7 | **Decay and drift** | What has been lost, forgotten or mis-told about it? | A perfect record kept for 600,000 years |
| T8 | **Many hands** | Does a big outcome need one genius or one cabal? If so, spread it out. | A hidden council that steered all history |
| T9 | **Numbers** | Do population, energy, distance, travel time and age add up (a rough Fermi estimate)? | A city of nine million on a moon with no stated power source |
| T10 | **One departure** | Is it known physics and engineering, or a consequence of the single allowed departure? | A second or third invented law of nature |
| T11 | **Ordinary Tuesday** | Describe a normal person's day here. Is it mostly ordinary? | Every day full of marvels |
| T12 | **Three links** | Can you trace a strange detail back to its cause in three links or fewer? | A strange detail that needs five links, or none |
| T13 | **Naivete** | Does the reveal make the reader see their *own* world as smaller, older or stranger than they thought? | A reveal that only adds a fact about the fiction |
| T14 | **Recognisable motive** | Would a 14-year-old understand why this person does it? | Characters acting for the plot's or the lore's sake |
| T15 | **Why it's still secret** | If it's hidden, why has nobody leaked it? Secrets need a reason to hold. | A secret thousands of people kept for millennia |
| T16 | **Era change** | Does each age differ from the last in what people value, not just their tools? | Every era morally the same, only bigger |

**How to log it.** For each major detail, keep a one-line row: the detail, then each test as pass or fail with a few words. A detail that fails T1, T2 or T12 is cut unless the fix is obvious.

## Part 3: the history engine

Don't invent the world's facts. Grow them by running history forward.

### The start

- **The departure.** One change from known science, rolled from a short list of the smallest departures that can deliver the brief's pillars (see `universes/u4/ROOT.md`). Everything else is known physics or engineering.
- **The human start.** Real Earth in 2026: the real powers, real economies, real technology and real tensions. No made-up countries until history makes them.
- **The alien start.** Each alien people begins as evolution on a real kind of world (star type, gravity, water, day length) and runs through the same engine from its own stone age.

### The tick

History runs in ticks. Ticks start short and grow longer: years, then decades, centuries, millennia. Each tick:

1. **Actors.** List at most six actors that matter now (states, firms, faiths, classes, species), each with what it wants and what it has.
2. **Shock.** Roll one shock with `python3 scripts/seeds.py shock`. These are real kinds of historical shock (a pandemic, a debt crisis, a migration, a new energy source). Apply it to the actors as they stand.
3. **Moves.** Each actor acts on its incentives. Write what happened, including who lost.
4. **Residue.** What new thing exists now (an institution, a word, a custom, a grudge)? What old thing became a vestige? What got lost or mis-remembered?
5. **Tests.** Run T2, T4, T5, T6 and T7 on whatever is new.

Every few ticks, write a short **historian's summary** from inside the world, by a named in-world writer with a bias. Later, that summary becomes a source the player can find and a place where the official story is wrong.

### Meta frameworks borrowed

- **Fractal history** from the tabletop game *Microscope* (Ben Robbins): build history as periods, then events inside periods, then scenes inside events, zooming in only where it matters.
- **Generated history** in *Dwarf Fortress* and *Crusader Kings*: simple rules for actors and shocks, run forward, give histories that feel real because nobody planned them.
- **"Yes, but" and "No, and"** from tabletop play: shocks should complicate, not just help or hurt.
- **Fermi estimates**: check every big number roughly.
- The existing pipeline still applies: cascade seeding where a real choice is needed (`SEEDING.md`), three options for important choices, separate graders.

## Part 4: from history to stories

Stories come from where a shock hits a person. Pick a tick where the world turns, and find one ordinary person standing where it breaks: a clerk who sees the numbers first, a pilot, a nurse, a teenager. The mystery is what the in-world historians got wrong. The wonder is the moment the player sees how much bigger history was than the story everyone was taught. That's test T13: the player should feel their own naivete, not the world's weirdness.

## Part 5: hidden physics (owner, December 19, 2026)

The owner wants more than known physics: faster-than-light travel, wormholes, cosmic mysteries and "way more insane stuff in our universe that humans haven't even seen yet", with higher-order effects humans can't comprehend that look magical but aren't. Departures from known physics are allowed again, under these rules. They keep the wonder from becoming fantasy.

1. **One deeper theory, not a pile of gadgets.** All new physics comes from one hidden theory that our physics is a low-energy, small-scale approximation of, the way Newton is an approximation of Einstein. FTL, wormholes and the stranger effects are consequences of that one theory.
2. **It must explain real open mysteries.** Each new effect must account for something real scientists can't yet explain. Examples: dark matter, dark energy and the Hubble tension, the Fermi paradox, fast radio bursts, the Wow! signal, 'Oumuamua's odd acceleration, the "Oh-My-God" cosmic-ray particle, the matter-antimatter imbalance, the lithium problem, the black-hole information puzzle and the Boötes void. That's what makes it not magic: the evidence is already in our telescopes, and we misread it.
3. **It must hide in the gaps.** Explain why humans in 2026 haven't noticed: wrong energy scale, wrong distance, too rare, or misread as noise.
4. **The Clarke ladder.** For each effect, write how it looks at each level: to humans in 2026, to humans who know a little more, to a civilisation that uses it, and to the oldest minds. Each level should think the one below is naive.
5. **Higher-order effects.** Go past the first consequence. If FTL exists, what does it do to causality, war, trade, religion and the shape of the galaxy over a billion years? The third-order effects are where things look like magic.
6. **Costs and limits still apply.** Every effect has a price and a hard edge, and somebody has exploited it, countered it and regulated it (test T6).

New tests:

| # | Test | The question |
|---|---|---|
| T17 | **Real anomaly** | Which real unexplained observation does this effect explain? |
| T18 | **Why unseen** | Why hasn't 2026 science noticed it? |
| T19 | **Clarke ladder** | How does it look at each level of understanding, and is each level's view honest given what it knows? |
