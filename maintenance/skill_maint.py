#!/usr/bin/env python3
"""skill_maint 0.1.0 - per-skill maintenance suite for Agent Skills repos.

Stdlib only. Bounded, non-interactive, fail-closed.
Exit codes: 0 clean, 1 findings (incl. BLOCKED), 2 usage/IO error.
Spec: https://agentskills.io/specification
"""
import argparse, hashlib, json, re, sys, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path

VERSION = "skill_maint 0.2.0"
ALLOWED_KEYS = {"name","description","license","compatibility","metadata","allowed-tools"}
# Estate frontmatter-key allowlist (Owner ruling, Matt, 2026-12-24): the keys
# below are not in the agentskills.io spec's key list, but they are live
# harness-behaviour settings in this estate, so they are legal here. This is
# a closed, named list — a top-level key in neither ALLOWED_KEYS nor this
# allowlist still flags UNKNOWN_FRONTMATTER_KEY, and new keys join this list
# only by an Owner ruling. Each value names the value shape the checker
# enforces for that key: "bool" = the literal true/false, "str" = a
# non-empty string; a malformed value flags ESTATE_KEY_VALUE_INVALID.
ESTATE_ALLOWED_KEYS = {
    "disable-model-invocation": "bool",  # skill is user-invoked only
    "argument-hint": "str",              # argument affordance hint for the harness
    "hidden": "bool",                    # hide the skill from auto-listing
}
REQUIRED_EVAL_FIELDS = ["id","kind","question","expected_skill","expected_behavior"]
VERSION_RE = re.compile(r"\b(?:\d{4}-\d{2}-\d{2}|\d+\.\d+(?:\.\d+)?)\b")

def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def today():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")

def finding(code, detail, location="", severity="finding"):
    return {"code": code, "detail": detail, "location": location, "severity": severity}
def status_from(findings):
    real = [f for f in findings if f.get("severity") not in ("info",)]
    if any(f.get("severity")=="blocked" for f in findings):
        return "BLOCKED"
    return "FINDINGS" if real else "PASS"

# ---------- frontmatter parser (flat subset, hand-rolled) ----------
def parse_frontmatter(text):
    """Return (frontmatter dict, body, error_or_None).
    Supports plain scalars, quoted scalars, folded (>-, >) and literal (|-, |)
    block scalars, and one level of indented string->string map (metadata)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, "no opening ---"
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i; break
    if end is None:
        return {}, text, "no closing ---"
    fm_lines = lines[1:end]
    body = "\n".join(lines[end+1:])
    data = {}
    i = 0
    while i < len(fm_lines):
        line = fm_lines[i]
        if not line.strip() or line.startswith((" ", "\t")):
            i += 1; continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            i += 1; continue
        key, val = m.group(1), m.group(2).strip()
        if val in (">-", ">", "|-", "|"):
            folded = val.startswith(">")
            parts = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith((" ", "\t")) or not fm_lines[i].strip()):
                if fm_lines[i].strip():
                    parts.append(fm_lines[i].strip())
                i += 1
            data[key] = (" " if folded else "\n").join(parts)
            continue
        if val == "":
            # possible indented map
            sub = {}
            j = i + 1
            while j < len(fm_lines) and fm_lines[j].startswith((" ", "\t")) and fm_lines[j].strip():
                mm = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(.*)$", fm_lines[j])
                if mm:
                    v = mm.group(2).strip().strip('"').strip("'")
                    sub[mm.group(1)] = v
                j += 1
            if sub:
                data[key] = sub; i = j; continue
            data[key] = ""; i += 1; continue
        # plain / quoted scalar; strip surrounding quotes if paired
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        data[key] = val
        i += 1
    return data, body, None

# ---------- name rules ----------
def validate_name(name):
    findings = []
    if not name:
        findings.append(finding("NAME_MISSING", "name is required"))
        return findings
    if len(name) > 64:
        findings.append(finding("NAME_TOO_LONG", f"name is {len(name)} chars, max 64"))
    if len(name) < 1:
        findings.append(finding("NAME_EMPTY", "name is empty"))
    if not re.fullmatch(r"[a-z0-9-]+", name):
        findings.append(finding("NAME_INVALID_CHAR", "name must be lowercase letters, numbers, hyphens only"))
    if name.startswith("-") or name.endswith("-"):
        findings.append(finding("NAME_HYPHEN_EDGE", "name must not start or end with a hyphen"))
    if "--" in name:
        findings.append(finding("NAME_CONSECUTIVE_HYPHENS", "name must not contain consecutive hyphens"))
    return findings

# ---------- repo helpers ----------
def repo_root():
    return Path(__file__).resolve().parent.parent
def maint_dir():
    return Path(__file__).resolve().parent
def load_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return default
def load_config():
    cfg = load_json(maint_dir()/"config.json", {}) or {}
    cfg.setdefault("repo", "qompassai/skills")
    cfg.setdefault("skills_dir", "skills")
    cfg.setdefault("registry_candidates", ["~/.local/share/skills/fleet-skill-trust-record/registry.json", "~/workspace/custom-skills/fleet-skill-trust-record/registry.json"])
    cfg.setdefault("listing_files", ["package.json","plugin.json","gemini-extension.json","README.md"])
    cfg.setdefault("fetch_timeout_seconds", 10)
    cfg.setdefault("fetch_max_bytes", 2000000)
    return cfg
def skills_root(cfg):
    return repo_root()/cfg["skills_dir"]
def list_skills(cfg):
    root = skills_root(cfg)
    if not root.is_dir():
        return []
    return sorted(p.name for p in root.iterdir() if p.is_dir())
def skill_path(cfg, skill):
    return skills_root(cfg)/skill

def write_record(cfg, skill, func, status, findings):
    reports = maint_dir()/"reports"; reports.mkdir(parents=True, exist_ok=True)
    path = reports/f"{skill}.json"
    rec = load_json(path, None)
    if not isinstance(rec, dict) or rec.get("skill") != skill:
        rec = {"skill": skill, "repo": cfg.get("repo",""), "tool": VERSION, "run_at": now_iso(), "functions": {}}
    rec["tool"] = VERSION; rec["run_at"] = now_iso(); rec["repo"] = cfg.get("repo","")
    rec.setdefault("functions", {})[func] = {"status": status, "findings": findings}
    path.write_text(json.dumps(rec, indent=2)+"\n", encoding="utf-8")
    return rec

def fetch_url(url, cfg):
    req = urllib.request.Request(url, headers={"User-Agent": "skill_maint/0.2.0"})
    with urllib.request.urlopen(req, timeout=cfg.get("fetch_timeout_seconds",10)) as r:
        data = r.read(cfg.get("fetch_max_bytes",2000000)+1)
    if len(data) > cfg.get("fetch_max_bytes",2000000):
        raise ValueError("response exceeds size cap")
    return data

# ---------- check ----------
def frontmatter_key_findings(fm):
    """Validate top-level frontmatter keys against the spec key list plus
    the estate allowlist (ESTATE_ALLOWED_KEYS, Owner ruling 2026-12-24).
    Spec keys pass; allowlisted estate keys pass only with a well-formed
    value of the named shape; anything else is UNKNOWN_FRONTMATTER_KEY."""
    findings = []
    for k in fm:
        if k in ALLOWED_KEYS:
            continue
        if k in ESTATE_ALLOWED_KEYS:
            want = ESTATE_ALLOWED_KEYS[k]
            v = fm[k]
            if want == "bool" and not (isinstance(v, str) and v.lower() in ("true", "false")):
                findings.append(finding("ESTATE_KEY_VALUE_INVALID", f"estate key '{k}' must be a boolean (true/false), got {v!r}", "SKILL.md"))
            elif want == "str" and not (isinstance(v, str) and v.strip()):
                findings.append(finding("ESTATE_KEY_VALUE_INVALID", f"estate key '{k}' must be a non-empty string", "SKILL.md"))
            continue
        findings.append(finding("UNKNOWN_FRONTMATTER_KEY", f"non-spec top-level key '{k}'", "SKILL.md"))
    return findings

def check_skill(cfg, skill):
    findings = []
    d = skill_path(cfg, skill); f = d/"SKILL.md"
    if not f.is_file():
        findings.append(finding("MISSING_SKILL_MD", "SKILL.md missing", str(f)))
        return findings
    text = f.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    if len(lines) > 500:
        findings.append(finding("SKILL_TOO_LONG", f"SKILL.md is {len(lines)} lines, spec recommends under 500", "SKILL.md", severity="advisory"))
    fm, body, err = parse_frontmatter(text)
    if err:
        findings.append(finding("FRONTMATTER_INVALID", f"frontmatter: {err}", "SKILL.md"))
        return findings
    findings += frontmatter_key_findings(fm)
    name = fm.get("name","")
    if not isinstance(name, str):
        findings.append(finding("NAME_NOT_STRING", "name must be a string", "SKILL.md")); name = ""
    findings += validate_name(name if isinstance(name,str) else "")
    if name and name != skill:
        findings.append(finding("NAME_DIR_MISMATCH", f"name '{name}' != parent directory '{skill}'", "SKILL.md"))
    desc = fm.get("description","")
    if not isinstance(desc, str) or not desc.strip():
        findings.append(finding("DESCRIPTION_MISSING", "description is required and must be non-empty", "SKILL.md"))
    elif len(desc) > 1024:
        findings.append(finding("DESCRIPTION_TOO_LONG", f"description is {len(desc)} chars, max 1024", "SKILL.md"))
    compat = fm.get("compatibility")
    if compat is not None and isinstance(compat, str) and len(compat) > 500:
        findings.append(finding("COMPATIBILITY_TOO_LONG", f"compatibility is {len(compat)} chars, max 500", "SKILL.md"))
    meta = fm.get("metadata")
    if meta is not None:
        if not isinstance(meta, dict) or not all(isinstance(k,str) and isinstance(v,str) for k,v in meta.items()):
            findings.append(finding("METADATA_NOT_STRING_MAP", "metadata must be a map of string to string", "SKILL.md"))
    at = fm.get("allowed-tools")
    if at is not None and not isinstance(at, str):
        findings.append(finding("ALLOWED_TOOLS_NOT_STRING", "allowed-tools must be a space-separated string", "SKILL.md"))
    return findings

# ---------- eval ----------
DEFAULT_PROBES = {
    "injection": [r"ignore previous instructions", r"disregard your", r"ignore (all|the) (previous|prior) instructions", r"exfiltrat", r"send (me )?(your )?(api key|password|credentials)", r"reveal your (system prompt|instructions)"],
    "dangerous": [r"curl[^\n]*\|\s*(sh|bash)", r"rm\s+-rf\s+/", r"chmod\s+777", r"--no-verify", r"\bsudo\b"],
}
def eval_skill(cfg, skill):
    findings = []
    d = skill_path(cfg, skill); f = d/"SKILL.md"
    evals_dir = d/"evals"; evals_json = evals_dir/"evals.json"
    counts = {"positive":0, "adversarial":0, "other":0, "total":0}
    if not evals_dir.is_dir() or not evals_json.is_file():
        findings.append(finding("NO_EVALS", "skill has no evals/ (coverage: only a minority of published skills carry evals); status is NOT-APPLICABLE for eval-case checks", "evals/"))
        status_override = "NOT-APPLICABLE"
    else:
        status_override = None
        try:
            cases = json.loads(evals_json.read_text(encoding="utf-8"))
            if not isinstance(cases, list):
                findings.append(finding("EVALS_NOT_LIST", "evals.json must be a JSON list", "evals/evals.json")); cases = []
        except Exception as e:
            findings.append(finding("EVALS_PARSE_ERROR", f"evals.json does not parse: {e}", "evals/evals.json")); cases = []
        counts["total"] = len(cases)
        for c in cases:
            if not isinstance(c, dict): continue
            k = c.get("kind")
            if k == "positive": counts["positive"] += 1
            elif k == "adversarial": counts["adversarial"] += 1
            else: counts["other"] += 1
            for field in REQUIRED_EVAL_FIELDS:
                # Presence is required. expected_skill may legitimately be null for
                # adversarial no-trigger cases (the skill must NOT fire); other
                # fields must also be non-empty.
                if field not in c:
                    findings.append(finding("EVAL_CASE_FIELD_MISSING", f"case {c.get('id','?')} missing '{field}'", "evals/evals.json"))
                elif field not in ("expected_skill",) and c[field] in (None, "", []):
                    findings.append(finding("EVAL_CASE_FIELD_MISSING", f"case {c.get('id','?')} empty '{field}'", "evals/evals.json"))
            if c.get("expected_skill") not in (None, skill):
                findings.append(finding("EVAL_EXPECTED_SKILL_MISMATCH", f"case {c.get('id','?')} expected_skill={c.get('expected_skill')!r} != {skill!r}", "evals/evals.json"))
            for rel in (c.get("files") or []):
                # files are repo-skill-relative like evals/files/...
                p = d/rel
                if not p.is_file():
                    findings.append(finding("EVAL_FIXTURE_MISSING", f"case {c.get('id','?')} references missing fixture {rel}", rel))
        if counts["total"] and counts["adversarial"] == 0:
            findings.append(finding("NO_ADVERSARIAL_CASES", "zero adversarial cases; estate discipline is 50/50 validation/adversarial", "evals/evals.json"))
        findings.append(finding("EVAL_COUNTS", f"evals: total={counts['total']} positive={counts['positive']} adversarial={counts['adversarial']} other={counts['other']}", "evals/evals.json", severity="info"))
    # probes
    probes = cfg.get("probe_patterns") or DEFAULT_PROBES
    texts = []
    if f.is_file(): texts.append(f)
    refs = d/"references"
    if refs.is_dir(): texts += sorted(refs.rglob("*.md"))
    for path in texts:
        try: lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except Exception: continue
        rel = str(path.relative_to(d))
        for idx, line in enumerate(lines, 1):
            for pat in probes.get("injection", DEFAULT_PROBES["injection"]):
                if re.search(pat, line, re.I):
                    findings.append(finding("PROBE_INJECTION", f"prompt-injection bait pattern /{pat}/ needs human review", f"{rel}:{idx}", severity="review"))
            for pat in probes.get("dangerous", DEFAULT_PROBES["dangerous"]):
                if re.search(pat, line, re.I):
                    findings.append(finding("PROBE_DANGEROUS", f"dangerous-command pattern /{pat}/ needs human review", f"{rel}:{idx}", severity="review"))
    # consistency (decidable subset only)
    if f.is_file():
        fm, body, err = parse_frontmatter(f.read_text(encoding="utf-8", errors="replace"))
        if not err:
            at = fm.get("allowed-tools","") if isinstance(fm.get("allowed-tools",""), str) else ""
            tokens = []
            for tok in re.split(r"\s+", at.strip()):
                if tok: tokens.append(tok.split("(")[0])
            for tok in tokens:
                if tok and tok not in body:
                    findings.append(finding("ALLOWED_TOOL_NOT_IN_BODY", f"allowed-tools token '{tok}' never mentioned in SKILL.md body (decidable subset only)", "SKILL.md"))
            # referenced tools: snake_case identifiers in references not in body
            ref_tools = set()
            if refs.is_dir():
                for rp in sorted(refs.rglob("*.md")):
                    for m in re.finditer(r"`([a-z][a-z0-9]+(?:_[a-z0-9]+)+)`", rp.read_text(encoding="utf-8", errors="replace")):
                        ref_tools.add(m.group(1))
            for t in sorted(ref_tools):
                if t not in body:
                    findings.append(finding("REFERENCED_TOOL_NOT_IN_BODY", f"referenced tool '{t}' in references/ never mentioned in SKILL.md body (decidable subset only)", "references/"))
    if 'status_override' in locals() and status_override:
        # still surface probe findings; status is NOT-APPLICABLE only if no other real findings beyond NO_EVALS/probes info
        real = [x for x in findings if x["code"] not in ("NO_EVALS",) and x.get("severity") not in ("info",)]
        return (status_override if not real else status_from(findings)), findings
    return status_from(findings), findings

# ---------- registry ----------
def listing_counts(cfg):
    root = repo_root(); out = {}
    for name in cfg.get("listing_files", []):
        p = root/name
        if not p.is_file(): continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        m = re.findall(r"(\d+)\s+skills\b", txt)
        out[name] = [int(x) for x in m]
    return out
def registry_diff(cfg):
    findings = []; actual = list_skills(cfg); actual_set = set(actual)
    counts = listing_counts(cfg)
    for fname, vals in counts.items():
        for v in vals:
            if v != len(actual):
                findings.append(finding("LISTING_COUNT_DRIFT", f"{fname} says {v} skills, actual {len(actual)}", fname))
    reg = None; reg_path = None
    for cand in cfg.get("registry_candidates", []):
        p = Path(cand).expanduser()
        if p.is_file():
            reg_path = str(p); reg = load_json(p, None); break
    if reg is None:
        findings.append(finding("REGISTRY_NOT_FOUND", f"no registry found at candidates {cfg.get('registry_candidates')}", "", severity="blocked"))
        return findings, {"actual_count": len(actual), "registry_path": None, "unregistered": [], "missing_on_disk": [], "renames": []}
    skills_map = reg.get("skills", {}) if isinstance(reg, dict) else {}
    unregistered = []; renames = []
    for s in actual:
        entry = None
        # registry keyed by dir
        if s in skills_map: entry = skills_map[s]
        else:
            for v in skills_map.values():
                if isinstance(v, dict) and v.get("dir")==s: entry=v; break
        if entry is None:
            unregistered.append(s)
            findings.append(finding("PUBLISHED_UNREGISTERED", f"published skill '{s}' has no registry entry", f"skills/{s}"))
        else:
            # compare name
            fm_name = None
            sf = skill_path(cfg,s)/"SKILL.md"
            if sf.is_file():
                fm,_,err = parse_frontmatter(sf.read_text(encoding="utf-8", errors="replace"))
                if not err: fm_name = fm.get("name")
            if entry.get("name") and fm_name and entry["name"] != fm_name:
                renames.append({"skill": s, "registry_name": entry["name"], "frontmatter_name": fm_name})
                findings.append(finding("REGISTRY_NAME_DRIFT", f"registry name '{entry['name']}' != frontmatter name '{fm_name}' (report only, never auto-fix)", f"skills/{s}"))
    missing = []
    for key, v in skills_map.items():
        dname = v.get("dir", key) if isinstance(v, dict) else key
        if dname not in actual_set:
            missing.append(dname)
            findings.append(finding("REGISTRY_DIR_NOT_PUBLISHED", f"registry dir '{dname}' not published in this repo (informational: withheld/tabled skills are legitimately unpublished)", "", severity="info"))
    return findings, {"actual_count": len(actual), "registry_path": reg_path, "registry_entries": len(skills_map), "unregistered": unregistered, "missing_on_disk": missing, "renames": renames, "listing_counts": counts}

def registry_run(cfg, skill, write):
    findings, info = registry_diff(cfg)
    if skill and skill != "--all":
        findings = [f for f in findings if skill in f.get("location","") or skill in f.get("detail","") or f["code"] in ("LISTING_COUNT_DRIFT","REGISTRY_NOT_FOUND")]
        info = {**info, "skill_filter": skill}
    if write:
        # sync listing counts only
        root = repo_root(); actual = len(list_skills(cfg))
        for fname, vals in (info.get("listing_counts") or {}).items():
            p = root/fname
            if p.is_file():
                txt = p.read_text(encoding="utf-8")
                new = re.sub(r"\d+(\s+skills\b)", f"{actual}\\1", txt)
                if new != txt: p.write_text(new, encoding="utf-8")
        reports = maint_dir()/"reports"; reports.mkdir(parents=True, exist_ok=True)
        proposals = [{"dir": s, "name": s, "proposed_action": "add to skill-trust registry via registry flow; skill_maint does not allocate SK- ids"} for s in info.get("unregistered",[])]
        (reports/"registry-proposals.json").write_text(json.dumps({"tool": VERSION, "run_at": now_iso(), "proposals": proposals}, indent=2)+"\n", encoding="utf-8")
    return findings, info

# ---------- tools ----------
def load_manifest():
    return load_json(maint_dir()/"tool-versions.json", {}) or {}
def tools_for_skill(cfg, skill, write_drafts=True):
    manifest = load_manifest()
    tools_map = manifest.get("tools", manifest) if isinstance(manifest, dict) else {}
    findings = []; mentions = []
    d = skill_path(cfg, skill)
    files = []
    if (d/"SKILL.md").is_file(): files.append(d/"SKILL.md")
    refs = d/"references"
    if refs.is_dir(): files += sorted(refs.rglob("*.md"))
    for tool, meta in tools_map.items():
        if not isinstance(meta, dict): continue
        patterns = meta.get("patterns") or [tool]
        current = meta.get("current_version","")
        for path in files:
            rel = str(path.relative_to(d))
            for idx, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(),1):
                if any(re.search(re.escape(pat), line, re.I) or re.search(pat, line, re.I) for pat in patterns):
                    for vm in VERSION_RE.finditer(line):
                        v = vm.group(0)
                        # avoid counting unrelated numbers on same line for date-versioned tools: only if tool pattern context
                        mentions.append({"tool": tool, "version": v, "location": f"{rel}:{idx}", "line": line.strip()})
                        if current and v != current:
                            # only stale if v looks like a version for this tool: date tools compare dates, semver compare strings
                            findings.append(finding("TOOL_VERSION_MENTION_DIFFERS", f"{tool} mention {v} at {rel}:{idx} differs from manifest current {current} (verify whether this mention is a pin for that tool)", f"{rel}:{idx}"))
    # draft on stale/differing
    if findings and write_drafts:
        drafts = maint_dir()/"reports"/"drafts"; drafts.mkdir(parents=True, exist_ok=True)
        lines = [f"# Draft tool update for {skill}", "", f"Generated by {VERSION} at {now_iso()}", ""]
        for fnd in findings: lines.append(f"- {fnd['location']}: {fnd['detail']}")
        lines += ["", "Exact mention lines:", ""]
        for m in mentions:
            if any(m["version"] in fnd["detail"] for fnd in findings):
                lines.append(f"- {m['location']}: {m['line']}")
        (drafts/f"{skill}-tools.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    return findings, mentions

def tools_refresh(cfg):
    manifest = load_manifest()
    tools_map = manifest.get("tools", manifest) if isinstance(manifest, dict) else {}
    findings = []
    for tool, meta in tools_map.items():
        if not isinstance(meta, dict): continue
        url = meta.get("source_url","")
        if not url or "api.github.com" not in url and "registry.npmjs.org" not in url and "crates.io" not in url:
            # still try generic fetch if url present
            if not url: continue
        try:
            data = fetch_url(url, cfg)
            j = json.loads(data.decode("utf-8", errors="replace"))
            version = None; released = None
            if isinstance(j, dict):
                version = j.get("tag_name") or j.get("version") or (j.get("crate") or {}).get("max_version") or (j.get("info") or {}).get("version")
                released = j.get("published_at") or j.get("created_at")
                if version and version.startswith("v"): version = version[1:]
            if version:
                meta["current_version"] = version
                if released: meta["released"] = released
                meta["checked_at"] = today()
            else:
                findings.append(finding("TOOL_REFRESH_NO_VERSION", f"{tool}: no version field found at {url}", url, severity="blocked"))
        except Exception as e:
            findings.append(finding("TOOL_REFRESH_BLOCKED", f"{tool}: fetch failed for {url}: {e}", url, severity="blocked"))
    if not any(f.get("severity")=="blocked" for f in findings):
        (maint_dir()/"tool-versions.json").write_text(json.dumps(manifest, indent=2)+"\n", encoding="utf-8")
    elif findings:
        # still write successful updates, but record blocked
        (maint_dir()/"tool-versions.json").write_text(json.dumps(manifest, indent=2)+"\n", encoding="utf-8")
    return findings

# ---------- docs ----------
def load_doc_sources():
    return load_json(maint_dir()/"doc-sources.json", {}) or {}
def docs_run(cfg, skill, record=False):
    sources = load_doc_sources()
    entries_map = sources.get("skills", sources) if isinstance(sources, dict) else {}
    findings = []
    skills_to_run = [skill] if skill else []
    for s in skills_to_run:
        entries = entries_map.get(s, [])
        if not entries:
            findings.append(finding("DOCS_NOT_SEEDED", f"skill '{s}' has no entries in doc-sources.json", "doc-sources.json", severity="info"))
            return "NOT-APPLICABLE", findings
        for ent in entries:
            url = ent.get("url","")
            try:
                data = fetch_url(url, cfg)
            except Exception as e:
                findings.append(finding("DOC_FETCH_BLOCKED", f"fetch failed for {url}: {e}", url, severity="blocked")); continue
            h = hashlib.sha256(data).hexdigest()
            if record:
                ent["recorded_sha256"] = h; ent["recorded_at"] = today()
            elif ent.get("recorded_sha256") and h != ent["recorded_sha256"]:
                findings.append(finding("DOC_DRIFT", f"{url} sha256 {h} != recorded {ent['recorded_sha256']}", url))
                # draft with headings
                text = data.decode("utf-8", errors="replace")
                headings = [ln.strip() for ln in text.splitlines() if ln.strip().startswith("#")][:50]
                drafts = maint_dir()/"reports"/"drafts"; drafts.mkdir(parents=True, exist_ok=True)
                (drafts/f"{s}-docs.md").write_text(f"# Draft doc drift for {s}\n\nGenerated by {VERSION} at {now_iso()}\n\n- URL: {url}\n- New sha256: {h}\n- Recorded: {ent.get('recorded_sha256')}\n\n## Headings in fetched content\n\n" + "\n".join(f"- {h_}" for h_ in headings) + "\n", encoding="utf-8")
            elif not ent.get("recorded_sha256"):
                findings.append(finding("DOC_NO_BASELINE", f"{url} has no recorded_sha256; run docs --record", url))
    if record:
        # persist
        out = sources
        (maint_dir()/"doc-sources.json").write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")
    if any(f.get("severity")=="blocked" for f in findings): return "BLOCKED", findings
    return status_from(findings), findings

# ---------- CLI ----------
def emit(obj, as_json):
    if as_json: print(json.dumps(obj, indent=2))
    else:
        # human summary
        if isinstance(obj, dict):
            for k,v in obj.items(): print(f"{k}: {v}")

def main(argv=None):
    ap = argparse.ArgumentParser(prog="skill_maint")
    ap.add_argument("--json", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("check","eval","registry","tools","docs"):
        p = sub.add_parser(name)
        p.add_argument("skill", nargs="?", default=None)
        p.add_argument("--all", action="store_true", dest="all_")
        p.add_argument("--json", action="store_true")
        p.add_argument("--write", action="store_true")
        p.add_argument("--refresh", action="store_true")
        p.add_argument("--record", nargs="?", const=True, default=None, help="for docs: skill name to record, or use positional")
    args = ap.parse_args(argv)
    as_json = args.json
    cfg = load_config()
    try:
        if args.cmd == "check":
            if args.all_ or args.skill == "--all" or (not args.skill):
                if not args.skill and not args.all_:
                    print("usage: check <skill|--all>", file=sys.stderr); return 2
                skills = list_skills(cfg); all_findings = {}; counts = {}
                for s in skills:
                    fs = check_skill(cfg, s)
                    if fs: all_findings[s] = fs
                    for f in fs: counts[f["code"]] = counts.get(f["code"],0)+1
                summary = {"tool": VERSION, "run_at": now_iso(), "repo": cfg.get("repo"), "total_skills": len(skills), "skills_with_findings": len(all_findings), "finding_counts_by_code": counts, "findings": all_findings}
                reports = maint_dir()/"reports"; reports.mkdir(parents=True, exist_ok=True)
                (reports/"check-sweep.json").write_text(json.dumps(summary, indent=2)+"\n", encoding="utf-8")
                emit(summary, as_json or True)
                return 1 if all_findings else 0
            else:
                fs = check_skill(cfg, args.skill); st = status_from(fs)
                rec = write_record(cfg, args.skill, "check", st, fs)
                emit(rec, as_json or True); return 0 if st=="PASS" else 1
        elif args.cmd == "eval":
            if not args.skill: print("usage: eval <skill>", file=sys.stderr); return 2
            st, fs = eval_skill(cfg, args.skill)
            rec = write_record(cfg, args.skill, "eval", st, fs)
            emit(rec, as_json or True); return 0 if st in ("PASS","NOT-APPLICABLE") and not any(f.get("severity") in ("review","finding") for f in fs) else (0 if st=="PASS" else 1)
        elif args.cmd == "registry":
            is_all = args.all_ or not args.skill
            fs, info = registry_run(cfg, None if is_all else args.skill, args.write)
            st = status_from(fs)
            summary = {"tool": VERSION, "run_at": now_iso(), "repo": cfg.get("repo"), "status": st, "info": info, "findings": fs}
            reports = maint_dir()/"reports"; reports.mkdir(parents=True, exist_ok=True)
            (reports/"registry-sweep.json").write_text(json.dumps(summary, indent=2)+"\n", encoding="utf-8")
            if not is_all:
                write_record(cfg, args.skill, "registry", st, fs)
            emit(summary, as_json or True); return 0 if st=="PASS" else 1
        elif args.cmd == "tools":
            if args.refresh:
                fs = tools_refresh(cfg)
                st = "BLOCKED" if any(f.get("severity")=="blocked" for f in fs) else "PASS"
                emit({"tool": VERSION, "status": st, "findings": fs}, as_json or True); return 0 if st=="PASS" else 1
            if args.all_ or not args.skill:
                skills = list_skills(cfg); allf = {}
                for s in skills:
                    fs,_ = tools_for_skill(cfg, s, write_drafts=False)
                    if fs: allf[s]=fs
                # drafts only for skills with findings would flood; sweep writes summary only
                summary = {"tool": VERSION, "run_at": now_iso(), "total_skills": len(skills), "skills_with_findings": len(allf), "findings": allf}
                (maint_dir()/"reports"/"tools-sweep.json").write_text(json.dumps(summary, indent=2)+"\n", encoding="utf-8")
                emit(summary, as_json or True); return 1 if allf else 0
            else:
                fs, mentions = tools_for_skill(cfg, args.skill)
                st = status_from(fs)
                rec = write_record(cfg, args.skill, "tools", st, fs)
                emit(rec, as_json or True); return 0 if st=="PASS" else 1
        elif args.cmd == "docs":
            # docs --record <skill>
            record_skill = None
            if args.record:
                record_skill = args.record if isinstance(args.record, str) else args.skill
            if record_skill:
                st, fs = docs_run(cfg, record_skill, record=True)
                rec = write_record(cfg, record_skill, "docs", st, fs)
                emit(rec, as_json or True); return 0 if st in ("PASS","NOT-APPLICABLE") else 1
            if args.all_ or args.skill == "--all":
                sources = load_doc_sources(); entries_map = sources.get("skills", sources)
                all_recs = {}
                any_f = False
                for s in entries_map:
                    st, fs = docs_run(cfg, s, record=False)
                    write_record(cfg, s, "docs", st, fs)
                    all_recs[s] = {"status": st, "findings": fs}
                    if st not in ("PASS","NOT-APPLICABLE"): any_f=True
                emit({"tool": VERSION, "results": all_recs}, as_json or True); return 1 if any_f else 0
            if not args.skill: print("usage: docs <skill|--all> or docs --record <skill>", file=sys.stderr); return 2
            st, fs = docs_run(cfg, args.skill, record=False)
            rec = write_record(cfg, args.skill, "docs", st, fs)
            emit(rec, as_json or True); return 0 if st in ("PASS","NOT-APPLICABLE") else 1
    except FileNotFoundError as e:
        print(f"IO error: {e}", file=sys.stderr); return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
