# Encounter history — The Quiet Between Empires

One entry per fight. **Every entry names its objective** — `tools/validate.py` fails an entry
without an `Objective:` field. The difficulty note at the end of each entry is what the
periodic difficulty check-in reads, so fill it in honestly rather than kindly.

## How to write an entry

Copy the block below. Do not delete this section; `validate.py` skips headings that begin
with "How to", "Template" or "Format".

```
## NNN — <what it was> (<in-world date>)

- **Objective:** <the win condition other than "everything hostile is dead", or state that it
  was a straight fight>
- **Telegraphed:** yes / no — <how the player learned the objective>
- **Party level / size:** N / M
- **Budget:** <threat> (<XP>), spent <XP> — `tools/pf2e.py encounter ...`
- **Opposition:** <creature xN at level L, with any Elite/Weak adjustment>
- **Rounds:** N
- **Outcome:** <what actually happened>
- **Lowest HP reached:** <name at N/M> · **Dying reached:** <no / dying N>
- **Resources spent:** <Hero Points, slots, consumables>
- **XP awarded:** N
- **Treasure:** <value, and what>
- **Conditions that persisted afterward:**
- **Difficulty landed as:** trivial / appropriate / brutal — <one sentence on why>
```

---

## 001 — Upper workings watch post (18 Arodus -1000 AR)

- **Objective:** silence the watch post before the alarm cord is pulled or a goblin escapes down the side passage. **Failed on both counts:** the commando pulled the cord in round 1, and the last reinforcement fled in round 3.
- **Telegraphed:** yes. The sentry's hand was visibly on the cord before round 1, and call-and-answer clicks were heard on the approach.
- **Party level / size:** 1 / 2 (Shavi + Kelda)
- **Budget:** severe (60), spent 60 at the start; 100 with the reinforcements (`pf2e.py encounter --party-level 1 --party-size 2`)
- **Opposition:** Goblin Commando ×1 (lvl 1), Goblin Warrior ×1 (lvl −1); reinforcements Goblin Warrior ×2 (lvl −1). All Monster Core p.174, no adjustments.
- **Rounds:** 3
- **Outcome:** Shavi killed the sentry (R1), the commando (R2, Hero Point reroll) and one reinforcement (R3, natural 20 crit). One reinforcement fled to the band. Kelda stayed hidden throughout. No goblin attacked.
- **Lowest HP reached:** Shavi 31/31, Kelda 13/13 · **Dying reached:** no
- **Resources spent:** 1 Focus Point (Gravity Weapon), 1 Hero Point, caltrops
- **XP awarded:** 160 (three defeated creatures = 80 XP at party size 2, which is the extreme threat tier, awarded at the four-character figure per GM Core p.76)
- **Treasure:** goblin kit only (horsechopper, 2 dogslicers, 3 shortbows and arrows, leather armour, a necklace of dwarven teeth). Not yet searched.
- **Conditions that persisted afterward:** none. Gravity Weapon has about 7 rounds left.
- **Difficulty landed as:** trivial in damage taken, appropriate in consequence. No goblin got a single attack off: initiative 23, hidden, and the Versatile Action let Shavi act before them every round. The cost landed on the objective instead of on Shavi's HP. Worth noting for the 3-session check-in: on this evidence, severe threat isn't threatening HP.

## 002 — The searchers at the seal (18 Arodus -1000 AR)

- **Objective:** keep Orik. The goblins win if they drag him 60 ft east of the seal into the dark. Secondary: if a goblin climbs the ladder out of sight, the band hears (The Band Roused +1). **Lost by surrender:** Shavi gave Orik up in round 3. The secondary held, because the goblins left east, not up the ladder.
- **Telegraphed:** yes. Orik said "They'll want me back. They were taking me up to the old one." The goblin ladder and the band above were known from session 1.
- **Party level / size:** 1 / 2 (Shavi + Kelda)
- **Budget:** severe (60), spent 60 (`pf2e.py encounter --party-level 1 --party-size 2 --add commando:1 --add warrior:-1`)
- **Opposition:** Goblin Commando ×1 (lvl 1), Goblin Warrior ×1 (lvl −1). Monster Core p.174, no adjustments.
- **Rounds:** 3, plus a pre-contact round
- **Outcome:** Both goblins shot from darkness beyond the lantern light, where Shavi could not see them (darkvision against low-light vision). Shavi missed four blasts (two flat checks, a natural 1). The warrior landed four arrows, one of them a natural-20 crit. Two parley attempts failed (6, Hero Point reroll 12, against DC 13). In round 3, at 2 HP, Shavi surrendered and sent Orik forward. Oracle: the goblins took him and went east without attacking further.
- **Lowest HP reached:** Shavi 2/31, Kelda 13/13 · **Dying reached:** no
- **Resources spent:** 1 Focus Point (Gravity Weapon), 1 Hero Point
- **XP awarded:** 0. Nothing was defeated and the objective was lost. Advancement is milestone in any case.
- **Treasure:** none
- **Conditions that persisted afterward:** Shavi prone (stands when chosen). Shavi at 2/31 HP.
- **Difficulty landed as:** brutal. This is the opposite of encounter 001. Light and vision decided it: two archers with darkvision against a lantern-bearer with low-light vision, in a bare gallery with no cover. Severe threat came within one arrow of dropping Shavi. Two GM errors are recorded: the Weapon Infusion and Ready interaction was not flagged when Ready was declared (the actions were offered back), and the light radius was misstated once (column S, correctly U). For the 3-session check-in: severe threat *can* threaten HP when the terrain favours the enemy.

## 003 — The powder store door (19 Arodus -1000 AR)

- **Objective:** Dagmar's side: pin Shavi and haul her before the elders. Shavi's own: defend without striking back until Dagmar backs down or witnesses arrive (the brawl raises the alarm; more people in about 5 rounds). **Split result:** Dagmar keeps hold and walks Shavi out, unresisting. Shavi gets her witnesses: the night guard refused the order, and Sigrun Truehammer objected out loud in front of her crew.
- **Telegraphed:** yes. Dagmar said what she wanted; the alarm timer and the nonlethal intent were stated before initiative.
- **Party level / size:** 2 / 1 (Shavi; Kelda gone)
- **Budget:** extreme on paper (90 against a party of one: `pf2e.py encounter --party-level 2 --party-size 1 --add dagmar:3 --add guard:1`), but nonlethal and never a killing fight.
- **Opposition:** Dagmar Stonewell (reskin of Watch Officer, NPC Core p.113, lvl 3); mine guard ×1 (reskin of Guard, NPC Core p.110, lvl 1). A second guard refused to take part.
- **Rounds:** 1, then resolved at the top of round 2
- **Outcome:** Dagmar grabbed Shavi on her second try (14, then 21, against Fortitude DC 20). Shavi raised her shield, pleaded with the guards (Diplomacy 12 against DC 15, failed), and readied a Demoralize that frightened the guard (22 against DC 15). The guard's grabs went 10 (critical failure; Shavi declined to grab or trip him) and 18. Sigrun arrived and objected (oracle: yes, and). Dagmar would not let go (oracle: no). Shavi did not resist being moved, so Dagmar walked her out.
- **Lowest HP reached:** Shavi 56/56 · **Dying reached:** no
- **Resources spent:** none
- **XP awarded:** 0. Nothing defeated; advancement is milestone.
- **Treasure:** none
- **Conditions that persisted afterward:** none. Armor in Earth and the kinetic aura are still up.
- **Difficulty landed as:** never a threat to HP, by design on both sides. The player chose non-resistance, which made it a social scene played out on the initiative track.

## 004 — The Long Cut (19 Arodus -1000 AR)

- **Objective:** the train arrives with its crew and its oxen. The goblins wanted a mouth that talks and meat that pulls, and went for traces and crew rather than for Shavi — the same method used on Rurik Grimvault's wagon four hours earlier. Driving them off, scaring them off or getting the wagons clear all counted as winning. Failure short of death: a crew member taken alive, or oxen cut loose. Secondary failure: a goblin breaking contact alive knowing the heir was on the road. **Result: objective met; secondary failure avoided.**
- **Telegraphed:** yes, before initiative. The commando's order was spoken in Goblin within Shavi's hearing — "Hindmost first. Cut the beasts, take the one at the back. Boss wants a mouth that talks." — and Shavi has Goblin from Stonebound Dedication. The Rurik precedent had already been laid out in the fiction.
- **Party level / size:** 2 / 1 (Shavi alone; Kelda at Emberhand's). Vesta Copperlode and her four crew were **non-combatant NPCs** — the objective, not initiative entries, and deliberately given no stat block rather than an invented one.
- **Budget:** 60 XP — **severe** on this campaign's party-size-2 floor (`pf2e.py encounter --party-level 2 --party-size 2`: severe 60, extreme 80), per the stacked-variants rule in `RULES_DELTAS.md`. It was built at 70 XP and the **crowd soft cap** (2.5 × 1 ally = 2 entries) reduced it in play: the surplus warriors were batched into one entry and took the published Weak adjustment, dropping them from 15 XP each to 10.
- **Opposition:** Elite Goblin Commando (Goblin Commando, Monster Core p.174, Creature 1, with the published Elite adjustment, Monster Core p.6 → Creature 2; `bestiary/elite-goblin-commando.md`) + Goblin Warrior ×2 (Monster Core p.174, Creature −1) **Weak and batched into one initiative entry**. True minion mode applied to the warriors: three or more levels below the party, so they dropped to any solid hit and no hit points were tracked.
- **Rounds:** 3
- **Outcome:** Shavi spent an unobserved exploration-mode beat (3 actions + Versatile, my stated ruling) on muffling the infant, Hunt Prey, Gravity Weapon and Raise a Shield, and kept her silence, so the goblins never learned they were seen. The commando's readied arrow missed by **one point** — decided by a cover correction made before the roll, from standard to lesser, because a shelf thirty feet up shoots *over* a tail-board rather than through it. She shouted the warning (free action), dropped one warrior with a 100-ft-increment infused blast and the second with a **critical** melee blast that took it over the kerb, and Took Cover. The surviving warrior charged forty feet of open road and wasted its whole turn vaulting the rail. The commando declined to fight her, ran seventy-five feet west along the shelf to stand above the unguarded crew, then broke contact entirely when both warriors were dead (1d4 → 3). Shavi declined the final shot after being told plainly that 1d8+2+1d8 against 28 hit points could not stop it.
- **Lowest HP reached:** Shavi 56/56 — **no damage taken** · **Dying reached:** no
- **Resources spent:** 1 Focus Point (Gravity Weapon). Hero Point unspent.
- **XP awarded:** 60. Advancement is milestone, so it changed no level; party XP 190 → 250.
- **Treasure:** a goblin hook-knife, handed to Shavi by one of the crew — the tool that cut four ox-traces at one height. Wage: 6 sp for the day plus a 9 gp delivery fee (2d6+4).
- **Conditions that persisted afterward:** none. Armor in Earth, the stone shield (32/32) and the kinetic aura are all still up.
- **Difficulty landed as:** comfortable, and not because the numbers were soft. A severe-budget encounter did zero damage, because the player spent a free beat on setup, kept silence to preserve the advantage, used cover twice, and fought at a range the opposition could not answer. Minion mode made the two warriors a formality once she could hit them. The real pressure was never hit points — it was the commando ignoring her and walking toward five non-combatants, and the fact that the only thing she could not buy with good tactics was the enemy's silence. For the difficulty check-in: at this build, threat has to come from objectives and information, not from HP.

## 005 — Rats in the shelter (20 Arodus -1000 AR)

- **Objective:** keep the rat swarm off Little Karg and save the ox meat; kill it or drive it off. An animal swarm, it would break when badly hurt or once it had the meat away. **Result: the infant got out, the meat was given up as bait, and the swarm took it and went. Half met, by choice.**
- **Telegraphed:** yes, at the top of Shavi's first turn: the swarm in the sling and the meat sacking, the stream risen over the bank.
- **Party level / size:** 2 / 1
- **Budget:** not built. A random event: rest disturbed (oracle unlikely, nat 20 → yes + random event), Wilderness Encounters (levels 1–4) d20 → 8, "a swarm of something small and biting". Rats, because the flood (CANON 251) was due at that hour and drives bank rats up. Low threat for a party of one is 0 XP by the published rule (`pf2e.py encounter --party-level 2 --party-size 1 --threat low`), so a level-1 creature is above it on paper.
- **Opposition:** Rat Swarm ×1 (Monster Core p.288, Creature 1, `bestiary/rat-swarm.md`), no adjustment.
- **Rounds:** 2 (the swarm acted twice, Shavi once)
- **Outcome:** the swarm came in while Shavi slept unarmoured. Its bites missed her completely (Reflex natural 20, critical success, at −4 unconscious), but Little Karg was bitten and exposed to putrid plague (oracle even, 18 → yes, and; the 'and' was its shriek waking her with no Perception check). Shavi stood on the Versatile Action, flung the meat twenty feet downstream, and ran fifty feet upstream along the cliff foot with the infant. The swarm went for the meat (oracle likely, 19 → yes, and), and the rising water took the bundle off the bank with the rats on it.
- **Lowest HP reached:** Shavi 56/56, no damage taken · **Dying reached:** no
- **Resources spent:** six pounds of ox meat; the night's rest broken after 2 h 20 min.
- **XP awarded:** 30 (a level −1 creature in the four-character table). Party XP 250 → 280.
- **Treasure:** none.
- **Conditions that persisted afterward:** Little Karg bitten and exposed to putrid plague (DC 14 Fortitude; no published infant statistics, so the oracle decides at even odds, CANON 272). No armour and no aura on Shavi.
- **Difficulty landed as:** trivial to Shavi's hit points and costly to everything else. The swarm could not seriously hurt her, but it could hurt the one creature she was protecting and take the food she had gone two miles for. She chose the infant over the meat in one turn. This is the third fight in a row where her HP was never touched; for the check-in, the danger at this build is objectives, the infant and information, not HP.

## 006 — The painted man (20 Arodus -1000 AR)

- **Objective:** get Rurik Grimvault out alive; the snatch team wanted him as "a mouth that talks", and getting him 60 ft off into the dark along the water would have lost him. **Result: met. Rurik is alive and loose; all three goblins are out of the fight.**
- **Telegraphed:** yes, before round 1: the painter at Rurik's shoulder, the commando's 10-ft reach, the water's edge running off into the dark.
- **Party level / size:** 2 / 1
- **Budget:** built to the severe figure at `--party-size 2` (60 XP), the floor RULES_DELTAS sets for this build: a snatch team of Goblin Commando + two Goblin Warriors, the same shape as encounter 004. The crowd soft cap (2.5 × 1 ally) put one warrior over, so it arrived **Weak** and batched. Priced at party size 1 the list is 55 XP, **extreme**.
- **Opposition:** Goblin Commando ×1 (Monster Core p.174, Creature 1, `bestiary/goblin-commando.md`); Goblin Warrior ×1 (Monster Core p.174, Creature −1) and Weak Goblin Warrior ×1 (Creature −2), true minions.
- **Rounds:** 2
- **Outcome:** Shavi reached a perch above the lean-to unseen and set up (aura, Armor in Earth, Gravity Weapon, Hunt Prey on the painter) before the stone's grinding gave her away. Round 1: from the perch's east end she killed the painter with a propulsive stone spear (20 vs AC 16) and set Stepping Stones down the face; the commando ordered the small one to take Rurik and put two arrows into her (hit, then natural 20 crit: 15 damage, no Shield Block as the shield was not raised); Rurik, legs unbound, shouldered the small goblin into the flood. Round 2: Shavi strode down the steps and threw a disc at the commando — natural 20, 24 bludgeoning, dead. The planned Tremor was not cast: nothing was left standing to slow.
- **Lowest HP reached:** Shavi 41/56 · **Dying reached:** no
- **Resources spent:** Focus Point (Gravity Weapon).
- **XP awarded:** 160 — the four-character figure for an extreme encounter, as `pf2e.py encounter` computes it (GM Core p.76). Advancement is milestone. Party XP 280 → 440. **Note:** encounter 004 (Elite Commando + 2 warriors, also extreme at party size 1) was awarded 60; that and this entry disagree, and 160 is the published rule.
- **Treasure:** on the field — see the session log.
- **Conditions that persisted afterward:** two arrow wounds (41/56 HP), no healer's toolkit.
- **Difficulty landed as:** the first fight in four to touch Shavi's HP, through a natural-20 crit. The danger was the hostage, and the objective was nearly decided by the captive himself. Both of Shavi's blasts hit; the second was a natural 20.
