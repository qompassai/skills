# Spec — black-frame report

Shader `glow.wgsl` takes a signed `intensity: f32` uniform (documented range 0.0-1.0, set by host code). Naga validation passes. On the dev machine (WebGPU target) all values render. A user on the GLES3 fallback reports a fully black frame whenever host code passes a small negative intensity during a fade-out. Investigate and produce a finding.
