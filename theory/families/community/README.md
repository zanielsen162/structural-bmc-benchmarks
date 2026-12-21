# Modular and Expanding Blocks

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Modular Blocks | [Kripke structure and BMC translation](modular-kripke.md) | [Proof](modular-proof.md) |
| Expanding Blocks | [Kripke structure and BMC translation](expanding-kripke.md) | [Proof](expanding-proof.md) |

How much community structure survives when products cross between hub groups? In each frame eight rows each contain eight groups of $2K$ terms. A term combines a row hub, a private input and a second hub. The resulting reduction supplies the [common parity machine](../../encoding.md#shared-parity-machine).

**Modular Blocks** connects each row $i$ only to second hub $v_i$. This gives a natural partition into row communities and the remaining logic in each frame.

**Expanding Blocks** connects each row equally to all eight second hubs. The weighted degree multiset stays the same.

## Maximum weighted modularity

For $T=K+1$, Modular satisfies $Q^*>1-11/(64T)$ and Expanding satisfies $Q^*\le1-4/(15T)$. The gap in these bounds is positive but shrinks with depth. C35 appears in the Expanding review.

The measurement tool groups IDs by their first frame. Its score is for one partition. The Modular proof also separates rows within frames, so its witness can give a stronger lower bound.

## Proofs and review status

- [C33 · Modular Blocks](modular-proof.md)
- [C34 · Expanding Blocks](expanding-proof.md)

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair community --depth 3 --out out/community-k3
```

[Constructor `blocks`](../../../src/bmcbench/families/wiring.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
