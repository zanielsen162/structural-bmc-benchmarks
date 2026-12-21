# Theorems by family

[Kripke structures and proof notes](README.md) · [General unrolling](encoding.md)

Use the pair key with `generate-pair` or either member with `generate`. The
left and right columns follow the [catalogue](../benchmarks/catalogue.csv).
K ≥ 2 is the depth and T = K + 1 counts complete frames. The entries summarize
the project claim ledger for the raw main formulas on the specified schedules.
C-numbers are project claim IDs. Review here means model-assisted project
review. The repository does not contain a formal proof checker for these bounds.

| Pair | Left / right | Parameter and estimates | Claims |
| --- | --- | --- | --- |
| [structure](families/parity-path-grid/README.md) | parity-path / parity-grid | Treewidth ≤ 13 versus ≥ 3 min(K,b) − 1. Shared IDs per cut 10 versus 3b + 7. | C11, C24 |
| [backdoor](families/word/README.md) | held / fresh | Minimum strong UP backdoor 7 versus 7(K − 1) | C18 |
| [summary](families/groups/README.md) | balanced / concentrated | Sequential clause optimum 128K versus 2^(K+6) + 64(K−1) | C19, C26 |
| [width](families/cycles/README.md) | rings / cylinder | Resolution width ≤ 5 versus between ⌈K/2⌉ and 3b | C20 |
| [pigeonhole](families/pigeonhole/README.md) | capped / original | Linear versus exponential resolution length. Bounded versus linear width and clause space. | C23, C25 |
| [sharing](families/sharing/README.md) | shared / distributed | Strong 2-CNF backdoor ≤ (22K + 23)T + 1 versus (32K + 23)T + 1 | C27, C28, C31 |
| [sign](families/signs/README.md) | aligned / opposed | Strong Horn backdoor (96K + 45)T + 1 versus (128K + 45)T + 1. Input merges 32KT versus zero. | C29, C30, C32 |
| [community](families/community/README.md) | modular / expanding | Maximum weighted variable interaction graph modularity > 1 − 11/(64T) versus ≤ 1 − 4/(15T) | C33–C35 |
| [chunk](families/frames/README.md) | frame-strip / frame-grid | Maximum incidence pathwidth within one frame in [6,12] versus [4K−2,4K+4] | C36, C37 individually. C38 comparison pending. |

[Definitions](definitions.md) · [Encoding](encoding.md) · [Literature](literature.md) · [Experiment guide](../experiments/README.md)

## Claim index

Extracted from the BMC Instance Library family and round notes through 2026-12-21. This is a historical record of mathematical submissions and model-assisted reviews. Read the decisions and all addenda at the end of each file first. They supersede earlier wording and pending labels. C8–C37 have project review decisions. C38, C41 and C44 are open comparisons. C39–40, C42–43 and C45 are unreviewed submissions. The original course claims C1–C5 are separate from this series.

The arguments concern the stated raw export schemas. Physical files additionally require the audits specified in each decision. Historical script names and empirical checks refer to the original research archive. This repository provides the [portable unroller](../src/bmcbench/core/unroll.py) and [family registry](../src/bmcbench/registry.py). The original audit scripts and review transcripts are not bundled.

| Claim | Proof or comparison |
| --- | --- |
| C8 | [Parity Path](families/parity-path-grid/parity-path-proof.md) |
| C9 | [Parity Grid](families/parity-path-grid/parity-grid-proof.md) |
| C10 | [Sequential optimum](families/parity-path-grid/sequential-optimum.md) |
| C11 | [Parity Path and Grid](families/parity-path-grid/parity-grid-proof.md) |
| C12 | [Held Word](families/word/held-proof.md) |
| C13 | [Fresh Word](families/word/fresh-proof.md) |
| C14 | [Balanced Groups](families/groups/balanced-proof.md) |
| C15 | [Concentrated Groups](families/groups/concentrated-proof.md) |
| C16 | [Rings](families/cycles/rings-proof.md) |
| C17 | [Cylinder](families/cycles/cylinder-proof.md) |
| C18 | [Words](families/word/fresh-proof.md) |
| C19 | [Groups](families/groups/concentrated-proof.md) |
| C20 | [Cycles](families/cycles/cylinder-proof.md) |
| C21 | [Pigeonhole](families/pigeonhole/original-proof.md) |
| C22 | [Capped Pigeonhole](families/pigeonhole/capped-proof.md) |
| C23 | [Pigeonhole comparison](families/pigeonhole/comparison.md) |
| C24 | [Branchwidth](families/parity-path-grid/branchwidth.md) |
| C25 | [Clause space](families/pigeonhole/clause-space.md) |
| C26 | [Support](families/groups/support.md) |
| C27 | [Shared Gates](families/sharing/shared-proof.md) |
| C28 | [Distributed Gates](families/sharing/distributed-proof.md) |
| C29 | [Aligned Gates](families/signs/aligned-proof.md) |
| C30 | [Opposed Gates](families/signs/opposed-proof.md) |
| C31 | [Sharing](families/sharing/distributed-proof.md) |
| C32 | [Signs](families/signs/opposed-proof.md) |
| C33 | [Modular Blocks](families/community/modular-proof.md) |
| C34 | [Expanding Blocks](families/community/expanding-proof.md) |
| C35 | [Community](families/community/expanding-proof.md) |
| C36 | [Frame Strip](families/frames/strip-proof.md) |
| C37 | [Frame Grid](families/frames/grid-proof.md) |
| C38 | Open. Within-frame incidence pathwidth separates from K = 4 onward. See [C36](families/frames/strip-proof.md) and [C37](families/frames/grid-proof.md). |
| C39 | [Held learning](families/word/held-learning.md) |
| C40 | [Fresh learning](families/word/fresh-learning.md) |
| C41 | Open. Under the stated learning policy both minima separate from K = 9 onward. See [C39](families/word/held-learning.md) and [C40](families/word/fresh-learning.md). |
| C42 | [Held control](families/word/held-control.md) |
| C43 | [Fresh control](families/word/fresh-control.md) |
| C44 | Open. Fresh adds 4(K−1) to the weak UP minimum and 50 fixed gate outputs. See [C42](families/word/held-control.md) and [C43](families/word/fresh-control.md). |
| C45 | [Parity path refinement](families/parity-path-grid/path-refinement.md) |
