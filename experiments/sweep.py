"""Plan or explicitly start a serial, resumable paired solver experiment."""
import argparse
import csv
from dataclasses import dataclass
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from bmcbench.artifacts import generate
from bmcbench.core.unroll import unroll
from bmcbench.measure import measure
from bmcbench.registry import build, PAIRS
from .screen import check, pins, sha256

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "benchmarks/catalogue.csv"


@dataclass(frozen=True)
class Case:
    pair: str
    k: int
    capacity: int | None
    side: str
    control: bool
    expected_hash: str | None
    claims: str

    @property
    def name(self):
        return PAIRS[self.pair][int(self.side == "right")]

    @property
    def key(self):
        suffix = "-sat" if self.control else ""
        return f"{self.pair}/k{self.k}-c{self.capacity or 0}/{self.name}{suffix}"


def cases(pair=None, depths=None):
    if depths:
        rows = [dict(pair=pair, K=k, C=k+1 if pair == "pigeonhole" else None,
                     claims="custom") for k in depths]
    else:
        with CATALOGUE.open() as stream:
            rows = list(csv.DictReader(stream))
    for row in rows:
        if pair and pair != row["pair"]:
            continue
        for control in (True, False):
            for side in ("left", "right"):
                field = side + ("_control" if control else "") + "_sha256"
                yield Case(row["pair"], int(row["K"]), int(row["C"]) if row["C"] else None,
                           side, control, row.get(field), row["claims"])


def jobs(selection, seeds):
    for i in range(0, len(selection), 4):
        controls = selection[i:i+2]
        mains = selection[i+2:i+4]
        for case in controls:
            yield case, 0
        for seed in range(seeds):
            # Reverse side order on alternate seeds to balance gradual system drift.
            for case in (mains if seed % 2 == 0 else reversed(mains)):
                yield case, seed


def save(path, record):
    tmp = path.with_suffix(".partial")
    tmp.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    tmp.replace(path)


def configure(args):
    for path, expected in pins(args.cadical, args.drat_trim).items():
        if sha256(path) != expected:
            raise ValueError(f"unexpected executable {path}")
    paths = [*ROOT.glob("src/bmcbench/**/*.py"), *ROOT.glob("experiments/*.py"), CATALOGUE]
    config = dict(pair=args.pair, depths=args.depths, timeout=args.timeout,
                  cadical=str(args.cadical), drat_trim=str(args.drat_trim),
                  sources={str(p.relative_to(ROOT)): sha256(p) for p in paths})
    manifest = args.out / "config.json"
    if manifest.exists():
        if json.loads(manifest.read_text()) != config:
            raise ValueError("configuration or code changed, use another output directory")
    else:
        args.out.mkdir(parents=True, exist_ok=True)
        if any(args.out.iterdir()):
            raise ValueError("refusing nonempty output directory without a manifest")
        save(manifest, config)
    # Increasing the seed count appends trials while preserving earlier evidence.
    previous = args.out / "seeds.json"
    if previous.exists() and json.loads(previous.read_text()) > args.seeds:
        raise ValueError("cannot decrease seed count on resume")
    save(previous, args.seeds)


def trial(args, case, seed):
    base = args.out / case.key
    target = base / f"seed-{seed}"
    bundle = base / "bundle"
    if target.exists():
        result = json.loads((target / "result.json").read_text())
        if result["seed"] != seed or result["sha256"]["model.cnf"] != sha256(bundle/"model.cnf"):
            raise ValueError(f"stale checkpoint at {target}")
        return result
    if not bundle.exists():
        generate(bundle, case.name, case.k, capacity=case.capacity, control=case.control)
    if case.expected_hash and sha256(bundle/"model.cnf") != case.expected_hash:
        raise ValueError(f"catalogue mismatch at {bundle}")
    metrics = base / "measurements.json"
    if not metrics.exists():
        save(metrics, measure(bundle))
    model = build(case.name, case.k, capacity=case.capacity, control=case.control)
    frames, _, _, _ = unroll(model, case.k)
    # Publish a checkpoint only after all subprocesses finish and evidence is saved.
    with TemporaryDirectory(dir=base) as tmp:
        stage = Path(tmp) / "run"
        stage.mkdir()
        (stage / "model.cnf").write_bytes((bundle / "model.cnf").read_bytes())
        result = check(stage, frames, case.control, cadical=args.cadical,
                       drat_trim=args.drat_trim, seed=seed, timeout=args.timeout)
        save(stage / "result.json", result)
        stage.rename(target)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="execute instead of preview")
    parser.add_argument("--pair", choices=PAIRS)
    parser.add_argument("--depths", type=int, nargs="+", help="replace catalogue for one pair")
    parser.add_argument("--seeds", type=int, default=5)
    parser.add_argument("--timeout", type=int, default=120)
    for name in ("out", "cadical", "drat-trim"):
        parser.add_argument("--"+name, type=lambda s: Path(s).resolve())
    args = parser.parse_args()
    if args.depths and (not args.pair or min(args.depths)<2 or len(set(args.depths))!=len(args.depths)):
        parser.error("custom depths require one pair and distinct integers >= 2")
    if args.pair == "scalar" and not args.depths:
        parser.error("scalar is outside the catalogue, specify depths")
    if not 1 <= args.seeds <= 2000000000 or args.timeout < 1:
        parser.error("invalid seed count or timeout")
    selection = list(cases(args.pair, args.depths))
    print(f"{len(selection)//4} comparisons, {len(selection)//2} controls, "
          f"{len(selection)//2 * args.seeds} main trials")
    if not args.run:
        print("Preview only. Supply --run and tool paths to execute.")
        return
    if not (args.out and args.cadical and args.drat_trim):
        parser.error("--run requires --out, --cadical and --drat-trim")
    configure(args)
    for case, seed in jobs(selection, args.seeds):
        result = trial(args, case, seed)
        print(case.key, seed, result["status"], *result["reasons"], flush=True)
    from .report import report
    report(args.out)


if __name__ == "__main__":
    main()
