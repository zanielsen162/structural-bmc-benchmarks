"""Rebuild the retained DIMACS files in memory and compare archival digests."""
import csv
from hashlib import sha256
from pathlib import Path

from bmcbench.registry import PAIRS, build
from bmcbench.core.unroll import dimacs, unroll


def check():
    hashes = []
    with Path(__file__).with_name("catalogue.csv").open() as stream:
        for row in csv.DictReader(stream):
            k = int(row["K"])
            capacity = int(row["C"]) if row["C"] else None
            for prefix, name in zip(("left", "right"), PAIRS[row["pair"]]):
                for control in (False, True):
                    m = build(name, k, capacity=capacity, control=control)
                    frames, _, _, n = unroll(m, k)
                    digest = sha256("".join(dimacs(frames, n)).encode()).hexdigest()
                    field = prefix + ("_control" if control else "") + "_sha256"
                    if digest != row[field]:
                        raise ValueError((name, k, capacity, control, digest, row[field]))
                    hashes.append(digest)
    if len(hashes) != 224 or len(set(hashes)) != 221:
        raise ValueError("Unexpected catalogue coverage")
    print(f"{len(hashes)} matching DIMACS files, {len(set(hashes))} unique hashes")


if __name__ == "__main__":
    check()
