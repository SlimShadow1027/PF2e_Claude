# Checkpoint 082 — encounter 004 round 2: one warrior down, the commando goes around her at the crew

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 082`.

- Taken: 2026-12-08T17:07:35Z
- In-world: 19 Arodus -1000 AR, 15:31
- Location: the long cut below the third switchback of the valley road, with Vesta Copperlode's five-wagon train, afternoon
- Session: 4
- Mid-combat: yes — The Long Cut, round 2

## Where we are

19 Arodus -1000 AR, 15:31, encounter 004 'The Long Cut', ROUND 2, Shavi's turn. Round 1: her shout alerted Vesta and the crew; the commando's readied arrow missed by 1 (lesser cover, corrected from standard — plunging fire over a tail-board); she blasted two warriors (nat-1 crit fail, then a hit) and dropped one under minion mode; she Took Cover. Round 2: the surviving Weak warrior charged 40 ft screaming and vaulted onto the tail-board rail adjacent to her, spending its whole turn and BREAKING her cover; the commando went AROUND her, 75 ft west along the shelf to 30 ft above wagon two, 45 ft from Vesta and four unguarded crew, ~100 ft from Shavi. Focus 0/1, Hero Point 1, 56/56 HP, shield raised, reaction available.

## Immediate situation

- Who is present: Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, 6 oxen, Elite Goblin Commando, 2 Goblin Warriors
- What is about to happen: Shavi's round 2 turn: 3 actions plus the Versatile Action, with a goblin on the rail beside her and the commando 100 ft west above the crew

## Encounter tracker at this moment

```
The Long Cut — round 2, objective: The train arrives with its crew and its oxen — the goblins want a mouth that talks and meat that pulls, and go for traces and crew, not for Shavi. Driving them off, scaring them off or getting the wagons clear all count. Failure short of death: a crew member taken alive, or oxen cut loose. Secondary failure: a goblin breaks contact alive knowing the heir is here.

   combatant              init           HP act   MAP rxn  pos   conditions
   Elite Goblin Commando    22        28/28 ◆◆◆     0 yes  shelf lip 30 ft up above WAGON TWO — 45 ft from Vesta and the four crew, ~100 ft from Shavi; readied shot spent 
   Goblin Warriors (×2, Weak, batched)   22          0/0 ◆◆◆     0 yes  ONE LEFT — perched on wagon five's tail-board rail, adjacent to Shavi, no cover either way; charged 40 ft open road, whole turn spent 
→  Shavi                    14        56/56 ◆◆◆     0 yes  on the road behind wagon five, tail-board cover BROKEN by the goblin on the rail; shield raised, reaction available 
```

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
  "updated_at": "2026-12-08T17:07:35Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 4,
  "scene_count": 2,
  "checkpoint_counter": 82,
  "last_checkpoint": {
    "id": "082",
    "name": "encounter 004 round 2: one warrior down, the commando goes around her at the crew",
    "at": "2026-12-08T17:07:35Z",
    "slug": "encounter-004-round-2-one-warrior-down-the-commando-goes-aro"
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
        "current": 0,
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
  "encounter": {
    "name": "The Long Cut",
    "objective": "The train arrives with its crew and its oxen — the goblins want a mouth that talks and meat that pulls, and go for traces and crew, not for Shavi. Driving them off, scaring them off or getting the wagons clear all count. Failure short of death: a crew member taken alive, or oxen cut loose. Secondary failure: a goblin breaks contact alive knowing the heir is here.",
    "map": null,
    "round": 2,
    "turn_index": 2,
    "started_at": "2026-12-08T16:45:17Z",
    "combatants": [
      {
        "id": "elite-goblin-commando",
        "name": "Elite Goblin Commando",
        "side": "adversary",
        "ref": null,
        "initiative": 22,
        "initiative_natural": null,
        "hp": {
          "current": 28,
          "max": 28,
          "temp": 0
        },
        "conditions": [],
        "dying": 0,
        "actions_remaining": 3,
        "actions_spent": 0,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "shelf lip 30 ft up above WAGON TWO — 45 ft from Vesta and the four crew, ~100 ft from Shavi; readied shot spent",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": 2,
        "notes": "",
        "defeated": false
      },
      {
        "id": "goblin-warriors-2-weak-batched",
        "name": "Goblin Warriors (×2, Weak, batched)",
        "side": "adversary",
        "ref": null,
        "initiative": 22,
        "initiative_natural": null,
        "hp": {
          "current": 0,
          "max": 0,
          "temp": 0
        },
        "conditions": [],
        "dying": 0,
        "actions_remaining": 3,
        "actions_spent": 0,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "ONE LEFT — perched on wagon five's tail-board rail, adjacent to Shavi, no cover either way; charged 40 ft open road, whole turn spent",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": -2,
        "notes": "",
        "defeated": false
      },
      {
        "id": "shavi",
        "name": "Shavi",
        "side": "party",
        "ref": "shavi-beifong",
        "initiative": 14,
        "initiative_natural": null,
        "hp": null,
        "conditions": null,
        "dying": null,
        "actions_remaining": 3,
        "actions_spent": 0,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "on the road behind wagon five, tail-board cover BROKEN by the goblin on the rail; shield raised, reaction available",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": null,
        "notes": "",
        "defeated": false
      }
    ],
    "log": [],
    "telegraphed": true,
    "telegraph_text": "In Goblin, which Shavi understands: 'Hindmost first. Cut the beasts, take the one at the back. Boss wants a mouth that talks.' They went for traces and a driver on Rurik Grimvault's wagon four hours ago and left the ore."
  },
  "notes": {
    "situation": "19 Arodus -1000 AR, 15:31, encounter 004 'The Long Cut', ROUND 2, Shavi's turn. Round 1: her shout alerted Vesta and the crew; the commando's readied arrow missed by 1 (lesser cover, corrected from standard — plunging fire over a tail-board); she blasted two warriors (nat-1 crit fail, then a hit) and dropped one under minion mode; she Took Cover. Round 2: the surviving Weak warrior charged 40 ft screaming and vaulted onto the tail-board rail adjacent to her, spending its whole turn and BREAKING her cover; the commando went AROUND her, 75 ft west along the shelf to 30 ft above wagon two, 45 ft from Vesta and four unguarded crew, ~100 ft from Shavi. Focus 0/1, Hero Point 1, 56/56 HP, shield raised, reaction available.",
    "next_beats": "Session 4 opens on the valley road below The Long Quiet, 19 Arodus ~07:51, Shavi carrying Little Karg. Player intent: new work elsewhere (ore-trains hire guards). Feeding the infant. Open: the band and its missing heir (The Band Roused 3/4), Orik dormant, Kelda's satchel, Hilde. Difficulty check-in done after session 3: fine, no change.",
    "present": "Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, 6 oxen, Elite Goblin Commando, 2 Goblin Warriors",
    "pending": "Shavi's round 2 turn: 3 actions plus the Versatile Action, with a goblin on the rail beside her and the commando 100 ft west above the crew"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

