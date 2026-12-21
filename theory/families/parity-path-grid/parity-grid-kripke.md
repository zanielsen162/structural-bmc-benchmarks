# Parity Grid · Kripke structure

[General unrolling](../../encoding.md) · [Pair comparison](README.md)

For $K\ge2$, let $M=(S,S_0,\delta,L)$ over $AP=\{p\}$. Check
$\varphi=\mathbf G p$. Below, $L(w)=\varnothing$ when $B(w)=1$ and
$L(w)=\{p\}$ otherwise. The transition relation contains exactly the
successors specified by the choices below. All updates are simultaneous.

## Kripke structure

Fix $b=\max(3,K-1)$ unless a width is supplied. Let $U=\{0,1\}^3$,
$\pi$ denote bit parity and $r=b$. Each vertex carries a triple.
For instance, 000 and 110 have equal labels.

1. **State space.** $S=\{0,1\}^3\times U\times\{0,1\}\times U^r$.
   In $(s,d,h,f,v,Z)$ the first three flags record started, closed and hit.
   The triple $f$ stores the first vertex, $v$ records validity, and $Z$
   stores the preceding row.
2. **Initial states.** $S_0=\{(0,0,0,000,1,0^{3r})\}$.
3. **Transition relation.** Choose a row $x\in U^b$ and a close bit $c$.
   Put $E(x)=\bigwedge_{i=0}^{b-2}[\pi(x_i)=\pi(x_{i+1})]$.
   Use $D(Z,x)=\bigwedge_{i=0}^{b-1}[\pi(Z_i)=\pi(x_i)]$ and $Z'=x$. The other updates are

$$
\begin{aligned}
s'&=1,& d'&=d\lor c,& f'&=\begin{cases}x_0&s=0,\\ f&s=1,\end{cases}\\
v'&=v\land(c\lor(E(x)\land(\neg s\lor D(Z,x)))),\\
h'&=c\land\neg d\land s\land v\land[\pi(f)\ne\pi(Z_{r-1})].
\end{aligned}
$$

4. **Labeling.** $B(s,d,h,f,v,Z)=h$. The closing transition records
   the result for one step. Only the first close can produce a hit.

## BMC translation

Use $3b$ row inputs plus close and enable. The state uses $7+3r$ bits.
Each equality test folds the three coordinatewise XORs and negates
the parity of the differences. The bridge contains one comparison per column. Keeping all previous triples makes each vertical edge available in the raw CNF.

To set $Y_K$, close at time $K-1$ after $K-1$ valid data rows.
The horizontal and bridge equalities connect the stored endpoints,
so their parities cannot differ. The SAT control replaces inequality
by equality in the hit update. Zero rows with this closing schedule suffice.

Writing $w_i$ for the state at time $i$, the output is $Y_i=e_i\land B(w_i)$. Use the [endpoint
query](../../encoding.md) with the appropriate main or control predicate.

[Structural proof](parity-grid-proof.md) · [Generator for `parity-grid`](../../../src/bmcbench/families/graphs.py)
