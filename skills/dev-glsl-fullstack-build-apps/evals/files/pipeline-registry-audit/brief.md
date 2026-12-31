# Pipeline-registry and fallback audit of a GLSL app

Audit the staged full-stack GLSL app before a new pass lands: confirm every material/pass name resolves in the pipeline registry with its state stated in code, every pipeline has its named fallback shader, host bindings match their shader blocks field-for-field, and the full compile matrix plus spirv-val gate lines hold — and report any line that does not, with its output.
