# Anti-patterns: what makes a desktop app look generated or "webby"

Read this before reviewing screenshots. Each item is a tell that people notice without naming it.
For every one there is a native replacement; use the replacement, don't just delete the thing.

| Tell | Why it reads as web / generated | Native replacement |
| --- | --- | --- |
| Bundled display or web fonts (Inter, Space Grotesk, Poppins, Roboto) | No Windows app uses them; they announce "SaaS landing page" | System font stack (`Segoe UI Variable`), see design-system.md |
| 16 px body text, 1.5 line height, big paddings | Web reading defaults; desktop UIs are denser | 14/20 body, 32 px controls, 4 px grid |
| Warm beige / tinted page background, gradients | Brand-tinted backgrounds are a template look; Windows is neutral grey | `--bg #F3F3F3` / `#202020`, brand only in the accent |
| Every region in a rounded, bordered, shadowed card; cards inside cards | Dashboard-template structure; real apps use layers and dividers | One surface per region, hairline dividers, layers for panes |
| Large radii (12-24 px) | Mobile/web card style | 4 px controls, 8 px surfaces |
| Shadows on static things | Makes the window look like a web page with floating boxes | Shadows only for flyouts, dialogs, toasts |
| UPPERCASE letter-spaced labels ("STEP 1 OF 3", "RECENT ORDERS") | A template/marketing habit | Sentence-case caption-strong group headers ("To do · 5") |
| Counts or numbers painted in the accent colour next to headings | Decorative colour without meaning | Count in `--text-3` after a middle dot |
| A top bar made of identical outlined boxes (status, toggles, links all boxed) | Looks like a form, not a command bar | Subtle (transparent) buttons; at most one standard button (a dropdown) |
| An outlined button plus a "⋯" box repeated on every row | Noise; the eye can't find the action | One action column with aligned buttons; ⋯ only on hover/selection, same menu on right-click |
| An accent (filled) button on every row | Everything shouts, nothing is primary | Standard buttons in rows; the accent goes to the details pane's primary action or one batch action |
| Three or more competing button styles in one view | No hierarchy | Standard, accent (once), subtle; that's all |
| Decorative progress bars, rings, sparkline "stats" | Filler that pretends to be information | Show a number or a sentence; progress only for real work in progress |
| Wordy helper text under every control ("Here you can configure...") | Explains instead of designing | Label + one short description on Settings rows; nothing elsewhere |
| Emoji as icons, mixed icon sets, filled + outlined mixed | Inconsistent; not Fluent | One line icon set, 16 px, 1.5 px stroke, `currentColor` |
| Status shown as a banner in the title/top bar, or pink/red cards | Web alert styling | InfoBar at the top of the content, Fluent severity colours |
| Browser-like behaviour: text selectable everywhere, right-click shows Back/Reload, links open in the app, pinch zoom, I-beam cursor on labels | It *is* a browser and shows it | `user-select: none` on chrome (keep it on content values), release builds disable the WebView menu, open links in the system browser, default cursor on labels |
| Page-style scrolling: the whole window scrolls, command bar scrolls away | Websites scroll; apps have fixed chrome | Fixed command bar and status bar; only the list or content region scrolls |
| Hover-only affordances with no keyboard path | Fine on web, broken for desktop users | Every action reachable by keyboard; shortcuts shown in the status bar or menu |
| Modal for everything, or a toast for errors that need action | Web pattern | InfoBar for persistent states, dialog only for decisions, toast for confirmations |
| Console window flashes up with the app | Instant "this is a dev tool" | `windows_subsystem = "windows"` in release |
| A "File / Edit / Window / Help" default menu bar | Dioxus default on Windows; not Windows 11 | `Config::with_menu(None)` |
| Generic or blurry icon, default "Dioxus" title, white flash on start | Unfinished | Full icon set, product title, background colour = `--bg` |
| "Download the zip, unzip, run the .exe" | Not installed software | NSIS installer, Start menu entry, uninstaller, per-user install |
| Lorem ipsum or "Item 1, Item 2" fixtures in reviewed screenshots | Hides alignment and truncation problems | Realistic fixtures with long and short values |

## Wording tells

- Exclamation marks, "Oops!", "Awesome!", "Let's get started!" -> plain statements: "Couldn't
  connect. Retry".
- Buttons named "Submit", "OK", "Yes" -> name the action: "Save", "Send invoice", "Delete 3 files".
- Title Case On Every Label -> sentence case.
- "Click here" links -> the link text is the destination.
- Error messages that blame or lecture -> what happened + what to do, one line.

## Layout tells

- Centered single-column "page" with a max-width of 720 px in a 1280 px window, leaving huge empty
  margins -> use the window: list + details, or a left nav + content.
- Hero headers ("Welcome back, Sam") on a working screen -> the working screen starts with the
  work. Greetings belong nowhere.
- KPI tiles across the top of every screen -> one "Today" summary in the details pane when nothing
  is selected, if the numbers matter at all.
