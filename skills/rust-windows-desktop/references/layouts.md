# Layout patterns for Windows 11 desktop apps

Pick the pattern from what the user does most. Class names refer to `assets/fluent.css`; the
starter app (`assets/starter/`) shows each pattern in Dioxus RSX.

## Contents
- Main window anatomy
- List + details (the default for "things to act on")
- Navigation (left nav) for apps with several areas
- InfoBars, toasts, dialogs: which one when
- First run (NavigationView-style setup)
- Settings (Windows 11 Settings rows)
- Empty, loading, offline and error states
- Keyboard and context menus
- Minimum window size

## Main window anatomy

```
┌───────────────────────────────────────────────────────────────────────────┐
│ [icon] Context name                         subtle  subtle  [Dropdown ▾] ⚙ │ command bar 48
├──────────────────────────────────────────────────┬────────────────────────┤
│ InfoBar (only when there is a state to report)   │                        │
│ Group header · 3                    batch action  │  Details pane 320-360  │
│ ▌row  col  col                col        [Action]│  (selected item, or a  │
│  row  col  col                col        [Action]│   summary when nothing │
│ Group header · 12                                │   is selected)         │
│  row ...                                         │                        │
├──────────────────────────────────────────────────┴────────────────────────┤
│ ● Connected · Device name                      kbd Action  kbd Action     │ status bar 28
└───────────────────────────────────────────────────────────────────────────┘
```

- Command bar: `--bg`, 48 px, no bottom border card. Left: 24 px app mark + the current context
  (account, workspace, file) in body-strong. Right: quiet subtle buttons with icons, at most one
  standard button (typically a state dropdown with a coloured dot), the Settings icon button last.
  Don't repeat the product name if the title bar already shows it, unless it is the only context.
- Content: the window body is fixed; only the list and the pane scroll, each on its own.
- Status bar: `--layer`, top divider, caption 12. Left: connection state with a dot, the device or
  account in use. Right: keyboard hints (`kbd` + label). It replaces the "footer" of web apps and
  is where ambient state lives, so the command bar stays calm.

## List + details

Use it whenever the screen is "a list of things, each with actions": orders, tickets, files,
messages, jobs, patients, devices, transactions.

**List** (one `--surface` block, 8 px radius, 1 px `--stroke`, scrolls inside):
- Groups by state, in the order the user must act: Needs attention, In progress, To do, Done.
  Hide empty groups except the main one. Header: 32 px, 12/600 sentence case in `--text-2`, count
  in `--text-3` after a middle dot. A batch action may sit on the right of a header (caption hint
  + one small button).
- Rows: CSS grid with the *same column template in every group* so values line up down the whole
  list (`grid-template-columns: var(--cols)`). Two-line rows (56-64 px): line 1 = the identifying
  name in body-strong + a tertiary age/time; line 2 = the summary in `--text-2`. Money and counts
  right-aligned and tabular. Done/archived rows: single line, 40 px, muted.
- One action column, fixed width (e.g. 128 px), so buttons align vertically. Each row gets at most
  one visible button: the next step for that state, standard style. Rows that need nothing show a
  status word instead.
- Selection: `--accent-tint` fill and a 3x16 px accent pill on the left edge (the Windows list
  selection), not a border or a shadow. Hover: `--fill-subtle-hover`.
- More actions: a 28 px ⋯ subtle button that appears on hover and on the selected row, opening a
  flyout menu; the same menu opens on right-click (`oncontextmenu`, `prevent_default`).
- Progress for a running item: a 2 px line along the row's bottom edge, not a bar in a column.
- Errors on a row: critical icon at the start of line 2 and the message in `--critical`; actions
  "Try again" (standard) + "Dismiss" (subtle).

**Details pane** (320-360 px, `--layer`, left divider, own scroll):
- Selected item: title (subtitle or title size) + status tag; the facts as a two-column
  definition list; callouts as InfoBars inside the pane; the primary action as one full-width accent
  button; secondary actions as a vertical list of subtle buttons with icons; destructive last, in
  critical text.
- Nothing selected: a summary of the whole list (today's totals, counts by state) and one helpful
  action. This is where KPI-style numbers go, not tiles across the top.
- Below 1100 px window width consider collapsing the pane into a flyout; at the app's minimum size
  it must still fit.

## Navigation (left nav)

For apps with 3-7 areas (e.g. Library / Downloads / Settings), use a NavigationView-style left
rail: 48 px collapsed or 280 px expanded, `--bg`, items 36 px with 20 px icons, the selected item
with `--fill-subtle-hover` fill and the 3x16 accent pill, Settings pinned at the bottom. Each area
then uses list+details or a settings layout. Don't combine a left nav with tabs across the top for
the same level.

## InfoBars, toasts, dialogs: which one when

| Situation | Use | Notes |
| --- | --- | --- |
| A state that lasts (offline, paused, read-only, permission missing, update ready) | **InfoBar** at the top of the content area | Icon + bold title + one-sentence message + one action; severity: info, success, caution, critical. Dismissible only if the state is not ongoing. |
| A result the user just caused (saved, sent, copied) | **Toast**, bottom-right, auto-dismiss 4-6 s | Optional Undo. Never for errors that need action. |
| A decision that blocks (delete, discard changes, sign out) | **ContentDialog** | Title as a question, one sentence of consequence, footer band in `--layer` with two equal-width buttons right-aligned: primary names the action, secondary "Cancel". Esc = cancel. |
| A choice of several commands on one thing | **Flyout menu** | 32 px items with 16 px icons, separators, destructive last in critical. |
| Field-level validation | Inline caption under the field in `--critical` | Not a dialog, not a toast. |

## First run (NavigationView-style setup)

```
┌─────────────────────┬──────────────────────────────────────────────┐
│ [icon] Set up Name  │                                              │
│                     │  Title 28/600                                │
│ ① Account      ✓   │  One sentence of what this step is for.      │
│ ▌② Device           │                                              │
│ ③ Finish            │  [the form for this one decision]            │
│                     │                                              │
│ --layer, 280-300 px │                       [Back]  [Primary ▸]    │
└─────────────────────┴──────────────────────────────────────────────┘
```

One decision per step, steps listed on the left with numbers that become checks, the current one
bold with the accent pill. Content max-width ~520 px, top aligned with generous top padding. Back
(standard) and the primary action (accent) bottom-right. No progress bar, no "STEP 2 OF 3", no
card around the form. Codes/keys: monospace 20-24 px input, 48 px tall. Finish with a summary and
"Open Name".

## Settings (Windows 11 Settings rows)

- Header: back icon button + "Settings" title 28/600. Single column, max-width ~820 px, scrolls.
- Groups with a 14/600 heading. Each setting is a row: `--surface`, 1 px stroke, 4 px radius,
  2 px gap between rows in a group, min height 64 px, padding 16. Left: optional 20 px icon, title
  (body) and description (caption `--text-2`, one line). Right: the control (toggle with On/Off
  label, dropdown, button, or a short value + chevron for rows that open a subpage).
- Prefer immediate apply (toggles, dropdowns) and toast "Saved"; if a group must be saved together,
  one Save button at the group's bottom right, accent only while there are unsaved changes.
- Dangerous things (sign out, reset, delete data) at the bottom, critical-text buttons, confirmed by
  a dialog.
- About: app icon, name, version, links (website, licenses), "Check for updates" if supported.

## Empty, loading, offline and error states

- Empty: centred in the list, 40-48 px line icon in `--text-3`, subtitle (what's empty), one
  sentence (how things get here), one standard button. No illustration packs, no jokes.
- Loading: if under ~300 ms show nothing; otherwise skeleton rows shaped like real rows, or a small
  spinner next to the thing loading. Never a full-window spinner after first launch.
- Offline: caution InfoBar with "Retry now", keep showing cached data, status bar says
  "Reconnecting…".
- Fatal (signed out elsewhere, license revoked): centred content, critical icon, title, one sentence,
  one accent button. No card.

## Keyboard and context menus

- Arrow keys move selection in lists; Enter runs the row's primary action; Delete deletes with
  confirmation; Esc clears selection / closes flyouts; Ctrl+F focuses search if there is one;
  Ctrl+, opens Settings. Single-letter shortcuts only when no text field has focus, and shown in the
  status bar.
- Put `tabindex` on the list container and handle `onkeydown` there; keep selection in a signal.
- Right-click on rows opens the row menu; right-click elsewhere does nothing (release builds already
  disable the WebView menu).

## Minimum window size

Pick one (1100x700 is a good default for list+details; 800x600 for simple tools) and set it with
`with_min_inner_size`. Screenshot every screen at it. Text must not wrap in rows, buttons must not
squeeze, the pane must not cover the list. Truncate long values with an ellipsis and show the full
value in the details pane and a `title` tooltip.
