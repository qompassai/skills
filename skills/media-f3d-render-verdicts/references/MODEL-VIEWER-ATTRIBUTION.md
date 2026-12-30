# Attribution — model-viewer (pinned reference)

The verdict-pack template (`verdict-pack-template.html` in this
directory) loads Google's `<model-viewer>` web component by pinned
reference: the template's `<script type="module">` tag names the
exact build below and carries an SRI `integrity` hash, so the
browser refuses any byte that differs from the build of record.
The module is **not** shipped inside this skill bundle.

- Package: `@google/model-viewer`
- Version: **3.5.0**
- Pinned URL: https://unpkg.com/@google/model-viewer@3.5.0/dist/model-viewer.min.js
  (byte-identical to the same file inside the npm registry tarball
  `@google/model-viewer/-/model-viewer-3.5.0.tgz`)
- sha256: `8923739c8c1b4a02dd9c8cf66da5c2a448235cb5e49e439dd7bbba944ba4fbe1`
- SRI (sha384, base64): `Ftcjj/GNLxPvzNDftO/oryXB9aGxsGZY9JGqsXG0uUKgQDl9RfDgsx9NJ/4IVNPe`
- Project: https://github.com/google/model-viewer (HEAD of record at
  adoption review: 13c3c982)
- Licence: Apache-2.0 — full text in `MODEL-VIEWER-LICENCE.txt`
  beside this note (the package's own LICENSE file, kept in the
  bundle so a locally vendored copy, below, carries its licence).
- Copyright 2017 Google LLC (per the file's licence header).

History: adopted 2026-12-13 for the verdict-pack template under the
X-review S-5 adoption, originally vendored into this directory.
**Un-vendored 2026-12-25** (skills.sh residual cure B1, user
ruling): the vendored copy was 935,174 B — the qompassai/skills
repo's sole file over 400 KB and the one anomaly on the only skill
skills.sh refused to index (539/540). The pinned reference serves
byte-identical code (the SRI hash is the proof, checked by the
browser on every load), so the inspector's behaviour is unchanged;
what changed is only where the bytes live.

Offline route: a pack that must work without network vendors the
module locally, per pack — fetch the pinned URL, verify the
download's sha256 against the value above, save it beside the pack
HTML as `model-viewer.min.js`, carry `MODEL-VIEWER-LICENCE.txt`
with it, and change the template's script `src` to the relative
path. Do not edit the minified file; to upgrade, replace the pin
wholesale from the pinned source and update this note's version,
sha256, and SRI in the same act.
