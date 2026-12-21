"""Structural measurements independent of solver output and theorem predictions."""
from collections import Counter
from itertools import combinations
import json
from math import comb
from pathlib import Path

from hashlib import sha256
from io import BytesIO

from .artifacts import _cuts
from .aig_metrics import circuit_profile
from .metrics import profile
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


def _read_case(folder):
    """Verify the exact bytes consumed. Never follow filenames from a manifest."""
    files = {}
    manifest = (folder / "checksums.sha256").read_text().splitlines()
    for name in ("metadata.json", "frame-map.json", "model.aig", "model.cnf"):
        data = (folder / name).read_bytes()
        if f"{sha256(data).hexdigest()}  {name}" not in manifest:
            raise ValueError(f"Checksum mismatch in {folder / name}")
        files[name] = data
    spec = json.loads(files["metadata.json"])
    if spec["format"] not in (1, 2):
        raise ValueError("Unsupported bundle format")
    aig = circuit_profile(BytesIO(files["model.aig"]))
    if any(aig[key] != spec[key] for key in ("inputs", "latches", "gates")):
        raise ValueError("AIG header disagrees with metadata")
    aig["sha256"] = sha256(files["model.aig"]).hexdigest()
    aig["bytes"] = len(files["model.aig"])
    data = files["model.cnf"]
    if sha256(data).hexdigest() != spec["cnf_sha256"]:
        raise ValueError("CNF digest disagrees with metadata")
    lines = BytesIO(data)
    if lines.readline().split() != [b"p", b"cnf", str(spec["dimacs_max_id"]).encode(),
                                    str(spec["clauses"]).encode()]:
        raise ValueError("Unexpected DIMACS header")
    rows = []
    for line in lines:
        if line.startswith(b"c "):
            continue
        *row, zero = map(int, line.split())
        if zero or any(not 1 <= abs(x) <= spec["dimacs_max_id"] for x in row):
            raise ValueError("Invalid generated clause")
        rows.append(tuple(row))
    meta = json.loads(files["frame-map.json"])
    if len(rows) != spec["clauses"] or len(meta["ranges"]) != spec["depth"] + 1:
        raise ValueError("Unexpected clause or frame count")
    return spec, meta, aig, rows, len(data)


def measure(folder):
    """Measure existing bytes, independently of the constructor and legacy profile."""
    spec, meta, aig, rows, size = _read_case(Path(folder))
    raw = profile(rows)
    raw["bytes"] = size
    if (raw["n"], raw["literals"]) != (spec["variables"], spec["literals"]):
        raise ValueError("CNF counts disagree with metadata")
    groups = {}
    frames = []
    ordered = []
    chunks = []
    for loc in meta["ranges"]:
        if loc["first"] != len(ordered) + 1 or loc["t"] != len(chunks):
            raise ValueError("Non-contiguous frame map")
        frame = rows[loc["first"] - 1:loc["query"]]
        chunks.append(frame)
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
    cuts = _cuts(chunks)
    if len(ordered) != len(rows) or cuts != meta["cuts"]:
        raise ValueError("Frame map disagrees with CNF")
    raw["interface_sizes"] = list(map(len, cuts))
    return dict(case=spec, aig=aig, theoretical=prediction(spec), raw=raw,
                native_order=widths(rows), gate_order=widths(ordered),
                frame_gate_order=frames,
                max_frame_incidence_pw_upper=max(f["incidence_pw_upper"] for f in frames),
                first_frame_partition_Q=modularity(rows, groups))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    print(json.dumps(measure(parser.parse_args().case), indent=2, sort_keys=True))
