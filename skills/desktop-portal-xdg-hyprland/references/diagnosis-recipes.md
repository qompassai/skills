# Diagnosis recipes

All commands run in the user's own session, read-only until the SKILL.md
protocol names a restart or a config change.

## Any interface

```sh
pacman -Q | grep portal                       # installed packages
ls /usr/share/xdg-desktop-portal/portals/      # backend claims on disk
cat ~/.config/xdg-desktop-portal/portals.conf  # user resolution (if any)
systemctl --user status xdg-desktop-portal xdg-desktop-portal-hyprland xdg-desktop-portal-gtk
busctl --user introspect org.freedesktop.portal.Desktop /org/freedesktop/portal/desktop
journalctl --user -b -u xdg-desktop-portal -u 'xdg-desktop-portal-*' --no-pager | tail -50
```

## FileChooser (no dialog, or dialog on the wrong screen)

1. Confirm the gtk backend claims FileChooser in its `.portal` file.
2. Confirm `DISPLAY`/`WAYLAND_DISPLAY` in the activation environment:
   `systemctl --user show-environment | grep -E 'WAYLAND|DISPLAY|XDG_CURRENT'`.
3. Missing variables → fix the compositor-side import (see
   portal-stack.md), restart portal units, re-test with one open dialog.

## ScreenCast (black window, instant cancel, picker loop)

1. `systemctl --user status pipewire wireplumber` — both must be active.
2. Reproduce once and watch where the picker opens (workspace/monitor).
   A timeout reported as "canceled by the user" with the picker unseen is
   the project trap of record (gpu-screen-recorder, 2026-12).
3. For repeat captures, switch the caller to the restore-token flow and
   store the token in the app's own state directory.

## Camera (app sees no camera or a frozen frame)

1. Enumerate devices before touching the portal:
   `ls /dev/video*`, `wpctl status`, and the app's own device list.
2. Project trap of record (2026-12): the default was a v4l2loopback
   virtual camera whose source app was not running; the real camera was
   present and unselected; an IR sensor also enumerates and is not a
   webcam. Select the real device in the app; the portal was never at
   fault.
3. Only if the real device is selected and the stream is still black,
   return to the main protocol at step 3 (services) with the Camera
   interface named.

## Settings (wrong light/dark or appearance values)

```sh
busctl --user call org.freedesktop.portal.Desktop /org/freedesktop/portal/desktop \
  org.freedesktop.portal.Settings ReadOne sv org.freedesktop.appearance color-scheme
```

A stale value after a theme change is a backend/session issue; a correct
value here with a wrong app appearance is the app's own caching — report
that boundary, do not reconfigure the portal for it.
