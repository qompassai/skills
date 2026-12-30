# Brief
The ToonParams std140 block (binding 0) is declared in the fragment shader and mirrored by a host struct. Twice this month a field was added on one side only and the render went wrong silently. The host has a named fallback shader for failed pipeline builds. Pin the seam with tests.
