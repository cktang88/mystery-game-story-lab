# Handoff

Read this first in a new session. Then read `BRIEF.md` (the owner's requirements). The owner's exact words are in `CONVERSATION.md`.

## What the owner wants

A science-fiction mystery video game that is not point-and-click and not walls of text, with a story as layered as Code Geass or NieR and a universe as deep as Dune, A Song of Ice and Fire, Harry Potter or Warhammer 40,000. Simple on top (one plain line), deep underneath, deeply human, cool rather than spooky. Since December 2026, at least two stories must use living in a simulation, real quantum physics, time-travelling humans and far better alien civilisations, as hard science fiction, never fantasy.

## Where things stand

| Stage | State | Where |
|---|---|---|
| Research | 14 notes and a compiled report; 4 new notes for the universe round (grand universes, fresh simulation/quantum/time travel, aliens and staying human, the owner's weird-web-games PDF) | `research/` |
| Rounds 1 to 4 | Archived. Each failed for a reason now built into the brief and the method | `archive/README.md` |
| Seeding | Rebuilt. One random root, then dice among derived options (owner's request: "first gen one seed and then gen the other seeds based off that seed") | `process/SEEDING.md`, `scripts/seeds.py` |
| Universe round | Done. Three universes grown by cascade (about 96,000 words). Fable judge: U1 "The Biggest Ear" 88/110, U3 "The One Who Answered" 86, U2 "The Tenth" 82. Every dice roll checked and honoured | `universes/`, verdict in `universes/VERDICT.md` |
| Universe 1 revision | Paused by the owner after the dice were rolled; choices logged | `universes/u1/revision.md` |
| Plausibility | Owner found U1 to U3 contrived. New framework: how real worlds form, 16 tests, a history engine | `process/PLAUSIBILITY.md` |
| Universe 4 | Done. Grown from real 2026 with no departure from known physics: 20 ticks, 13 dice rolls, 46 details tested | `universes/u4/` |
| Universe 5 | Done. Universe 4's history as the naive surface, over one hidden theory (the Crumpled Sheet) that explains real anomalies and allows crossing between folds of space | `universes/u5/`, start with `physics.md` |
| Universes 5.1 to 5.3 | Done. The three theories Universe 5's roll skipped: the Two Speeds (a faster second light, messages and copied minds only), the Thin Vacuum (tended fast lanes), Woven Space (roads carried slowly by ship) | `universes/u5.1/`, `u5.2/`, `u5.3/` |
| Universe 6 | Done. The Mirror Bang: black holes bridge to a backward-running twin universe past the Big Bang; you can write only the parts of the past nobody saw. Six-level Clarke ladder | `universes/u6/` |
| Red teams | One fresh agent per universe pokes holes ("why can't they just..."). All done, 25 to 30 holes each. Airtight now: U5 5/10, 5.1 5, 5.2 5, 5.3 4, U6 5; all 8/10 after fixes. No fixes applied yet | `redteam.md` in each folder; prompt is Stage 3b |
| Iconic classes | Owner wants classes fans love, like Space Marines or Spartans, never low tech. All done. Headline classes: U5 the Openers, 5.1 the Boarders, 5.2 the Layers, 5.3 the Carriers, U6 the Dark Hands. Several classes assume red-team fixes not yet applied (marked in each file) | `process/ICONS.md`; `classes.md` in each folder; prompt is Stage 3c |
| Next | Owner picks which universe(s) to keep; then a fix pass applies the red-team fixes the classes depend on | |

## How to continue

- **The pipeline and every subagent prompt** are in `process/PIPELINE.md`. Replace `$REPO` with the clone's absolute path.
- **Commits:** `scripts/commit.sh "subject" path ...`, then `git push origin main`. The owner wants everything on `main`. Subagents commit with `commit.sh` and never push.
- **Research notes** start with `topic:` / `tags:` / `works:` front matter, and each question has `### Takeaway`, `### Cited Findings`, `### Inferences` and `### Gaps`. Add new notes to `research/INDEX.md`.

## Open questions for the owner (none blocking)

- Platform, scope and length of the game are still open. The mechanics research comes from short games (3 to 10 hours); whether solving-by-doing scales to a long game is the main unproven risk.
- With a shared universe, the game could be one story or a series. The universe round assumes a series is possible but the first game stands alone.
