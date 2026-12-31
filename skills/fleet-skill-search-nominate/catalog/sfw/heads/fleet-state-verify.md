---
name: fleet-state-verify
description: >-
  Verify current state before deciding: check the remote tip, the
  local checkout, and the live machine or service directly, rather
  than trusting an implementer log, a finish-up record, or an earlier
  session note. Use before calling a machine, tunnel or service down
  on a heartbeat or probe failure, and name the exact leg that failed.
  Use also before partitioning a frozen pool among fronts, batches or
  lanes, when claiming a slice of one, and before calling such a pool
  complete. Use before calling a holding, file or registry entry
  missing, unlocated or a registry-versus-disk gap.
metadata:
  content_label: sfw
---


# Verify Current State Before Deciding

## Refresh the source of truth

- Check the remote tip directly for every repo a board item names, using a live remote read or a fresh fetch followed by a log of the fetched tip, before stating that work is open, landed or ready to land.

- Compare the local checkout HEAD and dirty state with that remote tip, and treat the primo checkout as the source of truth when a sandbox checkout and primo disagree.

- Check the live machine or live service state for deployed and installed claims rather than trusting an implementer log, a finish-up record or an earlier session note.

- Recheck any claim that rests on a checkout or log older than the current session, because a stale checkout or log produces a confident and wrong board.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-state-verify/SKILL.md (~2618 est. tokens)
