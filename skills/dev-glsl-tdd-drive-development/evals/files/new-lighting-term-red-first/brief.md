# Brief
Fragment shader for the toon pass (desktop GLSL 460, Vulkan SPIR-V). Add a wrap-lighting term to the diffuse response. Seams: golden seam primary (fixed test scene, tolerance already set from the measured noise floor: max channel delta 2/255, 0.1% of pixels may exceed 1/255), compile seam for the stage change. Edge frame: grazing angle.
