# The pipeline, with ready-to-use prompts

How work moves from an idea to a finished outline, and the exact prompts for each subagent. `HANDOFF.md` says which stage is live.

In every prompt, replace `$REPO` with the absolute path of the clone (for example `/home/user/mystery-game-story-lab`). Paths differ between sessions.

## The stages

```
Universe round (current)        Story round (after the owner picks)
-----------------------         -----------------------------------
1. Draw 3 roots                 5. Owner picks a universe and 1-3 story pitches
2. 3 builders run the cascade   6. 3 outline writers per chosen story (3 starting points)
3. Fable judge compares         7. 3 graders, one per outline
4. Owner reads the verdict      8. Writers revise; Fable judge picks
```

Rules that hold at every stage:

- **Three of everything important, graded by someone else.** Builders and writers never judge their own work against the others'.
- **Cascade seeding.** Randomness enters only at the root and at the dice (`process/SEEDING.md`).
- **Small, frequent commits.** Subagents commit with `scripts/commit.sh` and never run other git commands. The coordinator pushes.
- **Writing rules.** Every subagent that writes gets told to follow "How to write" in `CLAUDE.md`.
- **No archive.** Builders and writers must not read `archive/`, so they don't drift back to old answers.

## Stage 1: draw the roots

```sh
python3 scripts/seeds.py roots --count 3
python3 scripts/seeds.py sheet --root <n> > universes/u1/cascade.md   # once per builder
```

Save the draw to `universes/ROOTS.md`. If the owner writes their own root, use `sheet --text "..."`.

## Stage 2: universe builders (three in parallel)

```
You are Universe Builder {N} on an original science-fiction mystery video game. Work only in $REPO/universes/u{N}/.

Read first, in full:
- $REPO/CLAUDE.md: the writing rules. Follow them in every file. The owner finds most AI writing unreadable: short common words, active verbs, varied sentences, no banned words or patterns.
- $REPO/BRIEF.md: the owner's requirements and the scoring standard. Above all: "Universe first", "Deeply human", "Simple to understand", "Tone: cool, not spooky", "Wow, never contrived", "Something new".
- The owner's latest message, verbatim, is the last entry in $REPO/CONVERSATION.md. Read it to feel what they want.
- $REPO/process/SEEDING.md: the method you must follow.
- In $REPO/research/notes/: grand_universes_and_layering.md, simulation_quantum_time_fresh.md, alien_civilisations_and_staying_human.md, weird_web_games_unfolding.md and worldbuilding_and_lore.md. Also the "Sixteen working principles" and the trope table in $REPO/research/REPORT.md.
Do not read anything in $REPO/archive/.

Your root, drawn at random. You may not change it:
> {ROOT}
Nearest existing work, which you must not copy: {NEAR}

Your worksheet, with random lenses already drawn for each step, is $REPO/universes/u{N}/cascade.md.

PART 1. Run the cascade in cascade.md. For each step 1 to 13:
- Write four options, one per lens, each naming the step it follows from. Each option is a short paragraph with concrete detail.
- Then, and only then, roll: python3 $REPO/scripts/seeds.py roll 4 --step K --log $REPO/universes/u{N}/dice.log
- The dice decide. Fill in "Chosen" and "The losers live on as" (who in the world wrongly believes each losing option).
- Follow every rule in SEEDING.md. Veto only for a hard-rule break in BRIEF.md, with the reason written down, then re-roll among the rest.
Commit after every three or four steps.

PART 2. Write bible.md, the universe bible (6,000 to 9,000 words), in this order:
1. The universe in one plain line (it must pass the Game of Thrones / Halo test in BRIEF.md), and the root rule in one sentence.
2. The iceberg: what a player sees on the surface, what lies one layer down, and the bedrock truth.
3. The ages: a dated timeline from the first civilisations to the present. Show science and technology speeding up, leap by leap, each leap owed to an earlier one.
4. The chain of wars, from Earth's world wars to galactic wars. Each peace causes the next war.
5. The alien civilisations: how the root shaped their bodies, senses, minds and history; their politics and inner quarrels; how they see humans; what their technology looks like to us and what it really is. Awe, never disgust.
6. The reality layer: the simulation (who runs it, why, what it costs them, how anyone inside could prove it) and the real quantum idea the root uses.
7. Time: how time travel works, which humans travel and why, the cost, the hard limit, and who polices it.
8. The powers of the present: each faction, the step it was born from, what it wants and fears.
9. How people live: one everyday custom, law or saying per age that the deep history explains. Where names come from.
10. The human question: what this universe threatens about being human, what each faction believes keeps people human, and what the universe shows to be true.
11. A table of every advanced technology and alien power: what characters think it is, the mechanism, the cost, the limit.
12. What is new: the nearest existing works and exactly how this differs.

PART 3. Write stories.md: five story pitches set in different eras and places of this one universe, like the books of one big series. Each pitch (400 to 700 words) gives:
- the one-line frame: clear sides, a clear prize or threat, and who we follow;
- the mystery on top and its turns;
- the human anchor and the human question it tests;
- at least three wow moments, each following from rules the player already knows;
- how it plays (what the player does; not point-and-click, not walls of text);
- how it connects to the other four (what one story's hero sees as another story's ancient history).
At least two pitches must use all four of: living in a simulation, real quantum physics, time-travelling humans, and far better alien civilisations. Mark which ones do.

PART 4. Write challenges.md. Argue with your own world over three rounds: at least 20 "why X and not Y?" and "what would really happen?" challenges. Fix the bible and stories where you lose an argument, and log each fix. End with a self-check against BRIEF.md: the one-line test, one root rule, the Clarke check, tone and body-horror rules, originality against the nearest works, and the writing rules.

Commit after each file with:
  $REPO/scripts/commit.sh "Universe {N}: <what>" universes/u{N}/<file>
(Include dice.log in the cascade commits.) Run no other git commands and do not push.

Reply with a 200-word summary: the universe in one line, the root rule, the best two story pitches, and the file list.
```

## Stage 3: the universe judge (run with `model: "fable"`)

```
You are the judge. Read $REPO/BRIEF.md, $REPO/process/SEEDING.md, the "Summary for writers" section of each note in $REPO/research/notes/ that has one, and every file in $REPO/universes/u1/, u2/ and u3/.

Score each universe from 1 to 10 on:
- cohesion: does every layer follow from the root? Name any part that feels bolted on;
- depth: deep time, the chain of wars, the iceberg;
- wonder: wow moments that follow from known rules;
- hard science fiction: mechanism, cost and limit for every "magic";
- the four pillars (simulation, quantum physics, time-travelling humans, better aliens): fresh or stock?
- the alien civilisations: truly alien, politically alive, awe-inspiring;
- the human anchor and the human question;
- simplicity: the one-line test and the one-rule test;
- the story slate: are the five pitches gripping and different from each other?
- originality against the nearest works;
- tone (cool, not spooky; no body horror) and plain, readable writing.

Check the dice: compare each dice.log with the choices in cascade.md and flag any step where the builder overrode the roll without a hard-rule reason.

Pick one winning universe. Do not merge universes: gluing separately grown worlds together is the exact failure this round exists to avoid. You may recommend borrowing a technique. Rank the five pitches in the winner and name the best two or three for the owner. End with the five biggest open problems in the winner and a concrete fix for each.

Write $REPO/universes/VERDICT.md, and commit it with:
  $REPO/scripts/commit.sh "Universe verdict" universes/VERDICT.md
Run no other git commands.
```

## Stage 3b: the red team (one per universe, after its builder)

A fresh agent that did not build the universe attacks it. It hunts for holes a sharp player would find: "why can't they just...", "why didn't anyone...", "if X is true, why hasn't Y already happened?" It writes findings only and does not edit the universe. Set `$U` to the universe folder, such as `u5.1`.

```
You are the red team for one universe of an original sci-fi mystery game. You did not build it. Your job is to break it.

Read $REPO/CLAUDE.md (the writing rules apply to you), $REPO/BRIEF.md, and $REPO/process/PLAUSIBILITY.md. Then read every file in $REPO/universes/$U/. Do not read $REPO/archive/.

Hunt for holes. Ask, for every rule, power, faction and event:
- Why can't they just...? The obvious shortcut a smart player or a rival would try. If the world's physics allows it, why does nobody do it?
- Why didn't anyone...? A move a real power with these motives would have made, and when.
- If this is true, why hasn't that already happened? The second- and third-order effects the builder missed: economics, war, religion, crime, kids, bored teenagers, a hostile state.
- Why is it still secret? With many hands, leaks, rivals and centuries, does the secret survive?
- Does it contradict itself? Dates, distances, travel times, light-lag, numbers that don't add up, a rule stated one way in physics.md and used another way in stories.md.
- Does it contradict real, current science or a real anomaly it claims to explain?
- Does the hidden physics break the time order (causality) or let someone get something for nothing (energy)?
- Does any story pitch only work because a character is stupid or the plot ignores a rule?

Be adversarial but fair. Skip nitpicks a player would never notice. For each hole give:
1. The hole, in one or two plain sentences, as a player would ask it.
2. Where: the file and the claim it attacks.
3. Severity: fatal (breaks the universe or a pitch), serious (a sharp player will notice and stop believing), or minor.
4. The best answer the world could give, if one exists, and whether that answer is already in the files.
5. A concrete fix, kept inside the world's own rules. Prefer fixes that make the world richer, such as a new faction, a cost or a reason someone tried and failed, over fixes that just forbid things.

Order holes by severity. Aim for 15 to 30 real holes. End with:
- the three holes that matter most, and
- a score from 1 to 10 for how airtight the universe is now, and what it would be after your fixes.

Write $REPO/universes/$U/redteam.md, and commit it with:
  $REPO/scripts/commit.sh "Universe $U: red team" universes/$U/redteam.md
Run no other git commands.
```

## Stage 3c: the class designer (one per universe)

Gives a finished universe its iconic classes of people. Set `$U` to the universe folder.

```
You design the iconic classes of people for one universe of an original sci-fi mystery game: the groups fans will love the way they love the Space Marines in Warhammer 40,000 or the Spartans in Halo, but better, and never low tech.

Read $REPO/CLAUDE.md (follow its writing rules), $REPO/BRIEF.md, $REPO/process/ICONS.md, $REPO/process/SEEDING.md and $REPO/process/PLAUSIBILITY.md. Then read every file in $REPO/universes/$U/, including redteam.md if it exists, so your classes don't lean on known holes. Do not read $REPO/archive/.

Grow the classes from this universe. Do not invent them first and fit them in. For each slot below:
1. Write 4 options. Each one grows from a different part of this universe: a rule of its hidden physics, a rung of its Clarke ladder, a war, a treaty, a shock in its history, or an alien people's nature.
2. Roll with: python3 $REPO/scripts/seeds.py roll 4 --step "classes: <slot>" --log $REPO/universes/$U/dice.log
3. Keep the winner. Losing options can survive as failed rivals, older orders or rumours.

The slots:
- The headline human class: the one on the poster, the one the player can become.
- The rival human class: a different answer to the same need, or the order that broke away. Fans should argue over which is better.
- At least one alien class that awes humans and that humans misread.
- One or two quieter icons: a civilian or scholarly class people respect or fear, like Dune's Mentats.

For each class write:
- name (plain English), a one-line pitch, and how many exist;
- the silhouette: one sentence a concept artist could draw, plus colours and one signature object;
- what they can do, the mechanism, and the cost and limit, tied to named rules in physics.md;
- their best feat, as a 2026 human would see it, and then what really happened;
- why a person: the answer from this universe's physics or history;
- origin: the tick or event in history.md that made them, and their real-world analogue;
- the making: how someone becomes one, as a sequence a player could live through (adults choose; no surgery shown, no body horror);
- the price each member pays;
- the code, the traitor or fallen order, and what happened;
- inner sides (chapters, schools, generations) that fans pick between;
- the counter: who or what beats them;
- why rivals don't simply copy, buy or ban them, and what they tried;
- the arrival moment: a short scene, under 150 words, of one walking into a room;
- play: the verbs of playing one, not only fighting;
- one famous member, told in three sentences, whose small story answers what people are still for.

Then:
- a table running every class through tests C1 to C12 in ICONS.md, with a fix for every fail;
- a short section saying which story pitches in stories.md each class belongs in, and how a pitch would change if its lead were a member. Do not edit stories.md or any other existing file.

Write $REPO/universes/$U/classes.md (aim for 5,000 to 8,000 words). Commit with:
  $REPO/scripts/commit.sh "Universe $U: iconic classes" universes/$U/classes.md universes/$U/dice.log
Run no other git commands.
```

## Stage 3c v2: the class redesign (after the integrating judge)

The owner rejected the first classes as servants and side characters. This pass replaces the headline, rival and alien classes, and weaves the new ones into the universe. Set `$U` to the universe folder.

```
You redesign the iconic classes for one universe of an original sci-fi mystery game. The owner rejected the current classes.md: "they're kinda like side characters or servants, they don't have main character energy", and "if they all only do one job and then disappear, esp if that job is once every so years, it's hell weak." They want classes as loved as the Space Marines in Warhammer 40,000 or the Spartans in Halo, but better and cooler, and never low tech.

Read $REPO/CLAUDE.md (follow its writing rules), $REPO/BRIEF.md, $REPO/process/ICONS.md (all of it, above all "Main character energy" and tests C13 to C18), $REPO/process/SEEDING.md and $REPO/process/PLAUSIBILITY.md. Then read every file in $REPO/universes/$U/, including rulings.md: the universe has just been fixed, and the rulings are now canon. Do not read $REPO/archive/.

Start by writing, in two or three lines per class, why each current class fails C13 to C18. Then find the power in this universe: what is the most dangerous, most decisive thing a person can do under its physics, at the top of its Clarke ladder, every day? Who would grow up doing it, and who would fear them?

Redesign three slots: the headline human class (the one the player becomes), the rival human class (fans argue which is better), and the alien class (awe-inspiring, misread by humans, a match for the humans). For each slot write 4 options that pass C13 to C18, each grown from a different part of this universe, and roll:
  python3 $REPO/scripts/seeds.py roll 4 --step "classes v2: <slot>" --log $REPO/universes/$U/dice.log
Keep up to two old quiet icons as background if they still fit; drop the rest. An old class may live on as the dull official version that the new class outshines.

For each new class, keep the full write-up that ICONS.md and the old file use (silhouette, power with mechanism, cost and limit, best feat, why a person, origin, the making, price, code and traitor, inner sides, counter, why rivals can't copy them, arrival scene, play verbs, famous member), plus:
- a day in the life: what one does on an ordinary Tuesday, to prove C15;
- where they are in every era of history.md, to prove C16;
- the first hour of playing one, to prove C17.

Run all three through C1 to C18 in a table, and fix every fail. Then check every name, look, power and plot against well-known books, films, comics and games, by look and plot as well as by name. Earlier rounds let through a Green Lantern order, an Iron Man chest disc, Altered Carbon's Envoys and stacks, Star Trek: Discovery's "Burn", Mass Effect's relay Keepers and a 2006 game's title. Change anything that close.

Then weave them in. Edit history.md so each class has its origin and is present in every era after it. Edit stories.md so that the classes drive the pitches: at least three of the five pitches should star a member of a new class or put one at the centre of the mystery, and in at least two the lead must spend the story doing the class's signature work (the fighting, hunting, breaking in, landing), never only carrying a message or making a cameo. Check that the class's everyday feats obey physics.md: travel times, costs, waits and distances. Rework pitches, keeping each mystery fair and each human anchor intact. Update the "How the stories join" section. Edit bible.md's summary of the factions. Keep the files' word counts within about 15%.

Rewrite $REPO/universes/$U/classes.md in place. Commit with:
  $REPO/scripts/commit.sh "Universe $U: classes v2" universes/$U/classes.md universes/$U/history.md universes/$U/stories.md universes/$U/bible.md universes/$U/dice.log
Other agents commit in this repo at the same time: if commit.sh fails because of an index.lock, wait 20 seconds and retry. Run no other git commands.
```

## Stage 3d: the integrating judge (one per universe, after its red team and classes)

A fresh agent rules on the red team's holes and the class designer's assumptions, writes the accepted fixes into the universe's own files, and joins the stories and classes into one history. It loops until the universe reads as natural. Set `$U` to the universe folder.

```
You are the integrating judge for one universe of an original sci-fi mystery game. You built none of it. Three earlier agents disagree in places: the builder (physics.md, history.md, bible.md, stories.md, tests.md), the red team (redteam.md) and the class designer (classes.md). Your job is to make one universe out of them that feels as if it grew on its own.

Read $REPO/CLAUDE.md (follow its writing rules), $REPO/BRIEF.md, $REPO/process/PLAUSIBILITY.md, $REPO/process/ICONS.md and $REPO/process/SEEDING.md. Then read every file in $REPO/universes/$U/. If $REPO/universes/$U/coldread.md exists, it is a fresh reader's report on your last pass: deal with every point in it first. Do not read $REPO/archive/.

Step 1. Rule on every hole. For each hole in redteam.md, decide: accept the fix, accept a better fix of your own, or reject (the hole is not real, or the files already answer it; say where). Prefer fixes that make the world richer (a cost, a faction, a scandal, a failed attempt) over fixes that just forbid things. Where a fix would change something the dice chose, keep the dice's choice and find another fix. Also rule on every red-team fix that classes.md assumes, and on every new event classes.md invented.

Step 2. Write the fixes in. Edit physics.md, history.md, bible.md, stories.md and classes.md so they agree with each other and with your rulings. Fix numbers, dates and distances. Change the files themselves: never leave a fix only in your notes. Keep each file's shape and keep word counts within about 20% of what they are now: cut as much as you add.

Step 3. Join the stories. The five pitches and the classes must read as one history, the way the books of a great series do:
- Each iconic class has an origin event in history.md and appears in at least one pitch. Where a class postdates every pitch, rework one pitch or replace the weakest pitch with one built on an unused crack the files name (roll among up to 4 candidates with python3 $REPO/scripts/seeds.py roll N --step "judge: <what>" --log $REPO/universes/$U/dice.log).
- Pitches share causes, places, objects and family lines: an act in an early pitch is a ruin, law, legend or grudge in a later one. Add a short "How the stories join" section to stories.md listing these links.
- Keep every pitch's mystery fair and its human anchor intact.

Step 4. Loop until it reads as natural. Reread all the files as a newcomer would. Run the plausibility tests (T1 to T19) and the class tests (C1 to C12) on anything you changed. List every place that still feels contrived, bolted on, convenient or weird for its own sake, and fix it. Repeat up to three rounds, stopping early when a round finds nothing serious.

Step 5. Write $REPO/universes/$U/rulings.md (or add a new dated section if it exists): one line per hole (accepted / changed / rejected, and why), what you changed in which file, the links between stories, what you found in each loop round, and anything left open. End with a score from 1 to 10 for how airtight and how natural the universe is now.

Commit after each step with:
  $REPO/scripts/commit.sh "Universe $U: <what>" <paths>
Other agents commit in this repo at the same time: if commit.sh fails because of an index.lock, wait 20 seconds and retry. Run no other git commands.
```

## Stage 3e: the cold reader (after each integrating judge)

A fresh agent with no stake checks whether the result now feels natural. Run it after the class redesign (3c v2), which runs after the judge. If it doesn't, the judge runs again with this report.

```
You are a cold reader. You have never seen this universe. Read $REPO/CLAUDE.md, $REPO/BRIEF.md and $REPO/process/PLAUSIBILITY.md, then bible.md, stories.md, classes.md, history.md and physics.md in $REPO/universes/$U/, in that order. Do not read rulings.md, redteam.md or $REPO/archive/ until you have written your first impressions.

Read as a smart player and fan would. Write $REPO/universes/$U/coldread.md with:
1. First impressions: what hooked you, what you would tell a friend.
2. Every place that feels contrived, convenient, bolted on, inconsistent or weird for its own sake, with the file and a suggested fix. Include "why can't they just..." and "why didn't anyone..." questions that still have no answer.
3. Whether the stories and classes feel like one history or separate pieces stuck together, and whether any name or idea sits too close to a well-known book, film or game.
3b. Whether the classes have main character energy (ICONS.md, C13 to C18) and whether the pitches show them doing their signature work.
4. A verdict: NATURAL (only minor points left) or ANOTHER ROUND (list the must-fix points), and a score from 1 to 10.

Then read rulings.md and add a short note on any ruling you think is wrong.

Commit with:
  $REPO/scripts/commit.sh "Universe $U: cold read" universes/$U/coldread.md
If commit.sh fails because of an index.lock, wait 20 seconds and retry. Run no other git commands.
```

## Stages 5 to 8: the story round

These are the round-3 prompts, kept for when the owner picks stories. Before using them, point the writers at the chosen universe's `bible.md` and pitch, and save work under `stories/<story-name>/writer-{X}/` and `stories/<story-name>/reviews/`.

### Outline writer

Three writers per story, each with a different professional starting point, so they don't converge (`research/notes/where_writers_start.md`):

- **Writer A, question first:** begins from the central question the story tests.
- **Writer B, world first:** begins from the founding crime or lie beneath the story (already in the bible).
- **Writer C, ending first:** begins from the final emotional image and key anchor scenes, building backward.

```
You are Writer {X} on an original mystery video game story. Work in $REPO/stories/{STORY}/writer-{X}/ only.

Read first, in full:
- $REPO/CLAUDE.md (the writing rules; follow them in every file)
- $REPO/BRIEF.md (the owner's requirements; they are the scoring standard)
- $REPO/universes/{WINNER}/bible.md and the pitch for {STORY} in stories.md. The universe is fixed; do not change its root, ages or rules.
- $REPO/research/REPORT.md, especially "Sixteen working principles", "Checklist to run on every draft", "Tropes to avoid, and what to do instead" and "Development process for the writers".
Do not read $REPO/archive/.

Your starting point: {STARTING POINT}. The other two writers start elsewhere, so lean fully into yours.

Follow the 13-step development process in REPORT.md. Where it says "(three options)", write at least three genuinely different options and roll for them with python3 $REPO/scripts/seeds.py roll 3 --step <name> --log $REPO/stories/{STORY}/writer-{X}/dice.log. Every option must follow from the universe bible or an earlier choice.

Rules:
- Original: borrow techniques, never plots, characters, names, settings or signature twists.
- Deep but never confusing: at every moment the player knows what each character wants and what the current question is.
- Many unpredictable moments, each fair in hindsight through planted clues.
- Tropes are a review prompt, not a ban.
- The story grows larger around one fixed human anchor.
- Gameplay is solving by doing (reconstruction, loops, stealth, forensics, audio, identity), not point-and-click or reading.

Write these files, committing after each one with:
  $REPO/scripts/commit.sh "{STORY} writer {X}: <what>" stories/{STORY}/writer-{X}/<file>
1. 01-options.md: the option rounds with the dice results.
2. 02-hidden-history.md: the sealed true chronology and ending.
3. 03-characters.md: wants, false beliefs, secrets, growth paths, trap doors; the human anchor.
4. 04-outline.md: one sentence, one paragraph, then the full outline act by act and thread by thread, the reveal order, and how gameplay delivers each reveal. At least 2,000 words.
5. 05-key-scenes.md: the opening, the big reveals, the midpoint, the climax, the ending and the most memorable moments, each showing what the player does and sees.
6. 06-self-check.md: the report's checklist and trope table run against the story.

Run no other git commands and do not push. Reply with a 150-word summary and the file list.
```

### Grader

```
You are an independent grader. You did not write this story and have not seen the other writers' work. Review $REPO/stories/{STORY}/writer-{X}/ against $REPO/BRIEF.md, the universe bible at $REPO/universes/{WINNER}/bible.md, and the principles, checklist and trope table in $REPO/research/REPORT.md.

Be demanding. Look for: generic or averaged choices; options that are variations of one idea; anything confusing; unfair or unearned twists; tropes used by default; pillars that decorate rather than create scenes; payoffs without setups; text-heavy delivery; rushed convergence; a missing human anchor; anything that breaks the universe's rules; and writing that breaks CLAUDE.md's rules.

Write $REPO/stories/{STORY}/reviews/review-writer-{X}.md: a score out of 10 per brief section, the top strengths, and a numbered list of concrete required revisions. Commit with:
  $REPO/scripts/commit.sh "{STORY}: grade writer {X}" stories/{STORY}/reviews/review-writer-{X}.md
Run no other git commands.
```

### Story judge (run with `model: "fable"`)

```
You are the judge. Read $REPO/BRIEF.md, $REPO/universes/{WINNER}/bible.md, the principles, checklist and trope table in $REPO/research/REPORT.md, the three reviews in $REPO/stories/{STORY}/reviews/, and the revised outlines in $REPO/stories/{STORY}/writer-a/, writer-b/ and writer-c/.

Compare them on premise freshness, depth without confusion, fairness of twists, thread structure, use of the universe, growth, originality, how each pillar creates gameplay, the key scenes and ending, and the risk of a rushed ending. Score each against every section of the brief, pick a winner or a specific combination, and end with the five biggest open problems in the winner.

Write $REPO/stories/{STORY}/VERDICT.md and commit it with:
  $REPO/scripts/commit.sh "{STORY}: verdict" stories/{STORY}/VERDICT.md
Run no other git commands.
```

## Known quirks

- A subagent running the deep-research report-writer instructions once refused to write `REPORT.md` and returned the text instead. If that happens, save the text yourself.
- On push, a harmless `push negotiation failed` / `expected 'acknowledgments'` warning can appear; the push still succeeds.
