import unittest

from bmcbench.core.aig import AIG
from bmcbench.core.unroll import unroll, dimacs


class UnrollTests(unittest.TestCase):
    def test_signed_alias_and_endpoint(self):
        model = AIG(["x"], [("q", 0)])
        x, q = model.inputs["x"], model.latches["q"]
        model.bad = model.and_(x, q)
        model.next[q] = x ^ 1
        frames, maps, table, n = unroll(model, 1)
        self.assertEqual(maps[1][q // 2], -maps[0][x // 2])
        self.assertEqual(frames[0][0], (-2,))
        self.assertLess(frames[0][-1][0], 0)
        self.assertGreater(frames[1][-1][0], 0)
        self.assertIn("c iter 0 \n", list(dimacs(frames, n)))
        self.assertEqual(table["ranges"][-1]["query"], sum(map(len, frames)))
