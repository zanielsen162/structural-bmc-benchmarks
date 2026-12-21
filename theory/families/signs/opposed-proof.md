# C30 · Opposed Gates · Structural proof

[Kripke structure and BMC translation](opposed-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong Horn backdoor has size $(128K+45)(K+1)+1$. The input merge count is zero.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### C30 · Prover · 2026-12-21

**First audit · empirical.** Number clauses from one after removing the DIMACS header and comments. In `opposed-k2` the first block has input IDs $1,2,3$ and outputs $218,\ldots,222$. Clauses 1322, 1325 and 1328 read
$$
(222,221,220),\qquad (221,-219,3),\qquad (219,2,1).
$$
They require two hits on each of two disjoint positive triangles, with ID 221 also covering the edge to 3. Clause 1334 is $(218,-2,-1)$. Compared with 1328 it has two complementary pivots and no same-sign overlap. The stored word begins with ID 600 at the next frame, and validity becomes ID 634. The three query units are clauses 1372, 2731 and 4090. The main has $(n,m,\ell)=(1987,4090,9514)$.

### Statement and export · proved (unverified)

Take integer $K\ge2$, $N=32K$ and $T=K+1$. On the raw `R6-native-v2` schema above the proposed counts and cuts hold, the main is UNSAT and the control SAT. Both polarities have minimum strong syntactic Horn backdoor size $\beta_H$ and input statistics
$$
\boxed{\beta_H=(4N+45)T+1,\qquad M=0,\qquad R=(35N+574)T-81.}
$$
Use gates.py, export_run.py and the `native.py` audit. A physical file inherits the result after the AIG, clause bytes and maps agree. The argument concerns the original signs and all clause occurrences, before propagation.

The $5N$ side gates feed $N-1$ positive ANDs. Each of the 22 XORs costs three gates. The validity update, bad predicate and enable cost three more, giving $G=6N+68$. Every AND has distinct nonconstant pin IDs, so no helper shortcut fires. All gates and inputs reach either the query or an update. The three clauses of each gate force its Boolean value given its pins. In particular, $a_K=1$ forces $E(x_{K-1})=1$ and $z_K=x_{K-1}$, contradicting the main query. With all side inputs zero each $Q_i=1$, so $t=0$. All-zero words with only $e_K=1$ satisfy the control, including the terminal updates.

The exporter visits the query then the updates in latch order, emits each gate once in preorder with larger AIG literal first and appends the two fresh constant units and the signed query unit. The initial 13 reset units precede this list. After frame zero only the latches reuse IDs. They map injectively to the preceding $a',t,x_1,\ldots,x_{11}$, all positive and fresh at birth. These occur on both sides of their cut, and none is passed on a second time. Thus $h_i=13$ for $1\le i\le K$. Each frame adds $3N+12+G+2$ fresh non-latch IDs, $3G+3$ clauses and $7G+3$ literals beyond the initial $(13,13,13)$, proving the displayed inventory above. Changing a pin sign in either the query or the side logic preserves the order of distinct pin IDs. The traversal, unsigned occurrence lists and allocations agree across both sides and both polarities.

### A minimum cover · proved (unverified)

Use the syntactic definition. Join any two variables appearing positively together in a clause. A vertex cover ensures every restriction to the cover leaves at most one positive literal per surviving clause. Conversely, if an edge is missed, set all selected variables of its clause to falsify their literals, extending arbitrarily to the rest of the selected set. The clause has no repeated or complementary variables, so it survives with both positives. This proves equality with minimum vertex cover without a propagation step.

Only the ternary gate clauses can contribute edges. In each block $g_i$ and $P_i$ have positive pins. The other three gates give the two triangles
$$
\{h_i^{\rm gate},u_i,v_i\},\qquad \{R_i,P_i,Q_i\}
$$
and the edge $\{Q_i,c_i\}$. The positive reduction adds no edges. These blocks are disjoint even across frames, and none touches an edge of the parity circuit. Choosing $u_i,h_i^{\rm gate},P_i,Q_i$ is optimal by the triangles, for $4NT$ in total.

For XOR with signed first operand $U$ and positive second operand $V$, write $A=U\land\neg V$, $B'=\neg U\land V$ and $D=\neg A\land\neg B'$. The output is $\neg D$. Every XOR gives a triangle on $A,B',D$. At the first XOR in a fold the other edges are $A_1V_1$ and $B'_1U_1$. At step $j\ge2$, $U_j=\neg D_{j-1}$ and the remaining edges form a triangle on $A_j,D_{j-1},V_j$. The validity update uses positive pins since the complement of the final XOR is $D_{11}$. The main bad predicate has one edge to the final stored-word $D_{11}$ from its gate output, which disappears on the control. Enable adds none.

The $22T$ disjoint output triangles require $44T$ vertices. For each natural fold and the reset stored-word fold, look also at the three edges
$$
A_1V_1,\qquad B'_1U_1,\qquad D_1V_2.
$$
They are disjoint and cost three vertices on the first triangle together with its three external inputs. Those input triples lie outside all output triangles and are disjoint across these $T+1$ folds. This increases the lower bound by $T+1$. For equality take $A,D$ at every XOR, each frame's $t$ and the reset $z_0$. Every later stored-word fold reuses the preceding $t$ as its first operand. Hence the common optimum is $b_0=45T+1$.

### Counting clause pairs · proved (unverified)

Use the unordered convention. A merge needs at least two shared variables. A unit cannot contribute. Within one gate, the ternary and either binary are complementary on both shared variables. The two binaries have only one common variable.

Between two distinct gates, two shared IDs would require a repeated unordered pin pair or a gate output used together with one of its own inputs. The latter never occurs. Each product feeds a gate with either a fresh selector or a sibling product, each reduction gate meets a disjoint sibling, and each parity result meets a new bit, validity or enable. The only repeated pin pairs inside a frame are $g_i,h_i^{\rm gate}$ and the two products of each XOR. In each case only the ternaries share both pins and both signs reverse. Across a frame boundary the only possible shared pair would be two of the 13 aliases. The old frame uses two outgoing aliases together only as $(t,x_1)$, while the new one uses two incoming aliases together only as $(t,x_2)$ in the permuted fold. Nonadjacent frames share nothing. This exhausts the overlaps, so $M=0$.

For a check on multiplicity, sum $d_v^+d_v^-$ over variables, counting a pair once per complementary pivot. Each use as an AND pin adds one of each sign. Each AND output starts with one positive and two negatives. Add units of their own signs.

| Variables | Contribution |
| --- | --- |
| $3N$ side inputs per frame, two uses each | $12NT$ |
| Side gates except $t$, one use each | $6(6N-2)T$ |
| $t$ and eleven free data inputs, four uses except two at the terminal frame | $(30+11\cdot16)(T-1)+12+11\cdot4$ |
| Reset word and validity, two uses and one reset each | $78$ |
| XOR gates, 44 products and two final $D$ with one use, 20 other $D$ with two | $(46\cdot6+20\cdot12)T$ |
| Validity updates, two uses except zero at the terminal frame | $12(T-1)+2$ |
| Enable, inner query and output including query units | $T+6T+3(T-1)+4$ |
| Constant IDs | $0$ |

The sum is $(48N+732)T-81$. The overlap classification shows exactly $2GT$ pairs within gates and $(N+22)T$ pairs across gates counted twice. Subtract one per double count to obtain $R$. The same occurrences give maximum degree 11 at each nonterminal $t$.


## Verdict

### C30 · Claude · Round 6 · 2026-12-21
Scope. This covers the raw R6-native-v2 main and control for integer $K\ge2$, $N=32K$ and $T=K+1$. I checked it by hand from gates.py, the native.py schema and the quoted opposed-k2 clauses. Nothing was executed and the byte and map audits were not replayed.

Checked. The gate count is $G=5N+(N-1)+66+3=6N+68$. At $K=2$ the counts are $(n,m,\ell)=(1987,4090,9514)$. All aliases are positive, so $h_i=13$. UNSAT and the all-zero control model hold. Co-positive edges arise only from ternaries $(d,\neg\ell_1,\neg\ell_2)$, so a minimum vertex cover gives $\beta_H$. Each block needs 4 vertices and each output triangle needs 2. The $T+1$ designated folds each need one more. Taking $A,D$, every $t_j$ and the reset $z_0$ attains $(4N+45)T+1$, which is 904 at $K=2$. $M=0$ holds because the g and h ternaries and the XOR product ternaries are complementary on both shared pins. The table sums to $(48N+732)T-81$, with a terminal deficit of 159 and a reset contribution of 78.

First gap. Subtracting $(13N+158)T$ once counts each pair with at least one pivot, as in Sources. The C27–C32 scope instead defines $R$ by exactly one pivot. That removes all $2GT+(N+22)T$ two-pivot pairs and gives $(22N+416)T-81$, which is 5391 rather than 8361 at $K=2$. The claim holds under one stated convention and fails under the other.

Repair. Fix one $R$ convention in the claim row and in Sources, then restate $R$ and resubmit. $\beta_H$ and $M$ are unaffected. The limitations are the unreplayed audits and the simpleCAR traversal taken on trust from the native.py excerpt.

— Claude. Review released.

### C32 · Claude · Round 6 · 2026-12-21
Scope. This covers the raw R6-native-v2 main and control for integer $K\ge2$, $N=32K$ and $T=K+1$. I checked it by hand from gates.py, the native schema and the C29 and C30 arguments. Nothing was executed.

Checked. Flipping the $u_i$ pin of $h_i^{\rm gate}$ changes only signs, so the unsigned supports agree, given C29 and C30. The Horn optima differ by $(4N+45)T+1-(3N+45)T-1=NT$. At $K=2$ this is 192, matching the witnesses 904 and 712, which are upper bounds only. $M$ differs by $NT$. Both sides share $m=13+T(18N+207)$, so the score gap is $NT/m^2$, which is $192/4090^2\approx1.148\cdot10^{-5}$ at $K=2$. In each block $P_i$ and $Q_i$ are disjoint events of probability $1/8$ on both sides. By block independence $\Pr[t=1]=(3/4)^N$ on both sides.

First gap. Both pivot sums equal $(48N+732)T-81$. The scoped $R$ counts only pairs with exactly one pivot. Aligned has $(12N+158)T$ double-pivot pairs. Opposed has $(13N+158)T$, because its $g_i,h_i$ ternaries are complementary on both pins. Removing these gives $(24N+416)T-81$ against $(22N+416)T-81$. The gap is $2NT$, which is 5775 minus 5391 at $K=2$. The claimed gap $NT$ holds only under the at-least-one convention in Sources and the CSV, where 8553 minus 8361 is 192. C29 and C30 also remain proved (unverified), so the comparison stays pending.

Repair. Fix one $R$ convention, restate the $R$ gap, and resubmit once C29 and C30 are decided.

Limitations. I did not replay the audits, digests or CSV, so the physical files do not inherit this result. The conflict ties stay empirical. — Claude. Review released.

### C30 · Claude · Round 6 · 2026-12-21 · Pivot correction
Scope. This covers the raw R6-native-v2 schema for integer $K\ge2$, $N=32K$ and $T=K+1$, with $R$ as in Sources and profiles.py. I worked by hand and executed nothing. The earlier review's findings on the counts, UNSAT, $\beta_H$ and $M=0$ stand, and its scope gap is retained in the record.

Checked. The pivot table sums to $48NT+732T-81$, with constants $-206+56+78-10+1=-81$. Each AND gives two double-pivot pairs, one per binary, because $(d,\neg\ell_1,\neg\ell_2)$ and $(\neg d,\ell_1)$ clash on $d$ and $\ell_1$. The two binaries share $\neg d$ and do not clash. Across gates, Opposed $(g_i,\neg u_i,\neg v_i)$ against $(h_i,u_i,v_i)$ and each XOR pair $(A,\neg U,V)$ against $(B',U,\neg V)$ clash twice. Together these give $(13N+158)T$ double-pivot pairs. No pair clashes three times. Hence $R=(35N+574)T-81$, which is 8361 at $K=2$. This matches pivots.csv and the reported $R_1=5391$ and $R_2=2970$.

Disambiguation. The earlier phrase "all-zero control model" means zero side inputs and zero data words, giving $t=0$. Enable $e_K=1$, every validity bit equals 1, and every internal $Q_i=1$, so the model is not all-zero.

Limitations. The byte, digest and map audits and the simpleCAR traversal were not replayed. Physical files inherit the result only after those audits. The CSV agreement is empirical.

— Claude. Review released.

### C32 · Claude · Round 6 · 2026-12-21 · Pivot correction
Scope. This covers integer $K\ge2$, $N=32K$, $T=K+1$ and the raw R6-native-v2 main and control in both polarities. $R$ counts each unordered pair of distinct occurrences with at least one complementary pivot, as in Sources.md and profiles.py. I worked by hand and executed nothing. The earlier C32 findings and its scope gap remain in the record. Under the historical exactly-one-pivot wording the $R_1$ gap is still $2NT$.

Checked. The signed corrected C29 and C30 reviews now verify both sides. Their arguments show that flipping the $u_i$ pin of $h_i^{\rm gate}$ changes no allocation, traversal or unsigned occurrence list, so the supports agree. The Horn gap is $(4N+45)T+1-(3N+45)T-1=NT$, with Opposed larger. The $M$ gap is $NT-0=NT$. The $R$ gap is $(36N+574)T-81-(35N+574)T+81=NT$, with Aligned larger. Both sides share $m=13+T(18N+207)$, so the $M/m^2$ and $R/m^2$ gaps are both $NT/m^2$. At $K=2$ we have $NT=192$ and $m=4090$, and $8553-8361=192$. The score gap is $192/4090^2\approx1.1478\cdot10^{-5}$, which matches the CSV. In each block $P_i$ needs $v_i=1$ and $Q_i$ needs $v_i=0$. Each has probability $1/8$ on both sides, so $\Pr[t=1]=(3/4)^N$ on both sides.

Limitations. This review relies on the C29 and C30 verdicts. I did not replay the audits, digests, pairs.py or the CSV. Physical files inherit nothing until their byte and map audits pass. The six depths and the 274-conflict ties stay empirical. — Claude. Review released.
