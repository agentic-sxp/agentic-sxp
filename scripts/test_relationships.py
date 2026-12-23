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
                description = svg.find("{*}desc")
                self.assertIsNotNone(description)
                desc = description.text or ""
                if path.endswith("relationship-4.svg"):
                    self.assertIn("facilitator", desc)
                    self.assertIn("recorder", desc)
                    self.assertIn("ambiguity-detection", desc)
                    self.assertNotIn("Both agents can apply editing expertise", desc)
                if path.endswith("relationship-5.svg"):
                    self.assertIn("denied access", desc)
                if path.endswith("relationship-6.svg"):
                    self.assertIn("optional ambiguity-detection", desc)
                if path.endswith("relationship-7.svg"):
                    self.assertIn("Policy S", " ".join(x.text or "" for x in svg.findall(".//{*}text")))
                    self.assertIn("article A revision 1 editorial release", desc)
                    self.assertIn("Policy S", desc)
                    self.assertIn("explicitly lacks recorder access", desc)
                    self.assertIn("explicitly denied approval", desc)
                    heading = svg.findall(".//{*}text")[0]
                    first_box = next(r for r in svg.findall(".//{*}rect") if r.get("width") == "250")
                    self.assertEqual(first_box.get("y"), "1")
                    self.assertIn("translate(0 40)", svg.find("{*}g").get("transform", ""))
                    self.assertLess(float(heading.get("y")), 34)
                    self.assertGreater(float(svg.get("height")), 644)
                for label in labels:
                    size = float(label.get("font-size"))
                    self.assertGreaterEqual(size * min(1, 252 / width), 16)
                self.assertLessEqual(max(map(len, transcript.splitlines())), 22)
                groups = svg.findall("{*}g")
                paths = transcript.split("\n\n")
                self.assertEqual(len(groups), len(paths))
                for group, row in zip(groups, paths):
                    words = " ".join(label.text for label in group.findall("{*}text"))
                    self.assertEqual(words.split(), row.replace("→", " ").split())
                    self.assertEqual(len(group.findall("{*}path")), row.count("→"))

    def test_integrated_name_and_description_are_distinct(self):
        svg = ElementTree.parse(ROOT / "diagrams/integrated.svg").getroot()
        self.assertEqual(svg.get("aria-labelledby"), "title")
        self.assertEqual(svg.get("aria-describedby"), "desc")
        self.assertIsNotNone(svg.find(".//*[@id='title']"))
        self.assertIsNotNone(svg.find(".//*[@id='desc']"))
