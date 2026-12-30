# UI Motion Standards — Slint Reference

The precise values, curves, and rules behind the
`design-ui-motion-review` gate, ported from Emil Kowalski's
`review-animations/STANDARDS.md` (commit `64eb3deb`, MIT; see
the provenance note in `../SKILL.md`). Cite these in findings
instead of approximating.

Every upstream item carries a transfer status:

- **VERBATIM** — the value or rule transfers unchanged.
- **ADAPTED** — the rule transfers; the expression is Slint's.
- **NO TRANSFER** — the upstream item has no Slint analogue;
  what replaces it is named, with the reason.

## Transfer ledger (summary)

| Upstream item | Slint form | Status |
| --- | --- | --- |
| Frequency table | Unchanged | VERBATIM |
| Easing decision order | Unchanged | VERBATIM |
| `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` | `easing: cubic-bezier(0.23, 1, 0.32, 1)` / MotionTokens global | VERBATIM (values) |
| `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)` | Same, as token | VERBATIM (values) |
| `--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1)` | Same, as token | VERBATIM (values) |
| Duration table | `duration: Nms` literals | VERBATIM |
| `scale(0)` ban; start `scale(0.9–0.97)` | `transform-scale` ban at `0%`; start `90–97%` | ADAPTED |
| `transform-origin: var(--transform-origin)` | `transform-origin: { x: …, y: … }` (Point, default center) | ADAPTED |
| Button press `scale(0.97)`, 160 ms | `transform-scale: 97%`, `duration: 160ms` | ADAPTED |
| Spring configs (Apple-style & physics) | No spring easing exists in Slint 1.19 | **NO TRANSFER** → drawer curve interim; Rust spring utility is the real replacement (see Springs) |
| CSS transitions vs keyframes | `animate` blocks/transitions vs `Timer`/`animation-tick()` stepping | ADAPTED |
| `@starting-style` entry, mounted-state fallback | Initial property values + state entered from `init` | **NO TRANSFER** → Slint replacement named |
| Asymmetric timing example | Separate `in`/`out` transition timings | ADAPTED |
| `transform`/`opacity` GPU-only rule | Render-only property set (below) | ADAPTED |
| CSS-variable-on-parent trap | Animating a shared global consumed by many bindings | ADAPTED (same mechanism, Slint form) |
| Motion `x`/`y` shorthand & version caveats | No analogue (no Motion library) | **NO TRANSFER** — nothing replaces it; nothing needs to |
| CSS-beats-JS / WAAPI | Prefer declarative `animate` over per-frame Rust writes | ADAPTED (principle) |
| `translate` % of own size | `self.width`/`self.height` expressions | ADAPTED |
| `clip-path: inset()` reveals | No clip-path geometry in Slint (`clip` is a bool) | **NO TRANSFER** → opacity/offset reveals |
| Momentum dismissal velocity ≈ 0.11 | Same threshold in pointer handlers | VERBATIM (number) |
| `filter: blur()` crossfade masking | No per-element blur in Slint 1.19 | **NO TRANSFER** → shorten/ease the crossfade |
| Stagger 30–80 ms | `delay:` per item | VERBATIM |
| `@media (prefers-reduced-motion)` | `MotionSettings.reduced-motion` app global | **NO TRANSFER** → project replacement named |
| `@media (hover: hover) and (pointer: fine)` | `TouchArea.has-hover` + touch-build honesty rule | **NO TRANSFER** → project replacement named |
| DevTools animation inspector debugging | Duration scaling + judged-size screenshots (D-221) | ADAPTED |
| Velocity-model ambient/gesture loop (affectUI census C1) | Recognised class under §Velocity-model loops, contract-checked | ADAPTED (affectUI, 2026-12-27) |
| Measured size morph, WAAPI measure→animate (affectUI census C2) | Measured-morph exception shape under §Performance | ADAPTED (affectUI, 2026-12-27) |
| Two-edge indicator morph, direction-swapped duration pair (affectUI census C3) | Two-edge stretch-settle interim pattern under §Springs | ADAPTED (affectUI, 2026-12-27) |
| Per-area budget; tooltip singleton + skip-delay (affectUI census C4) | Cross-component coordination rules, §Cross-component coordination | ADAPTED (affectUI, 2026-12-27) |

## Should it animate? (frequency table) — VERBATIM

| Frequency | Decision |
| --- | --- |
| 100+ times/day (keyboard shortcuts, command palette toggle) | No animation. Ever. |
| Tens of times/day (hover effects, list navigation) | Remove or drastically reduce |
| Occasional (modals, drawers, toasts) | Standard animation |
| Rare / first-time (onboarding, feedback, celebrations) | Can add delight |

**Never animate keyboard-initiated actions** — they repeat
hundreds of times daily; animation makes them feel slow and
disconnected.

Valid purposes for motion: spatial consistency, state
indication, explanation, feedback, preventing jarring change.
"It looks cool" on a frequently-seen element is not valid.

## Easing — VERBATIM values, Slint tokens

Decision order:

- Entering or exiting → **ease-out** (starts fast, feels
  responsive)
- Moving / morphing on screen → **ease-in-out**
- Hover / color change → **`ease`**
- Constant motion (marquee, progress) → **`linear`** — a
  velocity-model loop (§Velocity-model loops) is not constant
  motion and is not judged by this line
- Default → **ease-out**

**Never `ease-in` on UI.** It starts slow, delaying the exact
moment the user is watching. The ease-out token at 200 ms
*feels* faster than `ease-in` at 200 ms.

Slint's built-in named easings (`ease`, `ease-in`, `ease-out`,
`ease-in-out`, the quad/quart/elastic/bounce families) are too
weak for deliberate animation — the same judgement upstream
passes on CSS built-ins. Use the strong custom curves. Slint
accepts `cubic-bezier(a, b, c, d)` exactly as in CSS, and an
`easing` value can live in a property, so the tokens are shared
constants, never magic numbers inline (Tiger Style):

```slint
export global MotionTokens {
    // Strong ease-out for UI entrances/exits (upstream --ease-out)
    out property <easing> ease-out-strong: cubic-bezier(0.23, 1, 0.32, 1);
    // Strong ease-in-out for on-screen movement (upstream --ease-in-out)
    out property <easing> ease-in-out-strong: cubic-bezier(0.77, 0, 0.175, 1);
    // iOS-like drawer/sheet curve (upstream --ease-drawer)
    out property <easing> ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
}
```

Usage: `easing: MotionTokens.ease-out-strong;`

(These tokens are the gate's values of record. Builders adopt
the same values in each app's own `global Motion` so gate and
builder can never drift apart. The former forward reference
to a planned shared-token skill, `local-animate-ui`
(shortlist item #5), never landed and was removed 2026-12-01
(U-MEDIA, per A-MEDIA M-4).)

## Duration — VERBATIM

| Element | Duration |
| --- | --- |
| Button press feedback | 100–160 ms |
| Tooltips, small popovers | 125–200 ms |
| Dropdowns, selects | 150–250 ms |
| Modals, drawers | 200–500 ms |
| Marketing / explanatory | Can be longer |

**Rule: UI animations stay under 300 ms. Modals, drawers,
sheets, and toasts are the documented exceptions** (modals and
drawers up to 500 ms). A 180 ms dropdown feels more responsive
than a 400 ms one. Faster spinners make load feel faster (same
actual time). Instant tooltips after the first (skip delay +
animation) make a toolbar feel faster — the skip-delay is a
coordination rule with a stated window, §Cross-component
coordination.

**Project exception (OE-1b):** dynamic-stage transitions are
exempt from this table's cap and bound by the override in
`../SKILL.md` instead — slower, flicker-free, user's-eye held.

## Physicality — ADAPTED

- **Never `transform-scale: 0%`.** Start from `90–97%` +
  `opacity: 0`. Nothing in the real world appears from
  nothing.
- **Origin-aware popovers.** Scale from the trigger, not
  center:

  ```slint
  AnchorMenu {
      transform-origin: { x: 12px, y: 0px }; // the trigger edge
  }
  ```

  `transform-origin` is a Point; its default is the element's
  center, which is exactly the wrong value this rule exists to
  catch. **Modals are exempt** — they appear centered, keep the
  default.
- **Button press feedback.** `transform-scale: 97%` while
  pressed, `animate transform-scale { duration: 160ms; easing:
  MotionTokens.ease-out-strong; }`. Subtle (95–98%). Applies to
  any pressable element.
- **Renderer caveat.** Transforms (`transform-scale`,
  `transform-rotation`) are not available on Slint's software
  renderer. On a surface that can fall back to it, a transform
  entrance silently becomes an instant pop. Such surfaces need
  an opacity-only entrance path; a review that finds
  transform-only entrances on a software-renderer surface
  flags it under Standard 7.

## Springs — NO TRANSFER (replacement named)

Upstream's values, recorded as the spec they remain:

- Apple-style (recommended upstream): `{ type: "spring",
  duration: 0.5, bounce: 0.2 }`
- Traditional physics: `{ type: "spring", mass: 1,
  stiffness: 100, damping: 10 }`
- Keep bounce subtle (0.1–0.3); reserve bounce for
  drag-to-dismiss and playful interactions. Springs maintain
  velocity when interrupted; keyframes restart from zero.

**Why no transfer:** Slint 1.19's `animate` is duration +
easing only; the easing type has no spring form. There is no
`.slint` expression of these configs, and pretending a
cubic-bezier *is* the spring would falsify the record.

**Replacement, two tiers:**

1. *Interim (declarative surfaces):* the drawer curve
   `cubic-bezier(0.32, 0.72, 0, 1)` for sheets/drawers, with
   duration scaled to travel distance; the ease-out token
   elsewhere. This approximates the settle, not the physics.
   For **travelling indicators** (a segmented-control pill, a
   tab underline — an element that slides between positions
   along one axis), the interim pattern is **two-edge
   stretch-settle** (adopted 2026-12-27, affectUI census C3;
   *interim* status is part of the pattern: it stands in for
   tier 2's spring on this surface class and is retired when
   the spring utility lands): animate the indicator's two
   edges on a duration pair — the **leading edge** (the edge
   on the side the indicator travels toward) takes the
   **shorter** duration, the **trailing edge** the **longer**,
   so the indicator stretches toward its target and then
   settles. The pair **swaps when the direction swaps**.
   Reference pair at full travel: **270 ms leading /
   400 ms trailing** (ratio ≈ 1.5:1); scale both durations
   down together for short travels, keeping the ratio. In
   Slint form the two edges are the indicator's `x` and
   `x + width`, so the pair is an `animate x` and an
   `animate width` with the direction-swapped durations —
   the `width` animation here is the pattern itself, not a
   §Performance finding. The pattern claims no velocity
   continuity and no interruption physics; a mid-flight
   retarget simply restarts both edges' `animate` blocks.
   Under reduced motion the pair collapses: no stretch, the
   indicator snaps or fades at the target. A travelling
   indicator on a single symmetric duration, or a pair that
   does not swap with direction, is a finding.
2. *Real (gesture-driven surfaces):* the tested Rust
   spring/gesture utility — shortlist item #2
   (`design-gestures-apply-physics`, from upstream `apple-design` +
   `gestures`), which implements damping/response springs,
   velocity handoff, and momentum projection in code and
   drives Slint properties from Rust. Until it lands, a review
   **Blocks** hand-rolled per-frame stepping that restarts
   from fixed endpoints on gesture surfaces (Standard 6) and
   notes the spring as pending rather than approving a fake.

Mouse-follow decoration: upstream interpolates pointer
tracking through a spring rather than tying the value to the
pointer directly. Same replacement: Rust-side smoothing via
the spring utility; direct 1:1 binding of a decorative element
to pointer position is a cohesion finding. Decorative only —
never on functional tracking (a drag handle follows 1:1 during
the track phase; see Gestures).

## Interruptibility — ADAPTED

Slint `animate` blocks and state `transitions` retarget from
the current value when the target changes mid-animation — the
transitions analogue. `Timer`-driven stepping,
`animation-tick()` loops, and Rust loops writing absolute
values restart from their endpoints — the keyframes analogue.
For anything triggered rapidly (toasts being added, toggles),
animate blocks are smoother and required.

Entry without a mount hack: upstream's `@starting-style` and
mounted-state fallback have **no Slint transfer** — Slint
needs neither. Declare the closed state's property values as
the defaults and let the `animate` block run on the first
change, or flip an `open` bool from the component's `init`
callback. A review finding that asks for a mount hack is
itself wrong; the Slint idiom above replaces it.

## Velocity-model loops — recognised class (ADAPTED, affectUI census C1)

Adopted 2026-12-27 (user ruling, affectUI census §6 C1).
A per-frame loop (`Timer`, `animation-tick()`, or a Rust
frame callback) is normally the keyframes analogue §Interruptibility
blocks on rapidly-triggered surfaces. One class of per-frame
loop is **recognised instead of blocked**: the
**velocity-model loop**, whose state is a *velocity* that
eases toward a *target velocity* each frame and whose
position integrates that velocity. It is the project form of
affectUI's ambient marquee/wall loops, and it feeds the same
pending Rust spring/gesture utility as §Springs tier 2 — a
loop built to this contract is a candidate caller of that
utility, not a rival to it.

The class is recognised only when **all five** contract
items hold; the reviewer checks each one:

1. **Ease-to-target.** Each frame moves the velocity toward
   the target; nothing in the loop restarts the position or
   the velocity from a fixed endpoint.
2. **Ease-to-stop.** Hover or focus on the loop's surface
   eases the target velocity to zero — the loop glides to a
   stop, it does not cut.
3. **Drag scrub with inertia.** A drag takes the position
   over directly; on release the loop resumes from a
   *smoothed release velocity* (the drag's recent velocity,
   not an instantaneous sample), so the handoff has no jump.
4. **Settle back.** After any disturbance (hover, focus,
   drag) ends, the velocity returns to the loop's own pace —
   the loop's resting target is its own, not the last
   disturbance's.
5. **Off-screen pause.** The loop does not run while its
   surface is off-screen, occluded, or hidden; a loop that
   burns frames on an invisible surface fails the class.

A per-frame loop missing any item is not in the class: it
is judged as ordinary stepping under Standard 6. The class
covers ambient and gesture-coupled loops only — it is not
a licence to step a toast, toggle, or dismissal per frame;
those stay declarative under §Interruptibility. Under
reduced motion a velocity-model loop does not run: the
surface renders its static form (the project equivalent of
affectUI's static wrapping row).

## Asymmetric timing — ADAPTED

Slow where the user is deciding, fast where the system
responds. Slint expresses it directly — separate `in`/`out`
transition timings:

```slint
states [
    pressed when touch.pressed: {
        overlay-clip: 100%; // hold-to-delete fills while held
    }
]
transitions [
    in pressed: {
        // deliberate phase: slow
        animate overlay-clip { duration: 2000ms; easing: linear; }
    }
    out pressed: {
        // system response: snap back
        animate overlay-clip { duration: 200ms; easing: MotionTokens.ease-out-strong; }
    }
]
```

(Upstream's example animates `clip-path`; Slint has no
clip-path — see Transforms. The timing rule is what transfers;
the property animated is the surface's own.)

## Performance — ADAPTED

- **Prefer render-only properties** — `opacity`,
  `transform-scale`, `transform-rotation`, and `x`/`y` on
  elements positioned outside layouts. They do not re-run
  layout. `width`/`height` and any layout-fed property re-run
  layout for the subtree on every frame of the animation.
  **The one exception is the measured-morph shape** (adopted
  2026-12-27, affectUI census C2, generalising the former
  measured-height accordion case to width and height): a
  `width`/`height` animation is acceptable only when *all*
  of these hold — (1) **measure-first:** the target size is
  the element's live measured size after the content change,
  not a guessed or hardcoded value; (2) **change-gated:** it
  animates old→new only when the content actually changed;
  (3) **no-op threshold:** a size change of ≤0.5 px does not
  animate at all; (4) **reduced-motion skip:** under
  `MotionSettings.reduced-motion` the size snaps, no morph;
  (5) **render-only first:** if a render-only property
  (`transform-scale`, `x`/`y`, `opacity`) would serve the
  same purpose, the morph is not used — the exception exists
  only where the layout must genuinely follow the size.
  The case must be **named** as a measured-morph in the code
  or the review. An unnamed `width`/`height` animation, or
  one missing any of the five items, is a finding. (The
  two-edge stretch-settle's `width` animation, §Springs, is
  a separate named pattern, not this exception.)
- **Don't drive child motion through an animated shared
  global.** A global property consumed by many child bindings
  re-evaluates every dependent binding per frame — the Slint
  form of upstream's CSS-variable-on-parent recalc storm. Set
  the animated property on the element that moves.
- **Declarative beats programmatic.** Upstream's "CSS
  animations beat JS under load; WAAPI for programmatic CSS"
  has no literal transfer (no web runtime), but its principle
  does: prefer `animate` blocks (the runtime interpolates)
  over `Timer`/Rust per-frame writes (your code interpolates,
  and competes with everything else on the UI thread).

## Transforms — ADAPTED / partial NO TRANSFER

- **Percentages of own size:** CSS `translateY(100%)` moves by
  the element's own height. Slint lengths are absolute; the
  equivalent is an expression — `y: self.height * 1.0` offsets,
  or binding to `self.width`/`self.height` — never hardcoded px
  copied from one device's geometry.
- **`transform-scale` scales children too** (text, icons,
  content) — a feature for press feedback, as upstream notes
  for `scale()`.
- **`clip-path: inset()`** — **NO TRANSFER.** Slint's `clip`
  is a boolean clip-to-geometry; there is no animatable
  clip-path geometry in 1.19. Upstream's clip-path uses
  (reveal-on-scroll, hold-to-delete overlay, tab color
  transitions, comparison sliders) are replaced case-by-case:
  opacity/offset reveals for entrances; a width-animated
  overlay Rectangle for hold-to-fill (accepting the layout
  cost on one small element, named in the review); no
  replacement exists for the comparison-slider wipe — flag it
  as a known platform gap rather than faking it.

## Gestures & drag — numbers VERBATIM, depth elsewhere

This gate checks the thresholds; the full track/release craft
is `design-gestures-apply-physics`'s (shortlist #2).

- **Momentum dismissal:** don't require crossing a distance
  threshold — compute velocity (`abs(distance)/elapsed` in
  px/ms); dismiss if `> ~0.11`. A flick should be enough.
- **Damping at boundaries:** dragging past a natural edge
  moves less the further you go.
- **Pointer capture** once dragging starts (Slint: keep the
  drag state on the `TouchArea` that took the press; don't let
  the gesture retarget to elements under the moving pointer).
- **Multi-touch protection:** ignore extra touch points after
  the drag begins — prevents jumps.
- **Friction over hard stops** — allow over-drag with rising
  resistance rather than an invisible wall.

## Masking imperfect crossfades — NO TRANSFER

Upstream adds subtle `filter: blur(2px)` during a crossfade to
blend two states into one perceived transformation. Slint 1.19
has no per-element blur filter. **Replacement:** shorten the
crossfade and put both states on the ease-in-out token; if the
crossfade still shows two states, the finding stands as a
cohesion item for the user's eye rather than being masked.
Do not fake blur with pre-blurred image copies except on
static artwork, named as such.

## Stagger — VERBATIM

Stagger group entrances; **30–80 ms between items** (Slint:
the `delay:` parameter of the item's `animate` block). Longer
delays feel slow. Stagger is decorative — never block
interaction while it plays. Delays are non-uniform (e.g. 0,
50, 90 ms), not a metronome; one entrance per container.

## Cross-component coordination — ADAPTED (affectUI census C4)

Adopted 2026-12-27 (user ruling). Two rules govern how
animations on *different* components coexist; the standards
above judge each animation on its own, these judge the
composition. Both are findings under Standard 10.

- **Per-area animated-item budget.** An *area* is one
  message, one card, one panel, or the composer — the unit a
  user reads as one place. **At most one item per area is
  animated at a time, and no two animated items sit side by
  side in one area.** A second item starting its animation
  in an area where one is already running is a cohesion
  finding; the fix is to queue it, shorten the first, or
  drop one — not to run both. (Stagger inside one group
  entrance is one item animating as a group, §Stagger, not
  a budget violation; the budget binds independent items.)
- **Tooltip singleton + skip-delay.** At most **one tooltip
  is visible at a time**, app-wide. When a tooltip closes, a
  **skip-delay window** opens — **500 ms** by default: a
  neighbouring tooltip shown inside the window appears
  **instantly, with no animation** (no scale, no fade). The
  first tooltip after the window has closed uses the
  standard tooltip budget (125–200 ms, §Duration). Two
  tooltips coexisting, or a tooltip animating inside the
  window, is a finding. The window is a duration of record:
  an app that tunes it states the value where its motion
  tokens live, and the review checks against the stated
  value, defaulting to 500 ms.

## Accessibility — NO TRANSFER (project replacements named)

Upstream's mechanism is CSS media queries. Slint exposes
neither an OS reduced-motion query nor a hover-capability
media query in `.slint`, so the *mechanism* does not transfer.
The *rules* do, through project replacements:

- **Reduced motion.** An app-level global is the contract:

  ```slint
  export global MotionSettings {
      in property <bool> reduced-motion: false;
  }
  ```

  Surfaces read it in their animate parameters — movement
  dropped, comprehension kept:

  ```slint
  animate transform-scale {
      duration: MotionSettings.reduced-motion ? 0ms : 180ms;
      easing: MotionTokens.ease-out-strong;
  }
  animate opacity {
      duration: MotionSettings.reduced-motion ? 120ms : 180ms;
      easing: MotionTokens.ease-out-strong;
  }
  ```

  Reduced motion means fewer and gentler animations, not
  zero — keep transitions that aid comprehension (opacity,
  color), remove movement/position changes. A surface with
  movement and no reduced-motion path is a finding. Wiring the
  global to an OS setting is app-side Rust work; the gate
  checks the `.slint` consumption, and notes unwired globals
  as findings.
- **Hover honesty.** Upstream gates hover motion behind
  `@media (hover: hover) and (pointer: fine)` because touch
  fires false hovers on tap. Slint replacement: hover-triggered
  motion is driven by `TouchArea.has-hover` (which only a real
  pointer raises), and on touch builds hover motion never
  carries state alone — the pressed/selected state must read
  without it. A hover-only affordance on a touch surface is a
  finding.

## Debugging (recommend in reviews when feel is uncertain)

- **Slow motion:** scale durations 2–5× temporarily (a
  debug multiplier on the token durations) and watch: colors
  crossfade cleanly, easing doesn't stop abruptly,
  `transform-origin` is right, coordinated properties stay in
  sync.
- **Frame-by-frame:** capture screenshots at judged size
  across the transition (project D-221 discipline — judge the
  artefact at viewing size, not the editor view).
- **Real devices** for gestures (drawers, swipe) — the
  project's physical-handset gate; emulation proves nothing
  about feel.
- **Fresh eyes next day** — imperfections invisible during
  development surface later.

## Cohesion — VERBATIM (rule)

Match motion to the surface's personality: playful can be
bouncier; a professional workbench should be crisp and fast.
Easing, duration, and design in harmony is what makes a
surface feel right; opacity + size behaviour in entering/
exiting lists is trial and error — there is no formula —
adjust until it feels right, then let the user's eye rule.
