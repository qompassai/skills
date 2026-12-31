# Project map — security-attack-detect-execution-persistence

- Family tree (primo): ~/.local/share/pax/skills-audit-20261230/attack-family/ — this skill, its siblings, watch/, QUEUE.md and CADENCE.md.
- Threat snapshot (primo): ~/.local/share/pax/skills-audit-20261230/data/threat/ — snapshot.json, feeds.json, SOURCES.md when the snapshot lane lands; raw/ holds its in-progress pulls.
- Gates (primo): ~/.local/bin/skillscan check <dir> and ~/.local/bin/skillcompat check <dir> — both must pass; a BLOCK stops the skill.
- Official sources: CISA KEV feed https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json; CISA advisories https://www.cisa.gov/cybersecurity-advisories/all.xml; NVD API 2.0 https://services.nvd.nist.gov/rest/json/cves/2.0; MITRE ATT&CK https://attack.mitre.org/.
- Related project skills: security-engagement-govern-run for red-team authority, security-file-intake-screen for untrusted file intake, dev-rust-security-review-code for code review. Find them with `muse.skill_search`.
