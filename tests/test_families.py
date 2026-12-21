import unittest

from bmcbench.registry import build, PAIR_OF
from bmcbench.core.unroll import unroll


class Families(unittest.TestCase):
    def test_full_terminal_frame(self):
        for name in PAIR_OF:
            for control in (False, True):
                with self.subTest(name=name, control=control):
                    frames, _, table, _ = unroll(build(name, 2, control=control), 2)
                    self.assertEqual(len(frames), 3)
                    self.assertEqual(len(frames[-1]), 3 * len(table["gate_order"]) + 3)

    def test_domain(self):
        for name, options in [("held", {"width": 5}), ("capped", {"capacity": 3}),
                              ("parity-path", {"width": 2}), ("original", {"cap": 0})]:
            with self.assertRaises(ValueError):
                build(name, 3, **options)

    def test_unsigned_match(self):
        def supports(name):
            rows, *_ = unroll(build(name, 3), 3)
            return [[tuple(map(abs, c)) for c in frame] for frame in rows]
        for a, b in [("held", "fresh"), ("aligned", "opposed")]:
            self.assertEqual(supports(a), supports(b))
