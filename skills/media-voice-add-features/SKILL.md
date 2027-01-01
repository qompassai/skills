---
name: media-voice-add-features
description: >-
  Build spoken-input and spoken-output capability into an project app
  or product surface: wire dictation (speech-to-text), read-aloud
  (text-to-speech), voice notes, and voice mode into software, on
  project routes, local first. The deliverable is working app
  functionality and a chosen route, not an audio artefact for
  listening. Route table: whisper STT for
  dictation and transcription, Kokoro and Phonon for utility read-aloud,
  Qwen3-TTS through torori for locked character voices (Aria discipline),
  the spoken-audio surface for conversational voice notes. The Grok
  realtime leg from the source plugin is carried as a designed,
  unverified route — the project holds no xAI API key of record — and
  realtime duplex, streaming STT, and diarization are named gaps, never
  back-filled with a paid signup. Use when adding dictation,
  transcription, read-aloud, narration, or voice output, or when
  choosing a voice route. Trigger keywords: dictation, transcribe, STT,
  read aloud, TTS, voice mode, narration, voice route.
metadata:
  category: audio-voice
  domain: art-and-media
compatibility: Requires the project voice routes on primo — the whisper transcription lane, Kokoro-82M (ONNX, CPU) for utility read-aloud, and torori/Qwen3-TTS for locked character voices; the Grok realtime leg stays designed-unverified until the user provisions a console.x.ai key, and no paid voice signup substitutes for a named gap.
---

# Voice Features — project routes, local first

Add dictation, read-aloud, or voice output to an project app or surface.
Every capability below names its route and its state. A capability with
no verified route is a **named gap** (§5): it is never silently dropped
and never back-filled with a new paid signup.

Provenance: adapted 2026-12-17 from `grok-voice` (Eric Zakariasson,
MIT, cursor/plugins) under the user's ruling of the same day. The
source's four skills (`add-voice`, `add-dictation`, `add-read-aloud`,
`debug-voice`) are built entirely on xAI's hosted voice APIs
(api.x.ai STT/TTS/realtime, Bearer `XAI_API_KEY`). The procedures and
UX discipline are kept; the hosted APIs are replaced by the project
routes below. The debug loop lives in the sibling skill
`media-voice-debug`.

## 1. Route table

| Capability | Project route | State |
| --- | --- | --- |
| Dictation, transcription of files/recordings | whisper lane on primo (`media-transcription-transcribe`) | LIVE — route of record |
| Read-aloud, narration, utility voice | Kokoro-82M (Apache-2.0, ONNX on primo, CPU) | LIVE — fixed preset voices only |
| Embedded / system voice (barks, prompts, readout) | Phonon-31m (Apache-2.0, Rust `ptts`, CPU) | LIVE — fixed catalog voices only |
| Character voice (designed + locked) | Qwen3-TTS via torori: VoiceDesign anchor, Base conditioning on the locked reference | CODE OF RECORD — verify the primo seat before a production run (seat restoration in flight at last check, 2026-12-17) |
| Conversational voice notes (agent → user) | spoken-audio surface (`spoken_audio` skill; `/opt/hatch/bin/tts` on hatch) | LIVE — files/voice notes, not duplex |
| Realtime speech-to-speech voice mode | Grok leg (§4) | DESIGNED-UNVERIFIED — no route of record |
| Streaming/interim STT, live captions | — | GAP G-2 |
| Speaker diarization | — | GAP G-3 |

Discipline that binds every route:

- **Local first.** A hosted route is used only where the table says no
  local route covers the capability, and only when its state is LIVE.
- **Character voice is Aria discipline** (`game-nsfw-voice-build-voice-pipeline`):
  synthetic anchors only, identity locked at the anchor, admission by
  the user's ear. No route in this skill clones a real person's voice.
- **Audio is files.** Nothing is played aloud on any device unless the
  user presses play or authorizes playback.
- **Keys never travel.** No API key in a client bundle, a chat message,
  or a log. (The source skills repeat this rule for xAI; it is project
  law for every provider.)
- **Chatterbox is not an project route** — rejected at the torori §8
  ear gate; it stays out unless the user reopens it. Do not propose
  it as a fallback.

## 2. Add dictation (speech → text)

Source procedure kept, engine substituted: the source wires a mic
button or file transcription to Grok STT (batch `POST /v1/stt`,
streaming `wss://api.x.ai/v1/stt`, word timestamps, diarization,
subtitles). The project path is the whisper lane.

1. **Map the surface.** Where the mic button or upload lives, where
   the text lands (insert at cursor vs replace), and whether the input
   is a live mic, a recording, or an existing file/URL.
2. **Batch is the default** (the source's default too): record or take
   the file, transcribe whole, insert the text. One request, no
   socket, nothing leaves the project.
3. **Run the whisper lane** per `media-transcription-transcribe`: bounded
   chunks for long media, resume without restarting. On primo, torch
   enumerates the A6000 as `cuda:0` — target it with
   `CUDA_VISIBLE_DEVICES=0` and verify with a device-name probe, never
   by nvidia-smi index (TOOLS.md trap).
4. **Timestamps and subtitles** come from whisper's segment/word
   timing: emit WebVTT/SRT from the same pass when the surface needs
   captions; do not re-run transcription to get them.
5. **Interim text while speaking is GAP G-2.** If the UX truly needs
   live captions, say so in the work record as an unmet requirement —
   do not wire the Grok streaming relay as if it were live (§4), and
   do not substitute a hosted STT signup.
6. **Diarization is GAP G-3.** For meeting-shaped input, the project
   answer today is one transcript, speakers unseparated; offer the
   `meeting_follow_up` skill's structure on top of the plain
   transcript rather than a diarized feed we do not have.
7. **Smoke:** transcribe a short known recording; check the text
   against the source by eye, check timestamps land inside the audio,
   and confirm no audio or transcript left the project.

Icon convention (from the source, kept): the **microphone icon is
dictation**. Waveform is voice mode, speaker is read-aloud; never
borrow one for another.

## 3. Add read-aloud (text → speech)

Source procedure kept: the source wires a speaker button on replies to
Grok TTS (batch `POST /v1/tts`, streaming relay, built-in voices,
speech tags, word timestamps). The project path is local synthesis to
files.

1. **Map the surface.** Where messages render, where per-message
   actions live, how the text stream ends. Render the speaker control
   only once the text is final — never speak a partial reply.
2. **Pick the engine by job, from the table:**
   - Utility read-aloud / narration scratch: **Kokoro** (fast, CPU,
     fixed voices; it cannot condition on a reference, so it is never
     a character voice).
   - Embedded/system voice in a shipped build: **Phonon** (small,
     streaming, Rust-native, publish-clear; fixed catalog only).
   - A named character speaking: **Qwen3-TTS via torori**, only with
     an admitted anchor (`game-nsfw-voice-build-voice-pipeline`); an unadmitted voice
     is a fresh admission, not a setting.
   - A voice note to the user from the agent: the **spoken-audio
     surface**, not an app engine.
3. **Prepare the text** (the source's text-prep rules, kept verbatim
   in effect): speak prose, not markup — headings to text, links to
   link text, fenced blocks to a spoken omission line, tables to one
   sentence per row. Keep punctuation; it drives pacing. Strip
   delivery-steering tags that arrive inside content text; citations
   and bracketed notes survive.
4. **Chunk and cache.** Split long text on paragraph, then sentence,
   then word boundaries; synthesize in order; cache by
   hash(text + voice + language + speed) — the same reply is replayed
   often. Kokoro's ONNX pack quirk is project record: the voice pack
   ships raw float32 `.bin` where the build expects a pickled dict —
   if a Kokoro run fails at voice load, check that first
   (`media-voice-debug` carries the row).
5. **One utterance at a time** in any player UI: starting a new one
   stops the current one. Auto-speak is opt-in, off by default, and
   only after a user gesture.
6. **Smoke:** synthesize one short line file-only, verify duration and
   format, and confirm the file — not a speaker — is what was
   produced. The user's ear admits voices and batches (Tier 3);
   intelligibility QC is ASR round-trip where the lane defines it
   (`game-nsfw-voice-build-voice-pipeline`).

## 4. The Grok leg — designed, unverified

The source's centre of gravity is realtime speech-to-speech
(`wss://api.x.ai/v1/realtime?model=grok-voice-latest`, ephemeral
client secrets, server VAD, duplex PCM with barge-in). The project
cannot run it today, and this skill does not pretend otherwise:

- **What the project actually holds** (verified 2026-12-17): Azoth is
  xAI's hosted **Grok Bot agent product** — the user's consumer
  account in the Grok app. It is not a developer-console/API account;
  the account established no `XAI_API_KEY` and no API credits (record
  of 2026-10-12, re-confirmed 2026-11-02). Azoth is an agent, not an
  API backend: it cannot serve STT/TTS/realtime calls for an app.
  Its channel is also dormant — the tailnet peer `grok-bot`
  (100.126.7.93) was offline, last seen 16 days before the check, and
  the recorded primo comms files (`~/grok-inbox.md`,
  `~/grok-status.md`, `~/grok-reports/`) were absent at their recorded
  paths. Even the manual scout route needs the user's doorbell in
  the Grok app before anything moves.
- **What exists but is unverified:** a primo `pass` entry named
  `api/xai` (name verified; value never read by this lane) and a rose
  provider definition that references `XAI_API_KEY`. Neither
  establishes a live, credited console.x.ai key.
- **The design, kept ready:** if the user provisions or verifies a
  console.x.ai key (his act — key creation and any credit purchase are
  never the lane's), the source's wiring applies as written in
  `grok-voice` (cursor/plugins, MIT): server-held key, ephemeral
  tokens for browser/mobile clients, one `AudioContext` per session
  created inside the user gesture, ~150 ms playback lead, barge-in on
  `speech_started`, transcript rows created on commit and filled on
  update, and `/debug-voice` instrumentation before the first human
  test (project form: `media-voice-debug`). Until that act, every
  artefact built from this section is labelled DESIGNED-UNVERIFIED.
- **Azoth's own boundary stands:** it holds a no-adult-content line
  and approval-gated action review. Nothing in this skill routes
  around either.

## 5. Named gaps

- **G-1 — Realtime duplex voice mode.** No local route of record;
  Grok leg designed-unverified (§4). Queued-not-live, not a route:
  the rose audio-serving amendment (2026-11-17) queues llama.cpp
  audio models into rose (ZONOS3-Mini TTS, Higgs Audio v3 STT,
  VibeVoice-ASR); its landing is unverified, so it changes nothing
  above until a record says it landed.
- **G-2 — Streaming/interim STT and live captions.** Whisper lane is
  batch/chunked. No local streaming recognizer of record.
- **G-3 — Diarization.** No local route of record; Grok STT's
  `diarize=true` sits behind the same unverified key.
- **G-4 — Hosted voice catalogue and speech-tag markup.** Grok's 28
  built-in voices, console custom voices, and inline tags
  (`[laugh]`, `<whisper>`, …) have no local equivalent. The partial
  local analogue for delivery direction is Qwen3-TTS design/conditioning
  text (torori) — direction by prompt, not by tag.
- **G-5 — Word-level TTS timestamps / karaoke timing.** Grok TTS
  `with_timestamps` has no local equivalent of record; read-aloud
  timing needs are met from file duration and chunk boundaries.

## 6. Out of scope

- Building or admitting a character voice (that is
  `game-nsfw-voice-build-voice-pipeline`), long-form voiced scenes
  (`game-nsfw-grammar-author-voiced-long-form-scenes`), and NSFW vocalization staging
  (`game-nsfw-voice-stage-nsfw-vocalization`) — this skill wires features and routes;
  those own the performances.
- Creating provider accounts, API keys, or credit purchases — the
  user's acts, always.
- Inventing endpoints, model ids, or event names for any provider.

## Intake addendum 2026-12-24 — CosyVoice-class candidate route (for §1 route table + §3)

Technique adapted clean-room from QwenAudio/CosyVoice (code Apache-2.0; weights Apache-2.0), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

**Candidate row (route table):** Multilingual / cross-lingual utility TTS (candidate) — CosyVoice-class zero-shot TTS (0.5B, Apache-2.0 code and weights): one locked reference speaks another language; pronunciation inpainting for names/terms; instruct control for dialect, emotion, speed, volume. Status: CANDIDATE — not a route of record until model gate, primo seat trial, and user ear pass are recorded.

Guardrails (bind every use):
- **Reference law is Aria discipline, unchanged.** The reference is an project-owned synthetic anchor or an already-EarAdmitted locked reference. A real person's recording is never a reference, in any language; cross-lingual mode does not loosen this — it changes the language the locked voice speaks, never whose voice it is.
- **A swap is a fresh admission.** A new reference, a new checkpoint, or a new language for a character voice each re-enters the ear pass; no lane substitutes silently.
- **Verifier target is the spec.** Intelligibility QC is ASR round-trip against the script text (CER/WER reported per language), never speaker-similarity against a real performer. A similarity score to a non-project voice is not a metric this project collects.
- **Bounded trial first.** First landing is a bounded trial: fixed line set, fixed seed posture where the engine supports it, hash-manifested outputs, measured VRAM and real-time factor on the named primo card, broker-serialised. Trial outputs are candidates, labelled as such, file-only (audio silence rule).
- **Self-generated synthetic data** produced with an admitted voice may enter training/eval sets per project doctrine, labelled synthetic with engine + checkpoint + reference hash cited.
- If the trial fails the ear or the gate, the row is struck and the failure recorded — the candidate is never kept as a silent fallback, and Chatterbox's rejected status is unaffected by this row.

Parity: NSFW use of this route for a character voice flows through `game-nsfw-voice-build-voice-pipeline` (Aria admission + voice-record/1); no separate NSFW route-table copy is created by this intake.

## Addendum 2026-12-27 — panel-video narration pack (C4)

The panel-video programme (`media-panel-video-produce`) consumes
this skill's routes as a narration pack: per-line synthesis through
Kokoro (utility) or torori/Qwen (admitted character voices only),
with a take cache keyed by script line + language + voice +
settings — reuse is exact and free, regeneration happens once.
Captions derive from the approved script and measured take
durations. Code and cache-law evidence: hatch
`~/workspace/m2w-programme-20261227/` (`src/panel_video/narration.py`).

## Guardrails

- Preconditions: the surface's need is named (dictation, read-aloud, voice notes, or voice mode) and the route is chosen from the §1 route table before wiring starts.
- Forbidden: back-filling a named gap (realtime duplex, streaming STT, diarization) with a paid signup or an unverified route; treating the Grok leg as live — the project holds no xAI API key of record and Azoth is an agent, not an API backend; voicing a locked character through any route but torori/Qwen3-TTS under the Aria discipline.
- Stop conditions: the chosen route's primo seat cannot be verified — the feature is wired to the route's contract and the unverified state is reported, never silently swapped to another voice.
- user-escalation: provisioning or verifying a console.x.ai key, and any credit purchase, are the user's acts only.

## Outputs

- Artefacts: the working voice functionality in the target app or surface (dictation, read-aloud, voice notes, or voice mode as commissioned) and the chosen route recorded from the §1 route table, with the named gaps stated as gaps.
- Homes: the target app's own tree; the route choice and any designed-unverified leg are recorded in that project's record.
- Formats: the surface's own integration form per route (whisper lane, Kokoro, torori/Qwen3-TTS, or the spoken-audio surface) — no audio artefact is this skill's deliverable.
- Verification: the wired feature is exercised end to end on its route (dictation transcribes, read-aloud speaks, the note plays back) before the feature is reported working; a route whose seat cannot be verified is reported as such.
- Failure output: the named gap or unverified route with its state — never a feature reported live on a route that was not exercised.
