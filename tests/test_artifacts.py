from bmcbench.measure import measure
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from bmcbench.artifacts import generate, verify


class Bundles(unittest.TestCase):
    def test_pair_and_tampering(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "pair"
            generate(root, "sign", 2, pair=True)
            self.assertEqual(len(list(root.iterdir())), 4)
            for case in root.iterdir():
                self.assertEqual(verify(case)["expected"],
                                 "SAT" if case.name.endswith("-sat") else "UNSAT")
            stats = measure(root / "aligned")["raw"]
            self.assertEqual((stats["M"], stats["R"]), (192, 8553))
            with self.assertRaises(FileExistsError):
                generate(root, "sign", 2, pair=True)
            (root / "aligned/model.cnf").write_bytes(b"corrupted")
            with self.assertRaisesRegex(ValueError, "model.cnf"):
                verify(root / "aligned")

    def test_failed_pair_leaves_no_partial_output(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "pair"
            with self.assertRaises(ValueError):
                generate(root, "pigeonhole", 3, pair=True, capacity=3)
            self.assertFalse(root.exists())

    def test_effective_schedule(self):
        with TemporaryDirectory() as tmp:
            for family, params in [("parity-grid", {"width": 4}),
                                   ("capped", {"capacity": 6, "cap": 5}),
                                   ("original", {"capacity": 6})]:
                folder = Path(tmp) / family
                generate(folder, family, 5)
                self.assertEqual(verify(folder)["options"], dict(params, control=False))
