# Checkpoint 043 — Shavi treats his wounds at the shaft bottom (13/31)

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 043`.

- Taken: 2026-12-02T14:44:56Z
- In-world: 18 Arodus -1000 AR, 13:04
- Location: bottom of Kelda's survey shaft: the survey gallery beside the seal of the deep cut (about 500 ft below the shaft head)
- Session: 2
- Mid-combat: no

## Where we are

Session 2, scene 2. Shaft bottom by the seal, 13:04 on 18 Arodus. Shavi has treated his own wounds (13/31). Orik was given up to the goblin escort, who took him east. The seal is still unopened. Kelda is shaken: 'He called me survey-mistress. And they looked at me.'

## Immediate situation

- Who is present: Shavi Beifong, Kelda Vornshield
- What is about to happen: none

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4

## Unresolved threads

- **Kelda's descent** (active) — Open the seal of the deep cut (Kelda knows the sign). The goblin path east leads toward the impossible gallery.
- **Orik Hammerfast** (active) — Given up to the goblin escort at the seal, 18 Arodus ~12:54, alive. They took him east along the survey gallery toward the impossible gallery, not up the shaft. Sigrun asked for him, or word of him.

## Next likely beats

Play Orik, mid-moment. The player's stated intent is to open the seal. Dagmar learns at about 18:00. The Band Roused is at 3/4. Milestone advancement: level 2 at the end of session 2. Off-screen prep: gm-private/prep/001-2026-11-30.md.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-02T14:44:56Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 2,
  "scene_count": 2,
  "checkpoint_counter": 43,
  "last_checkpoint": {
    "id": "043",
    "name": "Shavi treats his wounds at the shaft bottom (13/31)",
    "at": "2026-12-02T14:44:56Z",
    "slug": "shavi-treats-his-wounds-at-the-shaft-bottom-13-31"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 18,
    "minute_of_day": 784,
    "elapsed_minutes": 304
  },
  "location": "bottom of Kelda's survey shaft: the survey gallery beside the seal of the deep cut (about 500 ft below the shaft head)",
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
        "current": 13,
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
      "hero_points": 0,
      "hero_points_max": 3,
      "focus": {
        "current": 0,
        "max": 1,
        "refocus_available": false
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
      "notes": "Kinetic aura active. Gravity Weapon expired (12:54). Treat Wounds success at 12:54-13:04 (healed 11 of a 2d8 roll); immune to Treat Wounds until 13:54. Continuing the same treatment to a full hour would double it (+11 more, no new roll)."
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
      "lead": "Open the seal of the deep cut (Kelda knows the sign). The goblin path east leads toward the impossible gallery."
    },
    "Orik Hammerfast": {
      "status": "active",
      "lead": "Given up to the goblin escort at the seal, 18 Arodus ~12:54, alive. They took him east along the survey gallery toward the impossible gallery, not up the shaft. Sigrun asked for him, or word of him."
    }
  },
  "encounter": null,
  "notes": {
    "situation": "Session 2, scene 2. Shaft bottom by the seal, 13:04 on 18 Arodus. Shavi has treated his own wounds (13/31). Orik was given up to the goblin escort, who took him east. The seal is still unopened. Kelda is shaken: 'He called me survey-mistress. And they looked at me.'",
    "next_beats": "Play Orik, mid-moment. The player's stated intent is to open the seal. Dagmar learns at about 18:00. The Band Roused is at 3/4. Milestone advancement: level 2 at the end of session 2. Off-screen prep: gm-private/prep/001-2026-11-30.md.",
    "present": "Shavi Beifong, Kelda Vornshield",
    "pending": "none"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

