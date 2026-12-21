# Choosing a comparison

Use the pair key with `generate-pair` or either member with `generate`. The
left and right columns follow the [catalogue](../benchmarks/catalogue.csv).
K ≥ 2 is the depth and T = K + 1 counts complete frames. The entries summarize
the project claim ledger for the raw main formulas on the specified schedules.
C-numbers are project claim IDs. Review here means model-assisted project
review. The repository does not contain a formal proof checker for these bounds.

| Pair | Left / right | Parameter and estimates | Claims |
| --- | --- | --- | --- |
| structure | parity-path / parity-grid | Treewidth ≤ 13 versus ≥ 3 min(K,b) − 1. Shared IDs per cut 10 versus 3b + 7. | C11, C24 |
| backdoor | held / fresh | Minimum strong UP backdoor 7 versus 7(K − 1) | C18 |
| summary | balanced / concentrated | Sequential clause optimum 128K versus 2^(K+6) + 64(K−1) | C19, C26 |
| width | rings / cylinder | Resolution width ≤ 5 versus between ⌈K/2⌉ and 3b | C20 |
| pigeonhole | capped / original | Linear versus exponential resolution length. Bounded versus linear width and clause space. | C23, C25 |
| sharing | shared / distributed | Strong 2-CNF backdoor ≤ (22K + 23)T + 1 versus (32K + 23)T + 1 | C27, C28, C31 |
| sign | aligned / opposed | Strong Horn backdoor (96K + 45)T + 1 versus (128K + 45)T + 1. Input merges 32KT versus zero. | C29, C30, C32 |
| community | modular / expanding | Maximum weighted variable interaction graph modularity > 1 − 11/(64T) versus ≤ 1 − 4/(15T) | C33–C35 |
| chunk | frame-strip / frame-grid | Maximum incidence pathwidth within one frame in [6,12] versus [4K−2,4K+4] | C36, C37 individually. C38 comparison pending. |

## Which graph?

The historical `scalar` pair uses `path` and `grid`. Each vertex has one
bit. In the parity pair, its label is the XOR of three bits. Equal labels
allow different bit triples, for example 000 and 110. A path carries the
last vertex into the next row. A grid carries the entire row. Both use
b = max(3,K−1) by default and accept `--width` of at least 3.

For Parity Path the reviewed pathwidth upper bounds are 18 on the primal
graph and 19 on the incidence graph. For Parity Grid both lower bounds
are 3 min(K,b) − 1. The respective branchwidth estimates are ≤ 14 and
≥ 2 min(K,b). Later proposed improvements C45–C46 remain outside this
reviewed table. The chunk pair measures a single frame at a time.

## Other schedules

Rings and Cylinder use b = 3 max(2,⌈K/2⌉) columns. Rings closes each
three-column cycle separately. Cylinder joins the whole row into one cycle.
Pigeonhole uses physical capacity C = K + 1 and a fixed cap of 5 by default.
The comparison uses that schedule. A pair requires C > K. The original
alone permits C = K. Custom schedules and depths outside the catalogue
require their own empirical checks.

Strong Horn and 2-CNF backdoors count all variable IDs under restriction
alone. Held/Fresh and Aligned/Opposed preserve unsigned supports clause by
clause. A match on one statistic does not establish a causal effect on
solver time. The archived counts describe particular runs.

[Proof archive, review decisions and later refinements](proofs/README.md)
