# Design system: Windows 11 (Fluent) for a WebView2 app

`assets/fluent.css` implements everything here. This file explains the values and the reasons, so
you can extend the stylesheet without drifting away from the platform.

## Contents
- Why the platform look matters
- Type
- Colour and layers (light, dark)
- Shape, spacing, elevation
- Controls
- Icons
- Motion
- Accessibility
- Brand: where it is allowed to show

## Why the platform look matters

People judge "is this a real app?" in the first second, from cues they don't name: the font, the
grey of the window, how buttons are shaped, whether things float. Windows 11 apps (Settings, Files,
Mail, Store, Teams) share those cues. An app that matches them gets trusted as software; an app
that looks like a SaaS dashboard gets treated like a website that happens to have a taskbar icon.
Matching the platform is not about copying Microsoft's apps; it is about not fighting the user's
eye. Your brand still shows (accent, icon, name, illustrations in empty states).

## Type

| Role | Size / line | Weight | Font |
| --- | --- | --- | --- |
| Caption | 12 / 16 | 400 | Segoe UI Variable Text |
| Body | 14 / 20 | 400 | Segoe UI Variable Text |
| Body strong | 14 / 20 | 600 | Segoe UI Variable Text |
| Subtitle | 20 / 28 | 600 | Segoe UI Variable Display |
| Title | 28 / 36 | 600 | Segoe UI Variable Display |
| Display | 40 / 52 | 600 | Segoe UI Variable Display |

```css
--font: "Segoe UI Variable Text", "Segoe UI Variable", "Segoe UI", system-ui, sans-serif;
--display: "Segoe UI Variable Display", "Segoe UI Variable", "Segoe UI", system-ui, sans-serif;
--mono: "Cascadia Mono", Consolas, ui-monospace, monospace;
```

- Body text is 14 px, not 16. Web defaults (16 px, 1.5 line height) are the single biggest reason a
  webview app feels "webby" and loose.
- Sentence case everywhere: buttons, headings, group headers, menu items. Windows does not use
  Title Case For Buttons or UPPERCASE LABELS.
- `font-variant-numeric: tabular-nums` on anything that lines up in columns (money, counts, times,
  IDs). Put it on `body`; it costs nothing.
- `-webkit-font-smoothing: antialiased` is harmless on Windows and keeps previews consistent.
- Don't bundle fonts. Segoe UI Variable is on every Windows 11 machine; Windows 10 falls back to
  Segoe UI, which is still right. Bundled Inter/Roboto/Space Grotesk instantly reads as web.
- Hierarchy comes from size and weight, not colour. Secondary text is `--text-2`, tertiary
  (timestamps, counts) `--text-3`.

## Colour and layers

Windows 11 builds windows from layers: a base (Mica-like grey), a slightly lighter layer for
panes and bars, and solid surfaces for content and controls. Separation comes from those value
steps and hairline strokes, not from shadows or coloured borders.

### Light

| Token | Value | Used for |
| --- | --- | --- |
| `--bg` | `#F3F3F3` | window base, command bar |
| `--layer` | `#F9F9F9` | side panes, status bar, dialog footer, setup side panel |
| `--surface` | `#FFFFFF` | lists, cards that must exist, dialogs, menus, inputs |
| `--fill-subtle-hover` | `rgba(0,0,0,.037)` | hover on subtle buttons and rows |
| `--fill-subtle-press` | `rgba(0,0,0,.024)` | pressed |
| `--stroke` | `rgba(0,0,0,.0578)` | surface outlines |
| `--stroke-control` | `#E5E5E5` | control borders |
| `--stroke-control-strong` | `#CCCCCC` | control bottom edge (the Fluent "elevation" edge) |
| `--divider` | `rgba(0,0,0,.08)` | dividers between regions and rows |
| `--text` / `--text-2` / `--text-3` | `#1A1A1A` / `#5F5F5F` / `#8A8A8A` | primary / secondary / tertiary |
| `--accent` / hover / press | brand, e.g. `#4F46E5` / `#4338CA` / `#3730A3` | the one next action, selection, focus edge |
| `--accent-tint` | e.g. `#EEF0FE` | selected row fill |
| `--success` / `--success-bg` | `#0F7B0F` / `#DFF6DD` | done, connected |
| `--caution` / `--caution-bg` | `#9D5D00` / `#FFF4CE` | needs a look, offline, paused |
| `--critical` / `--critical-bg` | `#C42B1C` / `#FDE7E9` | failed, destructive |

### Dark

Dark is a separate palette, not an inversion. Surfaces get *lighter* as they rise.

| Token | Value |
| --- | --- |
| `--bg` | `#202020` |
| `--layer` | `#272727` |
| `--surface` | `#2B2B2B` |
| `--fill-subtle-hover` | `rgba(255,255,255,.06)` |
| `--stroke` / `--divider` | `rgba(255,255,255,.08)` |
| `--stroke-control` / strong | `#3A3A3A` / `#4D4D4D` |
| `--text` / `--text-2` / `--text-3` | `#FFFFFF` / `#C5C5C5` / `#9A9A9A` |
| `--accent` | a lighter tone of the brand, e.g. `#8B8CF6`, with dark ink `#111111` on it |
| `--accent-tint` | `rgba(<accent>, .14)` - keep it subtle; heavy tints look like errors |
| `--success` / bg | `#6CCB5F` / `#393D1B` |
| `--caution` / bg | `#FCE100` / `#433519` |
| `--critical` / bg | `#FF99A4` / `#442726` |

Use `@media (prefers-color-scheme: dark)`; WebView2 reports the Windows app theme. Provide a
manual override only if users ask; when you do, set a `data-theme` attribute on the root and
mirror the media query block under `[data-theme=dark]`.

### Choosing the accent

The brand colour becomes `--accent`. Check: white text on it has contrast >= 4.5:1 (light) and the
dark-mode tone has >= 4.5:1 with `#111` text. Make hover one step darker (light) or lighter
(dark), press one more. If the brand colour is too light (yellow, cyan), use a darker tone for
`--accent` and keep the bright one for the icon and illustrations.

## Shape, spacing, elevation

- Radius 4 px for controls (buttons, inputs, list rows' hover fill, tags), 8 px for surfaces
  (lists, dialogs, menus, panes' inner blocks). Toggles and the selection pill are fully rounded.
  Nothing has 12-24 px radii; large radii are a web-card tell.
- 4 px grid. Typical paddings: 12 px inside controls, 16 px list row sides, 24 px dialog body,
  24-32 px page gutters.
- Elevation only for things that float above the window: flyouts and menus
  (`0 8px 16px rgba(0,0,0,.14)`), dialogs (`0 32px 64px rgba(0,0,0,.19), 0 2px 21px
  rgba(0,0,0,.15)`), toasts. Lists, panes, buttons and "cards" get no shadow.
- Prefer one surface per region. A list is one `--surface` block with hairline dividers; its rows
  are not separate cards.

## Controls

All 32 px tall unless noted, 4 px radius, 14 px text.

- **Standard button**: `--control` fill, 1 px `--stroke-control` border with the bottom edge
  `--stroke-control-strong`. Hover `--control-hover`, press `--control-press` with `--text-2` text.
- **Accent button**: accent fill, no visible border, `--accent-ink` text. At most one per region
  (the region's next action). A list does not get one per row; the details pane does.
- **Subtle button**: transparent until hover; used in command bars, toolbars, and for icon
  buttons (32x32). This is what makes command bars look native instead of "a row of boxes".
- **Destructive**: critical text on a standard button in lists; critical fill only in the
  confirmation dialog's primary button. Label says the consequence ("Delete 3 files", not "OK").
- **Toggle switch**: 40x20 track, 12 px knob growing to 14 on hover, accent fill when on, a label
  saying the state ("On"/"Off") or the setting name on its left.
- **Text box / select**: 32 px, `--control` fill, 1 px border, the bottom edge turns into a 2 px
  accent line on focus. Placeholder in `--text-3`. Validation errors go under the field in
  `--critical` caption text, not as a red box.
- **Checkbox / radio**: 20 px, 4 px radius (checkbox), accent fill when checked.
- **Focus**: `:focus-visible` only (keyboard), 2 px `--text` outline with a 1 px inner surface ring.
  Never remove focus styles without replacing them.
- **Tags/badges**: 20 px tall, 4 px radius, caption 12, tinted background of the state colour with the
  state colour text. Use them for states, not decoration.
- **kbd**: caption 12, `--surface`, 1 px stroke, bottom edge 2 px, 4 px radius.

## Icons

Inline SVG, one consistent set, 16 px in controls and rows, 20 px in nav, 40-48 px in empty states,
1.5 px stroke, `currentColor`, rounded caps. Fluent System Icons (MIT) are the native choice; any
line set with the same weight works. Don't mix filled and outlined styles; don't use emoji as icons.
Icons sit to the left of text; icon-only buttons need `title` and `aria-label`.

## Motion

- Hover/press colour changes: 83 ms linear.
- Fades and small state changes: 167 ms.
- Flyouts, menus, dialogs entering: 250 ms `cubic-bezier(0,0,0,1)` (fast in, gentle out), from 4-8 px
  offset and 0 opacity. Leaving: 167 ms, no movement.
- New item highlight: accent tint fading out over 1.5 s.
- No bouncing, no spring overshoot, no sliding whole lists, no animated gradients, no skeletons longer
  than the real load.
- Wrap everything non-essential in `@media (prefers-reduced-motion: no-preference)`, or kill
  animations under `prefers-reduced-motion: reduce`.

## Accessibility

- Contrast: text 4.5:1, large text and UI parts 3:1, in both themes (check `--text-3` on `--layer`).
- Hit targets >= 32x32 (24 px icon buttons are too small for touch laptops).
- Every interactive element reachable by Tab in a sensible order; arrow keys inside lists; Enter
  activates the primary action; Esc closes dialogs and flyouts.
- Icon-only buttons have `aria-label`; state is never colour-only (add text or an icon).
- Respect Windows text scaling: use rem-free px sizes, but never fix heights on text containers that
  could wrap; test the minimum window size with long strings.

## Brand: where it is allowed to show

The accent colour, the app icon (command bar 24 px and the window/taskbar icon), the product name,
empty-state illustrations, the first-run side panel, and the About section. Not in: background
tints, gradient headers, coloured borders around everything, or a custom font.
