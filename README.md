# Structural BMC Benchmarks

Generate matched bounded model checking instances and study how a structural
parameter changes across a pair. Each construction has a main UNSAT query and
a SAT control. The catalogue covers all nine pairs.

**[Read the theory](theory/README.md)** · [From Kripke structures to BMC](theory/encoding.md)

[Run and resume the paired experiment](experiments/README.md) · [Theorems and families](theory/theorems.md) · [Definitions](theory/definitions.md) · [Literature](theory/literature.md)

## First experiment

Use Python 3.10 or newer from the repository root. Generation and regression
tests use only the standard library. Each export requires a new destination.

```sh
export PYTHONPATH=src
python3 -m bmcbench list
python3 -m bmcbench generate-pair backdoor --depth 3 --out out/words
python3 -m bmcbench verify out/words/held
python3 -m bmcbench generate capped --depth 6 --capacity 7 --cap 5 --out out/php
```

The first export contains `held`, `fresh`, `held-sat` and `fresh-sat`. At depth
3 the two main formulas have identical unsigned clause supports. Their
minimum strong unit propagation backdoors have sizes 7 and 14. To generate
a single SAT case, add `--control` to `generate`. Installing with
`python3 -m pip install -e .` also provides the `bmcbench` command.

[Choose a pair](theory/theorems.md) · [Worked parity example](theory/families/groups/worked-example.md) ·
[Browse retained comparisons](benchmarks/catalogue.csv)

## Reading a case

At depth K, the query requires the output to be false at frames 0 through K−1
and true at K. Where a separate enable input exists, earlier conditions can
be masked. All K+1 chunks include their gate clauses, even the terminal chunk.

| File | Contents |
| --- | --- |
| model.aig | Binary AIGER circuit |
| model.cnf | Raw DIMACS with native frame comments |
| frame-map.json | Signed frame maps, clause ranges, gate order and shared IDs at each cut |
| metadata.json | Family, options, predicted result, sizes and CNF digest |
| profile.json | Raw clause statistics, occurrence counts, interface sizes and packing bounds |
| checksums.sha256 | Digests of the five files above |

The profile counts distinct occurring variables. The DIMACS header gives
the highest allocated ID and can include gaps. Horn and 2-CNF bounds come
from disjoint obstruction packings and their unions. See
[metrics.py](src/bmcbench/metrics.py) for the counting rules.

## Three checks with different scopes

1. `verify` regenerates a single case and compares all canonical files. It
   checks reproducibility. The expected SAT status is a generator prediction.
2. Run the unit tests and replay all 56 retained pair-depth rows below.
   Each row covers two main queries and two controls, giving 224 digests
   with 221 distinct values. The catalogue preserves earlier main-case
   measurements. Hash replay does not rerun those solver measurements.

```sh
export PYTHONPATH=src
python3 -m unittest discover -s tests
python3 benchmarks/check.py
# Optional independent unrolling with the original executable
python3 benchmarks/check.py --simplecar /path/to/simplecar
```

3. To check a proof or witness, use the optional [solver screen](experiments/screen.py)
   with the archived CaDiCaL 2.1.3 launcher, its sibling cadical.elf and
   drat-trim. The script checks their pinned digests before execution.
   Binaries are external. Each process has a 120-second default timeout.

```sh
python3 experiments/screen.py out/words/held --out out/check-held \
  --cadical /path/to/cadical --drat-trim /path/to/drat-trim
```

Inspect `result.json` and the logs in the new directory. A main case must
survive root propagation and one preprocessing round, incur search conflicts
and pass DRAT checking. Controls require a total satisfying assignment checked
against the raw clauses. Search starts from the original CNF. Only the
checker copy drops frame comments. A finite check cannot establish a theorem
for every depth.

## Source and conventions

The AIGER primitives derive from the CSE 216 planted-instance project by
Z. Nielsen and A. Pearson. The constructors and catalogue adapt the subsequent
BMC Instance Library experiments through Round 10. The Python unroller
targets simpleCAR revision `be608d0db48731cb430fe16e3150645671185472`.
Keep allocation order, signed latch substitution and frame comments stable
when editing [the core](src/bmcbench/core). The [registry](src/bmcbench/registry.py)
defines left/right order and parameter schedules. Add tests for a new family
before changing archival reference data.
