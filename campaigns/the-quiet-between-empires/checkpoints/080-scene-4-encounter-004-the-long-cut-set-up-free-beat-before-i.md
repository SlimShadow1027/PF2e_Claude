# Checkpoint 080 — scene 4: encounter 004 The Long Cut set up, free beat before initiative

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 080`.

- Taken: 2026-12-04T17:20:22Z
- In-world: 19 Arodus -1000 AR, 15:31
- Location: the long cut below the third switchback of the valley road, with Vesta Copperlode's five-wagon train, afternoon
- Session: 4
- Mid-combat: no

## Where we are

19 Arodus -1000 AR, 15:31. Encounter 004 'The Long Cut' is about to start. Shavi said nothing to Vesta and has worked the back of the train for 3.5 hours. In the long cut below the third switchback, three goblins (Elite Goblin Commando + 2 Goblin Warriors, 70 XP, between severe and extreme on the party-size-2 floor) are moving into position on the rock shelf 60 ft back and 30 ft up. Shavi spotted them uncommitted (the oracle's 'and'), so she has one free beat before initiative. Objective: the train arrives with crew and oxen — the goblins go for traces and crew, not for her. Little Karg has woken to goblin voices and may answer; if heard, The Hunt for the Heir jumps.

## Immediate situation

- Who is present: Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, 6 oxen, Elite Goblin Commando, 2 Goblin Warriors
- What is about to happen: Shavi's free beat before initiative: deal with the infant, warn the train, pick ground / set up (Hunt Prey, Gravity Weapon, shield), or something else

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4
- **The Hunt for the Heir** `▰▰▱▱▱▱` 2/6

## Unresolved threads

- **Orik Hammerfast** (dormant) — Taken east from the seal. Shavi is banished from the worked and lower levels; the dead upper workings (Kelda's shaft) are excepted. The band sealed the upper adit from inside. Wakes if Shavi returns or word comes from Sigrun, Thrain or Kelda.

## Next likely beats

Session 4 opens on the valley road below The Long Quiet, 19 Arodus ~07:51, Shavi carrying Little Karg. Player intent: new work elsewhere (ore-trains hire guards). Feeding the infant. Open: the band and its missing heir (The Band Roused 3/4), Orik dormant, Kelda's satchel, Hilde. Difficulty check-in done after session 3: fine, no change.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-04T17:20:22Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 4,
  "scene_count": 2,
  "checkpoint_counter": 80,
  "last_checkpoint": {
    "id": "080",
    "name": "scene 4: encounter 004 The Long Cut set up, free beat before initiative",
    "at": "2026-12-04T17:20:22Z",
    "slug": "scene-4-encounter-004-the-long-cut-set-up-free-beat-before-i"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 19,
    "minute_of_day": 931,
    "elapsed_minutes": 1891
  },
  "location": "the long cut below the third switchback of the valley road, with Vesta Copperlode's five-wagon train, afternoon",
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
        },
        {
          "name": "Little Karg in Sszarn's rag sling",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Breastplate (carried, not worn)",
          "qty": 1,
          "bulk": "2",
          "kind": "permanent",
          "charges": null,
          "level": null
        },
        {
          "name": "Grubs and ant brood (belt pouch, ~2 days for the infant)",
          "qty": 1,
          "bulk": "-",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Pika, fresh-killed",
          "qty": 3,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Forage rations (self, several days)",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Waterskin of goat's milk (~2 pints; sours within a day in this heat)",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        }
      ],
      "sheet": "characters/shavi-beifong.md",
      "notes": "Level 2. Breastplate CARRIED, not worn (arms full of the infant). Armor in Earth UP: +4 AC stone, Dex cap +1, AC 19; stone shield formed (Hardness 4, HP 32/32, BT 16) — Shield Block only with it. Kinetic aura ACTIVE. Banished from the worked and lower levels of The Long Quiet. Languages include Goblin. CARRYING the goblin infant heir ('Little Karg') in Sszarn's rag sling: it eats soft meat, grubs, goat's milk; it bites. Mythic held."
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
    },
    "The Hunt for the Heir": {
      "filled": 2,
      "segments": 6,
      "ticking": false,
      "rate": null,
      "note": "the band is out of the dead workings by a second way, searching down the valley for the boss's infant heir; fills = they find who has it",
      "complete": false
    }
  },
  "quests": {
    "Kelda's descent": {
      "status": "completed",
      "lead": "Completed 19 Arodus: Kelda paid 16 gp and gave the healer's toolkit; she waits at Emberhand's for her satchel."
    },
    "Orik Hammerfast": {
      "status": "dormant",
      "lead": "Taken east from the seal. Shavi is banished from the worked and lower levels; the dead upper workings (Kelda's shaft) are excepted. The band sealed the upper adit from inside. Wakes if Shavi returns or word comes from Sigrun, Thrain or Kelda."
    }
  },
  "encounter": null,
  "notes": {
    "situation": "19 Arodus -1000 AR, 15:31. Encounter 004 'The Long Cut' is about to start. Shavi said nothing to Vesta and has worked the back of the train for 3.5 hours. In the long cut below the third switchback, three goblins (Elite Goblin Commando + 2 Goblin Warriors, 70 XP, between severe and extreme on the party-size-2 floor) are moving into position on the rock shelf 60 ft back and 30 ft up. Shavi spotted them uncommitted (the oracle's 'and'), so she has one free beat before initiative. Objective: the train arrives with crew and oxen — the goblins go for traces and crew, not for her. Little Karg has woken to goblin voices and may answer; if heard, The Hunt for the Heir jumps.",
    "next_beats": "Session 4 opens on the valley road below The Long Quiet, 19 Arodus ~07:51, Shavi carrying Little Karg. Player intent: new work elsewhere (ore-trains hire guards). Feeding the infant. Open: the band and its missing heir (The Band Roused 3/4), Orik dormant, Kelda's satchel, Hilde. Difficulty check-in done after session 3: fine, no change.",
    "present": "Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, 6 oxen, Elite Goblin Commando, 2 Goblin Warriors",
    "pending": "Shavi's free beat before initiative: deal with the infant, warn the train, pick ground / set up (Hunt Prey, Gravity Weapon, shield), or something else"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

