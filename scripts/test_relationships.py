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
