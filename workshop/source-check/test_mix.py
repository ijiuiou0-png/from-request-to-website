from pathlib import Path
import tempfile
import unittest
from mix import HERE, cells, counts, render


class Checks(unittest.TestCase):
    def test_cutoff_total_and_intersection(self):
        when, rows = counts(HERE / "dec30.csv")
        self.assertEqual(str(when), "2026-12-30")
        self.assertEqual(len(rows), 8)
        total = tuple(map(sum, zip(*rows.values())))
        self.assertEqual(total, (513, 127, 39, 40, 19))
        self.assertEqual(cells(*total), (20, 67, 19, 21))
        self.assertIn("Payment is unknown", render(HERE / "dec30.csv"))

    def test_two_categories(self):
        _, data = counts(HERE / "dec30.csv")
        self.assertEqual(data["Product images & photos"], (95, 26, 7, 8, 4))
        self.assertEqual(data["App migration"], (57, 22, 11, 8, 5))

    def test_earlier_export_with_extra_display_label(self):
        import csv
        with (HERE / "dec30.csv").open(encoding="utf-8-sig", newline="") as f:
            lines = list(csv.reader(f))
        with tempfile.TemporaryDirectory() as root:
            data = Path(root) / "export.csv"
            with data.open("w", encoding="utf-8-sig", newline="") as f:
                writer = csv.writer(f)
                for number, row in enumerate(lines):
                    row.insert(2, "topic_zh" if number == 0 else "Extra display label")
                    writer.writerow(row)
            self.assertEqual(counts(data), counts(HERE / "dec30.csv"))

    def test_bounds(self):
        self.assertEqual(cells(0, 0, 0, 0, 0), (0, 0, 0, 0))
        for bad in [(3, 4, 0, 0, 0), (8, 5, 3, 4, 1), (7, 6, 2, 1, 2),
                    (7, 6, 1, 3, 2), (2, 1, 0, -1, 0), (2.0, 1, 0, 0, 0)]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                cells(*bad)

    def test_bad_files(self):
        lines = (HERE / "dec30.csv").read_text(encoding="utf-8-sig").splitlines()
        with tempfile.TemporaryDirectory() as root:
            p = Path(root) / "data.csv"
            for extra in [lines[1], lines[2].replace("12-30", "12-31"),
                          lines[2]+",1", lines[2][:-1]+"0.5", lines[2][:-1]+"-1"]:
                p.write_text("\n".join([lines[0], lines[1], extra]), encoding="utf-8")
                with self.assertRaises(ValueError):
                    counts(p)
            p.write_text(lines[0], encoding="utf-8")
            with self.assertRaises(ValueError):
                counts(p)


if __name__ == "__main__":
    unittest.main()
