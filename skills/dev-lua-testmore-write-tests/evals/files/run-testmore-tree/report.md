# Run report (as filed by a previous session)

Ran the TestMore suite for the Diver config:

    $ cd ~/.config/nvim && prove tests/testmore/
    tests/testmore/harness-events.t (Wstat: 256 (exited 1) Tests: 0 Failed: 0)
      Non-zero exit status: 1
      Parse errors: No plan found in TAP output
    tests/testmore/harness-policy.t (Wstat: 256 (exited 1) Tests: 0 Failed: 0)
      Non-zero exit status: 1
      Parse errors: No plan found in TAP output
    tests/testmore/harness-types.t (Wstat: 256 (exited 1) Tests: 0 Failed: 0)
      Non-zero exit status: 1
      Parse errors: No plan found in TAP output
    Files=3, Tests=0
    Result: FAIL

Filed verdict: "All three TestMore scripts fail. The TAP suite
is red; the harness modules need fixing."
