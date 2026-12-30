# Brief
Add a rim-light fragment pass to the existing Vulkan app (desktop GLSL 460, SPIR-V output). It reads the existing ToonParams std140 block (binding 0) and writes one colour attachment. The host must keep rendering the previous pass if this one fails to build.
