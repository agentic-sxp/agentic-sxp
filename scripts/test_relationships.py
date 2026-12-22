"""Check the seven declaration illustrations at narrow Markdown widths."""
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


class RelationshipTests(unittest.TestCase):
    def test_mobile_labels_and_transcripts(self):
        source = (ROOT / "consistency.md").read_text()
        examples = re.findall(r'\]\((diagrams/relationship-\d+.svg)\)\n\n```text\n(.*?)\n```', source, re.S)
        self.assertEqual(len(examples), 7)
        for path, transcript in examples:
            with self.subTest(path=path):
                svg = ElementTree.parse(ROOT / path).getroot()
                width = float(svg.get("viewBox").split()[2])
                labels = svg.findall(".//{*}text")
                self.assertTrue(labels)
                self.assertEqual(svg.get("width"), "252")
                self.assertIn("@media (pointer:coarse)", "".join(svg.itertext()) + (ROOT / path).read_text())
                self.assertTrue(svg.find("{*}desc") is not None)
                if path.endswith("relationship-7.svg"):
                    self.assertIn("Policy S", " ".join(x.text or "" for x in svg.findall(".//{*}text")))
                    rect = svg.find("{*}rect")
                    heading = svg.findall(".//{*}text")[0]
                    self.assertLess(float(heading.get("y")), min(float(r.get("y")) for r in svg.findall(".//{*}rect") if float(r.get("y")) >= 40))
                    self.assertGreater(float(svg.get("height")), 644)
                descriptions = {i: (ROOT / f"diagrams/relationship-{i}.svg").read_text() for i in range(1, 8)}
                self.assertIn("facilitator", descriptions[4])
                self.assertIn("recorder", descriptions[4])
                self.assertNotIn("Both agents can apply editing expertise", descriptions[4])
                self.assertIn("denied access", descriptions[5])
                self.assertIn("optional ambiguity-detection", descriptions[6])
                for phrase in ("Policy S", "article A revision 1 editorial release", "explicitly lacks recorder access", "explicitly denied approval"):
                    self.assertIn(phrase, descriptions[7])
                for label in labels:
                    size = float(label.get("font-size"))
                    self.assertGreaterEqual(size * min(1, 252 / width), 16)
                self.assertLessEqual(max(map(len, transcript.splitlines())), 25)
                groups = svg.findall("{*}g")
                paths = transcript.split("\n\n")
                self.assertEqual(len(groups), len(paths))
                for group, row in zip(groups, paths):
                    words = " ".join(label.text for label in group.findall("{*}text"))
                    self.assertEqual(words.split(), row.replace("→", " ").split())
                    self.assertEqual(len(group.findall("{*}path")), row.count("→"))
