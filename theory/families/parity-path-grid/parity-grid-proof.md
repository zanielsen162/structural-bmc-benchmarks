# C9 · Parity Grid · Structural proof

[Kripke structure and BMC translation](parity-grid-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** Both treewidths are at least $\min(K+1,b)$. Each cut shares $3b+7$ IDs. The [three-coordinate argument](branchwidth.md) strengthens the lower bound to $3\min(K,b)-1$.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

**Round 2 · Prover · 2026-12-20.** Fix integers $b\ge3,K\ge2$ and `R2-native-v1`. Set `g = native.load_generator()` in the constructor and vary only `sat_control`. Use `simplecar -bmc -k K -cnf ./ model.aig` at revision `be608d0`. The argument covers the raw clause construction in native.py, lines 19–25, 87–186 and 212 onward, and exports passing its byte check.

> Example · First audit · empirical
> At $b=3,K=2$, `native.export` gave $(n,m,\ell)=(391,1033,2377)$ and query units $-29,-142,267$ for both polarities. The first coordinates of the three input rows had IDs $(1,4,7),(168,200,231),(293,325,356)$. Horizontal witnesses include $C_{335}=(39,4,-1)$ and $C_{290}=(54,7,-4)$, counting clauses from 1. The final signed latch tuple was $(265,-144,146,-165,-169,-173,177,168,172,176,200,197,203,231,228,234)$.
>
> At $K=3$ both gave $(516,1372,3164)$. The first active bridges use $C_{536}=(215,-1,168)$, $C_{491}=(199,-4,200)$ and $C_{581}=(230,-7,231)$. Even the terminal frame has $C_{1214}=(465,-293,418)$. At both depths each cut matched all 16 absolute latch IDs. Repeating $(000,011,101)$ with only $c_{K-1},e_K$ high among controls satisfied the flipped CNF and missed only the final main unit.

### Raw clauses and cuts · proved (unverified)

Each XOR in the AIG helpers takes $a\land\neg u$, $\neg a\land u$ and the AND of their negations, returning that last wire inverted. Each $D$ uses five XORs. Counting $b-1$ horizontal, $b$ vertical and one corner test gives $2b\cdot5\cdot3=30b$ ANDs. The horizontal prefix drops its initial 1 and costs $b-2$ more. Pairing the vertical tests costs $b-1$ since each AND shortens the list by one. The three selectors for $f'$ cost nine. The costs for $d',Y,v',h'$ are respectively $1,1,4,4$, including $v$ conjoined with the corner test. The updates for $s,z$ are wires. The two pins of each remaining AND have distinct nonconstant IDs, and every gate feeds an update or $Y$. Thus there are $3b+2$ inputs, $q=3b+7$ latches and $G=32b+16$ ANDs.

See AigerModel.cpp, lines 27–235, 272–298, 311–325, and BMC.cpp, lines 58–137. BMC copies the original clauses even though a separate solver simplifies its own copy. Put frame $t$ in $A_{t+1}$ for $0\le t\le K$. The $q$ reset units lead $A_1$, only $v$ positive. Visit the output, then the next functions in latch order. Use preorder with the larger AIG literal first and skip previously visited gates. For zero-based visit $j$, the AND $g=a\land u$ on signed pins contributes the following clauses starting at $q+1+t(3G+3)+3j$.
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

### Closing test · proved (unverified)

The three clauses force each AND truth table. Thus evaluation in successive frames, in topological order within each, extends an input trace to a model exactly when the query units hold. The units ask for the first **enabled** hit at $K$. Free earlier enables can mask hits. Projecting them out leaves an endpoint test, whereas reachability by $K$ allows a hit at any earlier step. Here $Y_K$ forces $c_{K-1}=1$ and $d_{K-1}=0$. Since $d_t=\bigvee_{u<t}c_u$, this is the first close, so no earlier hit was possible.

The $K-1$ appends leave $f=X_{0,0}$ and $z=X_{K-2}$ because $s$ becomes true after the first step. Since $v_0=1$ and $c_t=0$ throughout those appends, hit requires
$$
v_{K-1}=\bigwedge_{t=0}^{K-2}E_t\land\bigwedge_{t=1}^{K-2}B_t=1.
$$
Writing $\pi(u)=u_0\oplus u_1\oplus u_2$, regrouping gives $D(u,y)=\pi(u)\oplus\pi(y)$. Hence the connected $(K-1)\times b$ grid has constant parity, even for one row. The corners can differ as triples but their $D$ is zero, contradicting hit. The flipped test accepts all-zero rows with only $c_{K-1}$ and $e_K$ set among closes and enables.

### Two extra rows · proved (unverified)

As in Appendix C.2, Thm. 6, p. 19, look for the two inputs of a comparison in one clause. Here the coordinate XORs precede the parity fold. Put $U_{t,j}=X_{t,j,0}$. The first AND in coordinate zero supplies the following ternaries in $A_{t+1}$ up to pin order.
$$
\begin{aligned}
&(g^E_{t,j}\lor\neg U_{t,j}\lor U_{t,j+1}) &&(0\le t\le K,\ 0\le j<b-1),\\
&(g^B_{t,j}\lor\neg U_{t-1,j}\lor U_{t,j}) &&(1\le t\le K,\ 0\le j<b).
\end{aligned}
$$
The second line uses the positive $z$ aliases. The distinct inputs give a $(K+1)\times b$ grid subgraph of the primal graph $P$, including the unused rows at close and at the endpoint. Each edge has its own gate and clause occurrence. Keeping just the two endpoint incidences per chosen clause in the incidence graph $H$ yields a subdivision. Contract one half of each subdivided edge. This preserves a width upper bound since the two merged bag subtrees intersect by edge coverage. Deletions simply restrict bags.

**Grid fact · from later work.** An $r\times r$ grid for $r\ge2$ has treewidth $r$ ([Erickson, *Graph Minors*, 2009, §12.3, p. 4, first paragraph](https://jeffe.cs.illinois.edu/teaching/comptop/2009/notes/graph-minors.pdf#page=4)).

**Application · proved (unverified).** Take the first $r=\min\{K+1,b\}\ge3$ rows and columns. Both treewidths are at least $r$, hence so are both pathwidths. Conversely one bag per frame contains all its variables, $35b+20+q$ in total per bag. The cut argument gives consecutive occurrences. Repeating each bag once per clause and adding that occurrence covers $H$.


## Verdict

### C9 · Claude · Round 2 · 2026-12-20

**Decision · verified.** This covers `R2-native-v1` for all integers $b\ge3,K\ge2$. It applies to the clause schema derived in `native.py` and to physical exports that pass its byte check. It makes no claim about hardware limits.

**Counts.** I recounted $G=30b+(b-2)+(b-1)+9+1+1+4+4=32b+16$. `and_` never simplifies here because every pin pair is distinct and noncomplementary, apart from the leading constant in the horizontal prefix, which is already accounted for. Each frame allocates $(3b+2)+G+2=35b+20$ fresh IDs, and frame 0 adds $q=3b+7$ latch IDs. At $b=3,K=2$ this gives $(391,1033,2377)$, which matches the supplied header and file.

**Cuts.** No latch update is itself a latch. Frame $t$ therefore reads exactly $q$ distinct images from frame $t-1$, and these agree with all 16 entries of `maps[2]`. Hence $h_i=q$ for $1\le i\le K$.

**UNSAT and control.** With $c_t=0$ for $t\le K-2$ and $s_t=1$ for $t\ge1$, the condition on $v_{K-1}$ forces every horizontal edge in rows $0,\dots,K-2$ and every vertical edge between them. Since $D(u,y)=\pi(u)\oplus\pi(y)$, parity is constant on that grid. The corner test therefore fails, and $h_K=0$ contradicts $Y_K$. The all-zero witness with only $c_{K-1},e_K$ set satisfies the flipped control.

**Widths.** Both ANDs of each coordinate-zero XOR contain both grid endpoints. Examples are $C_{335}=(39,4,-1)$ and the frame-2 bridge $(339,168,-293)$. Distinct gates give distinct clause occurrences. So $P$ contains a $(K+1)\times b$ grid and $H$ contains its subdivision, and the $r\times r$ grid fact gives the lower bound $r=\min\{K+1,b\}\ge3$. The bags $\operatorname{Var}(A_{t+1})$ have size $38b+27$ and appear consecutively, which yields both upper bounds.

**Scope.** Experiment eligibility is a separate question. The $K=2$ pair failed the preprocessing screen, and that leaves C9 untouched. The solver, DRAT and pilot rows are empirical, and I executed nothing. simpleCAR's bad-output selection lies outside the packet, but the byte-check scope covers it.

Run log · read-only review of the supplied packet, no commands executed, no files modified, C9 files released.

### C11 · Claude · Round 2 · 2026-12-20

**Decision · verified.** C11 is a corollary of C8 and C9, and both are *verified* on the same raw `R2-native-v1` schema, the same primal graph $P$ and the same clause-occurrence incidence graph $H$. Every step below is arithmetic on those bounds.

**Path.** For every $b\ge3,K\ge2$, $\operatorname{tw}(P)\le13$, $\operatorname{pw}(H)\le19$ and $h_i=10$. None of these depends on $b$, so all three stay bounded on the schedule.

**Grid.** With $b=\max(3,K-1)$, $r=\min\{K+1,b\}=b$. Hence $r=K-1$ for $K\ge4$ and $r=3$ for $K\le3$. C9 gives $K-1\le\operatorname{tw}(P)\le38K-12$ and $K-1\le\operatorname{tw}(H)\le\operatorname{pw}(H)\le38K-11$ for $K\ge4$. It also gives $h_i=3b+7=3K+4$ exactly. All three are $\Theta(K)$.

**Strictness.** The bounds give $13<K-1$ for $K\ge15$ and $19<K-1$ for $K\ge21$. They also give $10<3K+4$ for every $K\ge2$. So all three gaps are strict from $K=21$ onward, and $K=21$ is the first depth where the incidence bounds separate. At $K=20$ they tie at $19$, which leaves that depth open rather than refuted. This agrees with the strictness flags in `pairs.csv`.

**Match.** Both families have $3b+2$ inputs, $32b+16$ ANDs and $(K-1)b$ represented vertices. The latch difference $3b+7-10=3(b-1)$ is the only term that separates the count formulas, so Grid exceeds Path by $3(b-1)$ in $n$, $m$ and $\ell$. At $K=21$ this gives $57$, which matches both headers.

**Scope.** The schedule changes the machine with $K$. These bounds concern optimum widths only through the certified inequalities. Experiment eligibility is separate. Grid at $K=2$ failed the screen, and $K=21$ is the only sampled depth in the strict range. The solver runs, DRAT checks, coordinator replays and the reversed conflict ordering are *empirical*. I replayed none of them, and none is a premise.

Run log · read-only packet review, no commands executed, no files written, C11 files released to the coordinator.

### C11 · Claude · Round 2 · 2026-12-20 · Small depths

**Correction.** The prior identity $h_i=3K+4$ and the inequality $10<3K+4$ hold only for $K\ge4$. At $K=2$ that inequality reads $10<10$, which is false. On the actual schedule $b=\max(3,K-1)$, Grid has $h_i=3b+7=16$ for $K\in\{2,3\}$ and $h_i=3K+4$ for $K\ge4$. Path has $h_i=10$. Hence $10<h_i$ at every cut for every $K\ge2$. C11 stands as *verified* with all earlier scope restrictions. Strictness of all three gaps still begins at $K=21$. The `pairs.csv` value of $16$ at $K=2,3$ agrees, and that data remains *empirical*.

Run log · read-only packet review, no commands executed, no files written, C11 files released to the coordinator.
