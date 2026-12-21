# Frame Strip and Frame Grid

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Frame Strip | [Kripke structure and BMC translation](strip-kripke.md) | [Proof](strip-proof.md) |
| Frame Grid | [Kripke structure and BMC translation](grid-kripke.md) | [Proof](grid-proof.md) |

How wide is the hardest individual frame? Both machines use $4K^2$ vertices on a torus. They scan columns, conjoin one negated product for each downward and rightward edge, then feed the result into the [common parity machine](../../encoding.md#shared-parity-machine).

**Frame Strip** arranges the vertices in $4\times K^2$. A column scan only needs a bounded frontier.

**Frame Grid** arranges them in $2K\times2K$. Both dimensions grow. The incidence graph of one chunk contains a subdivision of the toroidal grid.

## Maximum within-frame incidence pathwidth

The individual bounds are $6\le w\le12$ for Strip and $4K-2\le w\le4K+4$ for Grid. At $K=2$ the shapes coincide. At $K=4$ the Grid lower bound is 14, exceeding 12. C36 and C37 have individual project reviews. The paired claim C38 remains open.

These widths concern a single frame at a time. For the whole unrolling see [Parity Path and Grid](../parity-path-grid/README.md).

## Proofs and review status

- [C36 · Frame Strip](strip-proof.md)
- [C37 · Frame Grid](grid-proof.md)

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair chunk --depth 4 --out out/frames-k4
```

[Constructor `frames`](../../../src/bmcbench/families/wiring.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
