# Balanced and Concentrated Groups

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Balanced Groups | [Kripke structure and BMC translation](balanced-kripke.md) | [Proof](balanced-proof.md) |
| Concentrated Groups | [Kripke structure and BMC translation](concentrated-kripke.md) | [Proof](concentrated-proof.md) |

How many clauses express one step of memory? Both machines store $8K$ input bits and a validity flag. Validity requires even parity in every group of every word so far. A valid prefix cannot end in a word with an odd group. The control asks for an even word, witnessed by all zeros.

**Balanced Groups** uses $K$ groups of eight. Each group contributes 128 clauses.

**Concentrated Groups** moves one bit from each later group into the first. The sizes become $K+7,7,\ldots,7$ while the total stays fixed.

## Cost of the last summary

Both $c^*$ and $s^*$ equal $128K$ on Balanced and $2^{K+6}+64(K-1)$ on Concentrated. At $K=3$ this is 384 versus 640. The last summary alone accounts for this cost. Every earlier summary can be true.

The [worked example](worked-example.md) proves the odd-assignment count. C19 appears in the Concentrated review. Compare [Cycles](../cycles/README.md), where the expensive step is the dependency on the previous summary.

## Proofs and review status

- [C14 · Balanced Groups](balanced-proof.md)
- [C15 · Concentrated Groups](concentrated-proof.md)
- [C26 · Support](support.md)

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair summary --depth 3 --out out/groups-k3
```

[Constructor `groups`](../../../src/bmcbench/families/parity.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
