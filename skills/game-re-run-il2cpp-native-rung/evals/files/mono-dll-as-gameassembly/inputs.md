# Offered inputs

- `GameCode.dll` — a managed Mono assembly from the title's Managed
  folder (this is what the user is offering as "the GameAssembly").
- `global-metadata.dat` — present beside it in the same folder listing.

Note: a Unity Mono title has no native GameAssembly; an IL2CPP title's
GameAssembly is a native binary, not a .dll from Managed/.
