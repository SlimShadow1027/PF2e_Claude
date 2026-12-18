# Checkpoint 070 — bought the heir for a gold piece; paid off by Kelda; on the valley road

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 070`.

- Taken: 2026-12-03T19:09:20Z
- In-world: 19 Arodus -1000 AR, 07:51
- Location: the valley road below the terraces of The Long Quiet (surface), heading away, morning
- Session: 3
- Mid-combat: no

## Where we are

On the valley road below The Long Quiet's terraces, ~07:51 on 19 Arodus, carrying the goblin boss's infant heir (Little Karg) bought from the outcasts Karg and Sszarn for 1 gp. Paid off by Kelda (16 gp + the healer's toolkit); Kelda stays at Emberhand's until she gets her satchel back from Dagmar. The band sealed the upper adit from inside; whether it hunts for the heir after nightfall is open. Shavi is looking for new work; the ore-trains down the valley road hire guards.

## Immediate situation

- Who is present: Shavi Beifong, Karg, Sszarn
- What is about to happen: Shavi's response: the infant, the goblins, the clicking behind the boards

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4

## Unresolved threads

- **Kelda's descent** (active) — Kelda has released Shavi: no more need of her. Kelda goes up on Hilde's midnight lift run. Shavi's fee (15 gp plus 5 sp a day) waits on the surface, due when she comes up alive. Kelda will not tell the rest of the map while Shavi means to go east.
- **Orik Hammerfast** (active) — Shavi is banished from the worked and lower levels by the elders' sitting, but Balin ruled the dead upper workings are not the hold's. Kelda's survey shaft starts in the upper workings and still carries the goblin rope; at its bottom, the seal and the gallery east where the goblins took Orik. The Band Roused stands at 3/4 in those workings.

## Next likely beats

End of session 3 likely. Open threads: the band and its missing heir (clock The Band Roused 3/4); Orik still held east; Kelda's satchel with Dagmar; Hilde's denial; caring for an infant goblin on the road; new work via the ore-trains.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-03T19:09:20Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 3,
  "scene_count": 13,
  "checkpoint_counter": 70,
  "last_checkpoint": {
    "id": "070",
    "name": "bought the heir for a gold piece; paid off by Kelda; on the valley road",
    "at": "2026-12-03T19:09:20Z",
    "slug": "bought-the-heir-for-a-gold-piece-paid-off-by-kelda-on-the-va"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 19,
    "minute_of_day": 471,
    "elapsed_minutes": 1431
  },
  "location": "the valley road below the terraces of The Long Quiet (surface), heading away, morning",
  "party": {
    "level": 2,
    "xp": 190,
    "gold": {
      "pp": 0,
      "gp": 17,
      "sp": 2,
      "cp": 7
    },
    "stash": []
  },
  "pcs": {
    "kelda-vornshield": {
      "name": "Kelda Vornshield",
      "kind": "sidekick",
      "level": 2,
      "hp": {
        "current": 13,
        "max": 13,
        "temp": 0
      },
      "ac": 13,
      "saves": {
        "fortitude": 3,
        "reflex": 5,
        "will": 9
      },
      "perception": 7,
      "speed": 20,
      "str_mod": 0,
      "hero_points": 0,
      "hero_points_max": 3,
      "focus": {
        "current": 0,
        "max": 0,
        "refocus_available": true
      },
      "spell_slots": {},
      "conditions": [],
      "dying": 0,
      "wounded": 0,
      "doomed": 0,
      "dying_max": 4,
      "persistent": [],
      "items": [],
      "sheet": "npcs/kelda-vornshield.md",
      "notes": ""
    },
    "shavi-beifong": {
      "name": "Shavi Beifong",
      "kind": "pc",
      "level": 2,
      "hp": {
        "current": 56,
        "max": 56,
        "temp": 0
      },
      "ac": 19,
      "saves": {
        "fortitude": 10,
        "reflex": 7,
        "will": 6
      },
      "perception": 8,
      "speed": 25,
      "str_mod": 4,
      "hero_points": 0,
      "hero_points_max": 3,
      "focus": {
        "current": 1,
        "max": 1,
        "refocus_available": true
      },
      "spell_slots": {},
      "conditions": [],
      "dying": 0,
      "wounded": 0,
      "doomed": 0,
      "dying_max": 4,
      "persistent": [],
      "items": [
        {
          "name": "Breastplate (worn)",
          "qty": 1,
          "bulk": "2",
          "kind": "permanent",
          "charges": null,
          "level": null
        },
        {
          "name": "Wooden shield",
          "qty": 1,
          "bulk": "1",
          "kind": "permanent",
          "charges": null,
          "level": null
        },
        {
          "name": "Adventurer's Pack",
          "qty": 1,
          "bulk": "1",
          "kind": "container",
          "charges": null,
          "level": null
        },
        {
          "name": "Hooded lantern",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Oil (pint)",
          "qty": 5,
          "bulk": "-",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Climbing kit",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Grappling hook",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Crowbar",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Signal whistle",
          "qty": 1,
          "bulk": "-",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Caltrops",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Healer's toolkit (gift from Kelda)",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        }
      ],
      "sheet": "characters/shavi-beifong.md",
      "notes": "Level 2. Kinetic aura ACTIVE. Armor in Earth not up. Breastplate carried, not worn. Banished from the worked and lower levels. Languages include Goblin. CARRYING the goblin infant heir ('Little Karg') in Sszarn's rag sling: it eats soft meat, grubs, goat's milk; it bites."
    }
  },
  "clocks": {
    "The Band Roused": {
      "filled": 3,
      "segments": 4,
      "ticking": false,
      "rate": null,
      "note": "goblin band alerted; fills = war party hunts the intruders",
      "complete": false
    }
  },
  "quests": {
    "Kelda's descent": {
      "status": "active",
      "lead": "Kelda has released Shavi: no more need of her. Kelda goes up on Hilde's midnight lift run. Shavi's fee (15 gp plus 5 sp a day) waits on the surface, due when she comes up alive. Kelda will not tell the rest of the map while Shavi means to go east."
    },
    "Orik Hammerfast": {
      "status": "active",
      "lead": "Shavi is banished from the worked and lower levels by the elders' sitting, but Balin ruled the dead upper workings are not the hold's. Kelda's survey shaft starts in the upper workings and still carries the goblin rope; at its bottom, the seal and the gallery east where the goblins took Orik. The Band Roused stands at 3/4 in those workings."
    }
  },
  "encounter": null,
  "notes": {
    "situation": "On the valley road below The Long Quiet's terraces, ~07:51 on 19 Arodus, carrying the goblin boss's infant heir (Little Karg) bought from the outcasts Karg and Sszarn for 1 gp. Paid off by Kelda (16 gp + the healer's toolkit); Kelda stays at Emberhand's until she gets her satchel back from Dagmar. The band sealed the upper adit from inside; whether it hunts for the heir after nightfall is open. Shavi is looking for new work; the ore-trains down the valley road hire guards.",
    "next_beats": "End of session 3 likely. Open threads: the band and its missing heir (clock The Band Roused 3/4); Orik still held east; Kelda's satchel with Dagmar; Hilde's denial; caring for an infant goblin on the road; new work via the ore-trains.",
    "present": "Shavi Beifong, Karg, Sszarn",
    "pending": "Shavi's response: the infant, the goblins, the clicking behind the boards"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

