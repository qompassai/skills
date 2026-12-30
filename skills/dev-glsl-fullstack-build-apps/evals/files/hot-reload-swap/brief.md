# Brief
The app recompiles shaders by hand during material work, which is slow. Add file-watch hot reload for development. Uniform values, textures, and framebuffers must not reset on a swap, a broken edit must not blank the window, and the release build must stay a frozen, hashed build.
