# Anki Markdown add-on dialect notes

Reference for the rendering dialect of the **Anki Markdown** add-on
(the companion add-on to terkelg/anki-markdown, AnkiWeb code
`1172202975` per the upstream repo README). This dialect applies
only when the add-on's note types are in use. Under the stock
fallback (built-in `Basic`/`Cloze` types), write plain markdown and
skip the extensions marked add-on-only.

Note types:

- `Anki Markdown` — fields `Front` / `Back`; question-answer pairs.
- `Anki Markdown Cloze` — fields `Text` / `Extra`; fill-in-the-blank.
  The `Extra` field appears on the back of every generated card; use
  it for context, examples, or references. It supports full markdown
  including code blocks and callouts.

## Front and back formatting

- Front: use bold or `==highlight==` for the main concept being
  tested; inline code for technical terms, functions, or syntax.
  Example: ``What does **vertex_index** return in WGSL?``
- Back: bold one-liner with the direct answer, a blank line, then
  optional additional context in normal text. Use `==highlighted==`
  and bold so the core idea is graspable at a glance when skimming.
- Keyboard keys: `<kbd>` tags, e.g.
  `Press <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>`.
- Callouts (add-on-only): GitHub-style alerts, used sparingly —
  `> [!TIP]`, `> [!NOTE]`, `> [!WARNING]`, each followed by a blank
  `>` line and the note text.

## Code snippets

Always use syntax highlighting:

- Fenced blocks: triple backticks with a language (```js, ```python,
  ```rust).
- Inline code with `{lang}` tags (add-on-only): `` `const x = 1`{js} ``.
- Fenced-block extras (add-on-only): line highlighting
  ` ```js {2} ` highlights line 2; word highlighting
  ` ```js /pattern/ ` highlights matching words; focus mode via a
  `// [!code focus]` comment focuses specific lines.

## Math

Use Anki's native delimiters: `\(x^2\)` inline, `\[x^2\]` display.
The reviewer uses Anki's built-in MathJax; do not add external
scripts or fonts. Dollar delimiters are not supported. Use code
formatting for literal TeX examples.

## Cloze extensions (add-on dialect)

Base forms:

- `{{c1::answer}}` — shows `[...]` on the front.
- `{{c1::answer::hint}}` — shows `[hint]` on the front.
- `{{c1::answer::blur}}` — shows the content blurred on the front
  (reveals shape but not text).

Rules:

- Each distinct cloze number (c1, c2, …) generates a separate card;
  reusing the same number hides all its instances on the same card.
- Full markdown works inside cloze deletions: bold, italic,
  highlights, inline code with language tags, links, images, code
  blocks, and tables.
- **Shared deletions:** comma-separated cloze numbers
  (`{{c1,2::instructions}}`) hide the same text on multiple cards —
  requires Anki desktop 26.05 or later.
- **Nested clozes:** a cloze may contain another
  (`{{c1::Canberra was {{c2::founded}}}} in 1913.`); the outer cloze
  hides everything including the inner, the inner card hides only
  its own content.
- **Inline code in cloze:** the `{lang}` tag adds a third closing
  brace — `{{c1::`querySelector()`{js}}}` has `}}}` at the end.
- **Clozes and math:** clozes can contain equations
  (`{{c1::\(x^2\)}}`) or appear inside them (`\(x + {{c1::y}}\)`).
  Inside math, a hidden cloze shows `[...]` or a bracketed TeX hint,
  and `::blur` uses `[...]`. To blur a whole equation, put the cloze
  outside its delimiters: `{{c1::\(x^2\)::blur}}`. Keep the remaining
  TeX valid when content is hidden: after `\begin{aligned}` add `{}`
  before a cloze so its hint is not taken as an optional argument;
  separate adjacent closing TeX braces with a space and add a space
  before the cloze's closing `}}` when its body ends in `}` (TeX
  ignores the spaces).

Worked example (upstream):

```text
Front: What does `passEncoder.draw(3)`{js} do with **no vertex buffer**?
Back:
**Invokes the ==vertex shader== 3 times.**

The shader uses `@builtin(vertex_index)`{wgsl} to generate positions
==procedurally==.

> [!TIP]
> Useful for fullscreen quads without geometry data.
```
