# Frame Strip · Kripke structure

[General unrolling](../../encoding.md) · [Pair comparison](README.md)

For $K\ge2$, let $M=(S,S_0,\delta,L)$ over $AP=\{p\}$. Check
$\varphi=\mathbf G p$. Below, $L(w)=\varnothing$ when $B(w)=1$ and
$L(w)=\{p\}$ otherwise. The transition relation contains exactly the
successors specified by the choices below. All updates are simultaneous.

## Kripke structure

Choose one bit $y_{ij}$ at each vertex of a torus with
$(r,c)=(4,K^2)$. Indices wrap modulo $r$ and $c$. Define
$$
D(y)=\bigwedge_{i=0}^{r-1}\bigwedge_{j=0}^{c-1}
(\neg(y_{ij}\land y_{i+1,j})\land\neg(y_{ij}\land y_{i,j+1})).
$$
Thus the selected vertices form an independent set exactly when $D(y)=1$.

1. **State space.** $S=\{0,1\}\times\{0,1\}^{12}$. The state $(v,z)$
   stores a prefix-validity bit and the previous twelve-bit word.
2. **Initial states.** $S_0=\{(1,0^{12})\}$.
3. **Transition relation.** Choose $y$ as above and eleven free bits
   $x_1,\ldots,x_{11}$. Set $a=(D(y),x_1,\ldots,x_{11})$.
   For bit parity $\pi$, the successor is $(v\land[\pi(a)=0],a)$.
4. **Labeling.** $B(v,z)=v\land[\pi(z)=1]$. The target requires a valid
   prefix ending in an odd word.

## BMC translation

Visit the $4K^2$ vertices in column-major order. For each vertex append the downward term and then the rightward term to a single linear conjunction. At $K=4$ the torus has 4 rows and 16 columns. The shape and traversal determine the within-frame graph.

The thirteen latches store $v$ and $z$. The update folds $a$ in index
order. The output folds $z$ with even positions first, counting from
zero. Since $z'=a$, validity implies even stored parity. The SAT control
uses $v\land[\pi(z)=0]$. For any choice of $y$, set $x_1=D(y)$ and
all other free bits to zero. Enable only the last frame.

Writing $w_i$ for the state at time $i$, the output is $Y_i=e_i\land B(w_i)$. Use the [endpoint
query](../../encoding.md) with the appropriate main or control predicate.

[Structural proof](strip-proof.md) · [Generator for `frame-strip`](../../../src/bmcbench/families/wiring.py)
