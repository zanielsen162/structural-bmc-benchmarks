# Expanding Blocks · Kripke structure

[General unrolling](../../encoding.md) · [Pair comparison](README.md)

For $K\ge2$, let $M=(S,S_0,\delta,L)$ over $AP=\{p\}$. Check
$\varphi=\mathbf G p$. Below, $L(w)=\varnothing$ when $B(w)=1$ and
$L(w)=\{p\}$ otherwise. The transition relation contains exactly the
successors specified by the choices below. All updates are simultaneous.

## Kripke structure

Choose hubs $u_i,v_j$ for $0\le i,j<8$ and private bits $w_{ija}$
for $0\le a<2K$. Write $y$ for these choices. Define
$$
D(y)=\bigwedge_{i=0}^7\bigwedge_{j=0}^7\bigwedge_{a=0}^{2K-1}
\neg((u_i\land w_{ija})\land v_j).
$$

1. **State space.** $S=\{0,1\}\times\{0,1\}^{12}$. The state $(v,z)$
   stores a prefix-validity bit and the previous twelve-bit word.
2. **Initial states.** $S_0=\{(1,0^{12})\}$.
3. **Transition relation.** Choose $y$ as above and eleven free bits
   $x_1,\ldots,x_{11}$. Set $a=(D(y),x_1,\ldots,x_{11})$.
   For bit parity $\pi$, the successor is $(v\land[\pi(a)=0],a)$.
4. **Labeling.** $B(v,z)=v\land[\pi(z)=1]$. The target requires a valid
   prefix ending in an odd word.

## BMC translation

Within row $i$ exactly $2K$ terms use each $v_j$, so the row touches all eight second hubs. Build the inner product first. Reduce each row separately before combining the eight row roots. This fixes the placement of the $128K$ private inputs in the interaction graph.

The thirteen latches store $v$ and $z$. The update folds $a$ in index
order. The output folds $z$ with even positions first, counting from
zero. Since $z'=a$, validity implies even stored parity. The SAT control
uses $v\land[\pi(z)=0]$. For any choice of $y$, set $x_1=D(y)$ and
all other free bits to zero. Enable only the last frame.

Writing $w_i$ for the state at time $i$, the output is $Y_i=e_i\land B(w_i)$. Use the [endpoint
query](../../encoding.md) with the appropriate main or control predicate.

[Structural proof](expanding-proof.md) · [Generator for `expanding`](../../../src/bmcbench/families/wiring.py)
