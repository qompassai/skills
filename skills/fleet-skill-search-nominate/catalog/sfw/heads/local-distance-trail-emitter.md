---
name: game-vfx-emit-distance-trails
description: >-
  The general form of every project trail: emit motes per unit of distance travelled rather than on a timer, so spacing along the path is constant at any driver speed — a flick draws the same continuous ribbon as a crawl. Covers sub-segment placement, the ring-buffer ordering trap, emitter lag, coasting, scatter expressed against the hanging plane's extent, camera-anchored 3D trails, and the rare idle breath. Trigger when authoring cursor wisps, pointer sparks, embers, magic trails, comet tails or any mote trail whose density must not follow the clock.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  content_label: sfw
---


# Distance Trail Emitter

Distance-based emission is the correct general form of every trail.
This skill replaces timer-based emission everywhere trails are used
in game-feel juice (`game-motion-add-game-feel-juice`) and ambient work
(`game-scene-animate-ambient-life`). The driver may be a pointer, a character, a
projectile or a timeline cursor — the mechanism does not care what
moves, only how far it moved.

## Emit by distance, not by time

Accumulate the distance the emitter has moved and spend it in fixed
steps:

```
acc += moved
guard = 0
while acc >= STEP and guard++ < CAP:
    acc -= STEP
    spawn(...)
```

Spacing along the path is then `STEP`, whatever the driver is
doing. Tie emission to a timer instead and spacing becomes
proportional to speed: **a flick breaks the line into scattered
dots, and a resting driver piles every mote on one spot.** Measured
over one fixed path, distance emission's mote count follows the path
(≈1.08× spread between slow and fast sweeps); a timer's count
follows the clock (≈1.64× spread). Cap the loop: a teleporting
driver can hand you one enormous `moved`, and without the guard that
frame spawns thousands of motes and stalls.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-vfx-emit-distance-trails/SKILL.md (~1629 est. tokens)
- skill.yaml — 600 bytes
