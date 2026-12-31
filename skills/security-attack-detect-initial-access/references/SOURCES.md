# Source reports — security-attack-detect-initial-access

Snapshot date: 2026-12-30. Primary source pulled directly for this tranche: CISA Known Exploited Vulnerabilities catalog, official feed https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json, catalog version 2026.12.30, released 2026-12-30, 1,882 entries, 74 entries added in the 30 days to 2026-12-30. KEV items cited by this skill:

- CVE-2026-152654 — added to KEV 2026-12-28 — SonicWall SMA1000: Authentication bypass using an alternate path or channel; due 2026-12-31 in the KEV entry. Source: CISA KEV catalog 2026.12.30 (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); record: https://www.cve.org/CVERecord?id=CVE-2026-152654
- CVE-2026-149566 — added to KEV 2026-12-30 — Broadcom VMware vCenter: OS command injection; due 2027-01-02. Source: CISA KEV catalog 2026.12.30 (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); record: https://www.cve.org/CVERecord?id=CVE-2026-149566
- CVE-2025-29927 — added to KEV 2026-12-16 — Vercel Next.js: Improper authorization; due 2026-12-19. Source: CISA KEV catalog 2026.12.30 (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); record: https://www.cve.org/CVERecord?id=CVE-2025-29927
- CVE-2025-54249 — added to KEV 2026-12-16 — Adobe Experience Manager: Server-side request forgery; due 2026-12-30. Source: CISA KEV catalog 2026.12.30 (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); record: https://www.cve.org/CVERecord?id=CVE-2025-54249
- CVE-2025-4123 — added to KEV 2026-12-16 — Grafana: Cross-site scripting and open redirect; due 2026-12-30. Source: CISA KEV catalog 2026.12.30 (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); record: https://www.cve.org/CVERecord?id=CVE-2025-4123

## Snapshot status at authoring

The Codex lane's multi-source snapshot (seat data/threat/: snapshot.json, feeds.json, SOURCES.md) had not landed when this tranche was authored — only its raw pull files were present. This skill therefore grounds only in the CISA KEV material above, pulled firsthand from the official feed on 2026-12-30. When snapshot.json lands, the weekly refresh (see ../../QUEUE.md) adds NVD, CISA advisories, arXiv cs.CR, GitHub advisories, GitLab advisories and Hugging Face items to this file with their snapshot dates, and no technique claim is added without a named source report.

## Framework source

MITRE ATT&CK, official site https://attack.mitre.org/ and official STIX data https://github.com/mitre-attack/attack-stix-data (enterprise-attack.json), read as data only on 2026-12-30.
