# Player preferences — Hazard Pay

What the player asked for. The GM honours this without argument, and the player can change
any line mid-game with one sentence (`meta: ...`).

## Content boundaries

These outrank everything else in this repository, including flags.

- **Lines** (never appears, at all): none named by the player (2026-12-18: "none beyond your own limitations"). The GM's own limits still apply: sexual content is never explicit.
- **Veils** (happens, off-screen, not described): none named.
- **Check in before:** none named.
- **Tone by depth (player's request, not a boundary):** horror, exploitation, betrayal, man-eating and madness-inducing monsters are wanted, escalating with depth — light near the surface, grim by floor 20, grimdark by floor 30. See `CAMPAIGN.md` Tone.

## Transparency

- **Mode:** standard
  - `glass` — everything shown, including enemy rolls, enemy AC and HP, and DCs.
  - `standard` — the player's rolls and DCs shown; enemy rolls shown as numbers but their
    AC and HP hidden; `secret`-trait checks hidden.
  - `mystery` — only narration for anything on the enemy side; the player's own rolls are
    still always shown.
- In every mode **every roll is logged in full** to `logs/rolls.jsonl`, so the player can
  read it afterward and confirm nothing was invented.

## Narration

- **Length:** generally low prose, especially basic exploring. More detail at combat openings, enough to convey terrain and layout. A few significant events get incredible detail and poetic licence
- **Prose vs. bullets:** prose for scenes, bullets for mechanics
- **Person:** second person — treat the player as the character, except for out-of-character or above-the-table talk
- **Tense:** present
- **Name the rules being applied:** yes, and **link the rule** (Archives of Nethys) when discussing rules or ruling on something the player tries
- **Offer tactical suggestions:** short options in three focuses — **damage** (which weapon, feat or option has better odds, even with a penalty), **goal** (movement toward the objective when killing isn't the point; warnings on position or timing), **defense** (avoiding or reducing damage when the risk is great)
- **Remind the player of available actions and feats:** folded into the tactical options above
- **Enemy HP:** vague descriptors, but always say **bloodied** when an enemy reaches half HP or less (the player may design conditions keyed to it)

## Session rhythm

- **Typical sitting:** a couple of hours, up to about four
- **Target scene count:** GM proposes 6–10 per sitting; correct by experience
- **Open with:** a short recap of the previous run
- **Aim for a cliffhanger:** occasionally
- **Checkpoint aggressiveness:** as specified in system/05-checkpoint-protocol.md

The scene budget is a steering aid, never a timer. It never truncates a scene. See
`system/22-session-flow.md`.

## Between-session world prep

- **Off-screen turns:** on, minor only — calendar events move forward, merchants change inventory, people get lost or go down themselves while the party is in camp. Nothing story-significant
- **Cadence:** between sessions
- **`world_pace`:** slow (glacial / slow / steady / brisk / runaway)
- **Cap per pass:** 3 clocks and factions

Pausing or deleting the off-screen turn costs nothing — the framework works identically
with it off. See `system/18-between-session-prep.md`.

## Relationship graph

- **Enabled:** off (`tools/graph.py`)

Worth the most in intrigue and faction play; in a dungeon crawl with six named NPCs it is
noise.

## Difficulty check-ins

- **Offer an adjustment every:** 3 sessions, based on the pattern in
  `encounters/history.md` rather than on one bad night.
