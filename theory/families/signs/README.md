# Aligned and Opposed Gates

[General unrolling](../../encoding.md)

| Family | Construction | Structural properties |
| --- | --- | --- |
| Aligned Gates | [Kripke structure and BMC translation](aligned-kripke.md) | [Proof](aligned-proof.md) |
| Opposed Gates | [Kripke structure and BMC translation](opposed-kripke.md) | [Proof](opposed-proof.md) |

Can the sign of one wire per gadget change Horn distance? Both machines feed $32K$ gadgets to the [common parity machine](../../encoding.md#shared-parity-machine). Each gadget forms $g=u\land v$ and a second product $h$. Complementary selector literals choose between their contributions.

**Aligned Gates** uses $h=u\land\neg v$, retaining the sign of $u$.

**Opposed Gates** uses $h=\neg u\land\neg v$. This preserves every unsigned clause support, including variable degrees.

## Horn backdoors and merge count

With $T=K+1$, the exact strong Horn minima are $(96K+45)T+1$ and $(128K+45)T+1$. The input merge counts are $32KT$ and zero. At $K=3$ this gives 384 versus zero merges. Count a resolvable pair once even when multiple pivots are possible. Read the C30 and C32 pivot corrections in Opposed.

## Proofs and review status

- [C29 · Aligned Gates](aligned-proof.md)
- [C30 · Opposed Gates](opposed-proof.md)

## Generate both sides and their SAT controls

From the repository root, choose a new output directory.

```sh
PYTHONPATH=src python3 -m bmcbench generate-pair sign --depth 3 --out out/signs-k3
```

[Constructor `signs`](../../../src/bmcbench/families/wiring.py) · [Definitions](../../definitions.md) · [All theorems](../../theorems.md)
