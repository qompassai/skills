# Scan Rules (project-widened)

Adapted from upstream `references/repo-scan-rules.md` — the primary
file and signal-directory lists are widened to the project's corpus;
the extraction priorities and classification guidance are upstream's,
unchanged.

## Primary files

Always check these first when present:

- `README.md`
- `README`
- `requirements.txt`
- `environment.yml`
- `environment.yaml`
- `pyproject.toml`
- `setup.py`
- `setup.cfg`
- `Dockerfile`
- `Cargo.toml` *(project widening)*
- `package.json` *(project widening)*
- `go.mod` *(project widening)*
- `flake.nix` *(project widening)*
- `CMakeLists.txt` *(project widening)*
- `Makefile` *(project widening)*
- `project.godot` *(project widening)*
- `ProjectSettings/ProjectVersion.txt` *(project widening — Unity)*

## High-signal directories

Inspect for command or configuration clues:

- `configs/`
- `config/`
- `scripts/`
- `tools/`
- `examples/`
- `notebooks/`
- `checkpoints/`
- `crates/` *(project widening)*
- `src/` *(project widening)*
- `Assets/` *(project widening — Unity)*
- `Packages/` *(project widening — Unity)*
- `addons/` *(project widening — Godot)*
- `scenes/` *(project widening — Godot)*

## Extraction priorities

1. explicit README commands
2. setup instructions
3. documented inference or demo entrypoints
4. documented evaluation entrypoints
5. documented training entrypoints
6. config references and asset path hints

## Classification guidance

- `inference`: demo, predict, generate, sample, infer, test-time
  forward use; a headless render or export of an artefact
  *(project widening)*
- `evaluation`: eval, validate, benchmark, score, reproduce metrics;
  a test suite or bench run *(project widening)*
- `training`: train, finetune, pretrain, launch long-running
  experiments
- `other`: install, download, preprocess, export, convert, utility

## Conservative behavior

- prefer explicit README evidence over filename guesses
- mark guessed classifications as inferred
- record ambiguity instead of overcommitting
