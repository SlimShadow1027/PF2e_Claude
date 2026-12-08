# Checkpoint 083 — encounter 004 round 3: both warriors dead, the commando running to report

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 083`.

- Taken: 2026-12-08T17:20:46Z
- In-world: 19 Arodus -1000 AR, 15:31
- Location: the long cut below the third switchback of the valley road, with Vesta Copperlode's five-wagon train, afternoon
- Session: 4
- Mid-combat: yes — The Long Cut, round 3

## Where we are

19 Arodus -1000 AR, encounter 004 'The Long Cut', ROUND 3, Shavi's turn. Both Goblin Warriors are dead (one blast to the throat at 40 ft, one critical melee blast under the jaw and over the kerb). The Elite Goblin Commando is UNHURT and BREAKING CONTACT west and up the shelf, ~160 ft away (second range increment, -2), visible for one more moment. It does NOT know about Little Karg — the infant stayed muffled, so the secondary failure condition has not occurred. What it carries back is a description of a stone-throwing outlander guarding ore-trains, which the band can match against Karg and Sszarn calling her 'stone-one'. Objective already met: nothing cut, nobody taken, Vesta driving the oxen up the grade with all four crew armed and on their feet. Shavi 56/56, shield expired (AC 19), Focus 0/1, Hero Point 1, Gravity Weapon running.

## Immediate situation

- Who is present: Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, 6 oxen, Elite Goblin Commando, 2 Goblin Warriors
- What is about to happen: Shavi's round 3 turn: one window to stop the commando reporting — a hit at +7 averages ~13 against its 28 HP, so one hit will not drop it

## Encounter tracker at this moment

```
The Long Cut — round 3, objective: The train arrives with its crew and its oxen — the goblins want a mouth that talks and meat that pulls, and go for traces and crew, not for Shavi. Driving them off, scaring them off or getting the wagons clear all count. Failure short of death: a crew member taken alive, or oxen cut loose. Secondary failure: a goblin breaks contact alive knowing the heir is here.

   combatant              init           HP act   MAP rxn  pos   conditions
   Elite Goblin Commando    22        28/28 ◆◆◆     0 yes  breaking contact — ~160 ft west and up the shelf, open rock, one moment before the skyline takes it; unhurt 
→  Goblin Warriors (×2, Weak, batched)   22          0/0 ◆◆◆     0 yes  BOTH DOWN — one in the road with its throat opened, one knocked off the kerb into the drop (crit) 
   Shavi                    14        56/56 ◇◇◇     0 yes  on the road behind wagon five, shield expired (AC 19), no cover, Gravity Weapon running 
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
  "updated_at": "2026-12-08T17:20:46Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 4,
  "scene_count": 2,
  "checkpoint_counter": 83,
  "last_checkpoint": {
    "id": "083",
    "name": "encounter 004 round 3: both warriors dead, the commando running to report",
    "at": "2026-12-08T17:20:46Z",
    "slug": "encounter-004-round-3-both-warriors-dead-the-commando-runnin"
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
    "round": 3,
    "turn_index": 1,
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
        "position": "breaking contact — ~160 ft west and up the shelf, open rock, one moment before the skyline takes it; unhurt",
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
        "position": "BOTH DOWN — one in the road with its throat opened, one knocked off the kerb into the drop (crit)",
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
        "actions_remaining": 0,
        "actions_spent": 3,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "on the road behind wagon five, shield expired (AC 19), no cover, Gravity Weapon running",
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
    "situation": "19 Arodus -1000 AR, encounter 004 'The Long Cut', ROUND 3, Shavi's turn. Both Goblin Warriors are dead (one blast to the throat at 40 ft, one critical melee blast under the jaw and over the kerb). The Elite Goblin Commando is UNHURT and BREAKING CONTACT west and up the shelf, ~160 ft away (second range increment, -2), visible for one more moment. It does NOT know about Little Karg — the infant stayed muffled, so the secondary failure condition has not occurred. What it carries back is a description of a stone-throwing outlander guarding ore-trains, which the band can match against Karg and Sszarn calling her 'stone-one'. Objective already met: nothing cut, nobody taken, Vesta driving the oxen up the grade with all four crew armed and on their feet. Shavi 56/56, shield expired (AC 19), Focus 0/1, Hero Point 1, Gravity Weapon running.",
    "next_beats": "Session 4 opens on the valley road below The Long Quiet, 19 Arodus ~07:51, Shavi carrying Little Karg. Player intent: new work elsewhere (ore-trains hire guards). Feeding the infant. Open: the band and its missing heir (The Band Roused 3/4), Orik dormant, Kelda's satchel, Hilde. Difficulty check-in done after session 3: fine, no change.",
    "present": "Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, 6 oxen, Elite Goblin Commando, 2 Goblin Warriors",
    "pending": "Shavi's round 3 turn: one window to stop the commando reporting — a hit at +7 averages ~13 against its 28 HP, so one hit will not drop it"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

