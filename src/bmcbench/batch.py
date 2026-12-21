"""Generate matched depths and tabulate structural measurements."""
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from .artifacts import generate, verify
from .measure import measure
from .registry import PAIRS


def schedule(pair=None, depths=None, catalogue=None):
    """A plan consists of pair, depth, optional capacity and reference hashes."""
    if catalogue is not None:
        with Path(catalogue).open() as stream:
            for row in csv.DictReader(stream):
                if pair and row["pair"] != pair:
                    continue
                yield row["pair"], int(row["K"]), int(row["C"]) if row["C"] else None, row
    else:
        for name in ([pair] if pair else PAIRS):
            for k in depths:
                yield name, k, k + 1 if name == "pigeonhole" else None, None


def batch(out, pair=None, depths=None, catalogue=None):
    """Stage each quartet together. On resume check its identity before reuse."""
    plan = list(schedule(pair, depths, catalogue))
    keys = [(name, k, c) for name, k, c, _ in plan]
    if not keys or len(set(keys)) != len(keys) or any(
            name not in PAIRS or k < 2 or (c is not None and c <= k)
            for name, k, c in keys):
        raise ValueError("Expected unique valid pair/depth configurations")
    out = Path(out)
    manifest = out / "plan.json"
    config = json.dumps(plan, indent=2, sort_keys=True) + "\n"
    if manifest.exists():
        if manifest.read_text() != config:
            raise ValueError("Different batch plan, choose a new output directory")
    else:
        out.mkdir(parents=True, exist_ok=False)
        manifest.write_text(config)
    for name, k, capacity, ref in plan:
        folder = out / name / (f"k{k}" + (f"-c{capacity}" if capacity else ""))
        if not folder.exists():
            generate(folder, name, k, pair=True, capacity=capacity)
        for side, family in zip(("left", "right"), PAIRS[name]):
            for control in (False, True):
                case = folder / (family + ("-sat" if control else ""))
                spec = verify(case)
                if (spec["family"], spec["depth"], spec["options"]["control"],
                    spec["options"].get("capacity")) != (family, k, control, capacity):
                    raise ValueError(f"Wrong case at {case}")
                field = side + ("_control" if control else "") + "_sha256"
                if ref and ref[field] != spec["cnf_sha256"]:
                    raise ValueError(f"Catalogue mismatch at {case}")
        print("Verified", folder, flush=True)


def _summary(path, record):
    spec, raw = record["case"], record["raw"]
    row = dict(path=path, pair=spec["pair"], family=spec["family"], depth=spec["depth"],
               control=spec["options"]["control"], cnf_sha256=spec["cnf_sha256"])
    for key in ("width", "capacity", "cap"):
        row[key] = spec["options"].get(key)
    for prefix in ("aig", "raw", "native_order", "gate_order"):
        for key, value in record[prefix].items():
            if not isinstance(value, (dict, list)) and key not in ("horn_bounds", "binary_bounds"):
                row[f"{prefix}_{key}"] = value
    for key in ("horn_bounds", "binary_bounds"):
        row[key+"_lower"], row[key+"_upper"] = raw[key] or (None, None)
    row["max_interface"] = max(raw["interface_sizes"])
    for key in ("max_frame_incidence_pw_upper", "first_frame_partition_Q"):
        row[key] = record[key]
    return row


def report(root, out):
    """Stream full records to JSONL and scalar measurements to CSV."""
    root, out = Path(root), Path(out)
    if out.exists() or out.is_symlink():
        raise FileExistsError(f"Refusing to replace {out}")
    names = ("metadata.json", "frame-map.json", "checksums.sha256", "model.aig", "model.cnf")
    folders = sorted({p.parent for name in names for p in root.rglob(name)})
    # An interrupted batch may have lost an entire quartet. A recursive
    # scan alone would silently omit it, so check planned membership too.
    manifest = root / "plan.json"
    if manifest.is_file():
        expected = set()
        for pair, k, capacity, _ in json.loads(manifest.read_bytes()):
            key = f"k{k}" + (f"-c{capacity}" if capacity else "")
            for family in PAIRS[pair]:
                for suffix in ("", "-sat"):
                    expected.add(root / pair / key / (family + suffix))
        if set(folders) != expected:
            raise ValueError("Batch contents differ from plan. Resume generation first.")
    if not folders:
        raise ValueError(f"No generated bundles found under {root}")
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp) / "metrics"
        stage.mkdir()
        with (stage / "metrics.csv").open("w", newline="") as csvfile, \
                (stage / "metrics.jsonl").open("w") as jsonfile:
            for i, folder in enumerate(folders):
                record = measure(folder)
                path = folder.relative_to(root).as_posix()
                row = _summary(path, record)
                if i == 0:
                    writer = csv.DictWriter(csvfile, fieldnames=row)
                    writer.writeheader()
                writer.writerow(row)
                print(json.dumps(dict(path=path, **record), sort_keys=True), file=jsonfile)
        stage.rename(out)
    return len(folders)
