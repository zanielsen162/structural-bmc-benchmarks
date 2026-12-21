import unittest
from experiments.screen import up, _model_valid


class Screen(unittest.TestCase):
    def test_propagation_chain(self):
        self.assertEqual(up([(1,), (-1, 2), (-2,)]), [()])
        self.assertEqual(up([(1, 1), (-1, 2, 3), (4, -4)]), [(2, 3)])

    def test_witness_must_be_total_and_satisfying(self):
        formula = [(1,), (-1, 2)]
        self.assertTrue(_model_valid("v 1\nv 2 0", 2, formula))
        for line in ("v 1 0", "v 1 1 0", "v 1 -2 0", "v 1 2"):
            self.assertFalse(_model_valid(line, 2, formula))
