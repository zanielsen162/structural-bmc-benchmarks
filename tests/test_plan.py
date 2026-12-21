"""Synthetic records only. No circuit, solver or proof checker is run."""
import unittest
from experiments.sweep import cases, jobs
from experiments.report import summarize


class Planning(unittest.TestCase):
    def test_archive_keys(self):
        selection = list(cases())
        self.assertEqual(len({c.key for c in selection}), 224)
        self.assertEqual(len(list(jobs(selection, 5))), 672)

    def test_pairwise_filter(self):
        selection = list(cases("pigeonhole", [7]))
        self.assertTrue(all(c.capacity == 8 for c in selection))
        rows = [dict(pair=c.pair, K=c.k, C=c.capacity, seed=s, side=c.side,
                     control=c.control, status="pass", decisions=1, search_s=.1,
                     proof_bytes=12, conflicts=2 if c.side=="left" else 5)
                for c, s in jobs(selection, 2)]
        rows[-1]["status"] = "unresolved"
        result, = summarize(rows)
        self.assertEqual(result["matched"], 1)
        self.assertEqual(result["median_right_minus_left_conflicts"], 3)
        rows[0]["status"] = "fail"
        result, = summarize(rows)
        self.assertIsNone(result["median_right_minus_left_conflicts"])
