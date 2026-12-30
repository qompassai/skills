# Spec — vertical gradient shader

Shader `gradient.wgsl` must render colour_a at the top of the quad blending to colour_b at the bottom (uv.y = 1 at top). Current output is inverted: colour_b appears at the top. The shader passes naga validation. Add the test that would have caught this before it shipped.
