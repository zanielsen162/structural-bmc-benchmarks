# From Kripke structures to structural bounds

Start with **[Unrolling a Kripke structure into a BMC instance](encoding.md)**.
It derives the bounded safety query, specializes it to the enabled endpoint
used here and explains how the circuit becomes a sequence of CNF chunks.

Then pick a row. The construction note specifies the state space, initial
state, transition relation and labeling function, followed by the Boolean
translation and SAT control. Its companion proves properties of the raw
CNF. The pair column links to the comparison and additional results.

| Pair | Kripke structure and BMC translation | Structural proof |
| --- | --- | --- |
| [Parity Path and Parity Grid](families/parity-path-grid/README.md) | [Parity Path](families/parity-path-grid/parity-path-kripke.md) | [Proof for Parity Path](families/parity-path-grid/parity-path-proof.md) |
| [Parity Path and Parity Grid](families/parity-path-grid/README.md) | [Parity Grid](families/parity-path-grid/parity-grid-kripke.md) | [Proof for Parity Grid](families/parity-path-grid/parity-grid-proof.md) |
| [Held Word and Fresh Word](families/word/README.md) | [Held Word](families/word/held-kripke.md) | [Proof for Held Word](families/word/held-proof.md) |
| [Held Word and Fresh Word](families/word/README.md) | [Fresh Word](families/word/fresh-kripke.md) | [Proof for Fresh Word](families/word/fresh-proof.md) |
| [Balanced and Concentrated Groups](families/groups/README.md) | [Balanced Groups](families/groups/balanced-kripke.md) | [Proof for Balanced Groups](families/groups/balanced-proof.md) |
| [Balanced and Concentrated Groups](families/groups/README.md) | [Concentrated Groups](families/groups/concentrated-kripke.md) | [Proof for Concentrated Groups](families/groups/concentrated-proof.md) |
| [Rings and Cylinder](families/cycles/README.md) | [Rings](families/cycles/rings-kripke.md) | [Proof for Rings](families/cycles/rings-proof.md) |
| [Rings and Cylinder](families/cycles/README.md) | [Cylinder](families/cycles/cylinder-kripke.md) | [Proof for Cylinder](families/cycles/cylinder-proof.md) |
| [Capped and Original Pigeonhole](families/pigeonhole/README.md) | [Capped Pigeonhole](families/pigeonhole/capped-kripke.md) | [Proof for Capped Pigeonhole](families/pigeonhole/capped-proof.md) |
| [Capped and Original Pigeonhole](families/pigeonhole/README.md) | [Original Pigeonhole](families/pigeonhole/original-kripke.md) | [Proof for Original Pigeonhole](families/pigeonhole/original-proof.md) |
| [Shared and Distributed Gates](families/sharing/README.md) | [Shared Gates](families/sharing/shared-kripke.md) | [Proof for Shared Gates](families/sharing/shared-proof.md) |
| [Shared and Distributed Gates](families/sharing/README.md) | [Distributed Gates](families/sharing/distributed-kripke.md) | [Proof for Distributed Gates](families/sharing/distributed-proof.md) |
| [Aligned and Opposed Gates](families/signs/README.md) | [Aligned Gates](families/signs/aligned-kripke.md) | [Proof for Aligned Gates](families/signs/aligned-proof.md) |
| [Aligned and Opposed Gates](families/signs/README.md) | [Opposed Gates](families/signs/opposed-kripke.md) | [Proof for Opposed Gates](families/signs/opposed-proof.md) |
| [Modular and Expanding Blocks](families/community/README.md) | [Modular Blocks](families/community/modular-kripke.md) | [Proof for Modular Blocks](families/community/modular-proof.md) |
| [Modular and Expanding Blocks](families/community/README.md) | [Expanding Blocks](families/community/expanding-kripke.md) | [Proof for Expanding Blocks](families/community/expanding-proof.md) |
| [Frame Strip and Frame Grid](families/frames/README.md) | [Frame Strip](families/frames/strip-kripke.md) | [Proof for Frame Strip](families/frames/strip-proof.md) |
| [Frame Strip and Frame Grid](families/frames/README.md) | [Frame Grid](families/frames/grid-kripke.md) | [Proof for Frame Grid](families/frames/grid-proof.md) |

[Definitions](definitions.md) · [Theorems and review status](theorems.md) · [Literature](literature.md)
