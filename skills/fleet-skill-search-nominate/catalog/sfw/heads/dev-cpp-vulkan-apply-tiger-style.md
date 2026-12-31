---
name: "dev-cpp-vulkan-apply-tiger-style"
description: "Write or review Vulkan code in the user's Tiger Style: safety-first Vulkan standard (1.2/1.3 floor contract; 1.4 contract where the device contract names it) with explicit contracts, mandatory validation layers in dev, named synchronization, bounded submissions, and deterministic offscreen rendering — including the project's landed 2026-12-01 Vulkan work: Vulkan Video H.264 decode and ray-query contact AO / AO bake in torogao-render3d. Use when writing, regenerating, refactoring, or reviewing Vulkan — especially Rust ash or C rendering code for torogao-render3d, lumen, Bevy/wgpu debugging where raw Vulkan surfaces, reproducible offline frame rendering, in-engine video decode, or ray-query effects/bakes. Toolchain pairing: host code follows the Rust (ash) or C Tiger Style guides (rust-analyzer/clangd via theodolite); Vulkan-side gates are vulkaninfo, VK_LAYER_KHRONOS_validation, glslangValidator and spirv-val. See references/TIGER_STYLE_VULKAN.md for the full guide."
compatibility: Requires a Vulkan SDK at the project pin (SDK 1.4.370) with vulkaninfo, the Khronos validation layer (VK_LAYER_KHRONOS_validation, synchronization validation included), glslangValidator and spirv-val, and a host toolchain per the Rust (ash) or C Tiger Style guide the code follows; a device contract names Vulkan 1.4 or the 1.2/1.3 floor contract.
metadata:
  content_label: sfw
---


# Tiger Style Vulkan

## Purpose

Apply the user's Tiger Style standard to Vulkan API work. Priority order,
always: **Safety > Performance > Developer Experience.** The full guide
lives in [references/TIGER_STYLE_VULKAN.md](references/TIGER_STYLE_VULKAN.md);
this file is the operational core. When the two disagree, the full
guide wins.

Vulkan gives the programmer every rope at once: explicit memory,
explicit synchronization, explicit lifetimes. Tiger Style's answer is
to make every one of those explicit choices a written contract —
nothing assumed, nothing implicit, nothing "usually fine".

The baseline is two contracts, not one: the 1.2/1.3 **floor
contract** (the portability floor, Workflow step 1) and the **1.4
contract**, named per device contract where it applies. Neither is
"the baseline" full-stop; the contract a renderer writes names which
one it is built against.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-cpp-vulkan-apply-tiger-style/SKILL.md (~3702 est. tokens)
