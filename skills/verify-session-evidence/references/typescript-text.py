"""Shared typescript normaliser for mechanical checks — copy VERBATIM
into every bundle's checks.py. Do not edit the copy; if the normaliser
must change, change it here and let the change ride the next batch.

Why this exists (failure class "typescript-wrap token-split", four
occurrences in rollout batch 01 — bundles 04, 05, 08, 12): the project
terminal route records at 120 columns, and the terminal wraps long
lines mid-token. A literal token or order search over the raw
typescript (or over a merely ANSI-stripped form) then misses text
that IS in the recording, and the check fails a good session. The
wrap form in the byte stream is <char>\r<char> — the last character
of the wrapped line is re-echoed at the start of the continuation —
so de-wrapping must collapse X\rX to X (to a fixpoint) BEFORE
removing the remaining carriage returns.

The batch-01 sessions showed three wrap artefact forms in the byte
stream: the re-echo form above; a split with whitespace inserted at
the break ("--dry- -run"); and a duplicated character at the break
("--dry--run"). Bundle 12's local cure — compacting BOTH the text
and the searched token (all whitespace stripped, repeated hyphens
collapsed) — covers the second and third forms, so the shared base
adopts it as the invocation-search form, applied symmetrically.

Rule of the base: no check searches a typescript in raw or merely
ANSI-stripped form, and no bundle invents its own normaliser.
- Content / phrase / number searches run over dewrap() output.
- Invocation and order searches (echoed command lines) run over
  compact(dewrap(...)) with the token passed through ctoken() —
  the same transform on both sides, so the comparison invents
  nothing.
(Read that need line structure — e.g. extracting prompt lines — may
use a line-preserving ANSI strip, but never for token or order
searches.)
"""

import re


def dewrap(data: bytes) -> str:
    txt = re.sub(rb"\x1b\[[0-9;?]*[a-zA-Z]", b"", data)
    txt = re.sub(rb"\x1b\][^\x07]*\x07", b"", txt)
    prev = None
    while prev != txt:
        prev = txt
        txt = re.sub(rb"(.)\r\1", rb"\1", txt)
    txt = txt.replace(b"\r", b"")
    return re.sub(r"\s+", " ", txt.decode("utf-8", "replace"))


def compact(text: str) -> str:
    return re.sub(r"-{2,}", "-", re.sub(r"\s+", "", text))


def ctoken(token: str) -> str:
    return compact(token)
