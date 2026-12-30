# Touch map — mojo-python-interop

Guidance skill for Mojo code that interoperates with Python: calling Python libraries from Mojo via PythonObject, and building Python extension modules in Mojo. It touches only the caller's own Mojo/Python project — no project server, service or fixed path.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - mojo — the Mojo compiler, for extension modules: `mojo build --emit shared-lib` (plus `import mojo.importer` for auto-compilation from Python); no path of record is named in the bundle
  - python3 / CPython — the runtime the Mojo code interoperates with: Python.import_module, Python.evaluate, Python.add_to_path from Mojo, and the CPython side that loads a built extension module
paths_read:
  - the caller's Mojo and Python source files (machine: undetermined — the project the user is building, on the machine they build it on)
  - this bundle's own guidance: $HOME/workspace/custom-skills/mojo-python-interop/SKILL.md and references/project-intake-notes.md (machine: hatch)
paths_written:
  - the caller's project files: Mojo sources using the interop, and built Python extension modules (.so) from `mojo build --emit shared-lib` (machine: undetermined, as above)
processes_services:
  - none (no local unit, process or port; the Python interpreter is embedded/linked in the caller's own build, not a service)
sibling_skills:
  - mojo-syntax (SK-0622) — the bundle directs this skill be used in addition to mojo-syntax for interop work
external_services:
  - none (no external service is contacted; Python libraries are whatever the caller's project imports locally)

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md, references/project-intake-notes.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-09)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: mojo
      provisioned_by: host
      note: Modular toolchain; not in nixpkgs; host install of record
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
    - binary: CPython
      provisioned_by: flake
      flake_attrs: python3
