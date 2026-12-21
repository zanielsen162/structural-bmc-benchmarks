# Held Word · Kripke structure

[General unrolling](../../encoding.md) · [Pair comparison](README.md)

For $K\ge2$, let $M=(S,S_0,\delta,L)$ over $AP=\{p\}$. Check
$\varphi=\mathbf G p$. Below, $L(w)=\varnothing$ when $B(w)=1$ and
$L(w)=\{p\}$ otherwise. The transition relation contains exactly the
successors specified by the choices below. All updates are simultaneous.

## Kripke structure

Each word lies in $U=\{0,1\}^7$. Let $P(u)$ be the XOR fold in
order $0,1,2,3,4,5,6$ and $Q(u)$ the fold in order $0,2,4,6,1,3,5$.

1. **State space.** $S=\{0,1\}^2\times U$. In $(s,a,z)$, $s$ records
   whether the machine has started, $a$ is a latched alarm and $z$ the word.
2. **Initial states.** $S_0=\{(0,0,0^7)\}$.
3. **Transition relation.** Choose any $x\in U$. Set $q=\neg s$ and
   $u_i=(q\land x_i)\lor(\neg q\land z_i)$ for each bit. The successor is
   $(1,a\lor(P(u)\oplus Q(u)),u)$.
4. **Labeling.** $B(s,a,z)=a$. A violation means that some selected
   word made the two parity computations disagree.

## BMC translation

The nine state bits are latches. There are seven fresh word inputs and one
enable per frame. At time zero the selector loads the input. Once started, the register holds that word. For $K=3$ the three updates select $x_0,x_0,x_0$, writing $x_t$ for the entire time-$t$ input.

Both folds use the newly selected word. Since XOR is invariant under
permutation, the main alarm stays low. The control complements the
disagreement bit before combining it with the previous alarm. All-zero word
inputs set the control alarm on the first transition. Keep enables low
until $K$. Preserve both fold circuits even though their values agree.

Writing $w_i$ for the state at time $i$, the output is $Y_i=e_i\land B(w_i)$. Use the [endpoint
query](../../encoding.md) with the appropriate main or control predicate.

[Structural proof](held-proof.md) · [Generator for `held`](../../../src/bmcbench/families/parity.py)
