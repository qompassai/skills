#!/usr/bin/env python3
"""Pre-freeze lint for bundle check scripts — the static rung of the
"typescript-wrap token-split" cure (see evidence-bundle.md,
"Check-writing base — searching the typescript").

Run against a bundle's checks.py BEFORE its checks are frozen:

    python3 typescript-checks-lint.py <checks.py>

Exit 0 + a LINT PASS line when the script is clean; exit 1 with one
LINT FAIL line per finding otherwise. The PASS line and the
checks.py sha256 are recorded in the bundle's checks-freeze.txt;
a script that fails this lint does not freeze.

Findings:
  L1  no shared normaliser: the script defines no dewrap() and no
      strip/norm function whose body carries the wrap collapse
      (the (.)\r\1 -> \1 substitution).
  L2  raw-typescript search: a token/order search (`in <var>` or
      `<var>.find(`) runs over a variable assigned from a strip
      function that lacks the wrap collapse — i.e. over text the
      120-column terminal may have wrapped mid-token.
  L3  unsearched typescript: the script reads a typescript but the
      lint can find no token/order search at all (the recording
      contents then carry no mechanical weight).

Demonstrated on real past mistakes before adoption (2026-12-21):
batch-01 bundle 05's frozen checks.py FAILS (L1 + L2 — its
strip_ansi has no collapse and its searches run over the stripped
text; its frozen order search failed in the run for exactly this
reason) and bundle 08's amended form FAILS L1 (whitespace-collapse
only; it still missed two tokens in-run and resorted to fragment
matching). Bundle 04's amended strip_ansi carries the collapse and
PASSES. Bundle 12's local symmetric-compaction cure is flagged L1:
it worked, but it is a local invention, and the shared base
(dewrap + compact/ctoken, which subsumes it) replaces it — three
different local cures for one class is the fragmentation this lint
exists to end.
"""
import re
import sys
from pathlib import Path

COLLAPSE = re.compile(r"\(\.\)\\r\\1")  # the (.)\r\1 pattern in source form
FUNC_DEF = re.compile(r"^def (\w+)\(([^)]*)\)[^:]*:\n((?:^[ \t]+.*\n?)+)", re.M)
ASSIGN = re.compile(r"^(\w+) = (\w+)\(", re.M)


def func_bodies(src):
    return {m.group(1): m.group(3) for m in FUNC_DEF.finditer(src)}


def main():
    if len(sys.argv) != 2:
        print("usage: typescript-checks-lint.py <checks.py>")
        return 2
    path = Path(sys.argv[1])
    src = path.read_text()
    findings = []

    bodies = func_bodies(src)
    strip_funcs = {name for name, body in bodies.items()
                   if "\\x1b" in body or "x1b" in body}
    cured_funcs = {name for name in strip_funcs
                   if COLLAPSE.search(bodies[name])}
    if "dewrap" in bodies and COLLAPSE.search(bodies["dewrap"]):
        cured_funcs.add("dewrap")
    if not cured_funcs:
        findings.append(
            "L1 no shared normaliser: no dewrap()/strip function carries "
            "the wrap collapse ((.)\\r\\1 -> \\1); copy dewrap() verbatim "
            "from references/typescript-text.py")

    raw_vars = set()
    for var, fn in ASSIGN.findall(src):
        if fn in strip_funcs and fn not in cured_funcs:
            raw_vars.add(var)
    for var in sorted(raw_vars):
        if re.search(rf"\bin {re.escape(var)}\b", src) or \
           re.search(rf"\b{re.escape(var)}\.find\(", src):
            findings.append(
                f"L2 raw-typescript search: searches run over {var!r}, "
                f"assigned from {fn!r} which lacks the wrap collapse — "
                "run token/order searches over dewrap() output")

    reads_ts = "typescript" in src and ("read_bytes" in src or "read_text" in src)
    has_search = bool(re.search(r"\bin \w+|\.find\(", src))
    if reads_ts and not has_search:
        findings.append(
            "L3 unsearched typescript: the script reads a typescript but "
            "performs no token/order search over it")

    if findings:
        for f in findings:
            print(f"LINT FAIL {f}")
        return 1
    print(f"LINT PASS {path.name}: token/order searches run over "
          "wrap-collapsed text (shared normaliser present, no raw search)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
