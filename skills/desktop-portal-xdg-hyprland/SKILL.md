---
name: desktop-portal-xdg-hyprland
description: >-
  Diagnose and configure XDG desktop portals on the project's Wayland-first
  primo setup (Hyprland compositor, xdg-desktop-portal-hyprland preferred with
  the GTK backend as fallback): portals.conf backend selection, D-Bus
  activation environment, FileChooser / ScreenCast / Camera / Screenshot /
  GlobalShortcuts / Settings interfaces, PipeWire handoff, and Flatpak-style
  permission flows. Use when an project app gets no file dialog, a black or
  cancelled screen share, the wrong camera, or a portal request that times
  out, and when wiring a new project app to a portal instead of direct device
  or filesystem access. The portal consent dialog is a security boundary:
  this skill never teaches bypassing or auto-approving it.
license: MIT
compatibility: >-
  Linux only; primo-class Arch/Wayland hosts. Requires tmux-free shell access
  to the user's own session: systemctl --user, busctl, journalctl --user,
  pacman. Portal backends are read, never installed, by this skill.
metadata:
---

# XDG Desktop Portal on the Project's Hyprland Setup

## Purpose

One job: make portal-mediated desktop services work on primo — and prove
which layer failed when they do not. A portal failure has four possible
homes: the frontend (`xdg-desktop-portal`), the backend that serves the
interface, the D-Bus activation environment the backend inherited, and the
caller's own request (bad token, wrong interface, dialog left unanswered).
Guessing among them wastes hours; this skill separates them mechanically.

**Core principle:** the portal is a consent boundary, not plumbing.
Applications ask; the user grants, per request or per stored permission.
Any "fix" that removes the asking (auto-approve choosers, blanket
filesystem grants, a backend configured to never show a dialog) is a
security regression, not a repair, and is out of scope for this skill.

## The project configuration of record

Read these firsthand before changing anything; do not assume them.

- Compositor: Hyprland. Terminals ghostty and foot; Wayland-first is the
  project UI doctrine (2026-12-09 ruling): project surfaces use the portal
  protocol for OS services (file chooser, sharing) and must work with the
  Hyprland backend, with the same contracts abstracted for Android/Windows
  cross-builds.
- Portal resolution on primo, verified in the 2026-12 gpu-screen-recorder
  diagnosis: `~/.config/xdg-desktop-portal/portals.conf` carries
  `default=hyprland;gtk` under `[preferred]` — the Hyprland backend serves
  first, GTK is the fallback (it serves FileChooser dialogs and Settings
  on this stack).
- Backends present and running in that diagnosis: `xdg-desktop-portal`,
  `xdg-desktop-portal-hyprland`, `xdg-desktop-portal-gtk`, with PipeWire +
  WirePlumber active underneath (ScreenCast and Camera are PipeWire
  handoffs; a portal that "works" while PipeWire is down shares nothing).
- Installed-backend census route: `pacman -Q | grep portal` plus
  `ls /usr/share/xdg-desktop-portal/portals/` — the `.portal` files, not
  package names alone, state which interfaces each backend claims.

## Interfaces the project actually uses

| Interface | Project use | Backend on primo | Notes |
|---|---|---|---|
| FileChooser | Project apps opening/saving files without direct FS access | gtk (fallback) | The dialog *is* the grant; the returned handle is the access. |
| ScreenCast | Screen sharing; `gpu-screen-recorder -w portal` capture | hyprland | Session + restore token; see the cancelled-picker trap below. |
| Camera | Telegram calls via PipeWire | hyprland + PipeWire | Portal grants the stream; device choice happens in PipeWire, see below. |
| Screenshot | Capture tooling | hyprland | One-shot grant, no standing permission. |
| GlobalShortcuts | Compositor-level keybinds for project apps | hyprland | Bindings are per-app and user-approved. |
| Settings | Appearance / color-scheme reads | gtk | Read-only; `org.freedesktop.appearance color-scheme`. |

Anything not in this table (RemoteDesktop, Location, Secret, Background,
DynamicLauncher) is unproven on this stack: name it a gap, do not promise
it from generic portal documentation.

## Diagnosis protocol — in order, first failure owns the report

1. **Name the exact request.** Interface, calling app, and the verbatim
   error or symptom. "Portal is broken" is not a symptom. Record whether
   the caller is native or Flatpak — they live in separate permission and
   data worlds (primo carries both a native `/usr/bin/Telegram` and a
   dormant Flatpak build; state from one says nothing about the other).
2. **Check backend resolution.** Read `portals.conf` (user file first,
   then `/usr/share/xdg-desktop-portal/*-portals.conf`), confirm
   `XDG_CURRENT_DESKTOP` in the *session* environment, and list the
   `.portal` files to confirm a backend claims the failing interface.
3. **Check the services.** `systemctl --user status xdg-desktop-portal`
   and the matching backend unit; `busctl --user introspect
   org.freedesktop.portal.Desktop /org/freedesktop/portal/desktop` to
   read the interface versions actually served.
4. **Check the activation environment.** Backends are D-Bus-activated and
   inherit the activation environment, not your shell's. If
   `WAYLAND_DISPLAY`, `DISPLAY`, or `XDG_CURRENT_DESKTOP` never reached it
   (the compositor must push them with
   `dbus-update-activation-environment --systemd WAYLAND_DISPLAY
   DISPLAY XDG_CURRENT_DESKTOP`), dialogs appear on no screen and
   requests die as timeouts. Fix the environment import, restart the
   portal units, re-test — in that order.
5. **Check PipeWire** for ScreenCast/Camera: `systemctl --user status
   pipewire wireplumber`, then enumerate the real devices. Project trap of
   record: Telegram enumerated cameras with a v4l2loopback virtual device
   ("Droidcam", dead because its phone app was not streaming) as default
   while the real camera sat unselected — the portal and PipeWire were
   healthy; the *device choice* was the failure. An IR camera entry is
   not a webcam. Never report a portal fault until the device list has
   been read.
6. **Only then read the caller's request.** Wrong interface version,
   a restore token from a dead session, or a dialog the user never saw
   are caller/session faults, not stack faults.

## The cancelled-picker trap (project record, 2026-12)

`gpu-screen-recorder -w portal` failed with "desktop portal capture was
canceled by the user" and recorded nothing. Firsthand verification showed
the whole stack healthy. The working explanation: the source-picker
dialog opened where the user was not looking (another workspace/monitor)
and the request timed out — the portal reports that as *cancelled*.
Rules that follow:

- A `cancelled` result is a *report*, not a fact about the user. State
  which of {user declined, dialog unseen, timeout, session restore
  refused} the evidence supports; if none is proven, say so.
- For repeatable captures, use the ScreenCast restore-token flow
  (`persist_mode` + the stored token; gpu-screen-recorder's
  `-restore-portal-session yes`) so the picker is not re-litigated per
  run — with the token stored as the app's own state, never shared.
- Fallback capture that needs no dialog (region/window direct capture)
  is a legitimate alternative route, named as such — not evidence the
  portal route works.

## Configuration changes

- Edit only the user `portals.conf`; per-interface keys
  (`org.freedesktop.impl.portal.ScreenCast=hyprland`, …) beat broad
  `default=` rewrites. One interface per change, re-test that interface.
- After any change: `systemctl --user restart xdg-desktop-portal` (and
  the backend unit if its own config changed), then re-run step 3.
- Flatpak permission flows: inspect with `flatpak permission-show` /
  the permission store before touching overrides; prefer the Documents
  portal and per-file grants over `flatpak override --filesystem=host`.
  A standing broad grant needs the same explicit user ruling as any
  other standing permission — the skill does not grant it.

## Hard rules

- Never configure a backend to skip its dialog (no `chooser_type=none`,
  no auto-approve) — that pattern appears in headless-container tooling
  and is rejected here: on a personal desktop it silently converts every
  app request into a grant.
- Never kill the portal mid-request and report the caller's retry as a
  fix; a restart is a state change, named in the report.
- Never take a version, backend, or interface claim from a listing site
  or a third-party skill: versions come from `busctl` introspection on
  the machine, backend claims from the `.portal` files on the machine.
- Portal questions are answered for the user's own session only; do not
  introspect or reconfigure another user's session bus.

## References

- `references/portal-stack.md` — the layered model, portals.conf format
  and precedence, activation-environment mechanics, with primary-doc
  citations.
- `references/diagnosis-recipes.md` — copyable command sequences per
  interface (FileChooser, ScreenCast, Camera, Settings) and the project
  incidents each recipe is drawn from.
