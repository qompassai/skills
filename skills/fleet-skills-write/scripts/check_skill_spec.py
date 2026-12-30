#!/usr/bin/env python3
"""check_skill_spec.py — the blocking spec-conformance gate for skill authoring.

Runs the project skill-spec checker (skill_maint, the maintenance suite of
record) against ONE skill directory, plus the authoring description target,
and exits non-zero on ANY finding. A skill is not authored, edited-complete,
or deployable until this gate exits 0.

Enforced:
  * skill_maint check's full finding set (spec: https://agentskills.io/
    specification): required frontmatter keys only (name, description,
    license, compatibility, metadata, allowed-tools), plus the project
    frontmatter-key allowlist (user ruling 2026-12-24:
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
  * The authoring contract (R9, user commission 2026-12-27): the SKILL.md
    body is at most 2500 words (target 1000 — budgets derived from the
    project's own re-attach costs and size distribution, measured
    2026-12-27: median body 1006 words, p90 2542), and every skill that
    ships files under scripts/ carries a test suite (a tests/ directory
    or test files) — a script without tests blocks, exactly like a spec
    finding. Both bind at authoring / next material edit; the standing
    tree is not retroactively failed.

Usage:
  check_skill_spec.py <skill-dir>          # a directory containing SKILL.md
  check_skill_spec.py <skill-name>         # resolved under ~/workspace/custom-skills/

Exit codes (fail-closed):
  0  conforms — no findings, description within the authoring target
  1  findings — the skill does not conform; stop and cure, never ship
  2  the gate itself could not run (checker not found, bad target, IO error);
     a gate that cannot run never passes

The checker is located via $SKILL_MAINT_PY, else the maintenance suite's
known homes (the hatch authoring home and any skills repo's maintenance/
directory beside the current working directory). The located file is copied
into a scratch tree so the check runs exactly as the repos run it, with no
writes outside the scratch tree.
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AUTHORING_DESCRIPTION_MAX = 1010
SPEC_DESCRIPTION_MAX = 1024
BODY_WORD_TARGET = 1000
BODY_WORD_CAP = 2500

CHECKER_CANDIDATES = [
    os.environ.get("SKILL_MAINT_PY"),
    str(Path.home() / "workspace/skills-maintenance-scripts-20261223/work/maintenance/skill_maint.py"),
    str(Path.cwd() / "maintenance/skill_maint.py"),
    str(Path.home() / "workspace/custom-skills/fleet-skills-write/../../skills-maintenance-scripts-20261223/work/maintenance/skill_maint.py"),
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
    home = Path.home() / "workspace/custom-skills" / arg
    if home.is_dir():
        return home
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


def contract_findings(target, skill_md_text):
    """The R9 authoring-contract checks: body word budget + script tests.

    Pure and skill_maint-free so the gate's own test suite can exercise
    them directly. Returns a list of (code, detail) findings.
    """
    findings = []
    m = re.match(r"^---\n.*?\n---\n", skill_md_text, re.S)
    body = skill_md_text[m.end():] if m else skill_md_text
    words = len(body.split())
    if words > BODY_WORD_CAP:
        findings.append((
            "BODY_OVER_WORD_CAP",
            f"SKILL.md body is {words} words, over the {BODY_WORD_CAP}-word "
            f"cap (target {BODY_WORD_TARGET}; move heavy material to "
            "references/ — the body is paid in full by every invoking "
            "session and re-paid after compaction)"))
    scripts_dir = target / "scripts"
    if scripts_dir.is_dir():
        scripts = [p for p in scripts_dir.rglob("*")
                   if p.is_file() and "__pycache__" not in p.parts]
        if scripts:
            has_tests = any(
                ("test" in p.name.lower() or "test" in p.parent.name.lower())
                and "__pycache__" not in p.parts
                for p in target.rglob("*") if p.is_file())
            if not has_tests:
                findings.append((
                    "SCRIPT_WITHOUT_TEST_SUITE",
                    f"skill ships {len(scripts)} script file(s) under "
                    "scripts/ but no test suite (no tests/ directory or "
                    "test files anywhere in the skill) — every shipped "
                    "script carries a test suite or the gate fails"))
    return findings


def main(argv):
    if len(argv) != 2:
        print(__doc__.splitlines()[1], file=sys.stderr)
        print("usage: check_skill_spec.py <skill-dir|skill-name>", file=sys.stderr)
        return 2
    target = resolve_target(argv[1])
    if target is None:
        return fail2(f"target '{argv[1]}' is not a skill directory, a SKILL.md, "
                     "or a skill name under ~/workspace/custom-skills/")
    skill_md = target / "SKILL.md"
    if not skill_md.is_file():
        return fail2(f"{skill_md} missing — nothing to gate")
    name = target.name

    checker = locate_checker()
    if checker is None:
        return fail2("skill_maint.py not found (looked at $SKILL_MAINT_PY, the "
                     "maintenance suite's hatch authoring home, and ./maintenance/)")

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

    # The authoring contract (R9): body word cap + script test suites.
    findings.extend(contract_findings(
        target, skill_md.read_text(encoding="utf-8")))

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
