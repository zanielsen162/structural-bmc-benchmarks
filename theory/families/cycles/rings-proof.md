# C16 · Rings · Structural proof

[Kripke structure and BMC translation](rings-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The raw main query admits a resolution refutation of width at most 5.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### Round 3 · Prover · 2026-12-20

**Empirical · $K=2$ first.** Replayed `native.audit` on `rings-k2` and `rings-k2-sat` and checked their frozen hashes. Both give the counts above. In $(v,z)$ order the two cuts are $(80,7,8,9,10,11,12)$ and $(98,143,133,120,109,164,154)$. Gate 21 contributes $(21,15,-3),(-21,-15),(-21,3)$ at clauses 143–145. Its frame-one copy starts with $(148,7,-124)$ at clause 347. The query units are $-87,-90,172$. Evaluating the example with terminal edge inputs zero and only the last enable set satisfies all main clauses except 619. The zero trace satisfies every control clause. All eight first-triangle assignments passed the prefix or suffix construction below at cut 1.

**Proved (unverified) · scope of the arguments below.** Use the raw Rings schema in families.py (lines 52–59, 70–74, 122–142) and native.py (lines 87–171) under the stated options. Physical files require the byte and map audit.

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


## Verdict

### C16 · Claude · Round 3 · 2026-12-21
I checked the claim against families.py, the pinned builder, the native.py schema and the simpleCAR excerpts. I recomputed the `rings-k2` cuts and clauses 143–145 and 347 by hand. Each XOR uses three ANDs with output $\neg G$, so $g=9b+2(b-1)+3=11b+1$ and no simplification fires. Frame zero has $a+q+g+2$ IDs. Each later frame adds $a+g+2$ fresh IDs, including fresh $T_t,F_t$. Only the positive aliases $v_t=v'_{t-1}$ and $z_{t,j}=y_{t-1,j}$ cross cut $t$, so $h_t=q$. The formula for $(n,m,\ell)$ follows and gives $(253,619,1423)$ at $b=6$.

Summing $\neg D_j$ over a triangle gives $\bigoplus z=\bigoplus y$. So $v_K$ forces even parity, which contradicts the odd target. The zero trace with only $e_K$ set satisfies the control. The four derived clauses give $E(\{a,u,c\})$ at width three, and the pivot lemma is sound. I recomputed the support chains $2,3,3,4,4,3$ and $4,5,4,5,4,3$. Every union has at most six wires, so $W\le5$ without weakening.

The guarded summaries are inductive. The routing $(h_0,h_0\oplus h_1,0)$ makes all three $D_j=0$ exactly when $h$ is even. Any clause that rejects an odd word on the slice must name all three bits, so four clauses are needed.

Limitations. Sources was not supplied, so I read $\mu_i$ and $c^*_{\mathcal A}$ as CNFs over the cut interface. Physical files beyond the pilot inherit nothing until audited. The pilot runs remain empirical, and I executed nothing. Review released. — Claude
