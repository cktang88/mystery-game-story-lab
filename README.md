# mystery-game-story-lab

Story development for an original science-fiction mystery video game: not point-and-click, not walls of text, as layered as Code Geass or NieR, set in a universe as deep as Dune or Warhammer 40,000.

## Start here

| File | What it's for |
|---|---|
| `HANDOFF.md` | Where things stand and what to do next. Read first in a new session. |
| `BRIEF.md` | The owner's requirements. Everything is judged against it. |
| `CLAUDE.md` | Session rules and the plain-English writing rules. |
| `CONVERSATION.md` | The owner's own words, message by message. |

## Folders

| Folder | What's in it |
|---|---|
| `universes/` | **Current work.** Candidate universes grown from one random root each, with story slates and the judge's verdict. |
| `process/` | How the work is done: `PIPELINE.md` (stages and subagent prompts) and `SEEDING.md` (cascade seeding). |
| `research/` | Research notes and the compiled report. Start with `research/INDEX.md`. |
| `scripts/` | `seeds.py` (roots, worksheets, dice), `commit.sh` (safe commits for parallel agents), `add_front_matter.py`. |
| `archive/` | Every finished round, one folder each, with what went wrong. Not for writers to read. |

Once the owner picks a universe and stories, a `stories/` folder will hold the outline work for each chosen story.

## Quick search

```sh
grep -l "^tags:.*simulation" research/notes/*.md     # notes on a topic
grep -n -A3 "^### Takeaway" research/notes/*.md       # skim every finding
python3 scripts/seeds.py ladder                       # the cascade steps
```
