import json
from pathlib import Path
import sys
import unittest

BASE = Path(__file__).resolve().parents[1] / "skills" / "elementor-native"
sys.path.insert(0, str(BASE / "scripts"))
from auditar import audit


class TestAudit(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((BASE / "assets" / "exemplo.json").read_text(encoding="utf8"))
        self.nodes = self.data["content"][0]["elements"]

    def test_modelo(self):
        report = audit(self.data)
        self.assertEqual(report["tipos"], {"container": 2, "heading": 2, "text-editor": 2, "button": 1})
        self.assertEqual(report["revisar"] + report["erros"], [])

    def test_rest(self):
        self.assertEqual(audit({"meta": {"_elementor_data": json.dumps(self.data["content"])}}), audit(self.data))

    def test_html(self):
        self.nodes[0]["widgetType"] = "html"
        self.nodes[1]["settings"]["editor"] = '<SECTION><p>Uma página</p></SECTION>'
        self.nodes[2]["widgetType"] = "shortcode"
        self.assertEqual(len(audit(self.data)["revisar"]), 3)

    def test_ids(self):
        self.nodes[0]["id"] = self.data["content"][1]["id"]
        self.assertTrue(audit(self.data)["erros"])

    def test_invalid(self):
        for data in [None, [], {}, {"content": "texto"}]:
            with self.assertRaises(ValueError):
                audit(data)
        for data in [[None], [{"id":"a","elType":"container"}], [{"id":"a","elType":"widget","elements":1}]]:
            self.assertTrue(audit(data)["erros"])
