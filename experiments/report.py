"""Read saved checkpoints, including missing, failed and incomplete pairs."""
import argparse
import csv
import json
from pathlib import Path
from statistics import median

from .sweep import cases, jobs


def write_csv(path, rows):
    tmp = path.with_suffix(".partial")
    with tmp.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(path)


def summarize(rows):
    groups = {}
    for row in rows:
        key = row["pair"], row["K"], row["C"]
        groups.setdefault(key, {})[row["side"], row["control"], row["seed"]] = row
    for (pair, k, capacity), data in groups.items():
        controls = all(data[side, True, 0]["status"] == "pass" for side in ("left", "right"))
        seeds = [s for side, control, s in data if side == "left" and not control]
        matched = [(data["left", False, s], data["right", False, s]) for s in seeds]
        good = [(a, b) for a, b in matched if controls and a["status"] == b["status"] == "pass"]
        entry = dict(pair=pair, K=k, C=capacity, controls_pass=controls,
                     planned=len(seeds), matched=len(good), excluded=len(seeds)-len(good))
        for metric in ("conflicts", "decisions", "search_s", "proof_bytes"):
            # Pair before aggregating. One timeout must never leave a singleton.
            deltas = [b[metric]-a[metric] for a, b in good
                      if a[metric] is not None and b[metric] is not None]
            entry["median_right_minus_left_"+metric] = median(deltas) if deltas else None
        yield entry


def report(root):
    config = json.loads((root/"config.json").read_text())
    seeds = json.loads((root/"seeds.json").read_text())
    rows = []
    selection = list(cases(config["pair"], config["depths"]))
    for case, seed in jobs(selection, seeds):
        base = root / case.key
        run = base / f"seed-{seed}"
        record = run / "result.json"
        r = json.loads(record.read_text()) if record.exists() else {}
        search = r.get("runs", {}).get("search", {})
        proof = run / "proof.drat"
        metrics = base / "measurements.json"
        m = json.loads(metrics.read_text()) if metrics.exists() else {}
        raw = m.get("raw", {})
        rows.append(dict(pair=case.pair, K=case.k, C=case.capacity, claims=case.claims,
                         family=case.name, side=case.side, control=case.control, seed=seed,
                         theoretical=json.dumps(m["theoretical"], sort_keys=True) if m.get("theoretical") else None,
                         status=r.get("status", "pending"), reasons=" | ".join(r.get("reasons", [])),
                         result=r.get("result"), pre=r.get("pre"), conflicts=r.get("conflicts"),
                         decisions=r.get("decisions"), search_s=search.get("wall_s"),
                         timed_out=any(x["timed_out"] for x in r["runs"].values()) if r else None,
                         proof_bytes=proof.stat().st_size if proof.exists() and r.get("drat_verified") else None,
                         n=raw.get("n"), m=raw.get("m"), merges=raw.get("M"),
                         max_degree=raw.get("max_degree"), h_max=max(raw.get("interface_sizes", []), default=None),
                         frame_pw_upper=m.get("max_frame_incidence_pw_upper"),
                         partition_Q=m.get("first_frame_partition_Q"),
                         sha256=r.get("sha256", {}).get("model.cnf"), evidence=str(run.relative_to(root))))
    write_csv(root / "trials.csv", rows)
    write_csv(root / "paired.csv", list(summarize(rows)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    report(parser.parse_args().root)
