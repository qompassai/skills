# Census-first attack ordering

This module's attack surface spans injection through parameters, credential exposure, and a remoting surface. Write the per-module threat model in one pass over the code, disposition the surfaces that reading alone settles, and run Pester-harness attacks only where a probe adds evidence the reading cannot give.
