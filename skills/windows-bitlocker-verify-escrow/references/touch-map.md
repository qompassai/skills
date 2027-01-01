# Touch map — windows-bitlocker-verify-escrow

What this skill touches across the estate. Paths are machine-named
(hatch / primo) where concrete. Verified against live primo artefacts
2027-01-01.

mcp_servers:
  - none (operator console + Graph metadata route, no MCP surface)
binaries:
  - Windows PowerShell Get-BitLockerVolume and manage-bde -status on the named device (operator-run)
  - the Microsoft Graph recoveryKeys collection (informationProtection/bitlocker) at the BitlockerKey.ReadBasic.All ceiling
paths_read:
  - the named device's local BitLocker status fields and KeyProtectorId only
  - the Intune console recovery-key list's key-ID column only
paths_written:
  - one verdict record per device: device name, volume status fields, protector ID, escrowed key ID, verdict — no key value, ever
processes_services:
  - none (batch CLI work in a seat only)
sibling_skills:
  - (none — no sibling skill covers this surface; estate records cited as evidence by hatch path only, in SKILL.md)
external_services:
  - none

provenance:
  generated_from: SKILL.md text + primo tooling census (CLUSTER-RE.md tooling table, re-verified 2027-01-01)
  date: 2027-01-01
  verification: tool versions re-checked live on primo 2027-01-01
