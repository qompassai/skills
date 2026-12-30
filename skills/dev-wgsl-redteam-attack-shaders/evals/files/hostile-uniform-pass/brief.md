# Brief — pulse shader pre-release red team

Shader `pulse.wgsl` (fragment, Bevy host). Uniforms: `color_a`, `color_b` (vec4<f32>), `period_s: f32`. Both colours and the period are set from user settings in the app UI and persisted in a save file. Claimed backends: WebGPU target and GLES3. Red-team it before release.
