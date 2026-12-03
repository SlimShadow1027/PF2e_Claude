# Checkpoint 060 — round 1: readied Demoralize frightens the guard; his grab critically fails

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 060`.

- Taken: 2026-12-03T17:07:32Z
- In-world: 19 Arodus -1000 AR, 06:00
- Location: the powder store off Dagmar Stonewell's guardroom, at the main-lift barricade on the lowest worked level of The Long Quiet (about 600 ft down)
- Session: 3
- Mid-combat: yes — The powder store door, round 1

## Where we are

Session 3, scene 3. 06:00, 19 Arodus, the powder store doorway. Shavi called Dagmar a coward and refused to go before the elders. Dagmar ordered her guards to take Shavi by force; the night guard refused to move. Dagmar (reskin Watch Officer, lvl 3) and one guard (reskin Guard, lvl 1) are coming in to seize her, nonlethally. Initiative not yet rolled; awaiting Shavi's intent.

## Immediate situation

- Who is present: Shavi Beifong, Dagmar Stonewell, two of Dagmar's guards
- What is about to happen: Guard's Grapple critically failed: Shavi chooses to grab him, knock him prone, or do neither. Guard has 1 action left.

## Encounter tracker at this moment

```
The powder store door — round 1, objective: Dagmar's side: pin Shavi and haul her to the elders. Shavi: defend without striking back until Dagmar backs down or witnesses arrive (the brawl raises the alarm; more guards and onlookers in about 5 rounds)

   combatant              init           HP act   MAP rxn  pos   conditions
   Dagmar                   27        45/45 ◇◇◇     2 yes  adjacent to Shavi, in the powder store 
   Shavi Beifong            25        56/56 ◇◇◇     0 used back of the powder store grabbed
→  Guard                    20        20/20 ◆◇◇     0 yes  adjacent to Shavi, beside Dagmar frightened 1
```

## Active conditions and effects

- **Shavi Beifong**: grabbed (until removed)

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
  "updated_at": "2026-12-03T17:07:32Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 3,
  "scene_count": 3,
  "checkpoint_counter": 60,
  "last_checkpoint": {
    "id": "060",
    "name": "round 1: readied Demoralize frightens the guard; his grab critically fails",
    "at": "2026-12-03T17:07:32Z",
    "slug": "round-1-readied-demoralize-frightens-the-guard-his-grab-crit"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 19,
    "minute_of_day": 360,
    "elapsed_minutes": 1320
  },
  "location": "the powder store off Dagmar Stonewell's guardroom, at the main-lift barricade on the lowest worked level of The Long Quiet (about 600 ft down)",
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
      "hero_points": 1,
      "hero_points_max": 3,
      "focus": {
        "current": 1,
        "max": 1,
        "refocus_available": true
      },
      "spell_slots": {},
      "conditions": [
        {
          "name": "grabbed",
          "value": null,
          "duration": {
            "kind": "until-removed",
            "remaining": null
          },
          "source": "Dagmar's Grapple, round 1; ends at the end of Dagmar's next turn unless she Grapples again"
        }
      ],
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
      "notes": "Level 2. Kinetic aura ACTIVE. Armor in Earth ACTIVE; stone shield 32/32 HP (Hardness 4, BT 16), RAISED (round 1, until start of her next turn). Breastplate on the floor with the wooden shield. Languages include Goblin."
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
  "encounter": {
    "name": "The powder store door",
    "objective": "Dagmar's side: pin Shavi and haul her to the elders. Shavi: defend without striking back until Dagmar backs down or witnesses arrive (the brawl raises the alarm; more guards and onlookers in about 5 rounds)",
    "map": null,
    "round": 1,
    "turn_index": 2,
    "started_at": "2026-12-03T16:16:42Z",
    "combatants": [
      {
        "id": "dagmar",
        "name": "Dagmar",
        "side": "adversary",
        "ref": null,
        "initiative": 27,
        "initiative_natural": null,
        "hp": {
          "current": 45,
          "max": 45,
          "temp": 0
        },
        "conditions": [],
        "dying": 0,
        "actions_remaining": 0,
        "actions_spent": 3,
        "map_step": 2,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "adjacent to Shavi, in the powder store",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": 3,
        "notes": "",
        "defeated": false
      },
      {
        "id": "shavi-beifong",
        "name": "Shavi Beifong",
        "side": "party",
        "ref": "shavi-beifong",
        "initiative": 25,
        "initiative_natural": null,
        "hp": null,
        "conditions": null,
        "dying": null,
        "actions_remaining": 0,
        "actions_spent": 3,
        "map_step": 0,
        "reaction_available": false,
        "reaction_used_for": "Ready: Demoralize the guard",
        "position": "back of the powder store",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": null,
        "notes": "",
        "defeated": false
      },
      {
        "id": "guard",
        "name": "Guard",
        "side": "adversary",
        "ref": null,
        "initiative": 20,
        "initiative_natural": null,
        "hp": {
          "current": 20,
          "max": 20,
          "temp": 0
        },
        "conditions": [
          {
            "name": "frightened",
            "value": 1,
            "source": "Shavi Demoralize, round 1"
          }
        ],
        "dying": 0,
        "actions_remaining": 1,
        "actions_spent": 2,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "adjacent to Shavi, beside Dagmar",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": 1,
        "notes": "",
        "defeated": false
      }
    ],
    "log": [],
    "telegraphed": true,
    "telegraph_text": "Dagmar and one guard come in to pin Shavi and haul her before the elders, nonlethally; the night guard holds back; a brawl at the main lift raises the alarm, with more people in about 5 rounds"
  },
  "notes": {
    "situation": "Session 3, scene 3. 06:00, 19 Arodus, the powder store doorway. Shavi called Dagmar a coward and refused to go before the elders. Dagmar ordered her guards to take Shavi by force; the night guard refused to move. Dagmar (reskin Watch Officer, lvl 3) and one guard (reskin Guard, lvl 1) are coming in to seize her, nonlethally. Initiative not yet rolled; awaiting Shavi's intent.",
    "next_beats": "Shavi's answer to Hilde. Then the long rest (here or on the surface), or the elders at first shift. Level-up to 2 on the export: one Ranger feat, one Kineticist feat, one skill feat, one Free Archetype feat, one gradual boost; Mythic start (level 2 or 3) and ABP on impulses to settle.",
    "present": "Shavi Beifong, Dagmar Stonewell, two of Dagmar's guards",
    "pending": "Guard's Grapple critically failed: Shavi chooses to grab him, knock him prone, or do neither. Guard has 1 action left."
  }
}
```
<!-- STATE-SNAPSHOT-END -->

