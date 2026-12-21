import unittest
from bmcbench.measure import modularity, widths


class HandCalculations(unittest.TestCase):
    def test_intervals(self):
        # Variable 1 must remain present across the middle clause.
        self.assertEqual(widths([(1, 2), (3, 4), (-1,)]),
                         {"primal_pw_upper": 2, "incidence_pw_upper": 3})

    def test_partition(self):
        groups = {1: 0, 2: 0, 3: 1, 4: 1}
        self.assertEqual(modularity([(1, 2), (3, 4), (1,)], groups), .5)
        self.assertIsNone(modularity([(1,)], groups))
        self.assertAlmostEqual(modularity([(1, 2, 3)], groups), -2/9)
