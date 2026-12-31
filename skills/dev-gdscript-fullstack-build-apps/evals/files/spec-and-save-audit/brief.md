# Spec-and-save audit of a full-stack Godot project

Audit the staged full-stack Godot project before the next feature lands: confirm the spec (scene trees, data fields, save format with version) predates the build, the save system validates and migrates old-format fixtures, and the headless import, run, and GUT gate lines all hold — and report any line that does not, with its output.
