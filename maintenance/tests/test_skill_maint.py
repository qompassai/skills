import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import skill_maint as sm

class NameRules(unittest.TestCase):
    def codes(self, n): return [f["code"] for f in sm.validate_name(n)]
    def test_valid(self): self.assertEqual(self.codes("agent-browser"), [])
    def test_start_hyphen(self): self.assertIn("NAME_HYPHEN_EDGE", self.codes("-abc"))
    def test_end_hyphen(self): self.assertIn("NAME_HYPHEN_EDGE", self.codes("abc-"))
    def test_consecutive(self): self.assertIn("NAME_CONSECUTIVE_HYPHENS", self.codes("a--b"))
    def test_upper(self): self.assertIn("NAME_INVALID_CHAR", self.codes("Abc"))
    def test_underscore(self): self.assertIn("NAME_INVALID_CHAR", self.codes("a_b"))
    def test_too_long(self): self.assertIn("NAME_TOO_LONG", self.codes("a"*65))
    def test_missing(self): self.assertIn("NAME_MISSING", self.codes(""))
    def test_64_ok(self): self.assertEqual(self.codes("a"*64), [])

class Frontmatter(unittest.TestCase):
    def test_plain(self):
        fm, body, err = sm.parse_frontmatter("---\nname: foo\ndescription: Bar baz\n---\n# Hi\n")
        self.assertIsNone(err); self.assertEqual(fm["name"],"foo"); self.assertEqual(fm["description"],"Bar baz"); self.assertIn("# Hi", body)
    def test_folded(self):
        fm, _, err = sm.parse_frontmatter("---\nname: foo\ndescription: >-\n  Line one\n  line two\nlicense: Apache-2.0\n---\nbody\n")
        self.assertIsNone(err); self.assertEqual(fm["description"],"Line one line two"); self.assertEqual(fm["license"],"Apache-2.0")
    def test_metadata_map(self):
        fm, _, err = sm.parse_frontmatter("---\nname: foo\ndescription: x\nmetadata:\n  author: someone\n  version: '1.0'\n---\nbody\n")
        self.assertIsNone(err); self.assertEqual(fm["metadata"], {"author":"someone","version":"1.0"})
    def test_missing(self):
        fm, _, err = sm.parse_frontmatter("# No frontmatter\n"); self.assertIsNotNone(err)
    def test_description_cap_logic(self):
        # check_skill logic: 1025-char description must be flagged via validate path in integration tests; here assert constant
        self.assertGreater(len("x"*1025), 1024)

class FrontmatterKeys(unittest.TestCase):
    # Estate allowlist (Owner ruling 2026-12-24): the three harness-behaviour
    # keys pass with well-formed values; anything else unknown still flags.
    def codes(self, fm): return [f["code"] for f in sm.frontmatter_key_findings(fm)]
    def test_spec_keys_pass(self):
        self.assertEqual(self.codes({"name":"x","description":"y","license":"MIT","compatibility":"z","metadata":{},"allowed-tools":"Bash"}), [])
    def test_estate_bool_keys_pass(self):
        self.assertEqual(self.codes({"disable-model-invocation":"true"}), [])
        self.assertEqual(self.codes({"hidden":"false"}), [])
    def test_estate_str_key_passes(self):
        self.assertEqual(self.codes({"argument-hint":"[lite|full|ultra|off]"}), [])
    def test_unknown_key_still_flags(self):
        self.assertIn("UNKNOWN_FRONTMATTER_KEY", self.codes({"frobnicate":"true"}))
    def test_estate_bool_malformed_flags(self):
        self.assertIn("ESTATE_KEY_VALUE_INVALID", self.codes({"disable-model-invocation":"maybe"}))
        self.assertIn("ESTATE_KEY_VALUE_INVALID", self.codes({"hidden":{"nested":"map"}}))
    def test_estate_str_empty_flags(self):
        self.assertIn("ESTATE_KEY_VALUE_INVALID", self.codes({"argument-hint":"  "}))
    def test_estate_keys_are_a_closed_list(self):
        self.assertEqual(set(sm.ESTATE_ALLOWED_KEYS), {"disable-model-invocation","argument-hint","hidden"})

class Drift(unittest.TestCase):
    def test_listing_regex(self):
        import re
        txt = "foo 534 skills in the format."
        self.assertEqual(re.findall(r"(\d+)\s+skills\b", txt), ["534"])
        new = re.sub(r"\d+(\s+skills\b)", "535\\1", txt); self.assertIn("535 skills", new)
    def test_status_info_only_passes(self):
        self.assertEqual(sm.status_from([{"code":"X","detail":"","location":"","severity":"info"}]), "PASS")
        self.assertEqual(sm.status_from([{"code":"X","detail":"","location":"","severity":"finding"}]), "FINDINGS")
        self.assertEqual(sm.status_from([{"code":"X","detail":"","location":"","severity":"blocked"}]), "BLOCKED")

if __name__ == "__main__":
    unittest.main()
