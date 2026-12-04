# Checkpoint 065 — the sitting rules: Shavi put out of the hold, the dead workings excepted

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 065`.

- Taken: 2026-12-03T18:10:15Z
- In-world: 19 Arodus -1000 AR, 06:15
- Location: the elders' sitting in the shift hall beside the main lift, lowest worked level of The Long Quiet
- Session: 3
- Mid-combat: no

## Where we are

Session 3, scene 4. 06:25, 19 Arodus, the shift hall. The elders' sitting is hostile to Shavi and has put her out of the hold: up the main lift, forbidden the worked and lower levels. Balin ruled the dead upper workings are not the hold's concern. Hilde did not vote for it and will be dealt with separately. Shavi has 0 Hero Points.

## Immediate situation

- Who is present: Shavi Beifong, the six elders (Balin Coalmarrow presiding, Hilde Vornshield), Dagmar Stonewell, Sigrun Truehammer and crew, guards
- What is about to happen: Shavi's response to the ruling; escort to the lift; her breastplate and wooden shield are still in the powder store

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
  "updated_at": "2026-12-03T18:10:15Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 3,
  "scene_count": 4,
  "checkpoint_counter": 65,
  "last_checkpoint": {
    "id": "065",
    "name": "the sitting rules: Shavi put out of the hold, the dead workings excepted",
    "at": "2026-12-03T18:10:15Z",
    "slug": "the-sitting-rules-shavi-put-out-of-the-hold-the-dead-working"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 19,
    "minute_of_day": 375,
    "elapsed_minutes": 1335
  },
  "location": "the elders' sitting in the shift hall beside the main lift, lowest worked level of The Long Quiet",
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
      "notes": "Level 2. Kinetic aura and Armor in Earth DISMISSED before the elders (stone shield gone with it, 32/32, re-forms with Armor in Earth). Breastplate and wooden shield on the powder-store floor. Languages include Goblin. Sigrun's Aid (+1 circumstance) is banked for Shavi's Make an Impression before the sitting."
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
    "situation": "Session 3, scene 4. 06:25, 19 Arodus, the shift hall. The elders' sitting is hostile to Shavi and has put her out of the hold: up the main lift, forbidden the worked and lower levels. Balin ruled the dead upper workings are not the hold's concern. Hilde did not vote for it and will be dealt with separately. Shavi has 0 Hero Points.",
    "next_beats": "Shavi's answer to Hilde. Then the long rest (here or on the surface), or the elders at first shift. Level-up to 2 on the export: one Ranger feat, one Kineticist feat, one skill feat, one Free Archetype feat, one gradual boost; Mythic start (level 2 or 3) and ABP on impulses to settle.",
    "present": "Shavi Beifong, the six elders (Balin Coalmarrow presiding, Hilde Vornshield), Dagmar Stonewell, Sigrun Truehammer and crew, guards",
    "pending": "Shavi's response to the ruling; escort to the lift; her breastplate and wooden shield are still in the powder store"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

