# Running the paired experiment

**Question.** As depth increases, does the solver need more search on the
side with a larger structural parameter? Held and Fresh, for instance, have
the same unsigned clause supports. Their minimum strong UP backdoors have
sizes 7 and 7(K−1). Compare the difference in conflicts at each K and see
whether it persists across seeds. A tie or reversal is informative.

This experiment uses CaDiCaL on the raw bounded formulas. It does not run
a proofdoor solver, compute optimal decompositions or establish that a
parameter causes a runtime difference. Several properties can change
together. The [proof archive](../theory/proofs/README.md) describes the bounds.

## Preview

Run from the repository root using Python 3.10+. These commands only
describe the plan. No tools are launched and no run directory is created.

```bash
export PYTHONPATH=src
python3 -m experiments.sweep
python3 -m experiments.sweep --seeds 50
```

The default is the 56 retained pair/depth/capacity rows in
[catalogue.csv](../benchmarks/catalogue.csv). Five seeds give 560 main
trials and 112 one-time SAT controls. The two capacity schedules for
pigeonhole are distinct. This is a selected sample of previously eligible
cases, so avoid generalizing its preprocessing pass rate to all depths.

## Start later

This shell setup uses the original project layout. The runner verifies
the launcher, its sibling cadical.elf and drat-trim against pinned hashes.
No installation, network access or simpleCAR process is required.

```bash
cd "$HOME/Desktop/courses/structural-bmc-benchmarks"
export PYTHONPATH=src
tools=(
  --cadical "$HOME/Desktop/courses/bmc-proofdoor-benchmarks/tools/bin/cadical"
  --drat-trim "$HOME/Desktop/courses/proofdoor-phase2/upstream/ProofDoorTools/bin/drat-trim"
)
```

For a small end-to-end check first, use one pair, one depth and one seed.
The following commands **start real work**.

```bash
python3 -u -m experiments.sweep --run "${tools[@]}" \
  --out out/smoke --pair backdoor --depths 3 --seeds 1
```

For the longer catalogue run, use a persistent terminal such as tmux.
Fifty seeds produce 5,600 main trials and 112 controls. The time limit
applies separately to preprocessing, search and proof checking. It is
not a wall-clock budget for the campaign. Proofs, CNFs and logs accumulate
on disk. Check free space after the first few rows and periodically after that.

```bash
python3 -u -m experiments.sweep --run "${tools[@]}" \
  --out out/catalogue-50 --seeds 50 --timeout 120
```

To study scaling beyond the catalogue, change depth in a separate directory.
For example, this plan extends the word pair with 20 seeds per depth.

```bash
python3 -u -m experiments.sweep --run "${tools[@]}" \
  --out out/words-long --pair backdoor --depths 3 5 8 12 16 21 32 48 64 96 128 \
  --seeds 20 --timeout 300
```

Custom depths replace the catalogue and use generator defaults, including
C = K+1 for pigeonhole. They lack the catalogue digest check. Check
feasibility before extending the harder families. More seeds examine
sensitivity to solver randomization. They do not create independent
formulas, and deterministic traces may repeat.

## Stop, resume and inspect

Use Ctrl+C and rerun the identical command to resume. Only one writer
should use an output directory. A completed seed directory is the checkpoint.
The interrupted trial starts again. Completed failures and timeouts stay in
the data. Use a new output directory to retry under a different timeout or
code revision. Increasing the seed count is allowed. Do not edit checkpoints.
The runner records source digests, tool paths and settings in config.json.

The report runs automatically on completion. To inspect an interrupted
campaign, regenerate its tables from the same checkout without launching
a solver. Substitute the actual output path if necessary.

```bash
python3 -m experiments.report out/catalogue-50
du -sh out/catalogue-50
```

- **trials.csv** has one row per planned job, including pending jobs, rejected
  screens and timeouts. An empty measurement means unavailable. Each row
  points to its evidence directory. Search time is elapsed seconds for the
  fresh search process including proof output, excluding DRAT checking.
- **paired.csv** groups by pair, depth and capacity. For each metric it takes
  the median of right minus left over same-seed main trials where both
  screens and both SAT controls passed. Positive means the right member
  used more. Read the excluded count before interpreting the median.
  Report failures separately because censoring can hide difficult cases.
- **result.json** records stage commands, timings, seed, hashes, proof or
  model validation and reasons for exclusion. DRAT file bytes describe
  one solver trace. They do not equal minimum resolution length.
- **measurements.json** lives beside the case bundle. It stores raw
  occurrence statistics, merge counts, packing bounds, cut sizes, layout
  bounds, modularity and the applicable theoretical prediction. Each
  prediction is conditional on the claim's export hypotheses. The runner
  does not repeat every signed-map audit in the original research archive.

## Measurement conventions

For a single existing case, run
`python3 -m bmcbench.measure out/words/held` after the root README example.
A variable stays live from its first through last clause in a scan. The peak
live count minus one bounds primal pathwidth from above. Adding the clause
vertex gives an incidence pathwidth upper bound. Scans use native order or
gate allocation order. Per-frame scans restart the intervals in each frame.
Neither scan needs to attain the bounds in the proofs.

For weighted modularity, group variables by the first frame in which they
occur. Split one unit of weight equally among the distinct variable pairs
of each non-unit clause. The score is for this partition alone and lower
bounds maximum modularity. It may miss structure inside a frame.

Every trial runs root propagation, one preprocessing round with zero search
budget, then a fresh search on the raw CNF. Controls use seed zero once.
Main seeds start at zero and alternate side order. UNSAT results require
positive search conflicts and a checked DRAT proof. SAT controls require
a total witness satisfying every raw clause. A preprocessing win on a main
case excludes that trial from the paired search comparison.
