# Portal stack — layered model and configuration

Primary sources (read 2026-12-30):

- XDG Desktop Portal documentation, portals.conf manual page —
  https://flatpak.github.io/xdg-desktop-portal/docs/portals.conf.html
  (file format, search order, `[preferred]` section, per-interface keys,
  desktop-specific `DESKTOP-portals.conf` naming from `XDG_CURRENT_DESKTOP`).
- XDG Desktop Portal documentation, Building & Running —
  https://flatpak.github.io/xdg-desktop-portal/docs/building-and-running.html
  (the frontend is a user session service started on demand by D-Bus
  activation; backends likewise; `--replace` semantics for development).

## Layers

1. **Caller** — links libportal, a toolkit (GTK/Qt), or speaks D-Bus to
   `org.freedesktop.portal.Desktop` directly. Owns the request object and
   the response signal handling.
2. **Frontend** — `xdg-desktop-portal`. Owns the well-known name, applies
   `portals.conf` resolution, enforces the request lifecycle, and holds
   the permission store for Flatpak-style grants.
3. **Backend** (`org.freedesktop.impl.portal.*`) — one process per
   implementation (hyprland, gtk, wlr, gnome, kde…). Claims interfaces via
   its `.portal` file in `/usr/share/xdg-desktop-portal/portals/`:
   `Interfaces=` is the claim of record.
4. **Compositor / session services** — the backend asks the compositor
   for surfaces (screencast) and PipeWire for streams. A backend cannot
   serve ScreenCast without both.

## portals.conf mechanics

- Search order (per the manual): `$XDG_CONFIG_HOME/xdg-desktop-portal/`,
  then config dirs, then data dirs — user file wins. Desktop-specific
  files (`hyprland-portals.conf`) are selected by the case-folded
  `XDG_CURRENT_DESKTOP`; a wrong or unset value silently selects the
  generic/default configuration, which is why step 2 of the diagnosis
  protocol reads the session environment, not the file alone.
- `[preferred]` keys: `default=` (ordered `;`-separated backend list or
  `none`) and one key per interface
  (`org.freedesktop.impl.portal.<Interface>=<backend>`). Per-interface
  keys are the surgical tool; `default=` is the blunt one.
- Project file of record: primo `~/.config/xdg-desktop-portal/portals.conf`,
  `default=hyprland;gtk` (verified firsthand in the 2026-12 portal
  diagnosis recorded in hatch `~/memory/`).

## Activation environment

D-Bus-activated services inherit the *activation environment*, seeded at
session start and updated only by `dbus-update-activation-environment`.
A compositor started from a tty or a display manager that does not import
`WAYLAND_DISPLAY` / `DISPLAY` / `XDG_CURRENT_DESKTOP` leaves backends
unable to open dialogs or connect to the compositor socket. Symptom
signature: requests time out with no dialog and no backend crash in the
journal. Cure: import in the compositor's startup, restart the user
portal units, re-test. Restarting the portal alone, without fixing the
import, reproduces the fault at next login.
