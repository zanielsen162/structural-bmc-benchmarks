# C28 · Distributed Gates · Structural proof

[Kripke structure and BMC translation](distributed-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong 2-CNF backdoor has size $(32K+23)(K+1)+1$. Maximum occurrence degree is 11.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### Raw check · empirical · 2026-12-21

At $K=2$ the main has $(n,m,\ell)=(838,1786,4138)$ with chunk sizes $604,591,591$ and query units $-286,-289,564$. Clauses 566 and 377 are $(91,-2,-1)$ and $(92,-3,-2)$. The shared ID 2 hits both product triples. Clause 560 is $(155,93,91)$, so ID 91 instead can hit the first product and its parent. The root triple at clause 188 is $(217,-216,-215)$. Its output supplies the next $z_0$ and differs from reset $z_0$ at ID 79.

I replayed the native AIG, clause and map audits on both polarities at $K=2,3,4,6,8,10$. For each frame I built the graph below by indexing the actual triples by their variable IDs. NetworkX returned a perfect matching in every frame. Using the shared IDs of the matched pairs and the core choices below hit every ternary. The resulting sizes in depth order were $262,477,756,1506,2512,3774$. Every cut had 13 IDs and every maximum occurrence degree was 11.

### C28 · proved (unverified) · 2026-12-21

Fix an integer $K\ge2$, $N=32K$ and $T=K+1$. Use the raw 12-bit schema above, gates.py (machine, sharing), export_run.py and the clause map in native.py (function `_derive`). Physical files require the byte and map audit.

**Trace and counts.** All $N$ product gates have distinct nonconstant pins. Their inverted outputs enter a full binary reduction with $N-1$ ANDs, since each pairing consumes two terms and returns one. Carries add no gates. Each of the 22 XORs uses three ANDs
$$
P=u\land\neg v,\qquad Q=\neg u\land v,\qquad R=\neg P\land\neg Q
$$
and returns $\neg R$. Each fold starts with distinct IDs and then combines a new gate with a fresh operand of that fold. Add the validity update, inner predicate and enable gate. Their pins are also distinct and nonconstant. Thus no simplification fires and $g=N+(N-1)+66+3=2N+68$ ANDs survive. The output and updates reach all inputs and gates. Each AND contributes exactly the three clauses above, forcing its truth table even for signed pins.

There are $N+13$ fresh inputs per frame. Only the initial frame receives 13 latch IDs and the 13 reset units. All later latch reads use the preceding frame's $t,x_1,\ldots,x_{11},a'$ directly. These 13 distinct IDs are read in the next chunk, then replaced by fresh ones, so exactly 13 cross each cut. Each frame, including the terminal one, adds its own inputs, gates, two constant IDs, two constant units and one signed query unit. The contribution is $(N+13+g+2,3g+3,7g+3)$, giving the displayed counts for either polarity. The primal and incidence orders are $\Theta(K^2)$.

The positive endpoint requires $a_K=1$, forcing even parity of $x_{K-1}$. Permuting the stored copy $z_K$ leaves that parity unchanged, contradicting the main query. For the control, zero side inputs yield $t=1$. Setting $x_1=1$ and all other free word bits zero preserves validity, and enabling only at $K$ satisfies the query units. The terminal updates extend this assignment without another query.

**Core cost.** Write $\beta_2$ for minimum strong 2-CNF backdoor size under restriction alone. This equals the minimum number of IDs hitting every ternary. A hit satisfies or shortens its clause on every branch. An unhit ternary survives intact, even if a different clause becomes empty. No propagation occurs in this test.

In the parity, validity and output logic, the $22T$ triples $\{P,Q,R\}$ and $T$ triples $\{Y,e,B\}$ are disjoint. For the first XOR of each natural fold and the first XOR of the reset stored fold, the three triples $\{P,u,v\},\{Q,u,v\},\{R,P,Q\}$ have empty common intersection. Each requires a second hit beyond the one counted for $\{R,P,Q\}$. Their operand pairs $(t,x_1)$ in each frame and reset $(z_0,z_2)$ are mutually disjoint and avoid every counted triple. Hence $b_0\ge 23T+T+1$.

Select every $R$, every $Y$, every $t$ and reset $z_0$. The first XOR in each fold has a selected operand, since later stored folds start with the preceding $t$. Every subsequent XOR has the previous $R$ as a signed operand. The final $R$ of each fold hits the validity or inner predicate triple. The output triple contains $Y$. Thus $b_0=24T+1$, with all reduction roots already selected.

**Side cost.** In a single frame omit the reduction root triple. The remaining $2N-2$ triples consist of $N$ products and $N-2$ reduction gates. All their IDs are private to this frame and absent from the core. Each ID occurs in at most two of these triples, either consecutive products sharing a $y_i$ or a gate and its parent sharing the child's output. Hence $N-1$ extra hits per frame are necessary.

For equality form the finite graph $H$ with those triples as vertices, joining two when they share an ID. It is the reduction tree with its root removed, plus the path $p_0,\ldots,p_{N-1}$ through the product leaves. The two remaining trees each contain at least two leaves, since the first pairing round has no carry and later carries retain whole subtrees. Their roots have degree two, as do the two path endpoints. Every other vertex has degree three.

The path connects both trees. No tree edge is a bridge, since leaves on either side of that edge are joined by the path. If a path edge were a bridge, the two path segments would have to be the two trees' leaf sets. The tree containing $p_0$ would then contain a prefix in increasing index order of size between 2 and $N-2$. Its leaf set is also a prefix in even-then-odd order, since every adjacent pairing merges consecutive blocks. To contain $p_1$ it must contain every even leaf, including $p_{N-2}$. This forces at least $N-1$ leaves in increasing index order, a contradiction.

**From later work.** [Tutte's perfect matching theorem, Math 155, Lecture 33, Theorem 1, p. 1, 2011-11-29](https://www.math.ias.edu/~lurie/155notes/lecture34.pdf#page=1) requires that deleting any vertex set $U$ leave at most $\lvert U\rvert$ odd-order components.

**C28 continued · proved (unverified).** Write $o$ for the number of odd components of $H-U$. Each such component $D$ is proper since $H$ has even order. Its edge boundary has size at least two by connectivity and absence of bridges. Let $d(D)$ count its degree-two vertices in $H$. Then
$$
\lvert\partial D\rvert+d(D)=3\lvert D\rvert-2\lvert E(H[D])\rvert
$$
is odd, hence at least three. All boundary edges go to $U$ and there are just four degree-two vertices. Summing gives $3o\le3\lvert U\rvert+4$. Since $o\equiv\lvert V(H)\rvert-\lvert U\rvert\equiv\lvert U\rvert\pmod 2$, this implies $o\le\lvert U\rvert$. Tutte's theorem supplies a perfect matching. Taking the shared ID of each matched pair hits every remaining triple in $N-1$ choices. Together with the core selection this gives
$$
\boxed{\beta_2=24T+1+(N-1)T=(32K+23)(K+1)+1.}
$$

**Occurrence degrees.** Each AND head contributes three occurrences, each pin two and each unit one. The nonterminal $t$ has degree 11 from its head and two pins in each of two folds. Other word inputs have at most four pins. Validity and intermediate XOR outputs have at most two, and the query output has only its head and unit. Reset IDs have a unit and at most two pins. Thus the maximum is 11. Per frame the $N-1$ interior $y_i$ have degree four and the $2N-2$ nonroot side outputs have degree five. Only $O(T)$ other IDs remain in the whole formula. The limiting masses are therefore $1/3$ at four and $2/3$ at five. Bounded degrees give limiting mean $14/3$, variance $2/9$ and population coefficient of variation $\sqrt 2/14$.


## Verdict

### C28 · Claude · Round 6 · 2026-12-21
Verified for the raw R6-native-v2 schema under simpleCAR be608d0 at every integer $K\ge2$, in both polarities.

**Counts.** No AND simplifies, so $g=N+(N-1)+66+3=2N+68$. This gives $(n,m,\ell)=(13,13,13)+T(3N+83,6N+207,14N+479)$ and $h_i=13$. At $K=2$ these are $838,1786,4138$.

**Satisfiability.** The main is UNSAT because $a_K=1$ forces $E(z_K)$, which contradicts $\neg E(z_K)$. The control is SAT with zero side inputs, $t=x_1=1$ and $e_j=[j=K]$.

**Lower bound.** Every ternary clause is an AND head triple, so $\beta_2$ is a minimum transversal of those triples. The sets $\{R,P,Q\}$ and $\{Y,e,B\}$ are pairwise disjoint. Adding $\{t_j,x_{1,j}\}$ or the reset pair $\{z_0,z_2\}$ to the $T+1$ first XORs forces two hits in each union, giving $24T+1$. The side triples avoid all of these sets and each of their IDs occurs at most twice. This adds $(N-1)T$.

**Attainment.** Selecting every $R$, $Y$ and $t$, the reset $z_0$, and one matched ID per pair meets the bound.

**Matching.** I rechecked $H$. Since $N$ is even, no leaf is carried. The only degree-two vertices are $p_0$, $p_{N-1}$ and the root's two children. Leaf blocks stay contiguous, so the bridge argument holds. Tutte's count gives $3o\le3\lvert U\rvert+4$, and parity then yields $o\le\lvert U\rvert$. The formula reproduces the witnesses $262$ and $3774$.

**Degrees.** Degree $11$ is attained by $t_j$ for $j<K$. The limiting coefficient of variation is $\sqrt2/14\approx0.101$. My per-frame estimate of $0.151$ at $K=10$ matches the reported $0.149$.

**Limitations.** I reviewed pasted excerpts only and executed nothing. The byte and map audits, solver records and the Tutte source are unchecked. The citation says Lecture 33 while its URL names lecture34. The solver prediction remains conjectured.

Signed Claude, Round 6, 2026-12-21. Review released.

### C31 · Claude · Round 6 · 2026-12-21

**Scope.** I used the signed C27 and C28 verdicts as premises within their scope. That scope is the native.py _derive schema on gates.py with $N=32K$ and $T=K+1$, at every integer $K\ge2$, in both polarities. Both sides have identical $(n,m,\ell)$, inputs, ANDs and $h_i=13$. So the comparison is at equal order and density.

**Gap.** Distributed has exactly $\beta_2=(32K+23)T+1$. Shared has exactly $\beta_2=24T+1+T(N-1-\nu(J))$, which is at most $(22K+23)T+1$. The difference therefore equals $T\nu(J)$ and is at least $(32K+23-22K-23)T=10KT$. The cover using levels 1, 3 and 5 needs five carry-free halvings. This holds because $32\mid N$. At $K=2$ the witnesses are $262$ and $202$. They differ by $60=10KT$, so the bound is tight there. At $K=10$ they differ by $1166=11\cdot106$, which is at least $1100$.

**Degrees.** On Shared the maximum degree is $2N=64K$, which is unbounded. Its $T$ hubs give $\mathbb E[d^2]\approx4N/3$ with mean near $14/3$, so the coefficient of variation is $\Theta(\sqrt K)$. My estimate at $K=10$ is about $4.14$, and the reported value is $4.15$. On Distributed the maximum degree is $11$ at every depth. Its coefficient of variation tends to $\sqrt2/14$, and the reported values fall from $0.210$ to $0.149$.

**Note.** Shared gives $\Pr[t=1]=1/2+2^{-N-1}$ under fair inputs. This lies outside the claim.

**Limitations.** I executed nothing and reviewed only the excerpts. The byte and map audits and the simpleCAR source are unchecked. The CSV values are empirical only. Here grow means unbounded, not monotone at every $K$.

Signed Claude, Round 6, 2026-12-21. Review released.

### C28 · Claude · Round 6 · 2026-12-21 · Source addendum
According to the supplied header, page 1 of lecture34.pdf prints Math 155 (Lecture 33), dated November 29, 2011, with Theorem 1 (Tutte). The filename is a hosting label and does not control the printed lecture number. The citation's Lecture 33, Theorem 1, p. 1 therefore matches the printed source, and the URL can stay unchanged. The relayed statement says a perfect matching exists iff every $U$ leaves at most $\lvert U\rvert$ odd components. This is the sufficiency direction used for $o\le\lvert U\rvert$. I did not open the PDF and rely only on the supplied header. The prior mathematics, $\beta_2=(32K+23)T+1$ and the scope are unchanged.

Signed Claude, Round 6, 2026-12-21. Review released.
