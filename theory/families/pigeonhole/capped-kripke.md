# Capped Pigeonhole · Kripke structure

[General unrolling](../../encoding.md) · [Pair comparison](README.md)

For $K\ge2$, let $M=(S,S_0,\delta,L)$ over $AP=\{p\}$. Check
$\varphi=\mathbf G p$. Below, $L(w)=\varnothing$ when $B(w)=1$ and
$L(w)=\{p\}$ otherwise. The transition relation contains exactly the
successors specified by the choices below. All updates are simultaneous.

## Kripke structure

Let $[n]=\{1,\ldots,n\}$ and $H=[C-1]$. Choose $2\le K<C$ and a cap $B_0\ge1$ (default 5). Put $r(t)=\min(t-1,B_0)$ for $2\le t<C$. At $t=C$ put $r(C)=C-1$ because the circuit retains its original done selector.

1. **State space.** $S=\{0,\ldots,C\}\times 2^H\times\{0,1\}$.
   In $(t,O,v)$, $t$ counts completed placements, $O$ records occupied
   holes and $v$ says all placements have been valid.
2. **Initial states.** $S_0=\{(0,\varnothing,1)\}$.
3. **Transition relation.** For $t<C$ choose any $X\subseteq H$,
   including invalid choices. Move to
   $(t+1,O\cup X,v\land[|X|=1]\land[X\cap O=\varnothing])$.
   At $t=C$ every state has a self-loop.
4. **Labeling.** For $t<2$ put $B(t,O,v)=0$. Otherwise
   $B(t,O,v)=v\land[O\subseteq[r(t)]]$.

## BMC translation

| Component | Boolean representation |
| --- | --- |
| $t$ | One-hot step latches for $0,\ldots,C-1$ and a done latch for $C$ |
| $O$ | One occupancy latch per hole, updated by union while active |
| $v$ | One validity latch, initially true |
| $X$ | One input per hole, with prefix tests for multiple selections |

The output combines enable, validity and the selected clock test.
A suffix OR detects occupation beyond $r(t)$. Negating it tests containment.
At depth $K$, validity implies $|O|=K$, whereas $r(K)<K$.

The control flips the selected suffix condition for $2\le t<C$ and leaves the done selector alone. Choosing holes 1 through $K$ in order makes the suffix nonempty. At $C=8,K=7,B_0=5$ the main asks that holes 6 and 7 both be empty. The control needs at least one occupied.

Writing $w_i$ for the state at time $i$, the output is $Y_i=e_i\land B(w_i)$. Use the [endpoint
query](../../encoding.md) with the appropriate main or control predicate.

[Structural proof](capped-proof.md) · [Generator for `capped`](../../../src/bmcbench/families/pigeonhole.py)
