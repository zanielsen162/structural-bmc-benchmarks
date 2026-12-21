"""Create deterministic case bundles and verify them by regenerating their contents."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from .registry import build, PAIR_OF, PAIRS
from .core.unroll import dimacs, unroll
from .metrics import profile


def _json(path, obj):
    path.write_bytes((json.dumps(obj, indent=2, sort_keys=True) + "\n").encode())


def _cuts(frames):
    # An ID crosses every cut after its first use through its last use.
    # This also handles the shorter-lived clock latches in pigeonhole.
    first, last = {}, {}
    for t, frame in enumerate(frames):
        for clause in frame:
            for v in map(abs, clause):
                first.setdefault(v, t)
                last[v] = t
    cuts = [[] for _ in frames[1:]]
    for v in sorted(first):
        for i in range(first[v], last[v]):
            cuts[i].append(v)
    return cuts


def _write(folder, name, depth, options, version=2):
    model = build(name, depth, **options)
    # Store effective parameters so future defaults cannot change this case.
    options = dict(model.details, control=options.get("control", False))
    frames, _, table, n = unroll(model, depth)
    cuts = _cuts(frames)
    table["cuts"] = cuts
    model.write_binary(folder / "model.aig")
    with (folder / "model.cnf").open("w", encoding="ascii", newline="\n") as out:
        out.writelines(dimacs(frames, n))
    _json(folder / "frame-map.json", table)
    # Old bundles carried a precomputed profile. Keep their byte replay
    # available, but leave the expensive pair counts to the measure command.
    if version == 1:
        stats = profile([cl for frame in frames for cl in frame])
        stats["interface_sizes"] = list(map(len, cuts))
        _json(folder / "profile.json", stats)
    clauses = [cl for frame in frames for cl in frame]
    _json(folder / "metadata.json", {
        "format": version, "family": name, "pair": PAIR_OF[name], "depth": depth,
        "options": options, "expected": "SAT" if options.get("control") else "UNSAT",
        "inputs": len(model.inputs), "latches": len(model.latches),
        "gates": len(model.gates), "dimacs_max_id": n, "variables": len({abs(x) for c in clauses for x in c}),
        "clauses": len(clauses), "literals": sum(map(len, clauses)),
        "cnf_sha256": sha256((folder / "model.cnf").read_bytes()).hexdigest(),
    })
    sums = [f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in sorted(folder.iterdir())]
    (folder / "checksums.sha256").write_bytes("".join(sums).encode())


def generate(out, name, depth, *, pair=False, **options):
    """Stage the full export before exposing it. Require a new destination."""
    out = Path(out)
    if out.exists() or out.is_symlink():
        raise FileExistsError(f"Refusing to replace {out}")
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp) / "bundle"
        stage.mkdir()
        if pair:
            if name not in PAIRS or "control" in options:
                raise ValueError("A registered pair includes both polarities")
            for family in PAIRS[name]:
                for control in (False, True):
                    case = stage / (family + ("-sat" if control else ""))
                    case.mkdir()
                    _write(case, family, depth, dict(options, control=control))
        else:
            _write(stage, name, depth, options)
        stage.rename(out)


def verify(folder):
    """Check all canonical files, without trusting the stored checksums."""
    folder = Path(folder)
    spec = json.loads((folder / "metadata.json").read_bytes())
    with TemporaryDirectory() as tmp:
        ref = Path(tmp)
        if spec["format"] not in (1, 2):
            raise ValueError("Unsupported bundle format")
        _write(ref, spec["family"], spec["depth"], spec["options"], spec["format"])
        for item in ref.iterdir():
            if item.read_bytes() != (folder / item.name).read_bytes():
                raise ValueError(f"Regeneration mismatch in {item.name}")
    return spec
