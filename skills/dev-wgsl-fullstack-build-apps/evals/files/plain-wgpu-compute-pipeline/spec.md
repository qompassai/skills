# Spec — blur compute pipeline (plain wgpu)

Compute shader `blur.wgsl`: horizontal box blur over a read-only storage buffer of `f32` samples into a read-write storage buffer. Workgroup size 64. Host is plain wgpu (no Bevy). Radius is a uniform `u32`. Deliver the full pipeline: contract, validated WGSL, wgpu binding, read-back test, verified run.
