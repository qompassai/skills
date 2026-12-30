# WGSL threat model — attack table

| Surface | Attack inputs | Contract question |
|---|---|---|
| Uniform scalars | NaN, +Inf, -Inf, denormal, negative, past-max, zero divisor/period | Output defined? Guarded? Fallback named? |
| Uniform colours/vectors | Components outside [0,1], NaN components | Clamped, or does NaN spread to the whole frame? |
| Storage buffers | Empty, one short, past-end index, aliased bindings | Bounds behaviour defined per backend? |
| Host layout | Repacked/reordered host struct | Does the layout-match test fail loudly? |
| Dispatch scale | Max workgroups, max dispatch, uniform-driven loop at max | Finishes inside the timeout? Queue survives? |
| Texture/sampler | Non-uniform control flow around samples | Derivative uniformity upheld or restructured? |
| Backend matrix | Same hostile set per backend | Any per-backend divergence in output or failure mode? |

Evidence per finding: exact input, shader, backend and driver,
observed output (frame / read-back / timing), contract line
violated, smallest reproduction. Unreproduced suspicion is a lead.
