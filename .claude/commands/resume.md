---
description: Run the boot sequence for a campaign and pick up where we left off
argument-hint: [campaign slug]
---

Resume a campaign. Run the **boot sequence** from `CLAUDE.md`, in order, before narrating anything.

1. The brief — one read in place of the campaign files:

```
python3 tools/brief.py --campaign $1
```

   It carries state (rendered from `state.json`), boundaries and preferences, flags, rules in force,
   every canon fact, quests, clocks, the roster, the date-gated world view and nothing later, the
   last session, the sheets in play, and the validator verdict. Read nothing it already contains.
2. If the brief says a fight is live: `encounters/active.md`, the bestiary entries on screen, and
   `system/06-encounter-runner.md`. Otherwise open a full file only when the brief points at it.
3. **Give the recap and confirm the situation before narrating anything new.** Trailer (player-known
   only, 100–150 words, present tense, ending on the decision or the danger) and plain facts, kept
   separate. Then ask whether that is right, and wait.

If the last checkpoint was taken mid-combat, say out loud whose turn it is, how many actions they
have left, and whether their reaction is available, before anything else.
