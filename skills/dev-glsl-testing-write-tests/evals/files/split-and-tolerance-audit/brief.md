# Split-and-tolerance audit of a GLSL test suite report

Audit the staged GLSL test suite's gate report: run the full declared compile matrix and confirm every negative shader is rejected with its expected diagnostic class, confirm spirv-val is clean, read each golden's diff numbers against its named tolerance, and count and state the validation versus adversarial split — a report that omits any of these is reported as ungated.
