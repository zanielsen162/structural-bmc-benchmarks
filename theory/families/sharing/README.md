# Shared and Distributed Gates

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Shared Gates | [Kripke structure and BMC translation](shared-kripke.md) | [Proof](shared-proof.md) |
| Distributed Gates | [Kripke structure and BMC translation](distributed-kripke.md) | [Proof](distributed-proof.md) |

Can reusing one input change the cost of reducing the formula to 2-CNF? Take $n=32K$. Each side reduces $n$ negated products to one data bit in the [common parity machine](../../encoding.md#shared-parity-machine).

**Shared Gates** uses $\neg(y_0\land y_{i+1})$ at every position $0\le i<n$. One hub appears in every product.

**Distributed Gates** uses $\neg(y_i\land y_{i+1})$. Consecutive products share just the intermediate input.

## Degree and strong 2-CNF backdoors

Maximum occurrence degree is $64K$ versus 11. With $T=K+1$, the minimum strong 2-CNF backdoor is at most $(22K+23)T+1$ on Shared and exactly $(32K+23)T+1$ on Distributed. At $K=3$, the higher-degree side needs at most 357 variables, versus 477 on the other side. See C31 in the Distributed review.

## Proofs and review status

- [C27 · Shared Gates](shared-proof.md)
- [C28 · Distributed Gates](distributed-proof.md)

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair sharing --depth 3 --out out/sharing-k3
```

[Constructor `sharing`](../../../src/bmcbench/families/wiring.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
