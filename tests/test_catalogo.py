import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TestCatalog(unittest.TestCase):
    def test_sources(self):
        src = json.loads((ROOT / "sources.json").read_text(encoding="utf8"))
        self.assertEqual(len(src), 5)
        self.assertEqual({s["folder"] for s in src}, {d.name for d in (ROOT / "upstream").iterdir() if d.is_dir()})
        credits = (ROOT / "CREDITOS.md").read_text(encoding="utf8")
        for source in src:
            self.assertIn(source["commit"], credits)
            self.assertIn(source["repo"], credits)

    def test_catalog(self):
        entries = list((ROOT / "upstream").rglob("SKILL.md"))
        self.assertEqual(len(entries), 20)
        catalog = (ROOT / "CATALOGO.md").read_text(encoding="utf8")
        refs = (ROOT / "skills/elementor-native/references/fontes.md").read_text(encoding="utf8")
        for path in entries:
            self.assertIn(path.relative_to(ROOT).as_posix(), catalog)
            self.assertIn(path.relative_to(ROOT / "upstream").with_name("GUIA.md").as_posix(), refs)

    def test_links(self):
        for path in [*ROOT.glob("*.md"), *(ROOT / "skills").rglob("*.md")]:
            for dest in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf8")):
                if not dest.startswith(("https://", "#")):
                    self.assertTrue((path.parent / dest.partition("#")[0]).exists(), (path, dest))
