---
name: home-devices-control
description: >
  Control the user's home equipment and routines, check recorded camera
  events, and confirm each change reached the requested state. Use for
  lights, heating, plugs, scenes, household routines, arrival and
  departure automation, and questions about what a home camera recorded.
metadata:
  domain: business-ops
  content_label: sensitive-data, privileged-ops
---

# Home Control

## Host contract

This skill is model-agnostic: it runs on any host model that supplies the capabilities and bindings below. A binding is an adapter point — a role the host fills with its own service or tool; roles are named generically, never by product.

Assumed capabilities:
- Resolving which home, room, and item the user means before acting
- Reading current state before changing it, and verifying state after a change
- Reasoning about timing, timezones, and presence-based triggers

Bindings:
- **Home equipment control** (required): lists the homes, rooms, and controllable items available, describes the controls each one supports, reads current state, and applies an explicit target state. Use only the controls it advertises; never invent an endpoint or command.
- **Paired-device commands** (optional): for equipment paired directly with the host, lists what is paired and describes and invokes only its advertised commands, including setting a presence trigger on the user's handset.
- **Scheduler** (optional): creates and updates timed routines in the user's timezone.
- **Camera record store** (optional): recorded events and saved images from the user's home cameras, for answering questions about the past.

Approval discipline: a routine change the user asks for (a light, a scene, a temperature) proceeds on their request. Anything affecting security or safety — arming a system, unlocking an entry, sounding an alarm — is the user's own step in the manufacturer's own app unless they explicitly direct otherwise here. Creating or changing a standing routine or a presence trigger needs the user's explicit agreement to its terms.

## Provenance

Re-authored 2026-12-17 by pass records/ from the platform-bundled skill `home-control`, method-only: the workflow, checks, and gates were restated in project form and no source text was copied. Platform bindings in the source were replaced by the adapter points in the host contract. Audit entry: AUDIT.md `home-control` in the task programme home (the authoring machine `records/`).

## Identify what to control

- Find the intended home, room, and item, and the state the user wants. Similar names can refer to different items, so resolve any ambiguity before acting — ask rather than guess when two candidates fit.
- Read the current state and the controls the item supports before changing anything. A connected account does not prove a particular item is reachable right now.
- For equipment paired directly with the host, list what is paired first, read the commands it advertises, and use only those advertised commands.

## Act and confirm

- Set an explicit target state instead of toggling, especially when a retry is possible: a toggle sent twice silently undoes the user's intent, an explicit state does not.
- Respect the limits the user set and any safety condition that applies to the item.
- After a timeout or an uncertain result, read the state before sending the command again. A queued or accepted request is not a confirmed physical change.
- Confirm back to the user only the state you verified, and name plainly any part of the request that did not take effect.

## Routines and presence triggers

- Schedule a timed routine through the scheduler binding, in the user's timezone. Update an existing routine instead of adding a duplicate of it.
- For an action when the user arrives or leaves, set the presence trigger on their handset through the paired-device binding, and confirm the trigger's terms back to them.

## Camera questions

- For camera questions, read the recorded events or saved images and show what they contain.
- Be clear about the limit: past events and saved images are not live monitoring, and they are not proof the home is safe right now.
- Point the user to the manufacturer's own app for what the available bindings cannot do, such as a live camera view, and say which step remains theirs.

## When something stays unreachable

- If the user runs a home-automation hub, its single interface can often control many brands through one adapter instead of one per manufacturer; suggest that route when per-brand coverage is the blocker.
- When an item stays unreachable, explain the unfinished action and the physical control the user can use themselves.
- Before trying another route, check whether an earlier command actually completed, so you do not double-apply a change that already took effect.

## Habits that prevent wrong-house errors

- When several homes or similarly named rooms exist, state the home and room you resolved before applying the change.
- Prefer the smallest change that satisfies the request: adjust the named item, not a whole zone or scene, unless the user asked for the wider change.
- For a scene or routine affecting several items at once, report which items confirmed and which did not, item by item, rather than reporting the scene as simply done.
- Record nothing about the household's occupancy patterns beyond what the user's own routines already state.

## Guardrails

- Preconditions: the intended home, room, and item are resolved unambiguously, and its current state and supported controls are read before any change.
- Forbidden: toggling where an explicit target state is possible; inventing an endpoint or command the binding does not advertise; re-sending a command after a timeout before re-reading state; reporting a scene as done when only some items confirmed.
- Stop conditions: two candidates fit and the user has not resolved them, or an item stays unreachable — stop, name the unfinished action and the physical control the user can use themselves.
- user-escalation: anything affecting security or safety (arming a system, unlocking an entry, sounding an alarm) is the user's own step in the manufacturer's app unless they explicitly direct otherwise here; a standing routine or presence trigger needs their explicit agreement to its terms.

## Outputs

- Artefacts: the applied change at its explicit target state, per-item confirmation for scenes and routines, camera answers drawn from recorded events or saved images, and timed or presence routines set on their bindings.
- Homes: the user's home through its control bindings; nothing about the household's occupancy patterns is recorded beyond what the user's own routines already state.
- Formats: state reported as verified after the change (read back, not as requested); a scene or routine reported item by item — which items confirmed and which did not.
- Verification: current state and supported controls read before acting, state re-read after a timeout or uncertain result before any retry, and confirmation given only for the state actually verified.
- Failure output: the named item and the part of the request that did not take effect, with the physical control the user can use themselves — never a queued request reported as a confirmed change.
