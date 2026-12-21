# Held Word and Fresh Word

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Held Word | [Kripke structure and BMC translation](held-kripke.md) | [Proof](held-proof.md) |
| Fresh Word | [Kripke structure and BMC translation](fresh-kripke.md) | [Proof](fresh-proof.md) |

Does holding a word change the number of decisions needed to expose a contradiction? Both machines start with a zero seven-bit register. Each compares two XOR folds of the same selected word, one in index order and one with even positions first. These folds always agree. The main alarm latches disagreement. The control latches agreement.

**Held Word** loads the first input and keeps it. Branching on its seven bits suffices at every depth.

**Fresh Word** holds the reset word initially, then loads a new input on each subsequent update. The $K-1$ effective refreshes each supply seven bits.

## Strong UP backdoors

The exact minima are $7$ and $7(K-1)$, even allowing decisions on gate IDs. At $K=5$ this gives 7 versus 28. The selector changes polarity while unsigned supports remain identical clause by clause.

C39–C40 and C42–C43 propose bounds for learning and SAT controls respectively. Their comparisons C41 and C44 remain open. The strong UP result alone does not establish either comparison.

## Proofs and related bounds

- [C12 · Held Word](held-proof.md)
- [C13 · Fresh Word](fresh-proof.md)
- [C39 · Held learning](held-learning.md) · proposed
- [C40 · Fresh learning](fresh-learning.md) · proposed
- [C42 · Held control](held-control.md) · proposed
- [C43 · Fresh control](fresh-control.md) · proposed

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair backdoor --depth 5 --out out/word-k5
```

[Constructor `words`](../../../src/bmcbench/families/parity.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
