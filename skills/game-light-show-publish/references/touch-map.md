# Touch map — game-light-show-publish

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - none named in the bundle text
paths_read:
  - $HOME/.GH/Qompass/LightShow (machine: hatch or primo (mirror trees exist on both))
  - $HOME/app-release.aab (machine: per-machine binding)
  - $HOME/workspace/bin/primo-ssh (machine: hatch or primo (mirror trees exist on both))
  - /tmp/fdroid-ephemeral.jks (machine: unspecified in bundle text)
  - /usr/lib/jvm/java-17-openjdk (machine: unspecified in bundle text)
paths_written:
  - $HOME/workspace/goals/publish-light-show-on-google-play-f-droid-and-windows/files/light-show-publish-gate-audit.md (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/keystores/light-show/google-play-upload.jks (machine: per-machine binding)
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - qompass.ai

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/gates.md, skill-card.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification
