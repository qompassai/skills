# Bug report — inverted gradient

Shader `gradient.wgsl` should render colour_a at the top of the quad (uv.y = 1) blending to colour_b at the bottom. Shipped output is inverted. Naga validation passes; no golden test existed. Fix it test-first.
