# Checkpoint 067 — interrupted on the way to Kelda: two cast-out goblins in daylight want to trade

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 067`.

- Taken: 2026-12-03T18:23:37Z
- In-world: 19 Arodus -1000 AR, 06:45
- Location: the path below the upper lift-head of The Long Quiet, toward the terraces (surface), morning
- Session: 3
- Mid-combat: no

## Where we are

Session 3, scene 6. 06:45, 19 Arodus, the path down from the upper lift-head. On the way to find Kelda for her fee, Shavi is interrupted by two goblins (Karg and Sszarn) out of a side-adit of the dead workings, in daylight, their ear-pins torn out, asking in Goblin to trade. Kelda is somewhere on the terraces.

## Immediate situation

- Who is present: Shavi Beifong, Karg, Sszarn
- What is about to happen: Shavi's response to the goblins; then find Kelda for the fee; the player intends to seek new work elsewhere afterward

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4

## Unresolved threads

- **Kelda's descent** (active) — Kelda has released Shavi: no more need of her. Kelda goes up on Hilde's midnight lift run. Shavi's fee (15 gp plus 5 sp a day) waits on the surface, due when she comes up alive. Kelda will not tell the rest of the map while Shavi means to go east.
- **Orik Hammerfast** (active) — Shavi is banished from the worked and lower levels by the elders' sitting, but Balin ruled the dead upper workings are not the hold's. Kelda's survey shaft starts in the upper workings and still carries the goblin rope; at its bottom, the seal and the gallery east where the goblins took Orik. The Band Roused stands at 3/4 in those workings.

## Next likely beats

Shavi's answer to Hilde. Then the long rest (here or on the surface), or the elders at first shift. Level-up to 2 on the export: one Ranger feat, one Kineticist feat, one skill feat, one Free Archetype feat, one gradual boost; Mythic start (level 2 or 3) and ABP on impulses to settle.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-03T18:23:37Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 3,
  "scene_count": 6,
  "checkpoint_counter": 67,
  "last_checkpoint": {
    "id": "067",
    "name": "interrupted on the way to Kelda: two cast-out goblins in daylight want to trade",
    "at": "2026-12-03T18:23:37Z",
    "slug": "interrupted-on-the-way-to-kelda-two-cast-out-goblins-in-dayl"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 19,
    "minute_of_day": 405,
    "elapsed_minutes": 1365
  },
  "location": "the path below the upper lift-head of The Long Quiet, toward the terraces (surface), morning",
  "party": {
    "level": 2,
    "xp": 190,
    "gold": {
      "pp": 0,
      "gp": 2,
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
          "name": "Healer's toolkit (bought by Kelda, lent to Shavi)",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": 0
        },
        {
          "name": "Caltrops",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        }
      ],
      "sheet": "characters/shavi-beifong.md",
      "notes": "Level 2. Elements dismissed. Breastplate and wooden shield returned (carried, not worn). Banished from the worked and lower levels of The Long Quiet; the dead upper workings excepted. Languages include Goblin."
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
    "situation": "Session 3, scene 6. 06:45, 19 Arodus, the path down from the upper lift-head. On the way to find Kelda for her fee, Shavi is interrupted by two goblins (Karg and Sszarn) out of a side-adit of the dead workings, in daylight, their ear-pins torn out, asking in Goblin to trade. Kelda is somewhere on the terraces.",
    "next_beats": "Shavi's answer to Hilde. Then the long rest (here or on the surface), or the elders at first shift. Level-up to 2 on the export: one Ranger feat, one Kineticist feat, one skill feat, one Free Archetype feat, one gradual boost; Mythic start (level 2 or 3) and ABP on impulses to settle.",
    "present": "Shavi Beifong, Karg, Sszarn",
    "pending": "Shavi's response to the goblins; then find Kelda for the fee; the player intends to seek new work elsewhere afterward"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

