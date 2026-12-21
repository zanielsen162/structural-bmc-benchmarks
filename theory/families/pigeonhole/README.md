# Capped and Original Pigeonhole

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Capped Pigeonhole | [Kripke structure and BMC translation](capped-kripke.md) | [Proof](capped-proof.md) |
| Original Pigeonhole | [Kripke structure and BMC translation](original-kripke.md) | [Proof](original-proof.md) |

How much proof complexity remains if only a fixed prefix of holes is usable? Each step selects one previously unused hole. A clock selects the terminal limit. Use $C=K+1$ for physical capacity and $B=5$ for the cap by default. A pair requires $2\le K<C$.

**Capped Pigeonhole** permits only the first $\min(K-1,B)$ holes in the main query. The control flips the terminal suffix test. Choosing holes 1 through $K$ witnesses it.

**Original Pigeonhole** permits the first $K-1$ holes. Its control supplies an additional hole and allows $K$. Both mains demand $K$ distinct choices. The main circuits share their transition logic and differ in the selector wiring.

## Resolution resources

For fixed cap and $C=K+1$, Capped has linear length and bounded width and clause space. Original has exponential length and linear width and clause space. At $K=7$ the two limits are 5 and 6. The fixed $C=24$ catalogue rows are separate finite comparisons. The asymptotic statement uses growing capacity.

Use `--capacity` and `--cap` to change the schedule. Read the C23 boundary addendum in [Original](original-proof.md) alongside the comparison.

## Proofs and review status

- [C21 · Pigeonhole](original-proof.md)
- [C22 · Capped Pigeonhole](capped-proof.md)
- [C23 · Pigeonhole comparison](comparison.md)
- [C25 · Clause space](clause-space.md)

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair pigeonhole --depth 7 --out out/pigeonhole-k7
```

[Constructor `build`](../../../src/bmcbench/families/pigeonhole.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
