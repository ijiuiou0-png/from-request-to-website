import tempfile
from pathlib import Path
import unittest
from check import ROOT, SEARCH, margin, replay, summarize


class TestNotes(unittest.TestCase):
    def test_partition(self):
        total, counts = replay()
        self.assertEqual(total, 604)
        self.assertEqual([counts[k] for k in (*SEARCH, "any")], [13, 2, 2, 15])

    def test_time(self):
        self.assertEqual([str(margin(m)) for m in (35, 65)], ["8.44", "-0.56"])

    def test_demo(self):
        s, h = summarize(ROOT / "examples.csv", SEARCH)
        self.assertEqual(list(h.values()), [3, 2, 2])
        self.assertEqual((s['searched'], s['missing'], s['union'], s['groups']), (6, 1, 5, 4))
        s, h = summarize(ROOT / "examples.csv", SEARCH, ["board B"])
        self.assertEqual([h[k] for k in SEARCH], [3, 1, 0])
        self.assertEqual((s['omitted'], s['groups']), (2, 3))

    def test_blank_groups_and_case(self):
        with tempfile.TemporaryDirectory() as folder:
            f = Path(folder) / "new.csv"
            header = "id,source,kind,event,text\n"
            f.write_text(header+"1,A,q,,Clash CLASH\n2,B,q,,\u82b1\u675f\n", encoding="utf-8-sig")
            s, h = summarize(f, ["clash", "\u82b1\u675f"])
            self.assertEqual((s['groups'], s['ungrouped'], sum(h.values())), (0, 2, 2))
            with self.assertRaises(ValueError):
                summarize(f, [" "])
            f.write_text(header+"1,A,q,,a\n1,B,q,,b\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                summarize(f, ["a"])
            f.write_text(header+"1,B,q,missing_column\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                summarize(f, ["a"])


if __name__ == "__main__":
    unittest.main()
