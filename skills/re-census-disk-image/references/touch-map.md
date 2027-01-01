# Touch map — re-census-disk-image

What this skill touches across the estate. Paths are machine-named
(hatch / primo) where concrete. Verified against live primo artefacts
2027-01-01.

mcp_servers:
  - none (standalone CLI tools)
binaries:
  - primo /usr/bin/fls, icat, mmls (sleuthkit 4.15.0-1)
  - primo /usr/bin/ewfinfo, ewfmount, ewfexport, ewfacquire (libewf 20140816-1)
  - primo /usr/bin/binwalk (3.1.0-2), foremost (1.5.7-7)
paths_read:
  - the image file (read-only); a seat-local copy of any region carved
paths_written:
  - the seat workdir: census record, extracted files with hashes; an ewfmount mountpoint (read-only)
processes_services:
  - none (batch CLI work in a seat only)
sibling_skills:
  - re-triage-native-binary (downstream, for extracted binaries)
external_services:
  - none

provenance:
  generated_from: SKILL.md text + primo tooling census (CLUSTER-RE.md tooling table, re-verified 2027-01-01)
  date: 2027-01-01
  verification: tool versions re-checked live on primo 2027-01-01
