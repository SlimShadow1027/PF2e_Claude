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
