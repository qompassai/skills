# Brief — vignette effect, test-first

Effect: darken a fullscreen quad's corners. Uniforms: `strength: f32` (0.0-1.0) and `tint: vec4<f32>`. At strength 0 the frame is unchanged; at 1.0 the corners reach the tint colour. Fixed test scene: a plain mid-grey quad, strength 0.5. Implement test-first.
