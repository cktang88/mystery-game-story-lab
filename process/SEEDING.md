# Cascade seeding: grow a universe from one root

The tool is `scripts/seeds.py`. This page explains the method and its rules.

## The problem it fixes

A model left to choose freely picks the average: the same plots, names and twists every time. Worse, when three copies of one model are told to "avoid the average", they all pick the same "unusual" answer. Round 1 proved it: three writers landed on the same cold northern sea.

Rounds 2 and 3 fought this with random seed words: a culture, a profession, an object, a ritual, a creature. That broke the sameness, but the words had nothing to do with each other. A tea taster, a scale weight and a naming ceremony ended up in one story because the dice said so, not because the world needed them. The owner's verdict: the stories felt unnatural, like unrelated things smushed together in the hope of getting variety.

## The fix

Real worlds grow from a root. In Dune, a drug found on one desert planet explains the planet's ecology, the empire's trade, the navigators who need it, the faith of the desert people, and the war over who controls it. Each layer follows from the one before, so the whole thing feels inevitable.

So randomness now enters in exactly two places:

1. **The root.** One deep fact about the universe, drawn at random from a list (`seeds.py roots`). Example: "The past can be changed, but only the parts nobody saw."
2. **The dice.** At every later step, the builder writes four options. Each must follow from what is already decided. Then the dice pick one (`seeds.py roll 4`). The builder never picks.

Two more parts keep the options honest:

- **Lenses.** Each step draws four random lenses (money, war, faith, family, crime, art...). Each option starts from a different lens. Without this, four options from one model are four shades of one idea. With it, the dice choose between real alternatives.
- **Losers live on.** The three options the dice reject are not deleted. They become what some people in the world wrongly believe: rumours, heresies, rival theories, old propaganda. History is full of wrong answers people held. This gives the world depth for free, and the "wrong" beliefs can drive factions and red herrings.

## The ladder

Each step must follow from the steps named in its "follows from" column. `seeds.py ladder` prints the full questions.

| Step | What it decides | Follows from |
|---|---|---|
| 0 | The root: one deep fact (random) | |
| 1 | First consequence: who found or caused the root long before us, and what it did to them | 0 |
| 2 | The founding crime or lie: what was done with the root that is still hidden | 0-1 |
| 3 | The rule, its cost, its limit, and how it looks to those who don't understand it | 0-2 |
| 4 | The prize: what everyone needs, who controls it, how it shapes money and debt | 0-3 |
| 5 | The elder civilisations: at least two alien civilisations shaped by the root, with inner quarrels | 0-4 |
| 6 | Humanity's curve: the leaps in science and technology, dated, each owed to what came before | 0-5 |
| 7 | The chain of wars: world wars, then wars between worlds, then galactic wars; each peace causes the next | 4-6 |
| 8 | The reality layer: is it a simulation, who runs it and why; which real quantum idea the root uses | 0-7 |
| 9 | Time: how time travel works because of all the above, who travels, the cost, the limit, the police | 0-8 |
| 10 | The powers of the present: factions, each born from an earlier step | 0-9 |
| 11 | How people live: daily life, belief, art, food, names (names from the cultures that led step 6) | 6, 7, 10 |
| 12 | The human question: what this universe threatens about being human, and what each side thinks saves it | 0-11 |
| 13 | The crack: what is about to break, and at least five places in time and space where stories could start | 0-12 |

The order matters. Aliens come after the prize, so their minds are shaped by it. Wars come after the curve, so each war has a cause. The simulation and time travel come late, so they grow out of the world instead of being pasted on.

## Rules

1. **Every option names its parent.** Write "follows from step 4" next to each option. If an option can't name one, it doesn't qualify.
2. **No orphan nouns.** A new thing (a species, a city, a weapon) may appear only if something above it explains why it exists.
3. **The dice decide.** Roll after all four options are written, never before, and log every roll (`--log <folder>/dice.log`) so anyone can check.
4. **Veto only for hard rules.** You may reject the dice's pick only if it breaks a hard rule in `BRIEF.md` (horror or body horror, too confusing to say in one line, a copy of an existing work). Write the reason, then re-roll among the rest.
5. **Small polishing is fine; swaps are not.** You may sharpen the chosen option and borrow a detail from a loser if it follows from the same parents. You may not quietly swap in the option you liked better.
6. **Clarke check.** For every technology or alien power, write the mechanism, the cost and the limit, even when the characters see only "magic".
7. **One-line check.** After step 13, say the universe in one plain line. If you can't, something above is bolted on rather than grown. Find it and fix it.

## From universe to stories

Stories are not seeded separately. Each story is one crack from step 13, seen through one human question from step 12, following one person who sits where the crack runs. If there are more good cracks than slots, roll the dice among them too.

## Usage

```sh
python3 scripts/seeds.py roots --count 3            # three different roots, one per builder
python3 scripts/seeds.py roots --list               # see every root and its nearest existing work
python3 scripts/seeds.py sheet --root 7 > universes/u1/cascade.md   # worksheet with lenses
python3 scripts/seeds.py roll 4 --step 3 --log universes/u1/dice.log
```

`--text "..."` on `sheet` uses a root the owner writes instead of a drawn one. Add roots to the list in `seeds.py` freely; each needs a "near" note naming the closest existing work, so builders know what not to copy.
