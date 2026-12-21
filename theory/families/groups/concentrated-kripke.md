# Concentrated Groups · Kripke structure

[General unrolling](../../encoding.md) · [Pair comparison](README.md)

For $K\ge2$, let $M=(S,S_0,\delta,L)$ over $AP=\{p\}$. Check
$\varphi=\mathbf G p$. Below, $L(w)=\varnothing$ when $B(w)=1$ and
$L(w)=\{p\}$ otherwise. The transition relation contains exactly the
successors specified by the choices below. All updates are simultaneous.

## Kripke structure

Partition the coordinates of $U=\{0,1\}^{8K}$ into $K$ consecutive
groups of sizes $K+7,7,\ldots,7$.
Let $E(x)$ assert that every group of $x$ has even parity.

1. **State space.** $S=\{0,1\}\times U$, where $(v,z)$ records validity
   of the prefix and the most recent word.
2. **Initial states.** $S_0=\{(1,0^{8K})\}$.
3. **Transition relation.** For each $x\in U$, include
   $((v,z),(v\land E(x),x))$ in $\delta$.
4. **Labeling.** $B(v,z)=v\land\neg E(z)$. A violation would require
   a valid prefix whose final word has an odd group.

## BMC translation

Use one validity latch and $8K$ word latches. The $8K$ fresh input bits
are copied into the next state. The validity update folds each group in
index order. The output rechecks the stored groups in even-index then
odd-index order, numbering from zero within each group. Combine the
group tests by adjacent pairs, carrying an odd tail forward.

For $K=3$ the 24 coordinates split into $10+7+7$.
At time $K$, validity implies $E(z_K)$ directly from the last update.
The SAT control uses $v\land E(z)$ and admits the all-zero path.

Writing $w_i$ for the state at time $i$, the output is $Y_i=e_i\land B(w_i)$. Use the [endpoint
query](../../encoding.md) with the appropriate main or control predicate.

[Structural proof](concentrated-proof.md) · [Generator for `concentrated`](../../../src/bmcbench/families/parity.py)
