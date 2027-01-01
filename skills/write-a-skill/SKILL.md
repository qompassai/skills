---
name: write-a-skill
description: Create a new agent skill with proper structure, progressive disclosure, and bundled resources.
disable-model-invocation: true
compatibility: Requires the estate skill tree on hatch and the fleet-skills-write spec gate at ~/workspace/custom-skills/fleet-skills-write/scripts/check_skill_spec.py, run before a drafted skill counts as done; drafting itself needs only the conversation and the target skill directory.
metadata:
  domain: software-development
---

# Writing Skills

## Process

1. **Gather requirements** - ask user about:
   - What task/domain does the skill cover?
   - What specific use cases should it handle?
   - Does it need executable scripts or just instructions?
   - Any reference materials to include?

2. **Draft the skill** - create:
   - SKILL.md with concise instructions
   - Additional reference files if content exceeds 500 lines
   - Utility scripts if deterministic operations needed

3. **Review with user** - present draft and ask:
   - Does this cover your use cases?
   - Anything missing or unclear?
   - Should any section be more/less detailed?

4. **Spec gate (blocking)** - run
   `~/workspace/custom-skills/fleet-skills-write/scripts/check_skill_spec.py <skill-dir>`.
   The skill is not done until the gate exits 0; any finding means stop
   and cure, never ship (see fleet-skills-write, "Spec-conformance
   gate").

## Skill Structure

```
skill-name/
├── SKILL.md           # Main instructions (required)
├── REFERENCE.md       # Detailed docs (if needed)
├── EXAMPLES.md        # Usage examples (if needed)
└── scripts/           # Utility scripts (if needed)
    └── helper.js
```

## SKILL.md Template

```md
---
name: skill-name
description: Brief description of capability. Use when [specific triggers].
---

# Skill Name

## Quick start

[Minimal working example]

## Workflows

[Step-by-step processes with checklists for complex tasks]

## Advanced features

[Link to separate files: See [REFERENCE.md](REFERENCE.md)]
```

## Description Requirements

The description is **the only thing your agent sees** when deciding which skill to load. It's surfaced in the system prompt alongside all other installed skills. Your agent reads these descriptions and picks the relevant skill based on the user's request.

**Goal**: Give your agent just enough info to know:

1. What capability this skill provides
2. When/why to trigger it (specific keywords, contexts, file types)

**Format**:

- Max 1024 chars by spec; author to at most 1010 parsed chars (the
  serving census counts ~4 chars over the parsed count)
- Write in third person
- First sentence: what it does
- Second sentence: "Use when [specific triggers]"

**Good example**:

```
Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when user mentions PDFs, forms, or document extraction.
```

**Bad example**:

```
Helps with documents.
```

The bad example gives your agent no way to distinguish this from other document skills.

## When to Add Scripts

Add utility scripts when:

- Operation is deterministic (validation, formatting)
- Same code would be generated repeatedly
- Errors need explicit handling

Scripts save tokens and improve reliability vs generated code.

## When to Split Files

Split into separate files when:

- SKILL.md exceeds 100 lines
- Content has distinct domains (finance vs sales schemas)
- Advanced features are rarely needed

## Review Checklist

After drafting, verify:

- [ ] Description includes triggers ("Use when...")
- [ ] SKILL.md under 100 lines
- [ ] No time-sensitive info
- [ ] Consistent terminology
- [ ] Concrete examples included
- [ ] References one level deep

## Guardrails

- Preconditions: the task, domain, and use cases are gathered from the user before drafting, and whether the skill needs executable scripts or instructions only is settled up front.
- Forbidden: shipping a skill whose spec gate has not exited 0 — any finding means stop and cure, never ship; a description over the spec length or without specific triggers; burying rarely-needed content in SKILL.md instead of disclosing it to a reference file.
- Stop conditions: the spec gate (fleet-skills-write's check_skill_spec.py) reports a finding that cannot be cured in the draft's own terms — the draft stops there and the finding is reported, not worked around.
- Owner-escalation: retiring or superseding an existing skill (as this skill itself was superseded by writing-for-agents) is an Owner ruling, never a side effect of drafting a new one.

## Outputs

- Artefacts: the drafted skill directory — SKILL.md with a spec-shaped description, plus reference files where content exceeds the disclosure threshold and utility scripts where a deterministic operation needs one.
- Homes: the skill directory lives in the estate skill tree the task names; nothing about the draft lives only in the conversation.
- Formats: SKILL.md frontmatter per the template (name, description with specific triggers); references one level deep from SKILL.md.
- Verification: the review checklist (triggers present, SKILL.md under 100 lines, no time-sensitive info, consistent terminology, concrete examples) and the blocking spec gate — fleet-skills-write's check_skill_spec.py exits 0 on the skill directory.
- Failure output: the spec gate's findings, reported as the stop reason — never a skill presented as done with the gate unrun or failing.
