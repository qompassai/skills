# Assembly manifest — schema and proof records

## manifest.json (fields)

- `spec_id`, `spec_sha256`
- `sheet`: file name, width, height, sha256 (computed after the
  write, from the reloaded file)
- `cell`: width, height; `grid`: columns, rows; `padding_px`
- `frames[]`: id, role, state, index, cell_x, cell_y,
  origin_px [x, y], sha256 of the source frame
- `colour_set_digest`: digest of the sorted distinct-colour
  list of the inputs, and of the sheet; the two must be equal

## Proof record (worked, construction proof of record)

- shameless worker set: frames 32 (4 roles x 8), sheet 256x192,
  sheet SHA-256 recorded in the programme's metrics.json;
  twin render byte-identical across run-a / run-b.
- phlow lane set: frames 32 (4 roles x 8), sheet 384x256;
  twin render byte-identical across run-a / run-b.
- Slice round-trip: slicing either sheet by its grid returns
  the 32 source frames hash-for-hash (the renderer's cell
  compositing is the assembly under test; an independent
  assembler must reproduce the same two hashes).

## Refusal wording (use verbatim shapes)

- "assembly refused: frame <id> missing (spec inventory line
  <n>); no blank substituted"
- "assembly refused: frame <id> is <w>x<h>, cell is <W>x<H>"
- "assembly failed proof: colour set differs (inputs <d1>,
  sheet <d2>)"
