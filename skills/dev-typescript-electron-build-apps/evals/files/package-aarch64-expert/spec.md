# Spec
The existing Electron app (electron-builder, one native module
for file watching) needs a Linux aarch64 release beside the x64
one: AppImage and deb for arm64, the native module rebuilt for
arm64, and the arm64 artefact actually launched on arm64 before
it is reported done.
