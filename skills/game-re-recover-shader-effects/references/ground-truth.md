# Ground truth — shader effect recovery (measured 2026-12-20)

The proving case is Maji_Iki §1.11; all figures are from the
shader-capability programme's live runs at fathom main `da84dcf`
(full tables in the sibling skill's
`references/ground-truth.md`).

- Population: 66 shaders (0.551, Unity 6000.2.8f1), 391 parsed-form
  properties, 0 unresolved walks, all `unity_wrapped`.
- Resolution: 459 D3D11 programs carved in the decompile-off
  census run; the sibling lane's decompile sweep produced carved
  `.bin` + `.spv` pairs per program (1,588 files in its seat).
- Disassembly cross-check: carved vertex program (784 B) —
  ISGN/OSGN/SHDR, vertex SM 4.0, signatures POSITION/TEXCOORD/
  COLOR in, TEXCOORD/SV_POSITION/COLOR out; its SPIR-V form —
  168 instructions, entry `main`, debug names present.
- Named refusal: the raw class-48 payload refuses disassembly by
  name (DXBC magic at offset 6231 inside the wrapper) — the
  workflow's step-2 route (resolve) is the only carving route.

Residuals of record: the 0.470 build's SerializedFiles were not
present on primo at proving time (payload+tail treatment only);
operand-rendered text listing is a named v2 of the disassembly
rung; no recovered specification for a Maji shader has yet been
oracle-checked under step 5 — the §1.11 disposition rides on the
census + resolution evidence above until the title's own
behavioural oracle pass runs.
