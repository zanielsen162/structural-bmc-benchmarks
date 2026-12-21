# C9 · Parity Grid · Structural proof

[Kripke structure and BMC translation](parity-grid-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** Both treewidths are at least $\min(K+1,b)$. Each cut shares $3b+7$ IDs. The [three-coordinate argument](branchwidth.md) strengthens the lower bound to $3\min(K,b)-1$.

## Proof

Fix integers $b\ge3,K\ge2$ and use the raw Parity Grid encoding for either polarity.

### Raw clauses and cuts

Each XOR in the AIG helpers takes $a\land\neg u$, $\neg a\land u$ and the AND of their negations, returning that last wire inverted. Each $D$ uses five XORs. Counting $b-1$ horizontal, $b$ vertical and one corner test gives $2b\cdot5\cdot3=30b$ ANDs. The horizontal prefix drops its initial 1 and costs $b-2$ more. Pairing the vertical tests costs $b-1$ since each AND shortens the list by one. The three selectors for $f'$ cost nine. The costs for $d',Y,v',h'$ are respectively $1,1,4,4$, including $v$ conjoined with the corner test. The updates for $s,z$ are wires. The two pins of each remaining AND have distinct nonconstant IDs, and every gate feeds an update or $Y$. Thus there are $3b+2$ inputs, $q=3b+7$ latches and $G=32b+16$ ANDs.

See the [signed frame construction](../../encoding.md). BMC copies the original clauses even though a separate solver simplifies its own copy. Put frame $t$ in $A_{t+1}$ for $0\le t\le K$. The $q$ reset units lead $A_1$, only $v$ positive. Visit the output, then the next functions in latch order. Use preorder with the larger AIG literal first and skip previously visited gates. For zero-based visit $j$, the AND $g=a\land u$ on signed pins contributes the following clauses starting at $q+1+t(3G+3)+3j$.
$$
(g\lor\neg a\lor\neg u),\quad(\neg g\lor a),\quad(\neg g\lor u).
$$
Finish each frame with fresh constant units $T_t,\neg F_t$, then $\neg Y_t$ for $t<K$ or $Y_K$ at $K$. There are no constraints or clock. Frame $K$ retains all update gates without allocating state $K+1$.

Frame 0 keeps local IDs. Later frames allocate fresh nonlatch IDs on first use. Let $X_t$ be the input row and $g^u_t$ the positive final AND ID of update $u'$ (coordinatewise for $f$). At $t+1$ substitute the signed tuple
$$
(T_t,-g^d_t,g^h_t,-g^f_t,g^v_t,X_t).
$$
The negative signs come from the final ORs. Each ID occurs in frame $t$ and is read in $t+1$, including $T_t$ as $s$ and $g^h_t$ in $Y_{t+1}$. These IDs are distinct and each update root is local to $t$, so no ID skips a frame. Hence every cut has size $q$. All inputs, gates and both constants occur. Each AND adds three clauses and seven literals. Thus
$$
(n,m,\ell)=(q,q,q)+(K+1)(35b+20,96b+51,224b+115).
$$

### Closing test

The three clauses force each AND truth table. Thus evaluation in successive frames, in topological order within each, extends an input trace to a model exactly when the query units hold. The units ask for the first **enabled** hit at $K$. Free earlier enables can mask hits. Projecting them out leaves an endpoint test, whereas reachability by $K$ allows a hit at any earlier step. Here $Y_K$ forces $c_{K-1}=1$ and $d_{K-1}=0$. Since $d_t=\bigvee_{u<t}c_u$, this is the first close, so no earlier hit was possible.

The $K-1$ appends leave $f=X_{0,0}$ and $z=X_{K-2}$ because $s$ becomes true after the first step. Since $v_0=1$ and $c_t=0$ throughout those appends, hit requires
$$
v_{K-1}=\bigwedge_{t=0}^{K-2}E_t\land\bigwedge_{t=1}^{K-2}B_t=1.
$$
Writing $\pi(u)=u_0\oplus u_1\oplus u_2$, regrouping gives $D(u,y)=\pi(u)\oplus\pi(y)$. Hence the connected $(K-1)\times b$ grid has constant parity, even for one row. The corners can differ as triples but their $D$ is zero, contradicting hit. The flipped test accepts all-zero rows with only $c_{K-1}$ and $e_K$ set among closes and enables.

### Two extra rows

As in Appendix C.2, Thm. 6, p. 19, look for the two inputs of a comparison in one clause. Here the coordinate XORs precede the parity fold. Put $U_{t,j}=X_{t,j,0}$. The first AND in coordinate zero supplies the following ternaries in $A_{t+1}$ up to pin order.
$$
\begin{aligned}
&(g^E_{t,j}\lor\neg U_{t,j}\lor U_{t,j+1}) &&(0\le t\le K,\ 0\le j<b-1),\\
&(g^B_{t,j}\lor\neg U_{t-1,j}\lor U_{t,j}) &&(1\le t\le K,\ 0\le j<b).
\end{aligned}
$$
The second line uses the positive $z$ aliases. The distinct inputs give a $(K+1)\times b$ grid subgraph of the primal graph $P$, including the unused rows at close and at the endpoint. Each edge has its own gate and clause occurrence. Keeping just the two endpoint incidences per chosen clause in the incidence graph $H$ yields a subdivision. Contract one half of each subdivided edge. This preserves a width upper bound since the two merged bag subtrees intersect by edge coverage. Deletions simply restrict bags.

**Grid fact.** An $r\times r$ grid for $r\ge2$ has treewidth $r$ ([Erickson, *Graph Minors*, 2009, §12.3, p. 4, first paragraph](https://jeffe.cs.illinois.edu/teaching/comptop/2009/notes/graph-minors.pdf#page=4)).

**Application.** Take the first $r=\min\{K+1,b\}\ge3$ rows and columns. Both treewidths are at least $r$, hence so are both pathwidths. Conversely one bag per frame contains all its variables, $35b+20+q$ in total per bag. The cut argument gives consecutive occurrences. Repeating each bag once per clause and adding that occurrence covers $H$.

## C11 · Interface comparison

For $b=\max(3,K-1)$, Grid has $3b+7$ shared IDs at every cut.
This gives 16 at $K=2,3$ and $3K+4$ for $K\ge4$. Both exceed
the 10 shared IDs of [Parity Path](parity-path-proof.md).
See [C24](branchwidth.md) for the width comparison.
