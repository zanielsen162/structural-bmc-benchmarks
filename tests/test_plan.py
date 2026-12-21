"""Synthetic records only. No circuit, solver or proof checker is run."""
import unittest
from experiments.sweep import cases, jobs
from experiments.report import summarize


class Planning(unittest.TestCase):
    def test_archive_keys(self):
        selection = list(cases())
        from bmcbench.registry import PAIRS
        self.assertEqual(set(PAIRS), {c.pair for c in selection})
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

    def test_checkpoint_and_partial_report(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from types import SimpleNamespace
        from unittest.mock import patch
        from experiments import sweep
        from experiments.report import report
        # No real generator, unroller, measurement or solver is used here.
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            args = SimpleNamespace(out=root, timeout=10, cadical=None, drat_trim=None)
            case = next(cases("backdoor", [3]))
            folder = root / case.key / "bundle"
            folder.mkdir(parents=True)
            (folder/"model.cnf").write_text("placeholder")
            sweep.save(root/"config.json", dict(pair="backdoor", depths=[3]))
            sweep.save(root/"seeds.json", 1)
            result = dict(seed=0, status="pass", runs={}, sha256={
                "model.cnf": sweep.sha256(folder/"model.cnf")})
            with patch.object(sweep, "build"), patch.object(sweep, "measure", return_value={}), \
                    patch.object(sweep, "unroll", return_value=([], {}, {}, 0)), \
                    patch.object(sweep, "check", return_value=result) as fake:
                for _ in range(2):
                    self.assertEqual(sweep.trial(args, case, 0), result)
                fake.assert_called_once()
            report(root)
            self.assertEqual((root/"trials.csv").read_text().count("pending"), 3)
