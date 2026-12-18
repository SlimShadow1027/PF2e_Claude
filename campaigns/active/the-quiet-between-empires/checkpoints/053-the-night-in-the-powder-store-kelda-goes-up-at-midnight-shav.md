# Checkpoint 053 — the night in the powder store: Kelda goes up at midnight; Shavi rests

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 053`.

- Taken: 2026-12-03T03:13:50Z
- In-world: 19 Arodus -1000 AR, 04:00
- Location: the powder store off Dagmar Stonewell's guardroom, at the main-lift barricade on the lowest worked level of The Long Quiet (about 600 ft down)
- Session: 3
- Mid-combat: no

## Where we are

Session 3, scene 2. The powder store, 04:00 on 19 Arodus. Kelda left with Hilde on the midnight lift; Shavi is alone, rested (out of armour) and prepared. The elders sit at first shift; Dagmar has not yet opened the door. Shavi's level 2 is under review: HP is held at 24 until the build is confirmed, after which level-up and the rest bring her to full.

## Immediate situation

- Who is present: Shavi Beifong
- What is about to happen: Level 2 build confirmation (feat feedback, the export's unexplained awarded feats, Stonebound access); then HP to full. Then Shavi's move before first shift.

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4

## Unresolved threads

- **Kelda's descent** (active) — Kelda has released Shavi: no more need of her. Kelda goes up on Hilde's midnight lift run. Shavi's fee (15 gp plus 5 sp a day) waits on the surface, due when she comes up alive. Kelda will not tell the rest of the map while Shavi means to go east.
- **Orik Hammerfast** (active) — Surrendered to the goblin escort at the seal ~12:54, alive; taken east along the survey gallery toward the impossible gallery. Thrain: 'The count's still going.' Shavi means to go back for him after resting. Dagmar wants the clan elders to give leave.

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
  "updated_at": "2026-12-03T03:13:50Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 3,
  "scene_count": 2,
  "checkpoint_counter": 53,
  "last_checkpoint": {
    "id": "053",
    "name": "the night in the powder store: Kelda goes up at midnight; Shavi rests",
    "at": "2026-12-03T03:13:50Z",
    "slug": "the-night-in-the-powder-store-kelda-goes-up-at-midnight-shav"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 19,
    "minute_of_day": 240,
    "elapsed_minutes": 1200
  },
  "location": "the powder store off Dagmar Stonewell's guardroom, at the main-lift barricade on the lowest worked level of The Long Quiet (about 600 ft down)",
  "party": {
    "level": 1,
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
      "level": -1,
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
      "level": 1,
      "hp": {
        "current": 24,
        "max": 31,
        "temp": 0
      },
      "ac": 18,
      "saves": {
        "fortitude": 9,
        "reflex": 6,
        "will": 4
      },
      "perception": 6,
      "speed": 25,
      "str_mod": 4,
      "hero_points": 1,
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
        },
        {
          "name": "Necklace of dwarven teeth (from the goblin commando)",
          "qty": 1,
          "bulk": "-",
          "kind": "gear",
          "charges": null,
          "level": null
        }
      ],
      "sheet": "characters/shavi-beifong.md",
      "notes": "Kinetic aura active. Gravity Weapon expired (12:54). Treat Wounds for a full hour 12:54-13:54 (2d8 = 11, doubled to 22). Treat Wounds immunity ends 13:54."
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
      "lead": "Surrendered to the goblin escort at the seal ~12:54, alive; taken east along the survey gallery toward the impossible gallery. Thrain: 'The count's still going.' Shavi means to go back for him after resting. Dagmar wants the clan elders to give leave."
    }
  },
  "encounter": null,
  "notes": {
    "situation": "Session 3, scene 2. The powder store, 04:00 on 19 Arodus. Kelda left with Hilde on the midnight lift; Shavi is alone, rested (out of armour) and prepared. The elders sit at first shift; Dagmar has not yet opened the door. Shavi's level 2 is under review: HP is held at 24 until the build is confirmed, after which level-up and the rest bring her to full.",
    "next_beats": "Shavi's answer to Hilde. Then the long rest (here or on the surface), or the elders at first shift. Level-up to 2 on the export: one Ranger feat, one Kineticist feat, one skill feat, one Free Archetype feat, one gradual boost; Mythic start (level 2 or 3) and ABP on impulses to settle.",
    "present": "Shavi Beifong",
    "pending": "Level 2 build confirmation (feat feedback, the export's unexplained awarded feats, Stonebound access); then HP to full. Then Shavi's move before first shift."
  }
}
```
<!-- STATE-SNAPSHOT-END -->

