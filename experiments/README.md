# Generate instances and measure their structure

The two experiments can run independently. Generation writes a binary
AIGER circuit and its raw DIMACS unrolling for each case. Measurement reads
those saved files and their sidecars. Both use the Python 3.10+ standard
library. Neither launches a solver or changes the formulas.

From the repository root, run `export PYTHONPATH=src` in your shell.
Run `python3 -m bmcbench list` to see the pair keys and family names.

## 1. Generate AIGs and CNFs

Choose a new output directory for each example.

```sh
# One family at one depth. Add --control for its SAT variant.
python3 -m bmcbench generate held --depth 5 --out out/held

# Both families and both controls at one depth
python3 -m bmcbench generate-pair structure --depth 8 --out out/graphs

# One pair at several depths. Omit --pair for all nine pairs.
python3 -m bmcbench generate-batch --pair backdoor --depths 3 5 8 12 16 21 --out out/words

# All 56 retained comparisons, including both pigeonhole capacity schedules
python3 -m bmcbench generate-batch --catalogue benchmarks/catalogue.csv --out out/catalogue
```

The last command produces 224 bundles, checking every CNF digest against
the [catalogue](../benchmarks/catalogue.csv). Its historical conflicts and
decisions columns are unused. A custom depth list uses the [registry
defaults](../src/bmcbench/registry.py), including pigeonhole capacity K+1.
For custom parameters use `generate` or `generate-pair` with `--width` for
the parity graphs or `--capacity` and `--cap` for pigeonhole.

Each bundle includes `model.aig`, `model.cnf`, `metadata.json`,
`frame-map.json` and `checksums.sha256`. Keep them together. The batch
command also writes `plan.json` and groups bundles by pair and depth.
To resume an interrupted batch, repeat the same command. The generator
checks completed bundles and creates missing quartets. A changed plan
requires another destination.

## 2. Measure saved files

Use one bundle, one pair directory or an entire batch. These examples
assume you generated the corresponding inputs above.

```sh
python3 -m bmcbench measure out/held --out out/held-metrics
python3 -m bmcbench measure out/graphs --out out/graph-metrics
python3 -m bmcbench measure out/words --out out/word-metrics
python3 -m bmcbench measure out/catalogue --out out/catalogue-metrics
```

Measurement checks the four input digests, reads AIGER and DIMACS directly
and checks the frame ranges and shared IDs. It accepts earlier bundles
with a cached profile and recomputes the statistics from the files.
The output directory must be new. An incomplete batch or failed checksum
stops the report before publication. For one case printed as JSON, use
`python3 -m bmcbench.measure out/held`.

| Output | What it contains |
| --- | --- |
| `metrics.csv` | One row per bundle with its relative path, family, depth, control flag, parameters, file hashes and scalar measurements |
| `metrics.jsonl` | One JSON object per bundle with full histograms, individual cuts, per-frame bounds and a separate `theoretical` field |

### Reading the metrics

| Group | Interpretation |
| --- | --- |
| AIG size | Primary inputs, latches, outputs, AND gates and binary bytes |
| AIG depth | Longest AND path to the output and to any next-state function. Inputs and latch outputs start at level zero. Negation adds no level. |
| AIG fanout | Maximum uses of one nonconstant signal across AND pins, next-state roots and the output. Both polarities count together. |
| Raw CNF | Occurring variables, clauses, literals, file bytes, density, arity and occurrence degrees |
| Clause pairs | Resolvable pairs, pairs with merges, common signed literal count and normalized scores |
| Backdoors | Lower and upper bounds from greedy disjoint obstruction packing for Horn and 2-CNF |
| Temporal structure | Number of shared IDs at each cut and the maximum across cuts |
| Layout | Primal and incidence pathwidth upper bounds for native and gate allocation orders, plus within-frame bounds |
| Communities | Weighted modularity of the partition assigning each ID to its first frame |

For an example comparison, filter the word table to main queries and
compare Held and Fresh at the same depth. Their unsigned supports agree.
The [word proofs](../theory/families/word/README.md) give strong UP
backdoor sizes 7 and 7(K−1). Those optima are mathematical predictions.
The CSV reports only measurements and computed bounds. A missing value
is unknown or inapplicable. See [definitions](../theory/definitions.md)
for the exact counting conventions.
