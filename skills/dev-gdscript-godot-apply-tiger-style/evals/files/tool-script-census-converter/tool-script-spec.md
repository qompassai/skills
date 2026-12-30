# gdcensus spec

Invocation shape: godot --headless --path <project> --script res://tools/gdcensus.gd -- <output-path>
Output: a text census of scenes, scripts and resources in the project, stable enough to diff between runs (per-save random identifiers must not churn the diff). Bad usage (missing output path, unwritable destination) must end the run promptly with a failure, never hang.
