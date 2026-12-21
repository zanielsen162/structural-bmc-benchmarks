"""Measure the single-output binary AIGER format emitted by this package."""
from collections import Counter


def _delta(stream):
    value = 0
    for shift in range(0, 64, 7):
        byte = stream.read(1)
        if not byte:
            raise ValueError("Truncated AIGER delta")
        value |= (byte[0] & 127) << shift
        if byte[0] < 128:
            return value
    raise ValueError("Oversize AIGER delta")


def circuit_profile(stream):
    magic, *fields = stream.readline().split()
    maximum, inputs, latches, outputs, gates = map(int, fields)
    if magic != b"aig" or outputs != 1 or maximum != inputs + latches + gates:
        raise ValueError("Expected a generated single-output binary AIG")
    roots = []
    for _ in range(latches):
        lit, reset = map(int, stream.readline().split())
        if reset not in (0, 1):
            raise ValueError("Unexpected latch reset")
        roots.append(lit)
    roots.append(int(stream.readline()))
    if any(x < 0 or x // 2 > maximum for x in roots):
        raise ValueError("Invalid AIGER root")

    # Latch outputs start new combinational paths. A complemented edge
    # changes a sign but adds no gate level.
    levels = [0] * (1 + inputs + latches)
    uses = Counter()
    for node in range(len(levels), maximum + 1):
        high = 2 * node - _delta(stream)
        low = high - _delta(stream)
        if not 0 <= low <= high < 2 * node:
            raise ValueError("Non-topological AND gate")
        uses.update((high // 2, low // 2))
        levels.append(1 + max(levels[high // 2], levels[low // 2]))
    uses.update(x // 2 for x in roots)
    uses.pop(0, None)  # The constant is not a signal.
    return dict(inputs=inputs, latches=latches, outputs=outputs, gates=gates,
                output_depth=levels[roots[-1] // 2],
                max_next_depth=max((levels[x // 2] for x in roots[:-1]), default=0),
                max_fanout=max(uses.values(), default=0))
