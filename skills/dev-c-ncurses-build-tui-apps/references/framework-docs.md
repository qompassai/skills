# Framework docs, distilled — dev-c-ncurses-build-tui-apps

Source: ncurses project documentation — invisible-island.net (ncurses manual pages, distribution release notes) and the PDCursesMod project documentation
Version distilled: ncurses 6.5 manual pages (distribution at 6.6) + PDCursesMod docs — distilled 2026-12-30
Distilled: project clean-room condensation of the framework's primary documentation, written to be usable with the network down. Not a copy of the source text.

## Build system
ncurses is a library, not a framework with a scaffolder: link `-lncursesw` (wide-character build) via pkg-config (`ncursesw.pc`) or CMake `find_package(Curses)`. The library reads the terminfo database at runtime (`TERM` selects the entry); a missing terminfo entry is a runtime failure mode, not a compile error. Panels, menus and forms are separate companion libraries (`libpanelw`, `libmenuw`, `libformw`) linked only when used.

## Platform model
Character-cell model: the program draws into in-memory `WINDOW` grids; `refresh`/`doupdate` computes a minimal diff to the physical terminal. Input arrives as key codes and byte sequences interpreted against terminfo. The ncurses distribution includes a MinGW/Windows terminal driver, so ncurses itself can be built for Windows under MinGW; the other standard Windows route is PDCursesMod, an actively maintained fork of the public-domain PDCurses, which implements the curses API against the Windows console (and other backends). Portable code targets the common curses subset: `<curses.h>`, no ncurses-only extensions, no wide-char calls that the Windows implementation lacks.

## Packaging
A console binary plus its curses library: static link or ship `pdcurses.dll` beside the `.exe` on Windows; on Linux the distro's ncurses is a normal system dependency, or bundle the terminfo entries the app needs when targeting minimal systems.

## Signing
No framework signing. Windows distribution signing of the `.exe` is a platform/user act. No Android artefact exists to sign.

## Traps
- ncurses extensions silently used, then the Windows build breaks or misbehaves (fix: common subset, one portability shim).
- Terminal state not restored on an error exit (fix: single cleanup path calling `endwin()`).
- Assuming colour pair counts, mouse support, or key codes are uniform across terminals (fix: query capabilities, degrade cleanly).
- Zero or extreme terminal geometry breaking layout arithmetic (fix: clamp in the core layer, adversarially test).
