# Cylinder · Kripke structure

[General unrolling](../../encoding.md) · [Pair comparison](README.md)

For $K\ge2$, let $M=(S,S_0,\delta,L)$ over $AP=\{p\}$. Check
$\varphi=\mathbf G p$. Below, $L(w)=\varnothing$ when $B(w)=1$ and
$L(w)=\{p\}$ otherwise. The transition relation contains exactly the
successors specified by the choices below. All updates are simultaneous.

## Kripke structure

Put $b=3\max(2,\lceil K/2\rceil)$ and let $U=\{0,1\}^b$.
Partition the columns into consecutive cycles of length $r=b$.
Write $a(i)$ for the predecessor of $i$ within its cycle, wrapping at the start.

1. **State space.** $S=\{0,1\}\times U$. In $(v,z)$, $v$ records validity
   and $z$ is the vector of incoming vertical edge bits.
2. **Initial states.** $S_0=\{(1,0^b)\}$.
3. **Transition relation.** Choose horizontal bits $x\in U$ and outgoing
   vertical bits $y\in U$. The successor is $(v\land E(z,x,y),y)$, where

$$
E(z,x,y)=\bigwedge_{i=0}^{b-1}
[x_{a(i)}\oplus z_i\oplus x_i\oplus y_i=0].
$$

4. **Labeling.** $B(v,z)=v\land[z=(1,0,\ldots,0)]$.

## BMC translation

Use $b+1$ latches and $2b+1$ inputs including enable. Fold each vertex's
four bits from left to top to right to bottom. Reduce the even-parity
checks by conjunction and store $y$ directly.

At $K=5$ there are nine columns in a single cycle. Summing all nine vertex equations cancels the horizontal edges.
On every valid step each horizontal bit occurs twice in its cycle,
so vertical parity stays even on that cycle. The target has odd parity
on the first cycle. The control requests $z=0^b$ and accepts zero inputs.

Writing $w_i$ for the state at time $i$, the output is $Y_i=e_i\land B(w_i)$. Use the [endpoint
query](../../encoding.md) with the appropriate main or control predicate.

[Structural proof](cylinder-proof.md) · [Generator for `cylinder`](../../../src/bmcbench/families/parity.py)
