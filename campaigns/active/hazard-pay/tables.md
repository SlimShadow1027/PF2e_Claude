# Tables — Hazard Pay

Campaign-specific roll tables. Roll them for real, and logged:

```
python3 tools/roll.py table campaigns/active/hazard-pay/tables.md "<table>" --campaign hazard-pay
```

Source: this campaign's own homebrew (world build, 2026-12-18). Mechanics referenced here are
defined in `RULES_DELTAS.md` → Dungeon mechanics.

---

### Filing Errors

Rolled on a failed mapping check. The error is true next time the party reaches this floor.

1. A door you drew on the wrong wall now exists on that wall too. It opens onto the room it should.
2. A corridor you sketched too short is now too short: two rooms are closer together than they were.
3. You labelled a room "stores". It now has a few mundane supplies in it.
4. A staircase you drew slightly off now comes out in a quieter corner. Handy.
5. You mis-numbered the rooms. Everyone on the floor now numbers them your way, and so do the signs.
6. A dead end you drew as open is open, into a tight crawlway to the floor's far side.
7. You drew a door where there was a wall. It is there, locked, and nobody has the key.
8. A room you forgot to draw is gone, and its contents are wherever they ended up.
9. A corridor you drew as straight is now straight, which puts it through the middle of something's den.
10. You labelled a room "safe". It is not, and now it has a sign saying it is.
11. Two rooms you drew on top of each other are now one awkward, overlapping room.
12. You marked the stairs on the wrong side of the floor. The stairs agree with you; the route does not.

### Serious Filing Errors

Rolled on a critically failed mapping check.

1. You left out a wall. Something on the next floor down now has a way up.
2. You drew the stairs to the next floor twice. Both exist; one of them goes somewhere older.
3. A room you inked in a hurry is now flooded, smoke-filled or collapsed, as the smudge suggests.
4. You copied a detail from someone else's map. Their mistake is on this floor now too.
5. A corridor loops back on itself as drawn, and the party will only notice on the second lap.
6. You marked a room with a skull as a joke. Now it earns the skull.
7. The floor's scale is wrong: every distance on it is half again as far.
8. The way up is drawn where the way down is. Coming back costs a detour through the worst room.

---

### Monster Meals

Choose the boon that fits the creature; roll when nothing fits. Status bonuses are +1 for creatures
of level 1–6 and +2 for level 7 and up. A boon lasts until the eater surfaces or dies.

1. **Hearty:** status bonus to Fortitude saves.
2. **Light on the feet:** status bonus to Reflex saves.
3. **Bracing:** status bonus to Will saves.
4. **Sustaining:** temporary HP equal to the creature's level at each daily preparations.
5. **Warding:** resistance equal to 2 + half the creature's level against one damage type the creature dealt or resisted.
6. **Keen-eyed:** low-light vision, or darkvision if the eater already has low-light vision.
7. **Alert:** status bonus to Perception.
8. **Knack:** status bonus to one skill the creature was good at (its highest-listed skill).

---

### Rooms (Floors 1–5)

For reshuffled, unmapped space on the shallow floors. Pair with *Dungeon Dressing* from
`system/16-random-tables.md` for detail.

1. A cellar or storeroom from the floor's era, picked over by a century of delvers.
2. A guild waymark: a painted arrow, an advert, a tally of crews passed through.
3. A collapsed passage that can be cleared (Athletics, floor DC) or skirted the long way.
4. A lair: roll an encounter for the floor level.
5. A street or room of the old city, oddly intact, as if someone still keeps it.
6. Running water: a cistern, a drain or a flooded stair.
7. Another crew's abandoned camp: what they left, and why they left it.
8. A hazard built for the floor level.
9. A shrine or office of the distant gods; paperwork carved in stone.
10. A dead end with a reason (a sealed door, a fresh wall, a sign saying CLOSED).
11. A narrow place where something smaller lives.
12. A stair, up or down, that the party's map does not have.
