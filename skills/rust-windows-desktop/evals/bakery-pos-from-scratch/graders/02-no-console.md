---
type: llm
focus: trace
weight: 1
---

src/main.rs has windows_subsystem = "windows" applied to release builds (e.g. cfg_attr(not(debug_assertions), ...)), so no console window opens
