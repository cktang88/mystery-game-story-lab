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
| Next | Owner picks a universe (judge recommends U1) and one to three pitches (judge: *Six Hours*, *The Empty Seat*, *The Bond*). Then a revision pass on the winner for the judge's five open problems, using the dice where options are needed. Then the story round in `process/PIPELINE.md` (stages 5 to 8) | |

## How to continue

- **The pipeline and every subagent prompt** are in `process/PIPELINE.md`. Replace `$REPO` with the clone's absolute path.
- **Commits:** `scripts/commit.sh "subject" path ...`, then `git push origin main`. The owner wants everything on `main`. Subagents commit with `commit.sh` and never push.
- **Research notes** start with `topic:` / `tags:` / `works:` front matter, and each question has `### Takeaway`, `### Cited Findings`, `### Inferences` and `### Gaps`. Add new notes to `research/INDEX.md`.

## Open questions for the owner (none blocking)

- Platform, scope and length of the game are still open. The mechanics research comes from short games (3 to 10 hours); whether solving-by-doing scales to a long game is the main unproven risk.
- With a shared universe, the game could be one story or a series. The universe round assumes a series is possible but the first game stands alone.
