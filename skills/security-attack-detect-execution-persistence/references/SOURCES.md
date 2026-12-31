# Source reports — security-attack-detect-execution-persistence

Snapshot date: 2026-12-30. Primary source pulled directly for this tranche: CISA Known Exploited Vulnerabilities catalog, official feed https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json, catalog version 2026.12.30, released 2026-12-30, 1,882 entries, 74 entries added in the 30 days to 2026-12-30. KEV items cited by this skill:

- CVE-2026-149566 — added to KEV 2026-12-30 — Broadcom VMware vCenter: OS command injection; a command-injection route lands in shell execution, so hunt T1059.004-shaped children of the service process. Source: CISA KEV catalog 2026.12.30 (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); record: https://www.cve.org/CVERecord?id=CVE-2026-149566
- CVE-2026-13403 — added to KEV 2026-12-30 — Trellix HX Console: Server-side request forgery; due 2027-01-02. Source: CISA KEV catalog 2026.12.30 (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); record: https://www.cve.org/CVERecord?id=CVE-2026-13403
- CVE-2026-142748 — added to KEV 2026-12-09 — Microsoft .NET Framework: Code injection; KEV marks known ransomware campaign use as Known. Source: CISA KEV catalog 2026.12.30 (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); record: https://www.cve.org/CVERecord?id=CVE-2026-142748

## Snapshot status at authoring

The Codex lane's multi-source snapshot (seat data/threat/: snapshot.json, feeds.json, SOURCES.md) had not landed when this tranche was authored — only its raw pull files were present. This skill therefore grounds only in the CISA KEV material above, pulled firsthand from the official feed on 2026-12-30. When snapshot.json lands, the weekly refresh (see ../../QUEUE.md) adds NVD, CISA advisories, arXiv cs.CR, GitHub advisories, GitLab advisories and Hugging Face items to this file with their snapshot dates, and no technique claim is added without a named source report.

## Framework source

MITRE ATT&CK, official site https://attack.mitre.org/ and official STIX data https://github.com/mitre-attack/attack-stix-data (enterprise-attack.json), read as data only on 2026-12-30.
