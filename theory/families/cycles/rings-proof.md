# C16 · Rings · Structural proof

[Kripke structure and BMC translation](rings-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The raw main query admits a resolution refutation of width at most 5.

## Proof

Use the raw Rings encoding before preprocessing.

### Raw clauses and cuts

Each column has three XORs on distinct wires. Each XOR allocates three ANDs, with the last output negated. The even test negates that output again. The two conjunction trees reduce $b$ distinct leaves to one apiece, so neither tree nor the three final ANDs for $v',B,Y$ trigger a constant, duplicate or complement simplification. Every gate feeds $Y$ or $v'$. This gives $g=11b+1$. The checked graph has $K$ rows of $b$ vertices and $b$ horizontal edges each, plus $(K-1)b$ edges between rows.

Frame zero uses local IDs with the $q=b+1$ reset units $v_0,\neg z_{0,j}$ first. In each frame visit $Y$ then next functions in latch order, preorder with larger AIG literal first, emitting the three clauses once per AND. Negating a wire negates its mapped literal. For $t>0$ the only aliases are $v_t=v'_{t-1}$ and $z_{t,j}=y_{t-1,j}$, all positive. Each occurs on both sides of cut $t$ and every other new ID is fresh. Thus $h_t=q$. The two fresh constant units $T_t,\neg F_t$ and the query unit close each frame. Each frame adds $(2b+1+g+2,3g+3,7g+3)$ to $(n,m,\ell)$ beyond the initial $(q,q,q)$, giving the table for both targets.

The three clauses enforce each AND in both directions. Frame $K$ computes the entire next state. No frame $K+1$ reads it, so arbitrary terminal inputs extend by gate evaluation once the query holds. No clock is present. Earlier negative queries allow $e_t=0$ regardless of $B_t$. The final positive query forces $e_K=v_K=1$ and $z_K=d$. Thus the zero trace with only $e_K$ set witnesses control SAT.

### Width five on the main query

Resolve $Y_K$ down through the binary AND clauses to get the endpoint units. Follow $v_K$ back through the aliased validity gates and their conjunction trees. This gives $\neg D_{t,j}$ for every $t<K$. We need only columns $0,1,2$ from here on.

Write $E(S)$ for all clauses blocking odd assignments to a set $S$ of signed wires on distinct variables. These express even parity. For $c=a\oplus u$ let $P=a\land\neg u$, $Q=\neg a\land u$, so $\neg c=\neg P\land\neg Q$. Resolve the ternary clauses defining $P,Q$ respectively with $\neg P\lor c,\neg Q\lor c$ to get $\neg a\lor u\lor c$ and $a\lor\neg u\lor c$. In $\neg c\lor P\lor Q$ resolve out $P,Q$ using their binary clauses, replacing them by $(a,u)$ or $(\neg u,\neg a)$. These four clauses give $E(\{a,u,c\})$ at width three.

**Combining equations.** Suppose $S\cap T\ne\varnothing$ and shared variables have the same sign. From $E(S),E(T)$ derive $E(S\triangle T)$ with every new clause of width at most $|S\cup T|-1$. Fix an odd assignment on the symmetric difference. For each assignment to the common wires except one pivot, the equations require opposite pivot values since exactly one side has odd parity off the intersection. Resolve the two clauses blocking the respective wrong values on that pivot. This blocks the chosen assignment on the union minus the pivot. Pair the resulting clauses on each remaining common wire in turn to eliminate it. This uses only resolution.

Within one checked row suppress $t$. Keep $r_j=x_{p(j)}\oplus z_j$ and write $u_j=r_j\oplus x_j$. Combine $E(\{u_j,y_j,D_j\})$ with the unit $\neg D_j$, then with $E(\{r_j,x_j,u_j\})$. Together with the first XOR this gives two equations per vertex,
$$
E(L_j),\quad L_j=\{x_{p(j)},z_j,r_j\},\qquad
E(R_j),\quad R_j=\{r_j,x_j,y_j\}.
$$
In row zero remove each $z_j$ from $L_j$ with its reset unit. Start with this reduced $L_0$ and combine successively with $R_0,L_1,R_1,L_2,R_2$. The successive support sizes including the start are $2,3,3,4,4,3$. The final support is $\{y_0,y_1,y_2\}$.

Each subsequent row starts with the preceding result on $\{z_0,z_1,z_2\}$ by literal identity. Combine in order with $L_0,R_0,L_1,R_1,L_2,R_2$. The six intersection sizes are $1,1,2,1,2,2$, and the resulting support sizes are $4,5,4,5,4,3$. Hence every union has size at most six, also in row zero. The final parity is again on the three outgoing wires. In row $K-1$ these wires are the first three bits of $z_K$. Resolve the clause blocking $100$ with the endpoint units to get the empty clause. Including the used axioms this proves $W(F_K)\le5$ without weakening.

### Sequential optimum

At cuts $1\le i\le K$ take $I_i$ to be $E(\{z_{i,0},z_{i,1},z_{i,2}\})$ with $\neg v_i$ added to each clause. All four variables occur in $A_i$ and in the suffix. Start with $I_0=\top$ and reset. If outgoing validity is true, incoming validity is true and XORing the first three vertex equations cancels each horizontal bit twice. The row preserves even parity, giving $I_{i-1}\land A_i\models I_i$. The terminal target contradicts $I_K$, so backward induction gives suffix inconsistency at each cut.

At cut $K-1$ fix validity true and the other triangles zero. Any two first-triangle words $a,b'$ of equal parity can be connected in one checked row. Put $h=a\oplus b'$, choose $(x_0,x_1,x_2)=(h_0,h_0\oplus h_1,0)$ and output $b'$. Then $x_{p(j)}\oplus x_j=h_j$ since $h_2=h_0\oplus h_1$. Leave other triangles zero. The prefix reaches every even word by staying at zero for $K-2$ rows and routing once. Every odd word extends through the suffix by routing once to $100$. Mask earlier queries, enable at $K$ and evaluate all gates, including the free terminal transition.

Every sequential summary at this cut follows from the prefix by induction and excludes the suffix. After the fixing, any clause rejecting an odd word must mention all three bits, since flipping an omitted bit yields an even word. It therefore rejects at most one odd word. Four are necessary, giving $\mu_{K-1}=c^*_{\mathcal A}=4$.
