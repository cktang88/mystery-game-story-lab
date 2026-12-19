# Universe 5.3: red team

Written by an agent that did not build this universe. It reads `physics.md`, `history.md`, `bible.md`, `stories.md`, `tests.md` and `dice.log`, and attacks them the way a sharp player would. It changes nothing in those files.

The holes run from worst to least. Each one gives the player's question, where it hits, how bad it is, the best answer the world could give, and a fix that stays inside the world's own rules.

---

## Fatal

### 1. A fast or slow pocket's door breaks the physics

1. The hole. "If Garden runs fifty times faster than Ceres, what happens at the door?" A door between two clocks running at different rates behaves like a step in gravity. Light leaving Garden comes out fifty times bluer, so a lamp inside looks like a soft X-ray source from outside. Matter pays too: lifting one kilogram from the slow side to the fast side costs about its whole rest-mass energy, roughly 9 × 10^16 joules, or twenty megatonnes. Coming back out releases it. A 50 kg child walking into Garden needs about a gigatonne's worth of energy, nearly three days of the whole world's 2026 energy use. Walking into the Keeper's slow pocket would release the same kind of blast. There is a second problem. By the files' own skew rule, a spool sitting inside a fast pocket ages fifty times faster than one outside. Any link from it gains 49 seconds of skew every second, so it closes a loop with the door almost at once.
2. Where. `physics.md` Part 3, "Pockets" ("Its clock is the machine's clock"); Part 7, items 3 and 4; `bible.md`, "Simulations" table; *The Keeper*, *Fifty Times* and *Last by Her Own Clock* in `stories.md`; `tests.md` rows 10 and 11, which mark T10 "woven" without showing how a time rate follows from the rule.
3. Severity. Fatal. It hits the Inside, the Keeper, Garden, the pocket courts and three of the five pitches.
4. Best answer. Half of one is already there: the Keeper "speeds her pocket up to meet them". That only covers one scene, and the files never say why she must.
5. Fix. State the rule outright. A pocket's speed is the update rate of its code, and its door opens only when both sides run at the same speed. A fast town is a closed world. It slows to normal speed on lock days, takes in minds, cold stores and visitors, then speeds up again. Everything else crosses as data into bodies grown inside. That makes Garden much stranger and better: the children inside are copies, and their originals are growing up outside at normal speed. Ada's original is a seven-year-old somewhere on Ceres. The skew problem becomes a feature: a spool smuggled into a fast town is a time machine aimed at its own door, and it burns the moment it welds. That is the burner's bomb in *Fifty Times*, and it follows from rules the player already knows. Log the time rate as a stretch in `tests.md` instead of a clean pass.

### 2. Threads can't survive millions of years at the stated decay rate

1. The hole. "If good spools lose 1% a year, how is a three-million-year-old post still holding a link?" At 1% a year for 3.1 million years, the surviving fraction is about e^-31,000, which is zero. The same goes for the 230 sleeping ends at the Climbers' harbour (asleep 2.4 million years), the three "live" links to Cluster hubs, and the "first posts". Early human spools are worse. At 1% a day, *Pathik*'s spool arrives at Alpha Centauri after 44 years holding e^-160 of what it left with. A fifty-year vault key at 1% a day keeps e^-183 of itself, so the Fifty-Year Rule vaults that start human history couldn't work.
2. Where. `physics.md`, "Holding a mouth open binds threads" ("Good spools lose about 1% a year; early human ones lost 1% a day"); `bible.md` technology table; `history.md` A5, A6, B4, Part 4 (the vaults), H6 (*Pathik*), H8 (the post).
3. Severity. Fatal. Contact, the Climbers' harbour and the first touch all rest on it.
4. Best answer. None in the files. The decay figure is quoted "with correction", so correction can't be the excuse.
5. Fix. Give spools two states. A working spool under traffic heat loses about 1% a year. A spool put to sleep in deep code, the same error-correcting weave that makes pockets, loses about one thread in a billion a year but can't be used until it's woken, and waking takes weeks. This makes the world richer in four places. The post's eleven-day delay before its laser primer becomes the time it takes to wake. *Pathik* sleeps its spool in flight. The vaults needed thousands of physical pairs to store each sealed key in deep code, which is why their spools grew large enough to weld by accident. And sleeping posts need a trickle of power forever, a cost the Contraction had to vote on.

### 3. *Fifty Times*' climax can't happen

1. The hole. "How does a warm girl walk through a 40-kilogram spool?" At mature density, 40 kg of spool holds 4 × 10^25 threads. A warm person costs 3 × 10^28, 750 times more, and a mouth wide enough for a person needs 10^26 threads just to stay open. Ada can't fit through and couldn't finish crossing. The files never say what happens to someone whose crossing runs out halfway. Worse, "heat kills threads" is one of the first rules the player learns. Warming the hidden cold store would close the link in seconds, so a player will ask why she doesn't just pull the plug. Also, the burner plans to "burn Garden's link", but a burning ring destroys its weakest link, which would be the small smuggled one.
2. Where. `stories.md`, *Fifty Times*, "Wow moments" 2 and 3; `tests.md` row 53 ("40 kg spool vs warm crossing").
3. Severity. Fatal for the pitch. Its climax uses the spend rule backwards.
4. Best answer. None in the files.
5. Fix. Keep the shape, change the act. The smuggled spool is the bomb (see hole 1): when it welds, it burns inside the town. The insider has wired it so that warming it starts the weld, so pulling the plug sets it off. The way to close a road is to spend its threads before it welds, and the spend rule says warm things are expensive. A hot mug of tea, about 100 grams of water near boiling, carries about 4 × 10^25 bits of disorder, enough to drain a 40 kg spool. Ada's last act is carrying a cup of tea across a town that's watching for her and pouring it into a pinhole. It's small, it follows from the first rule she learned, and players will tell their friends about it.

### 4. A loop doesn't need a ring of links; a radio message or a short flight closes it

1. The hole. The files' own limit says you can go into a far place's past "only as far as news of your leaving couldn't yet have reached it". News travels by radio and by ship as well as through links. Three cases break.
   - Sol and the Climbers. The post was carried from the harbour, so from Sol you step 32 years into the harbour's past. Any link Sol carries to Lupus has the opposite sign. At 0.9c the trip is 131 years outside and 57 aboard, so stepping from Lupus puts you 74 years into Sol's past. Step from Sol into the harbour, fly a few hours to a Range town, step home, and you arrive 106 years before you left. After 2512, Sol "may build its own links anywhere" and holds the Range-town links from the war, while the bible says the harbour still lives 32 years behind Sol in 3190. Both roads can't exist.
   - Seaward. It's "a Sol colony" with a 12-year link to the harbour. If it also has its own link to Sol, as Sol colonies do, then Sol to harbour (−32), harbour to Seaward (−12), Seaward to Sol (minus its own skew) is a loop of 44 years or more.
   - Radio. Take two colonies five light years apart, one with a 20-year skew to Sol and one with a 2-year skew. Leave the first in 3000, step to Sol's 2980, step to the second colony's 2982, and radio home: the message arrives in 2987, thirteen years before you left. With "a thousand links with skews from seconds to twenty years", pairs like this are everywhere. Skew traders who use one colony's future prices at a second colony make these loops for a living.
2. Where. `physics.md`, hard limit 5 and Part 7; `history.md` H11 (Range links and the Treaty of Two Tides) and H12; `bible.md` bedrock 5; *Last by Her Own Clock*.
3. Severity. Fatal. As written, the Ledger era and the 3190 map would burn themselves apart.
4. Best answer. During the Harbour War itself the Trust had cut the post link, so that war works. Nothing covers the years after it.
5. Fix. Write down the real rule and make it the Count's actual job. Skew zoning: between any two places, the difference in skew must stay smaller than the light distance between them. Then let history pay for it. At Two Tides, Sol had to pick one road to Lupus. It kept the post and burned its own Range links on purpose, and the Range calls that the Second Betrayal. Seaward's own Sol link burned in the Burn War, so it reaches Sol only through the harbour. That explains why Seaward guards its one road so jealously and why its governor can close it. Skew traders who break zoning become the real burners.

---

## Serious

### 5. The files use skew backwards

1. The hole. The carried end of a link always lags, because the spool on the ship aged less. From the carried end you step into the home end's past. The files get this right for the post: from Sol you reach the harbour's 2139. But Sol builds its colony links by flying spools out, so the colony end is carried, and from Sol you can only step into a colony's future. Yet the files have Sol settlers "step into colonies' pasts to claim land", traders "cross into a colony's past", and people become "alive twice" by crossing from home into a colony's past.
2. Where. `physics.md` Part 7 ("Cross a skewed link into a colony's past"); `bible.md`, "What it does to a society" and the 2540 Tuesday; `history.md` H12.
3. Severity. Serious. The game teaches this rule, so players will apply it.
4. Best answer. It works if the colonies carried spools to Sol. The files never say they did.
5. Fix. Add colony-built roads. A colony that wants trade with Sol flies a spool home, and from that road Sol can step into the colony's past. Colonies hate settlers from Sol but built the road for the money themselves, which is a good irony. It also means most people alive twice are colonists who stepped into Sol's past, so "the Twice problem" is a home-world inheritance fight. Say outright that Seaward flew the spool for its 12-year road to the harbour, about 67 years at 0.6c. That was Seaward's founding ambition and its biggest debt.

### 6. Arcadia's eleven days don't come from Mars's orbit

1. The hole. "Why eleven days? Bombs have timers. So does the orbit of Mars." The ring has two long links, each with one end on Earth and one on Mars, plus a short link on Mars. As Mars moves deeper into the Sun's gravity, both long links drift by the same amount in opposite directions around the ring, and the drift cancels. Only the links' different flight histories count, and those don't change. The ring would have burned when it closed, or never.
2. Where. *The Arcadia Burn*, "Wow moments" 3; `history.md` H7 ("different depths in the Sun's gravity"); `tests.md` row 50 ("Mars's orbit drives the drift").
3. Severity. Serious. It's a headline wow moment, and the player solves it with a physical model, so it has to be right.
4. Best answer. None in the files.
5. Fix. The drift needs one end that moves alone. Put the bloc's Earth end on a station in a high, eccentric Earth orbit, or on the Moon, using Beijing's Moon link as the Earth leg. Or make the timer a resupply: a top-up of threads flown on a different ship docked on day eleven and shifted the link's skew. That gives a new line: "Why eleven days? Because the supply ship docked." Pick one, and decide what skew new threads carry (see hole 9).

### 7. Clock-keepers can't shave seconds by spinning a spool

1. The hole. "A keeper spins a spool for nine minutes to shave nine seconds." Losing 9 seconds in 540 needs a rim speed of about 0.18c. No material survives that. A real centrifuge at 1 km/s shaves about three billionths of a second in nine minutes. Holding a spool higher or lower on a planet changes its rate by about one part in a billion.
2. Where. `physics.md` second-order effect 3; `bible.md`, the Outside's ordinary day and the technology table; `history.md` A6.
3. Severity. Serious. Every clock officer's job rests on it, and the image repeats three times.
4. Best answer. Small corrections of nanoseconds work as stated. Seconds don't.
5. Fix. The only deep clocks in reach are scars. A spool held in a tight orbit near a caught scar runs measurably slow, and that's how seconds get shaved, over days. This makes caught scars the clock wells of every network. It also explains why the Hidden Moon is worth more than any planet, why clock officers live at harbours, and why the Count's office sits wherever scars are.

### 8. How did the post see Arcadia, and why didn't Hiroshima wake it?

1. The hole. A burn releases about 10^10 joules. At 13 light days, less than one of its gamma photons would hit a two-kilometre post. Radio from it would be faint but catchable with a big dish. Meanwhile hundreds of nuclear tests from 1945 onward made gamma flashes a thousand times stronger than any burn. A post set to wake on flashes should have woken in the 1950s.
2. Where. `history.md` H8; `bible.md` bedrock 2; *The Arcadia Burn* last shot; *The Keeper* setup; `tests.md` row 37.
3. Severity. Serious. Contact hinges on this one trigger.
4. Best answer. None in the files.
5. Fix. A burn is felt, not seen. When a ring burns, the noise that destroys the weakest link shakes the weave nearby, and every spool within some range flickers. The post feels Arcadia in its own threads, which is why bombs never stirred it. Humans then learn to build burn detectors from spare spools, a new trade with its own slang, and burners learn to hide from it.

### 9. Who refilled the post, and what skew do new threads carry?

1. The hole. The iron law says every thread must be carried. The post is Sol's only road to the galaxy until 2491. The first refill from the harbour can't arrive before about 2260 even at 0.9c, since the Trust only heard of humans in its 2139. Before then, the post must hold everything: Liu Shaoqing's 30-tonne warm crossing in 2201, a mouth wide enough for a person, the Hired, and a century of cold freight. Yet history describes a post as "a small cold machine... a few tonnes of spool". A second question is unanswered: when a link is topped up with threads flown on a different ship, whose skew do they carry? If each batch keeps its own flight skew, a link refilled from many ships forms a loop with itself.
2. Where. `physics.md`, "Nothing refills a spool through its own link"; `history.md` A5, H8 and H9; `bible.md` technology table; `tests.md` row 40.
3. Severity. Serious. The debt economics of the Toll and Keeper's years depend on it.
4. Best answer. *The Keeper* calls the post "a dark rock two kilometres long". If most of that rock is spool, it could hold billions of tonnes. Nothing in the files says it does.
5. Fix. Say the post was planted as a future harbour, so the rock is mostly spool, and fix the "few tonnes" line. Then settle the refill rule. The richer choice is that threads keep the skew of the ship that carried them, so every refill ship on a road must fly at the road's speed or burn it. Refill schedules become law, and "flying off-speed" becomes a crime. The Trust's real head start then becomes a race: it launched its first refill ship the year the Keeper reported, and the thread debt is that ship's bill.

### 10. The Keeper's lie can't survive the Trust's own letters

1. The hole. The Trust's messages have reached Earth since 2173, six years before the crew arrive. Humans would already know who sits at the far end. And the Trust is "majority foreign: Cluster Outside houses". It's partly the Keeper's own people, so "if your hub is no longer ours" isn't clearly triggered at all.
2. Where. *The Keeper*; `history.md` H8 ("The Trust's first message... reaches Earth in 2173") and B5.
3. Severity. Serious. The pitch's central secret leaks before the story starts.
4. Best answer. None in the files.
5. Fix. Make it a shared lie. The Trust writes to Earth through her, in Cluster standard, signing as "the hub". It wants to keep its new client, and she wants to stay awake. The two-rhythm count is the Trust's slip, not hers. Sharpen her orders to "if your hub is not held by the Keepers of the Count". The Outside houses on the Trust are traders, not Keepers. Now Kavya's discovery exposes both of them, and the choice gets harder.

### 11. The harbour had a door to Earth for 32,000 years. Why did nobody look?

1. The hole. The Climbers have run a harbour with a locked end to a star 118 light years away for 32,500 years. The Count records every link. The Outside's Run faction wants to sow again. Earth has shown oxygen and life the whole time, and its radio reaches Lupus by about 2050. Yet "the Trust has never heard of her". A ship sent at 0.9c when the radio arrived would reach Sol by about 2180.
2. Where. `history.md` B4 and H8; `bible.md`, "The Keeper".
3. Severity. Serious. A sharp player will ask why the aliens waited for us to burn something.
4. Best answer. The link is locked from the post's side, so the harbour couldn't open it. That explains why they couldn't call. It doesn't explain why they didn't send a ship.
5. Fix. They knew. The Count lists the post as one of 230 dead ends at worthless stars. A Contraction-era law, the Sleep Law, forbids waking a post from the harbour side because the Stream can't afford the upkeep. The Trust heard Earth's radio around 2050 and filed it. Best of all, a Range ship launched in the 2050s to look for itself is still on its way and arrives in the 2190s. That's a ready-made hook for an unused story crack.

### 12. Where does a pocket's heat go?

1. The hole. Every warm town makes disorder. Sending it out through a link spends a thread per bit. Garden's 6,000 people at a modest 10 kilowatts each make 6 × 10^7 watts at room temperature. That's about 2 × 10^28 bits of disorder a second, which would spend 20 tonnes of mature spool every second inside, or about a thousand tonnes every second outside. Dumping it into the spool itself kills threads.
2. Where. `physics.md`, "Pockets"; `bible.md` technology table; *Fifty Times* (the "extra power a hidden cold store draws" clue).
3. Severity. Serious. A hard-SF player asks it the moment they learn the spend rule.
4. Best answer. "Until the heat from driving it becomes too much" hints at a limit but not a route out.
5. Fix. The pocket's edge is the machine's skin. Heat leaves through the boundary as infrared into the machine's radiators, costing power but no threads. A pocket's sky is a heat sink. Fast towns glow, so Garden is the brightest infrared object on Ceres, and Ada can find the hidden cold store on a heat map. It also feeds hole 20: Inside towns would make Omega Centauri glow.

### 13. *Hired*'s frame needs a stupid villain

1. The hole. A link's bill is just the size of what crossed. The bible says the player learns spend logs as fingerprints, so every harbour clerk knows it too. A house clever enough to frame a human would pad or trim its pilot's mind to human size. Also, the nine copies have drifted for fifteen years, so treating them as "identical minds" is weak law.
2. Where. *Hired*, "The mystery"; `bible.md`, "How the player learns all this".
3. Severity. Serious. The twist only works if the Seventh Shelf forgot the most famous forensic fact in the world.
4. Best answer. None in the files.
5. Fix. The framers did pad it, perfectly, to the size of Rahimi's 2271 scan. That's the clue. Every living copy has grown by fifteen years of memory and is larger now. Only a house holding the original sale file could forge that exact size, and the Seventh Shelf hired Copy Four, so it has one. Same scene, smarter villain, and the player proves it with a number.

### 14. Seventy years of wormholes, and nobody thought of time machines?

1. The hole. The 1988 paper that started traversable-wormhole physics is literally titled "Wormholes, Time Machines, and the Weak Energy Condition". Hawking's 1992 chronology protection is famous. Labs welded links from 2097, yet Tree Law comes from "a 1997 paper nobody read until 2168". Separately, `physics.md` Part 9 says schoolbooks taught "silent refusal" until the Burn War, though Arcadia showed loud burns in 2168, six centuries earlier.
2. Where. `bible.md`, "One layer down"; `history.md` H7; `physics.md` Part 9, "Silent refusal".
3. Severity. Serious. Anyone who knows the wormhole-time-machine idea will stop believing here.
4. Best answer. None in the files.
5. Fix. Everyone knew a single link could become a time machine, and they policed each link's skew. What they missed was Visser's point that a ring of links, each safe alone, can still make a loop. The popular belief was "silent refusal": a loop simply wouldn't weld. That sharpens the buried warning. Move the end of "silent refusal" to 2168.

### 15. Why is the Hidden Moon gate irreplaceable?

1. The hole. In 3190, Sol has a swarm and ships at 0.9c, and the Outside's tree spans the galaxy. Nothing in the physics stops Sol flying a spool to the nearest Outside hub and making a second gate. Then the most valuable property in the galaxy is worth one long voyage.
2. Where. `bible.md`, "Prize"; `history.md` H13 (the Partition) and H14.
3. Severity. Serious. It's the prize of the 3190 crisis.
4. Best answer. The Partition treaty forbids it. A treaty doesn't stop a ship.
5. Fix. A gate joins two trees that keep different Counts, so its skew must be held near zero by clock wells on both sides (hole 7). Gates need caught scars, and only a handful sit where trees touch. Then add a clock: Sol launched a ship toward a free scar in the 3060s, and it arrives in the 3200s. Everyone wants the chair settled before then.

### 16. Why does a private will decide the chair?

1. The hole. The Range has held half the Trust's seats since 2512. Why does the chair that controls a gate pass by one woman's will instead of a vote?
2. Where. `history.md` H14; *Last by Her Own Clock*.
3. Severity. Serious. The whole succession plot assumes it.
4. Best answer. "Kept the chair as its reward" hints at a deal but doesn't make it binding.
5. Fix. The Treaty of Two Tides made the chair a hereditary golden share, the price of the Seventh Shelf changing sides. The Range signed it to end the war and can't undo it without the Trust's half of the seats. The Range is trapped by its own peace, which matches the universe's chain of wars.

### 17. A few houses held the Count for two million years

1. The hole. `PLAUSIBILITY.md` Part 1, point 8, calls a cabal that runs things for ten thousand years "the biggest tell of fake history". Third Well's note says a few Outside houses have passed the Count among themselves for two million years. The Trust has been majority foreign "since 3000 BCE", and the Range has wanted it gone "for five thousand years". These are smaller versions of the same tell.
2. Where. `history.md`, Third Well's summary; `bible.md`, the Outside's quarrels.
3. Severity. Serious. It breaks the project's own test T8.
4. Best answer. None in the files.
5. Fix. Keep the claim but make it a wrong history book. The house names are continuous and nothing else is. The office has been captured, sold, reformed and refounded many times, and "two million years" is the Keepers' own story about themselves. A player who finds the gaps learns something about every institution that claims to be ancient.

---

## Minor

### 18. Burns can't be the 16-day fast radio burst

1. The hole. FRB 20180916B sits in a galaxy about 500 million light years away, and each burst carries something like 10^31 joules. A burn is about 10^10. That's a gap of twenty-one orders of magnitude.
2. Where. `physics.md` Part 4, row 27; `tests.md` fix 8.
3. Severity. Minor for players, but it's in the anomaly table the owner checks.
4. Best answer. The files already downgrade it to "disputed".
5. Fix. Either drop the claim or make burns at scar harbours far bigger: a burn there releases part of the scar's pinch. That also makes every scar gate a doomsday target, which raises the stakes of the Hidden Moon.

### 19. A moon-mass speck "smaller than an atom" is a black hole

1. The hole. Anything with half a moon's mass packed smaller than 0.06 mm is inside its own event horizon. Most scars of 10^17 to 10^19 kg are too. From outside, scars are primordial black holes, yet the files treat "twinned black holes" as a crank theory.
2. Where. `physics.md`, "Scars"; `history.md` B3.
3. Severity. Minor.
4. Best answer. A scar is a one-ended wormhole, which looks like a black hole from outside.
5. Fix. Say so. From outside, a scar is exactly an asteroid-mass primordial black hole, which is the real open window in row 23. The only difference is on the inside. The relic-twin hunters then have a real basis, which makes them better cranks.

### 20. Waste heat cuts both ways

1. The hole. Fix 7 in `tests.md` cut "mined galaxies" because real searches find no waste heat. The same test hits 300 peoples running for millions of years, Inside towns at a hundred times speed, and laser launches that push 1,000-tonne spools to 0.9c.
2. Where. `physics.md` Part 4, row 6; `tests.md` fix 7.
3. Severity. Minor.
4. Best answer. A few hundred swarms among a hundred billion stars sit below what real surveys can see. Laser beams are narrow and point away from us.
5. Fix. Write that answer into `physics.md`, and name one real infrared oddity in Omega Centauri for the Inside to be blamed for.

### 21. The files never mention entanglement swapping

1. The hole. Real quantum physics lets a hub join one spoke's threads to another's, turning A–B and B–C threads into A–C threads. The files say "every road was walked first" and "nobody can share a link", but never say this.
2. Where. `physics.md` Part 3 and Part 8.
3. Severity. Minor. It mostly helps the world.
4. Best answer. "The Trust will sell you a link" implies it.
5. Fix. State it. Hubs stitch roads, which is why hubs are rich. It's also how burners close rings without flying a ship, and why gate-houses inspect every stitch.

### 22. Copies can meet themselves

1. The hole. `physics.md` says "you can never meet yourself". A mind copy sent cheaply into Seaward's past can wait for its own warm self to arrive later.
2. Where. `physics.md` Part 7; `bible.md`, "The limits a player learns".
3. Severity. Minor.
4. Best answer. The line means bodies.
5. Fix. Limit the claim to one continuous body, and let the Twice Law's case law cover copies who greet their originals at the dock.

### 23. A third of Sol's income for ninety years

1. The hole. The Body Banks take "a third of Sol's income" for ninety years. No real project comes close. Apollo peaked near 4% of the US federal budget.
2. Where. `history.md` H10; `bible.md` technology table.
3. Severity. Minor.
4. Best answer. None.
5. Fix. Make it a few percent, financed by bonds sold to hiring houses. When demand fails, the Banks become a debt crisis, which plants the Harbour War more firmly.

### 24. Omega Centauri's "outer part" is packed like its core

1. The hole. Neighbours a tenth of a light year away is core density. At that density, close stellar flybys over 11.5 billion years would likely scramble an Earth-like orbit.
2. Where. `history.md` Part 1, "The world".
3. Severity. Minor.
4. Best answer. Lucky planet.
5. Fix. Move the neighbours to about 0.3 light years. The sky still drifts within a lifetime, and the Long Run still works.

### 25. Why murder, when the governor controls the only road?

1. The hole. The governor closed Seaward's link for six hours on his own order. If keeping Weshet from the harbour is the goal, closing the road "for tuning" works without a killing.
2. Where. *Last by Her Own Clock*.
3. Severity. Minor.
4. Best answer. A long closure would bring Trust inspectors.
5. Fix. Give Weshet a way out the governor can't block: a Trust courier already booked, or her sealed copy ready to cross as data in any open hour. Killing her before the copy is woken is his only window.

### 26. Number and date slips

1. The hole. Small mismatches a careful player will catch:
   - A tonne of steel near absolute zero at 10^25 threads costs ten kilograms of mature spool, not "ten grams" (`physics.md` cost table).
   - "A mind as data is a few hundred trillion bits", about 3 × 10^14, but the table says 10^17.
   - The swarm is "ten million times humanity's 2026 energy use". It's closer to twenty billion times.
   - "Fifty-four [years] from *Pathik* to ships at nine-tenths" should be about 354.
   - "A spool of a few thousand tonnes holds a town" against "a hill of spool per town".
   - "The delegate's town has lived a year since breakfast" needs about 700 times speed, above the stated cap of 100.
   - The Food Law is dated 3000 BCE, 3200 BCE and "about 5,200 years ago" in different places.
   - 700,000 burns over 60 years are called "the brightest fortnight".
   - A post is "a small cold machine" holding "a few tonnes" in `history.md` and "a dark rock two kilometres long" in `stories.md`.
   - Gates are "kept by neutral gate-houses" and also "held by the Harbour Trust".
   - A seal "shows that someone read it, never who", yet in *Hired* reading with his key "tells his employer he did". The key log does that, not the seal; say so.
   - `history.md` H14 says "Sol wants neither", while the story has Sol kill to steer the chair. If the first is the official line, mark it as one.
2. Where. As listed.
3. Severity. Minor.
4. Best answer. Most are typos.
5. Fix. Correct each one. Mark the Sol line as the official story in the wrong-history table.

---

## The three holes that matter most

1. **Pocket doors (hole 1).** A door between clocks running at different speeds is a gravity step and a time machine. Fixing it with lock days and copies inside fast towns repairs the Inside, the Keeper and the courts, and turns *Fifty Times* into a stronger story.
2. **Thread decay and the post's reserve (holes 2 and 9).** As written, the three-million-year-old post, the Climbers' sleeping harbour, *Pathik* and the first vaults all hold nothing. Deep-sleep spools and a post that is mostly spool fix all of it and add costs the history can use.
3. **Loops through ordinary travel (holes 4 and 5).** Radio and short flights close loops, and the files' skew directions are backwards in places. Skew zoning, one road to Lupus, colony-built roads and a Seaward that reaches Sol only through the harbour make the 3190 map consistent and give the Two Tides treaty a hidden clause worth a story.

## Score

- Airtight now: **4 out of 10.** The history engine, the cost table and the war chain are careful work, but the core time rules break in four places, and three pitches lean on them.
- After these fixes: **8 out of 10.** Almost every fix adds a cost, a law, a faction or a clue instead of a ban, so the world gets richer as it gets tighter. What's left is the one stretch any pocket story needs, a time rate set by a machine, logged honestly.
