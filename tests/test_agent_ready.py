import importlib.util
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("agent_ready", ROOT / "skills/elementor-native/scripts/agent_ready.py")
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)


class ReadyTests(unittest.TestCase):
    def test_cooldown_and_scoring(self):
        report = {"score": 18.222, "checks": [
            {"id": "schema", "status": "partial", "message": "WAF blocked https://private.invalid"},
            {"id": "links", "status": "fail", "message": "HTTP 403"},
            {"id": "optional", "status": "fail", "possible": 0},
            {"id": "manual", "status": "fail"},
            {"id": "skip", "status": "na"}, {"id": "ok", "status": "pass"},
        ]}
        result = audit.triage({"report": report, "retryAt": "later"})
        self.assertEqual(result, audit.triage(report))
        self.assertEqual(result["verify_access"], ["schema", "links"])
        self.assertEqual(result["unscored"], ["optional"])
        self.assertEqual(result["review"], ["manual"])
        self.assertEqual(result["reported_score"], 18.22)
        self.assertNotIn("private.invalid", json.dumps(result))

    def test_bad_report(self):
        for data in ([], {}, {"report": None}, {"checks": [{"id": "https://example.org"}]}):
            with self.assertRaises(ValueError):
                audit.triage(data)

    def test_schema_and_robots(self):
        page = audit.Page()
        page.feed("""<html lang="pt"><title>A</title><meta name="robots" content="noindex, follow">
          <link rel="canonical" href="https://example.org/"><h1>A</h1><h1>B</h1>
          <p itemtype="https://schema.org/AboutPage">Info</p>
          <script type="application/ld+json">{"@graph":[{"@type":["WebSite","Organization"]}]}</script>
          <script type="application/ld+json">{</script></html>""")
        result = page.summary()
        self.assertEqual(result["schema_types"], ["AboutPage", "Organization", "WebSite"])
        self.assertEqual(result["h1"], 2)
        self.assertEqual(result["invalid_jsonld"], 1)
        self.assertEqual(result["noindex"], 1)
        self.assertEqual(page.canonicals, ["https://example.org/"])

    def test_sitemap_exact_page_only(self):
        xml = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://example.org/a/</loc><image><loc>https://example.org/p/</loc></image></url></urlset>'
        self.assertTrue(audit.in_sitemap(xml, "https://example.org/a/"))
        self.assertFalse(audit.in_sitemap(xml, "https://example.org/p/"))
        self.assertFalse(audit.in_sitemap(xml, "https://example.org/a"))
        for data in ("<sitemapindex/>", "<!DOCTYPE urlset><urlset/>", "<html>"):
            with self.assertRaises((ValueError, ET.ParseError)):
                audit.in_sitemap(data, "https://example.org/")

    def test_example(self):
        data = json.loads((ROOT / "skills/elementor-native/assets/agent-ready.example.json").read_text("utf-8-sig"))
        self.assertEqual(audit.triage(data)["verify_access"], ["json-ld"])
