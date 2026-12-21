"""Rebuild the retained DIMACS files in memory and compare reference digests."""
import argparse
import csv
import subprocess
from tempfile import TemporaryDirectory
from hashlib import sha256
from pathlib import Path

from bmcbench.registry import PAIRS, build
from bmcbench.core.unroll import dimacs, unroll


def native_digest(binary, model, depth):
    # A fresh directory prevents an earlier run from masking missing output.
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        model.write_binary(folder / "model.aig")
        subprocess.run([str(binary), "-bmc", "-k", str(depth), "-cnf", "./", "model.aig"],
                       cwd=folder, check=True, timeout=120, stdout=subprocess.DEVNULL)
        return sha256((folder / f"model.{depth}.cnf").read_bytes()).hexdigest()


def check(binary=None):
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
                    if binary and native_digest(binary, m, k) != digest:
                        raise ValueError(("native mismatch", name, k, capacity, control))
                    hashes.append(digest)
    if len(hashes) != 224 or len(set(hashes)) != 221:
        raise ValueError("Unexpected catalogue coverage")
    print(f"{len(hashes)} matching DIMACS files, {len(set(hashes))} unique hashes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--simplecar", type=Path, help="also unroll each binary AIG with simpleCAR")
    binary = parser.parse_args().simplecar
    check(binary.resolve() if binary else None)
