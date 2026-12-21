# Opposed Gates · Kripke structure

[General unrolling](../../encoding.md) · [Pair comparison](README.md)

For $K\ge2$, let $M=(S,S_0,\delta,L)$ over $AP=\{p\}$. Check
$\varphi=\mathbf G p$. Below, $L(w)=\varnothing$ when $B(w)=1$ and
$L(w)=\{p\}$ otherwise. The transition relation contains exactly the
successors specified by the choices below. All updates are simultaneous.

## Kripke structure

Let $n=32K$. Choose triples $(u_i,v_i,c_i)$ for $0\le i<n$.
With $y$ denoting all these choices, put
$$
\begin{aligned}
g_i&=u_i\land v_i, & h_i&=\neg u_i\land\neg v_i,\\
D(y)&=\bigwedge_{i=0}^{n-1}(\neg(g_i\land c_i)\land\neg(h_i\land\neg c_i)).
\end{aligned}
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

The second product reads the complement of $u_i$. Keep both products, both selector terms and their conjunction as distinct gates. Changing the sign of the pin preserves unsigned clause supports.

The thirteen latches store $v$ and $z$. The update folds $a$ in index
order. The output folds $z$ with even positions first, counting from
zero. Since $z'=a$, validity implies even stored parity. The SAT control
uses $v\land[\pi(z)=0]$. For any choice of $y$, set $x_1=D(y)$ and
all other free bits to zero. Enable only the last frame.

Writing $w_i$ for the state at time $i$, the output is $Y_i=e_i\land B(w_i)$. Use the [endpoint
query](../../encoding.md) with the appropriate main or control predicate.

[Structural proof](opposed-proof.md) · [Generator for `opposed`](../../../src/bmcbench/families/wiring.py)
