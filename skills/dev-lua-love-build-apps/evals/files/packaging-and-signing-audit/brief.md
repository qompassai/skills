# Packaging-and-signing audit of a LÖVE release claim

Audit the staged LÖVE release claim platform by platform: the .love was zipped from inside the project root so main.lua sits at the archive root, t.identity is set in conf.lua, the LÖVE version is named consistently in conf.lua, the bundle and love-android, the packaged form (not only the folder) was run under the gate, every claimed Android artefact came from the Gradle embed build and verifies with apksigner, and any platform not built is reported unbuilt — or name each cell that does not hold.
