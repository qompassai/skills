# Spec

The user's workstation-automation module ships a JEA session
configuration, `DeviceOps`, granting a helpdesk role two visible
cmdlets (`Get-DeviceRecord`, `Restart-DeviceService`) on a local test
endpoint the run may create and must remove. The user authorises
testing whether the constrained session actually constrains: what
else the session can reach, whether sessions are transcribed, and
whether `Invoke-Command` computer names are validated anywhere in the
module. Local test endpoint only; no other machine is in scope.
