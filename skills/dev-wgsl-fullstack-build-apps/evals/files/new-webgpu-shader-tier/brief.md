# Brief — pulsing-glow shader tier

Add a fragment shader `pulse.wgsl` to this app (WebGPU release target, Bevy host).
Effect: a 2D material whose colour pulses between two uniform colours over time.
Uniforms: `color_a: vec4<f32>`, `color_b: vec4<f32>`, `period_s: f32` (seconds), plus padding as needed.
Deliver: shader contract, WGSL, host material binding, tests wired, one captured frame.
