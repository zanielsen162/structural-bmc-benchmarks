"""Replay the original solver screen against a regenerated benchmark bundle."""
import argparse
from collections import defaultdict, deque
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from time import monotonic


from bmcbench.artifacts import verify
from bmcbench.registry import build
from bmcbench.core.unroll import unroll

VERSION = "2.1.3 f13d74439a5b5c963ac5b02d05ce93a8098018b8"


def pins(cadical, drat_trim):
    # The archived CaDiCaL launcher uses a sibling ELF executable.
    return {
        cadical: "565cea374a562d47d0347e12d514f0c0331b0e128c308f45c52c674bbc503855",
        cadical.with_suffix(".elf"): "e18ef18fb399fd7d0ef86a3c8d01e011545a1856e5d92e5f0df7e1467010573f",
        drat_trim: "7646115a92cf14a04f9827c4402efa28870986b677fe8c03812691f00b83f27d",
    }


OUTPUTS = ("up.cnf", "check.cnf", "pre.cnf", "proof.drat", "pre.log", "search.log", "drat.log")


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def up(clauses):
    """Root unit propagation. Preserve clause order, multiplicity and IDs.

    Collapse repeated literals in first-occurrence order and drop tautologies.
    Return [()] on contradiction, [] on satisfaction. For each live clause
    size[i] counts its unfalsified literals. A satisfied clause has size zero.
    """
    rows, size, queue = [], [], deque()
    occurs = defaultdict(list)
    for clause in clauses:
        row = dict.fromkeys(clause)
        if not row:
            return [()]
        if any(-x in row for x in row):
            continue
        for x in row:
            occurs[x].append(len(rows))
        rows.append(tuple(row))
        size.append(len(row))
        if len(row) == 1:
            queue.append(rows[-1][0])

    true = set()
    while queue:
        lit = queue.popleft()
        if -lit in true:
            return [()]
        if lit in true:
            continue
        true.add(lit)
        for i in occurs[lit]:
            size[i] = 0
        for i in occurs[-lit]:
            if size[i] == 0:
                continue
            size[i] -= 1
            if size[i] == 0:
                return [()]
            if size[i] == 1:
                queue.append(next(x for x in rows[i] if -x not in true))
    return [tuple(x for x in row if -x not in true)
            for i, row in enumerate(rows) if size[i]]


def _mirror(folder, clauses):
    """Validate and copy header and clause bytes. Never edit the raw file."""
    with (folder / "model.cnf").open("rb") as src, (folder / "check.cnf").open("xb") as dst:
        header = src.readline()
        p, kind, n, m = header.split()
        n = int(n)
        if (p, kind) != (b"p", b"cnf") or n < 0 or int(m) != len(clauses):
            raise ValueError("DIMACS header mismatch")
        dst.write(header)
        lines = (line for line in src if not re.fullmatch(rb"c iter [0-9]+ *\n", line))
        for i, (line, clause) in enumerate(zip(lines, clauses, strict=True), 1):
            if tuple(map(int, line.split())) != (*clause, 0) or any(
                    not 1 <= abs(lit) <= n for lit in clause):
                raise ValueError(f"frame/raw mismatch at clause {i}")
            dst.write(line)
    return n


def _run(folder, stage, argv, timeout):
    log = folder / (stage + ".log")
    info = dict(argv=argv, log=log.name, returncode=None, timed_out=False)
    env = {k: v for k, v in os.environ.items() if not k.startswith("CADICAL_")}
    started = monotonic()
    try:
        with log.open("xb") as out:
            run = subprocess.run(argv, cwd=folder, env=env, stdout=out, stderr=subprocess.STDOUT,
                                 timeout=timeout)
        info["returncode"] = run.returncode
    except subprocess.TimeoutExpired:
        info.update(timed_out=True, error=f"wall timeout at {timeout} s")
    except OSError as e:
        info["error"] = str(e)
    info["wall_s"] = round(monotonic() - started, 6)
    return info


def _read_cadical(folder, info):
    """Accept only matching exit codes and result lines. Missing counts stay null."""
    if "error" in info:
        return None, ""
    log = (folder / info["log"]).read_text(errors="replace")
    for name in ("conflicts", "decisions"):
        counts = re.findall(rf"^c {name}: +([0-9]+)\b", log, re.M)
        info[name] = int(counts[0]) if len(counts) == 1 else None
    results = {"c UNKNOWN": (0, "UNKNOWN"), "s UNKNOWN": (0, "UNKNOWN"),
               "s SATISFIABLE": (10, "SAT"), "s UNSATISFIABLE": (20, "UNSAT")}
    found = [results[line] for line in log.splitlines() if line in results]
    if (len(found) != 1 or found[0][0] != info["returncode"] or
            f"c Version {VERSION}\n" not in log or
            not log.rstrip().endswith(f"c exit {info['returncode']}")):
        info["error"] = f"incomplete or inconsistent solver output, exit {info['returncode']}"
        return None, log
    return found[0][1], log


def _model_valid(log, n, clauses):
    """Require a total witness with one literal per ID and a terminal zero."""
    try:
        witness = [int(word) for line in log.splitlines() if line.startswith("v ")
                   for word in line.split()[1:]]
    except ValueError:
        return False
    if len(witness) != n + 1 or witness.pop() != 0 or set(map(abs, witness)) != set(range(1, n + 1)):
        return False
    true = set(witness)
    return all(any(lit in true for lit in clause) for clause in clauses)


def _checks(folder, frames, record, failed, unresolved, cadical, drat_trim):
    for path, expected in pins(cadical, drat_trim).items():
        actual = sha256(path)
        record["tools"][path.name] = dict(path=str(path), sha256=actual)
        if actual != expected:
            raise ValueError(f"binary changed: {path}")
    raw = sha256(folder / "model.cnf")
    clauses = [tuple(c) for frame in frames for c in frame]
    n = _mirror(folder, clauses)
    residual = up(clauses)
    record["up_conflict"] = residual == [()]
    if record["up_conflict"]:
        failed.append("root UP conflict")
    with (folder / "up.cnf").open("x", encoding="ascii") as out:
        print("p cnf", n, len(residual), file=out)
        for clause in residual:
            print(*clause, 0, file=out)

    timeout, runs = record["timeout_s"], record["runs"]
    # --stats prints zero counters that default verbosity can silently omit.
    base = [str(cadical), f"--seed={record['seed']}", "--stats"]
    pre = base + ["-P1", "-c", "0", "-o", "pre.cnf", "model.cnf"]
    search = base + ["model.cnf", "proof.drat"]
    for stage, command in (("pre", pre), ("search", search)):
        run = runs[stage] = _run(folder, stage, command, timeout)
        result, log = _read_cadical(folder, run)
        record["pre" if stage == "pre" else "result"] = result
        if "error" in run:
            unresolved.append(f"{stage}: {run['error']}")
            continue
        if run["conflicts"] is None or run["decisions"] is None:
            unresolved.append(f"{stage}: missing conflicts or decisions")
        if stage == "pre":
            if (run["conflicts"] or run["decisions"] or
                    "c enabling 1 initial rounds of preprocessing" not in log or
                    "c setting conflict limit to 0 conflicts" not in log or
                    not (folder / "pre.cnf").is_file()):
                unresolved.append("pre: unexpected budget, search activity or missing output")
            if result == "UNSAT" or (result == "SAT" and not record["sat_control"]):
                failed.append(f"preprocessing decided {result}")
            continue

        record.update(conflicts=run["conflicts"], decisions=run["decisions"])
        if result == "UNKNOWN":
            unresolved.append("search: UNKNOWN")
        elif result == "SAT":
            record["model_valid"] = _model_valid(log, n, clauses)
            if not record["model_valid"]:
                failed.append("SAT model missing or invalid")
            if not record["sat_control"]:
                failed.append("main query SAT")
        elif result == "UNSAT":
            if record["sat_control"]:
                failed.append("SAT control UNSAT")
            if run["conflicts"] == 0:
                failed.append("zero search conflicts")
            if "writing binary proof trace" not in log or not (folder / "proof.drat").is_file() or not (folder / "proof.drat").stat().st_size:
                unresolved.append("missing binary proof")
                continue
            cmd = [str(drat_trim), "check.cnf", "proof.drat"]
            proof = runs["drat"] = _run(folder, "drat", cmd, timeout)
            if "error" in proof or proof["returncode"] not in (0, 1):
                unresolved.append(f"drat: {proof.get('error', proof['returncode'])}")
                continue
            lines = (folder / proof["log"]).read_text(errors="replace").splitlines()
            record["drat_verified"] = (
                proof["returncode"] == 0 and [s for s in lines if s.startswith("s ")] == ["s VERIFIED"]
                and "c trivial UNSAT" not in lines
                and f"c parsing input formula with {n} variables and {len(clauses)} clauses" in lines
            )
            if not record["drat_verified"]:
                failed.append("DRAT verification failed")
    if raw != sha256(folder / "model.cnf"):
        unresolved.append("raw input changed during checks")


def check(folder, frames, sat_control=False, *, cadical, drat_trim, timeout=120, seed=0):
    """Return JSON-ready evidence. The wall timeout is per process.

    For a control, accepted means that the SAT witness passed. Main cases
    additionally require an undecided screen, positive conflicts and DRAT.
    A failed or incomplete run must use a fresh directory for a retry.
    """
    folder = Path(folder)
    failed, unresolved = [], []
    record = dict(accepted=False, sat_control=sat_control, status="unresolved", reasons=[],
                  up_conflict=None, pre=None, result=None, conflicts=None, decisions=None,
                  drat_verified=None, model_valid=None, sha256={}, tools={}, runs={},
                  timeout_s=timeout, seed=seed, cadical_version=VERSION, cwd="case directory",
                  environment="CADICAL_* removed", solver_py_sha256=sha256(Path(__file__)))
    stale = [name for name in OUTPUTS if os.path.lexists(folder / name)]
    if stale:
        record["reasons"] = [f"refusing to overwrite {', '.join(stale)}"]
        return record
    try:
        _checks(folder, frames, record, failed, unresolved, cadical, drat_trim)
    except (OSError, ValueError, KeyError, MemoryError) as e:
        unresolved.append(f"{type(e).__name__}: {e}")
    for name in ("model.cnf", *OUTPUTS):
        try:
            if (folder / name).is_file():
                record["sha256"][name] = sha256(folder / name)
        except OSError as e:
            unresolved.append(f"{name}: {e}")
    record["reasons"] = failed + unresolved
    record["status"] = "unresolved" if unresolved else "fail" if failed else "pass"
    record["accepted"] = record["status"] == "pass"
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--cadical", required=True, type=Path)
    parser.add_argument("--drat-trim", required=True, type=Path)
    parser.add_argument("--timeout", type=int, default=120)
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("timeout must be positive")
    spec = verify(args.case)
    depth = spec["depth"]
    model = build(spec["family"], depth, **spec["options"])
    frames, _, _, _ = unroll(model, depth)

    # Keep the raw bundle immutable. Even failed checks get their own evidence.
    args.out.mkdir(parents=True, exist_ok=False)
    raw = args.out / "model.cnf"
    raw.write_bytes((args.case / "model.cnf").read_bytes())
    if sha256(raw) != spec["cnf_sha256"]:
        parser.error("case changed after verification")
    record = check(args.out, frames, spec["expected"] == "SAT",
                   cadical=args.cadical.resolve(), drat_trim=args.drat_trim.resolve(),
                   timeout=args.timeout)
    record["case"] = spec
    (args.out / "result.json").write_text(json.dumps(record, indent=2) + "\n")
    print(spec["family"], record["result"], record["status"], *record["reasons"])
    return 0 if record["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
