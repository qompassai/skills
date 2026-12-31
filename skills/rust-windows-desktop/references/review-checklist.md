# Screenshot review checklist

Go through this for every scenario, in light and dark, at the default and minimum size. Write
down concrete findings ("Done rows' price column starts 8 px left of the To do rows'"), fix them,
re-render, look again. Two rounds minimum; stop when a round finds nothing.

## First glance (one second per screenshot)
- [ ] Does it read as a Windows 11 app (Settings, Files, Outlook) rather than a web dashboard?
      If not, find which tell from `anti-patterns.md` is responsible.
- [ ] Is it obvious what the main thing is and what the next action is?
- [ ] Exactly one accent-filled button per region? (Count them.)

## Type
- [ ] System font everywhere (no fallback serif, no bundled face). In screenshots from plain Linux,
      the fallback is expected; judge spacing, not glyphs.
- [ ] Body 14 px, captions 12, titles from the ramp; no 15/16/18 px stragglers.
- [ ] Sentence case for all labels and buttons; no UPPERCASE tracking.
- [ ] Numbers tabular and right-aligned in columns.

## Structure
- [ ] Neutral base, layers and surfaces as in the design system; no tinted page background.
- [ ] No card inside a card; one surface per region; shadows only on floating things.
- [ ] Columns line up across every group of the list; the action column is one column.
- [ ] Group headers consistent (size, colour, count style), batch actions aligned with the row
      actions below them.
- [ ] Details pane fills its height, has its own background, and its divider doesn't cross the
      command bar or status bar.
- [ ] Command bar is quiet: subtle buttons, at most one boxed control.
- [ ] Status bar present when there is ambient state (connection, device, shortcuts).

## Content
- [ ] Fixtures realistic; long values truncate with an ellipsis instead of wrapping or overflowing.
- [ ] Every text is necessary; helper text is one short line or gone.
- [ ] Buttons name actions ("Send invoice"), errors say what happened and what to do.
- [ ] Empty, offline, error and dialog scenarios exist and look intentional.

## Dark mode
- [ ] Surfaces get lighter as they rise (bg < layer < surface).
- [ ] Selection tint subtle; accent readable; caution/critical text readable on their backgrounds.
- [ ] No pure-white areas left over (hardcoded `#fff` instead of a token).

## Minimum size
- [ ] Nothing wraps that shouldn't (row lines, buttons, command bar).
- [ ] Pane and list both usable; no horizontal scrollbar.

## Behaviour (from code, since screenshots can't show it)
- [ ] Hover/pressed/focus-visible styles exist for every interactive element.
- [ ] ⋯ menu also opens on right-click; Esc closes menus and dialogs.
- [ ] Keyboard: arrows move selection, Enter runs the primary action, shortcuts shown.
- [ ] Only the content regions scroll; command bar and status bar are fixed.
- [ ] `user-select: none` on chrome; content values (IDs, paths, amounts) still selectable.
- [ ] Animations short and covered by `prefers-reduced-motion`.

## Report format to the user
Show the screenshots that changed (light first, then dark, then minimum), say in one line each what
changed and why, and list anything you couldn't verify (fonts on non-Windows hosts, native chrome,
real data volume).
