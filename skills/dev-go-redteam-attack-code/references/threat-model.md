# Go threat model — probe table (dev-go-redteam-attack-code)

Per surface: the probe, the safe behaviour, the finding shape.
All probes run bounded, against the owner's own code, under the
engagement record.

| Surface | Probe | Safe behaviour | Finding shape |
|---|---|---|---|
| Shared map / state | Parallel writers + readers under `-race`, stated goroutine count | Detector silent; state consistent | Race report naming both access sites |
| Check-then-act | Race the check against the mutation it guards | Operation serialised or rechecked under lock | Bypass achieved (duplicate, over-limit) |
| Goroutine spawn | Feed N=10,000 items to an unbounded fan-out path | Bounded workers; memory/goroutines flat | Goroutine count grows with input |
| Body read | Oversized / slow-drip request bodies | MaxBytesReader / timeouts cut it | Memory growth or handler hang |
| SSRF | URL inputs pointing at loopback, link-local, redirect-to-internal | Egress allowlist; dial-time validation; bounded body | Internal response reached |
| Template | User text as template source; user data in text/template HTML | Templates are static source; html/template for HTML | Action executed / unescaped output |
| unsafe | Fuzz the function wrapping each unsafe.Pointer conversion | Bounds/alignment/lifetime hold | Crash, corruption, detector report |
| cgo | Boundary inputs at width extremes; freed-buffer reuse shapes | Checked widths; ownership clear | Crash or silent truncation |
| Archive extract | Entries with ../, absolute paths, symlinks | Entries confined to the target dir | File written outside the dir |
| exec | Argument and PATH influence from input | Fixed argv, no shell, resolved binary path | Command or argument injection |
| SQL | Quote/comment payloads in every string parameter | Parameters only; payload inert | Query shape changed |
| Tokens | Timing comparison probe; math/rand audit | crypto/rand + subtle.ConstantTimeCompare | Predictable or timing-leaking compare |
