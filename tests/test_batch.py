"""Small local bundles only. The full catalogue is inspected as a plan."""
import csv
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from bmcbench.aig_metrics import circuit_profile
from bmcbench.artifacts import generate, verify, _write
from bmcbench.batch import batch, report, schedule
from bmcbench.measure import measure
from bmcbench.registry import PAIRS


class Measurements(unittest.TestCase):
    def test_gate_levels_and_uses(self):
        # Inputs 1,2. Gate 3 = 1 AND 2. Gate 4 = 3 AND ~1.
        data = b"aig 4 2 0 1 2\n8\n" + bytes([2, 2, 2, 3])
        metrics = circuit_profile(BytesIO(data))
        self.assertEqual(metrics["output_depth"], 2)
        self.assertEqual(metrics["max_next_depth"], 0)
        self.assertEqual(metrics["max_fanout"], 2)
        with self.assertRaises(ValueError):
            circuit_profile(BytesIO(data[:-1]))

    def test_existing_format(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            _write(folder, "held", 2, {}, version=1)
            self.assertEqual(verify(folder)["format"], 1)
            (folder / "profile.json").write_text("{}")
            self.assertEqual(measure(folder)["raw"]["n"], 225)

    def test_catalogue_plan(self):
        path = Path(__file__).resolve().parents[1] / "benchmarks/catalogue.csv"
        rows = list(schedule(catalogue=path))
        self.assertEqual({row[0] for row in rows}, set(PAIRS))
        self.assertEqual(len({row[:3] for row in rows}), 56)

    def test_measuring_existing_files(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            cases = root / "cases"
            batch(cases, "backdoor", [2, 3])
            batch(cases, "backdoor", [2, 3])
            with self.assertRaises(ValueError):
                batch(cases, "backdoor", [3])
            output = root / "result"
            with patch("bmcbench.artifacts.build", side_effect=AssertionError):
                self.assertEqual(report(cases, output), 8)
            with (output / "metrics.csv").open() as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 8)
            self.assertEqual({r["aig_latches"] for r in rows}, {"9"})
            records = [json.loads(s) for s in (output/"metrics.jsonl").read_text().splitlines()]
            self.assertEqual([r["path"] for r in records], [r["path"] for r in rows])
            for r in records:
                self.assertEqual(len(r["raw"]["interface_sizes"]), r["case"]["depth"])
            with self.assertRaises(FileExistsError):
                report(cases, output)
            (cases/"backdoor/k2").rename(root/"moved")
            with self.assertRaisesRegex(ValueError, "differ from plan"):
                report(cases, root/"incomplete")

    def test_corruption_is_not_reported(self):
        for name in ("model.aig", "model.cnf", "frame-map.json", "metadata.json"):
            with TemporaryDirectory() as tmp:
                folder = Path(tmp)/"case"
                generate(folder, "held", 2)
                (folder/name).write_bytes(b"corrupt")
                with self.assertRaisesRegex(ValueError, "Checksum mismatch"):
                    report(folder, Path(tmp)/"result")
                self.assertFalse((Path(tmp)/"result").exists())
