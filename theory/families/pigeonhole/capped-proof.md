# C22 · Capped Pigeonhole · Structural proof

[Kripke structure and BMC translation](capped-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** For a fixed cap and $C=K+1$, resolution length is linear and width is bounded. See also the [clause-space proof](clause-space.md).

## Proof

**C22.** Use the raw clause construction for integers $2\le K<C$ and $B\ge1$. Set
$$
H=C-1,\quad r=\min(K-1,B),\quad \tau=K-r-1 .
$$
The flipped control is SAT. Main is UNSAT and admits a single DAG resolution refutation with width at most $\max(3,r)$ and length at most
$$
3M+1+(r+1)(4r-1)+2^{r-2}r(r+5),
\qquad M=q+5\tau+(r+2)(3g+3).
$$
Every refutation uses at least $H$ axiom lines and has width at least three. In particular $L(F)=\Theta_B(C)$ for fixed $B$, including on $C=K+1$. Count all used axioms, allow reuse and use ordinary binary resolution without weakening.

#### Raw clauses, counts and controls

Use the displayed updates and the capped output above. Each live AND $z=a\land b$ has precisely the clauses
$$
(z\lor\neg a\lor\neg b),\qquad(\neg z\lor a),\qquad(\neg z\lor b)
$$
on **signed literals**. Thus an OR $u=a\lor b$ has $(\neg u\lor a\lor b),(u\lor\neg a),(u\lor\neg b)$. Each triple forces the gate value given its inputs. No inference uses a latch equality as a free axiom. At frame $t+1$ a latch literal is the signed update literal from $t$.

Both polarities have $a=H+1=C$ inputs and $q=C+H+2=2C+1$ latches. Count one done gate, $H-1$ prefix gates, $H-1$ multiple-choice and $H$ collision gates, $2H-2$ gates reducing the violations, $2H$ gates for the occupancy updates and three for $V,D\lor V,v'$. The first multiple-choice product simplifies to zero. Reducing the other $2H-1$ terms takes one fewer gate than terms. This gives $7H$ gates. Add $H-1$ suffix gates, $C-2$ selectors, $C-2$ gates reducing them with $D$, and two output gates. In all, $G=10C-11$ ANDs are stored. The selector at $j=2$ still reads $T_1$ in either polarity, reaching all suffix gates except $T_0$ even when several selectors share a pin. The other logic feeds the output or a latch update. Hence $g=G-1$ ANDs are live.

Frame zero includes $q$ resets. Every frame $0,\ldots,K$ includes $g$ triples, two constant units and the query unit, negative before $K$ and positive at $K$. The update gates at $K$ are included. Inputs, live gates and both constant IDs are fresh at every frame. Thus the counts of occurring IDs, clauses and literal occurrences are
$$
(n,m,\ell)=(q,q,q)+(K+1)(a+g+2,\,3g+3,\,7g+3).
$$
The header includes one additional ID for $T_0$ in frame zero. Later frames allocate IDs only on demand.

At cut $i$ before frame $i$, $1\le i\le K$, the $H$ occupancy wires, $v$ and $D$ cross as distinct gate IDs. Step $s_j$ at $i$ aliases the initial $s_{j-i}$ if $j\ge i$ and the false constant ID of frame $i-j-1$ otherwise. Each alias has an earlier unit. These IDs are pairwise distinct. The step enters a later clause exactly when its shifts reach an index in $[2,C-1]$ by frame $K$, including immediate use at $i$. Only incoming latch aliases can cross. Consequently
$$
h_i=q-\max(0,2-(K-i)).
$$

For the control, choose hole $t+1$ in frame $0\le t<K$, zero placements at $K$ and enable only at $K$. Since $K\le H$, all checked choices are fresh and $v_K=1$. The reset clock shifts to $s_K$ with $D_K=0$. Hole $K>r$ witnesses $T_r$. Evaluate every gate, including the terminal updates, in circuit order. This satisfies all clauses with the flipped query.

#### Force the last rows

Index row $i$ by its transition from $i-1$ to $i$. Write $x_{i,h}$ for its input and $o_{i,h}$ for the **resulting** occupancy. The proof uses the $q$ resets, both constants and the done triple in each frame before $\tau$, and all triples, constants and query units in frames $\tau,\ldots,K$. This is the stated budget $M$. Earlier negative query clauses and unused update clauses may remain in the formula. Any refutation from a subset is a refutation of the full CNF.

1. Reset and shift aliases give $s_{t,j}=[t=j]$ through $K$. The done triples propagate $\neg D_t$ for $0\le t\le K$ since $K<C$. From $Y_K$ propagate $v_K$ and truth of the selector OR. Every disjunct except the $K$ selector is false by the clock. In the OR tree the false subtrees propagate upwards and then force the unique remaining leaf. The selector implies $\neg T_r$, so the suffix chain forces $\neg o_{K,h}$ for $h>r$.
2. For each such hole, propagate backwards from row $K$ through row $\tau+1$. With $a_{i,h}=\neg D_{i-1}\land x_{i,h}$, a false output $o_{i,h}=o_{i-1,h}\lor a_{i,h}$ forces both inputs false. Then $\neg D_{i-1}$ and $\neg a_{i,h}$ force $\neg x_{i,h}$.
3. Traverse these rows backwards from $v_K$. Each $v_i$ forces $v_{i-1}$ and $D_{i-1}\lor V_i$, hence $V_i$. This forces the final prefix true and every violation product false via the reduction tree. The high choices are false, so the prefix ORs propagate truth down to $u_{i,r}$, the prefix covering the first $r$ choices.

Each unit propagation step is binary resolution against already derived units, with at most two resolutions per new unit since raw arity is at most three. A chosen reason becomes satisfied, so each clause serves at most once as a reason. Even if a conflict ends the proof early, one final conflicting clause takes at most three resolutions. Counting the axioms once gives at most $3M+1$ lines, of width at most three.

#### Count occupied holes by resolution

In each of the last $r+1$ rows, expand the true prefix $u_{i,r}$ using the ternary OR clauses down to $u_{i,1}=x_{i,1}$. This yields $A_i=\bigvee_{h=1}^r x_{i,h}$ in $r-1$ resolutions. For each $h\le r$ obtain the binary clauses
$$
\neg x_{i,h}\lor o_{i,h},\qquad
\neg x_{i,h}\lor\neg o_{i-1,h},\qquad
\neg o_{i-1,h}\lor o_{i,h}.
$$
For the first resolve $(a_{i,h}\lor D_{i-1}\lor\neg x_{i,h})$ with $\neg D_{i-1}$ and then with $(\neg a_{i,h}\lor o_{i,h})$. For the second resolve the negative collision unit with the collision gate's ternary clause. The third is an occupancy axiom. This costs at most $4r-1$ extra lines per row.

For $|S|=s$ with $S\subseteq[r]$, put $i=\tau+s+1$ and derive
$$
P(S)=\bigvee_{h\in[r]\setminus S}o_{i,h}.
$$
It says that after $s+1$ placements the occupied holes cannot all lie in $S$. Proceed in increasing $s$. Resolve $A_i$ first on each $x_{i,h}$ outside $S$ using the first binary clause. This gives $P(S)\lor\bigvee_{h\in S}x_{i,h}$ and already finishes $S=\varnothing$.

For each $h\in S$, the previous row's $P(S\setminus\{h\})$ contains $o_{i-1,h}$ and the previous occupancies outside $S$. Resolve on $o_{i-1,h}$ with the second binary clause, then carry each other occupancy forward using the third. This gives $\neg x_{i,h}\lor P(S)$. Resolve away $x_{i,h}$. When all such choices are removed only $P(S)$ remains. In particular $P([r])$ is empty. The argument allows **any** incoming occupancy at frame $\tau$.

Replacing choices outside $S$ first keeps the intermediate row clauses at width at most $r$. The clauses derived from a predecessor have width at most $1+r-s\le r$ whenever used. The final stage uses at most
$$
\sum_{s=0}^r\binom rs\bigl(r+s(1+r-s)\bigr)=2^{r-2}r(r+5)
$$
resolutions, by counting the subsets containing one marked element or an ordered pair of distinct elements. This proves the claimed upper bounds, also for $r=1$ when the prefix is just one input.

#### Lower bounds

**Width.** The subformula of units and binary clauses is satisfiable. Respect resets and constant units, set only the final enable high among inputs, and set all AND outputs false except the $v'$ gates in every frame, the final $e\land v$ and the final $Y$. Each binary gate clause says that a true AND output requires a true signed pin. All $v'$ gates see true validity by reset and induction. Their $D\lor V$ pin is the negation of a false AND output. Likewise $Y_K$ sees the true $e\land v$ gate and the negated output of the last selector reduction gate, which exists since $C\ge3$. These are all the requirements. Thus a refutation must use a ternary axiom, giving $W(F)=3$ when $r\le3$ by the upper bound.

**Length.** Fix $h\in[H]$. Choose only $h$ in each checked row and keep **all** occupancy wires false by assigning their signed update outputs accordingly. Use the actual clock, enable only at $K$, choose nothing in the terminal frame and evaluate all other gates consistently. Each collision reads a false occupancy. Validity therefore stays true through $K$, and the empty occupancy passes the main query. Only the binary clauses $\neg a_{i,h}\lor o_{i,h}$ for $1\le i\le K$ fail. Indeed each forced false OR has its old occupancy input false, with the active input true only at the chosen hole in checked rows. The terminal ORs have both inputs false.

Every refutation must use an axiom falsified by this assignment, by soundness of resolution. Different $h$ give disjoint sets of such clauses, hence at least $H$ axiom lines. The $O_B(C)$ upper bound follows from $K<C$ and $r\le B$.
