#!/usr/bin/env python3
"""check_skill_spec.py — the blocking spec-conformance gate for skill authoring.

Runs the estate skill-spec checker (skill_maint, the maintenance suite of
record) against ONE skill directory, plus the authoring description target,
and exits non-zero on ANY finding. A skill is not authored, edited-complete,
or deployable until this gate exits 0.

Enforced:
  * skill_maint check's full finding set (spec: https://agentskills.io/
    specification): required frontmatter keys only (name, description,
    license, compatibility, metadata, allowed-tools), plus the estate
    frontmatter-key allowlist (Owner ruling 2026-12-24:
    disable-model-invocation, argument-hint, hidden — well-formed values
    only; any other non-spec key still blocks); name rules (present,
    <=64 chars, lowercase letters/numbers/hyphens, no edge or consecutive
    hyphens, name == directory); description present; compatibility <=500
    chars; metadata a string->string map; allowed-tools a string; SKILL.md
    line count (advisory findings block too — the checker's own contract).
  * The authoring description target: parsed description <= 1010 chars.
    The spec maximum is 1024, but gunsmith's census counting runs ~4 chars
    over the parsed count (it read a 1096-char description as 1100), so
    authoring headroom is mandatory, not taste.

Usage:
  check_skill_spec.py <skill-dir>          # a directory containing SKILL.md
  check_skill_spec.py <skill-name>         # resolved under ./skills/ in a skills repo

Exit codes (fail-closed):
  0  conforms — no findings, description within the authoring target
  1  findings — the skill does not conform; stop and cure, never ship
  2  the gate itself could not run (checker not found, bad target, IO error);
     a gate that cannot run never passes

The checker is located via $SKILL_MAINT_PY, else this repo's maintenance/
directory (relative to this script or the current working directory). The
located file is copied into a scratch tree so the check runs exactly as
the repos run it, with no writes outside the scratch tree.
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AUTHORING_DESCRIPTION_MAX = 1010
SPEC_DESCRIPTION_MAX = 1024

CHECKER_CANDIDATES = [
    os.environ.get("SKILL_MAINT_PY"),
    str(Path(__file__).resolve().parents[3] / "maintenance/skill_maint.py"),
    str(Path.cwd() / "maintenance/skill_maint.py"),
]


def fail2(msg):
    print(f"GATE ERROR: {msg}", file=sys.stderr)
    print("The gate could not run; a gate that cannot run never passes.", file=sys.stderr)
    return 2


def locate_checker():
    for cand in CHECKER_CANDIDATES:
        if cand and Path(cand).is_file():
            return Path(cand)
    return None


def resolve_target(arg):
    p = Path(arg).expanduser()
    if p.is_dir():
        return p
    if p.is_file() and p.name == "SKILL.md":
        return p.parent
    repo = Path.cwd() / "skills" / arg
    if repo.is_dir():
        return repo
    return None


def parsed_description(checker_path, skill_md_text):
    """Parse the frontmatter with the checker's own parser (single source)."""
    spec = importlib.util.spec_from_file_location("skill_maint", checker_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fm, _body, err = mod.parse_frontmatter(skill_md_text)
    if err:
        return None, err
    desc = fm.get("description")
    return (desc if isinstance(desc, str) else None), None


def main(argv):
    if len(argv) != 2:
        print(__doc__.splitlines()[1], file=sys.stderr)
        print("usage: check_skill_spec.py <skill-dir|skill-name>", file=sys.stderr)
        return 2
    target = resolve_target(argv[1])
    if target is None:
        return fail2(f"target '{argv[1]}' is not a skill directory, a SKILL.md, "
                     "or a skill name under ./skills/")
    skill_md = target / "SKILL.md"
    if not skill_md.is_file():
        return fail2(f"{skill_md} missing — nothing to gate")
    name = target.name

    checker = locate_checker()
    if checker is None:
        return fail2("skill_maint.py not found (looked at $SKILL_MAINT_PY, the "
                     "repo's maintenance/ directory, and ./maintenance/)")

    findings = []

    # Authoring description target, parsed by the checker's own parser.
    desc, perr = parsed_description(checker, skill_md.read_text(encoding="utf-8"))
    if perr:
        findings.append(("FRONTMATTER_INVALID", f"frontmatter: {perr}"))
    elif desc is None or not desc.strip():
        findings.append(("DESCRIPTION_MISSING", "description is required and must be non-empty"))
    elif len(desc) > AUTHORING_DESCRIPTION_MAX:
        findings.append((
            "DESCRIPTION_OVER_AUTHORING_TARGET",
            f"description is {len(desc)} parsed chars, authoring target max "
            f"{AUTHORING_DESCRIPTION_MAX} (spec max {SPEC_DESCRIPTION_MAX}; gunsmith's "
            "census counting runs ~4 chars over the parsed count)"))

    # The checker's full finding set, run in a scratch tree exactly as the
    # repos run it (repo_root/maintenance + repo_root/skills/<name>).
    with tempfile.TemporaryDirectory(prefix="skill-spec-gate-") as td:
        root = Path(td)
        maint = root / "maintenance"
        maint.mkdir()
        shutil.copy2(checker, maint / "skill_maint.py")
        (maint / "config.json").write_text(
            json.dumps({"repo": "authoring-gate", "skills_dir": "skills"}) + "\n",
            encoding="utf-8")
        dest = root / "skills" / name
        shutil.copytree(target, dest, ignore=shutil.ignore_patterns(
            "__pycache__", ".git", ".write-lock"))
        proc = subprocess.run(
            [sys.executable, str(maint / "skill_maint.py"), "--json", "check", name],
            capture_output=True, text=True, timeout=120)
        if proc.returncode not in (0, 1):
            return fail2(f"skill_maint exited {proc.returncode}: {proc.stderr.strip()[:400]}")
        try:
            rec = json.loads(proc.stdout)
            check_findings = rec["functions"]["check"]["findings"]
        except Exception as e:
            return fail2(f"could not parse skill_maint output: {e}")
        for f in check_findings:
            if f.get("severity") == "info":
                continue
            findings.append((f.get("code", "?"), f.get("detail", "")))

    if findings:
        print(f"SPEC GATE: FAIL — {name} does not conform ({len(findings)} finding(s)):")
        for code, detail in findings:
            print(f"  [{code}] {detail}")
        print("Stop and cure. The skill is not authored/complete until this gate exits 0.")
        return 1
    print(f"SPEC GATE: PASS — {name} conforms (skill_maint check clean; "
          f"description {len(desc)} parsed chars <= {AUTHORING_DESCRIPTION_MAX} authoring target).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
