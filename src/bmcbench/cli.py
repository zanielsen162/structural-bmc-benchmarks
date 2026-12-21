"""Command-line entry point for reproducible matched instances."""
import argparse
from pathlib import Path

from .artifacts import generate, verify
from .registry import PAIRS, PAIR_OF


def main():
    parser = argparse.ArgumentParser(prog="bmcbench", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="show pair names and member families")
    for pair in (False, True):
        cmd = commands.add_parser("generate-pair" if pair else "generate")
        cmd.add_argument("name", choices=PAIRS if pair else PAIR_OF)
        cmd.add_argument("--depth", type=int, required=True)
        cmd.add_argument("--out", type=Path, required=True)
        cmd.add_argument("--width", type=int, help="graph row width")
        cmd.add_argument("--capacity", type=int, help="physical pigeonhole capacity")
        cmd.add_argument("--cap", type=int, help="capped selector limit")
        if not pair:
            cmd.add_argument("--control", action="store_true", help="emit SAT polarity")
    group = commands.add_parser("generate-batch", help="generate one or all pairs at multiple depths")
    group.add_argument("--pair", choices=PAIRS)
    plan = group.add_mutually_exclusive_group(required=True)
    plan.add_argument("--depths", type=int, nargs="+")
    plan.add_argument("--catalogue", type=Path)
    group.add_argument("--out", type=Path, required=True)
    metrics = commands.add_parser("measure", help="measure exported bundles recursively")
    metrics.add_argument("root", type=Path)
    metrics.add_argument("--out", type=Path, required=True)
    check = commands.add_parser("verify", help="regenerate and byte-check one case")
    check.add_argument("case", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "list":
            for pair, names in PAIRS.items():
                print(f"{pair:14} {names[0]:18} {names[1]}")
        elif args.command == "generate-batch":
            from .batch import batch
            batch(args.out, args.pair, args.depths, args.catalogue)
        elif args.command == "measure":
            from .batch import report
            count = report(args.root, args.out)
            print(f"Measured {count} cases in {args.out}")
        elif args.command == "verify":
            print("Reproduced", verify(args.case)["cnf_sha256"])
        else:
            options = {k: v for k, v in vars(args).items()
                       if k in ("capacity", "width", "cap", "control") and v is not None}
            generate(args.out, args.name, args.depth, pair=args.command == "generate-pair",
                     **options)
            print("Created", args.out)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
