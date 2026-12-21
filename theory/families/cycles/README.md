# Rings and Cylinder

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Rings | [Kripke structure and BMC translation](rings-kripke.md) | [Proof](rings-proof.md) |
| Cylinder | [Kripke structure and BMC translation](cylinder-kripke.md) | [Proof](cylinder-proof.md) |

Can changing horizontal connectivity make a local parity contradiction global? Each row has $b=3\max(2,\lceil K/2\rceil)$ vertices. Every vertex checks even parity of its left, incoming, right and outgoing edges. Summing over a cycle cancels each horizontal bit twice. Even incoming parity therefore implies even outgoing parity.

**Rings** closes a separate cycle every three vertices. Only the first triangle is needed to rule out the target.

**Cylinder** closes one cycle around the entire row. In both machines the initial vertical bits are zero. The main query requires only the first terminal bit set, contradicting parity. The control accepts all zeros.

## Resolution and summary support

Rings has resolution width at most 5. Cylinder has width between $\lceil K/2\rceil$ and $3b$, giving a strict separation by $K=11$. The sequential clause and support optima are 4 versus $2^{b-1}$. At $K=5$, $b=9$ gives 4 versus 256 even though one final clause suffices.

See C20 in [Cylinder](cylinder-proof.md) and [C26b on backward support](../groups/support.md).

## Proofs and related bounds

- [C16 · Rings](rings-proof.md)
- [C17 · Cylinder](cylinder-proof.md)

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair width --depth 5 --out out/cycles-k5
```

[Constructor `cylinder`](../../../src/bmcbench/families/parity.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
