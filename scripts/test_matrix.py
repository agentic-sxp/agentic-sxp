import re
import unittest
from pathlib import Path
from presentation import label_cells


ROOT = Path(__file__).resolve().parents[1]


class MatrixSourceTests(unittest.TestCase):
    def setUp(self):
        text = (ROOT / "consistency.md").read_text()
        self.matrix = text.split("## Eligibility matrix", 1)[1].split("\n## ", 1)[0]
        self.rows = re.findall(r"^\| ([YN]{4}) \| (eligible|ineligible) · ([^|]+) \|$", self.matrix, re.M)

    def validate(self, matrix):
        rows = re.findall(r"^\| ([YN]{4}) \| (eligible|ineligible) · ([^|]+) \|$", matrix, re.M)
        expected = ["YYYY", "YYYN", "YYNY", "YYNN", "YNYY", "YNYN", "YNNY", "YNNN", "NYYY", "NYYN", "NYNY", "NYNN", "NNYY", "NNYN", "NNNY", "NNNN"]
        if [x[0] for x in rows] != expected: return False
        for bits, verdict, reason in rows:
            fails = [n for b, n in zip(("expertise", "access", "authority", "readiness"), bits) if b == "N"]
            if verdict != ("ineligible" if fails else "eligible") or reason.strip() != (", ".join(fails) or "none"): return False
        return True

    def test_all_explicit_combinations_and_reasons(self):
        self.assertEqual(len(self.rows), 16)
        expected = ["YYYY", "YYYN", "YYNY", "YYNN", "YNYY", "YNYN", "YNNY", "YNNN",
                    "NYYY", "NYYN", "NYNY", "NYNN", "NNYY", "NNYN", "NNNY", "NNNN"]
        self.assertEqual([bits for bits, _, _ in self.rows], expected)
        names = ("expertise", "access", "authority", "readiness")
        for bits, verdict, reason in self.rows:
            failures = [name for bit, name in zip(bits, names) if bit == "N"]
            self.assertEqual(verdict, "ineligible" if failures else "eligible")
            self.assertEqual(reason.strip(), ", ".join(failures) or "none")

    def test_invalid_outcome_mutation_is_detected(self):
        mutated = self.matrix.replace("| YYYN | ineligible · readiness |", "| YYYN | eligible · none |")
        self.assertFalse(self.validate(mutated))
        self.assertFalse(self.validate(self.matrix.replace("| YNNY |", "| YNNX |")))
        self.assertFalse(self.validate(self.matrix.replace("| YNNY |", "| YYNY |")))

    def test_malformed_source_fails_shape_check(self):
        malformed = self.matrix.replace("| NNNN | ineligible · expertise, access, authority, readiness |", "")
        self.assertFalse(self.validate(malformed))

    def test_expanded_render_has_16_rows_and_six_accessible_cells(self):
        source = "<table><tr><th>EADR</th><th>Eligibility and reason</th></tr>" + "".join(
            f"<tr><td>{bits}</td><td>{verdict} · {reason}</td></tr>" for bits, verdict, reason in self.rows
        ) + "</table>"
        rendered = label_cells(type("Match", (), {"group": lambda self: source})())
        self.assertEqual(rendered.count("<tr>"), 17)
        trs = rendered.split("<tbody>", 1)[1].split("<tr>")[1:]
        self.assertEqual(len(trs), 16)
        for tr, (bits, verdict, reason) in zip(trs, self.rows):
            self.assertEqual(tr.count("<td data-label="), 6)
            self.assertEqual("".join(re.findall(r">([YN])</td>", tr)), bits)
            self.assertIn(f">{verdict}</td>", tr)
            self.assertIn(f">{reason}</td>", tr)


if __name__ == "__main__":
    unittest.main()
