# Split-count audit of a C# test suite

Audit the staged C# test suite's gate claim: run dotnet test and report the observed counts, count and state the validation versus adversarial split by intent, and name any flaky test found — a test that passes on re-run without a code change — as investigated or quarantined by name, never silently re-run into green.
