# Parity Path and Parity Grid

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Parity Path | [Kripke structure and BMC translation](parity-path-kripke.md) | [Proof](parity-path-proof.md) |
| Parity Grid | [Kripke structure and BMC translation](parity-grid-kripke.md) | [Proof](parity-grid-proof.md) |

How much of one row must survive to check the next? Each vertex carries three bits. Its label is their XOR, so 000 and 110 agree. The default row width is $b=\max(3,K-1)$, adjustable with `--width` for $b\ge3$.

**Parity Path** carries the previous row's last vertex and compares it with the new first vertex. A second, rotated horizontal comparison preserves parity and matches Grid's gate count.

**Parity Grid** retains all $b$ vertices and compares corresponding columns. Both machines check adjacent vertices within each row. Once the prefix is valid, the first and last labels agree along a connected chain. Closing with unequal labels is impossible. The control requests equality instead.

## Width and interface

| Raw formula | Path | Grid |
| --- | --- | --- |
| Shared IDs at each cut | 10 | $3b+7$ |
| Primal and incidence treewidth | ≤ 13 | ≥ $3\min(K,b)-1$ |
| Primal / incidence pathwidth | ≤ 18 / ≤ 19 | both ≥ $3\min(K,b)-1$ |
| Branchwidth | ≤ 14 | ≥ $2\min(K,b)$ |

At $K=8$, Grid has 28 shared IDs and pathwidth at least 20. Both sides still have sequential clause optimum 32. C11 is in the Grid review. C45 proposes tighter upper bounds and awaits review.

## Proofs and review status

- [C8 · Parity Path](parity-path-proof.md)
- [C9 · Parity Grid](parity-grid-proof.md)
- [C10 · Sequential optimum](sequential-optimum.md)
- [C24 · Branchwidth](branchwidth.md)
- [C45 · Parity path refinement](path-refinement.md) · unreviewed

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair structure --depth 8 --out out/parity-path-grid-k8
```

[Constructor `encoded`](../../../src/bmcbench/families/graphs.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
