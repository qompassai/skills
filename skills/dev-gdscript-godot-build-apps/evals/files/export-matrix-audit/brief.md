# Export-matrix audit for a Godot release

Audit the staged Godot project's release claim platform by platform: the export templates match the editor version, every claimed platform has its reviewed preset, the Android AAB comes from the Gradle-build preset, no release artefact is debug-signed, and the gate was run on the exported artefacts in a clean folder — and report any cell that does not hold, with its evidence.
