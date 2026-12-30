# Brief — fade shader tests

Shader `fade.wgsl`: fragment shader fading a colour uniform to transparent over a `duration_s: f32` uniform; colour is `vec4<f32>`, followed by `duration_s` and padding. Host: Bevy material. Backends claimed: WebGPU target and GLES3. Write the full test suite for this effect.
