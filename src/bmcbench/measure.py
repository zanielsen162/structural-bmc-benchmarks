"""Structural measurements independent of solver output and theorem predictions."""
from collections import Counter
from itertools import combinations
import json
from math import comb
from pathlib import Path

from .artifacts import verify
from .predictions import prediction


def widths(rows):
    """Keep each variable from first through last clause and add one clause vertex.

    Every edge is covered at the clause's position. Variable bags are intervals.
    Removing the clause vertex gives a primal decomposition in the same order.
    """
    remaining = Counter(abs(x) for row in rows for x in row)
    live = set()
    peak = 0
    for row in rows:
        live.update(map(abs, row))
        peak = max(peak, len(live))
        for v in map(abs, row):
            remaining[v] -= 1
            if not remaining[v]:
                live.remove(v)
    return {"primal_pw_upper": peak - 1, "incidence_pw_upper": peak}


def modularity(rows, groups):
    """Evaluate one partition. Every non-unit clause contributes one unit of mass."""
    volume = Counter()
    internal = mass = 0
    for row in rows:
        vs = sorted(set(map(abs, row)))
        if len(vs) < 2:
            continue
        mass += 1
        weight = 1 / comb(len(vs), 2)
        for x, y in combinations(vs, 2):
            a, b = groups[x], groups[y]
            volume[a] += weight
            volume[b] += weight
            if a == b:
                internal += weight
    if not mass:
        return None
    return internal / mass - sum((v / (2 * mass))**2 for v in volume.values())


def measure(folder):
    """Read only canonical raw clauses. Keep per-frame and whole widths separate."""
    folder = Path(folder)
    spec = verify(folder)
    meta = json.loads((folder / "frame-map.json").read_bytes())
    raw = json.loads((folder / "profile.json").read_bytes())
    rows = [tuple(map(int, line.split()[:-1]))
            for line in (folder / "model.cnf").read_text().splitlines()
            if not line.startswith(("p", "c"))]
    groups = {}
    frames = []
    ordered = []
    for loc in meta["ranges"]:
        frame = rows[loc["first"] - 1:loc["query"]]
        for row in frame:
            for v in map(abs, row):
                groups.setdefault(v, loc["t"])
        # AND triples appear in DFS order in the export. Scan by allocation
        # order too, preserving the reset prefix and the three terminal units.
        start = loc["first_and"] - loc["first"]
        gates = sorted(zip(meta["gate_order"], range(start, len(frame)-3, 3), strict=True))
        scan = frame[:start] + [frame[j+i] for _, j in gates for i in range(3)] + frame[-3:]
        ordered.extend(scan)
        frames.append(widths(scan))
    return dict(case=spec, theoretical=prediction(spec), raw=raw, native_order=widths(rows), gate_order=widths(ordered),
                frame_gate_order=frames,
                max_frame_incidence_pw_upper=max(f["incidence_pw_upper"] for f in frames),
                first_frame_partition_Q=modularity(rows, groups))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    print(json.dumps(measure(parser.parse_args().case), indent=2, sort_keys=True))
