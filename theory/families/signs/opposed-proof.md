# C30 · Opposed Gates · Structural proof

[Kripke structure and BMC translation](opposed-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong Horn backdoor has size $(128K+45)(K+1)+1$. The input merge count is zero.

## Proof

### Statement and export

Take integer $K\ge2$, $N=32K$ and $T=K+1$. On the raw schema above the proposed counts and cuts hold, the main is UNSAT and the control SAT. Both polarities have minimum strong syntactic Horn backdoor size $\beta_H$ and input statistics
$$
\boxed{\beta_H=(4N+45)T+1,\qquad M=0,\qquad R=(35N+574)T-81.}
$$
A physical file inherits the result after the AIG, clause bytes and maps agree. The argument concerns the original signs and all clause occurrences, before propagation.

The $5N$ side gates feed $N-1$ positive ANDs. Each of the 22 XORs costs three gates. The validity update, bad predicate and enable cost three more, giving $G=6N+68$. Every AND has distinct nonconstant pin IDs, so no helper shortcut fires. All gates and inputs reach either the query or an update. The three clauses of each gate force its Boolean value given its pins. In particular, $a_K=1$ forces $E(x_{K-1})=1$ and $z_K=x_{K-1}$, contradicting the main query. With all side inputs zero each $Q_i=1$, so $t=0$. All-zero words with only $e_K=1$ satisfy the control, including the terminal updates.

The exporter visits the query then the updates in latch order, emits each gate once in preorder with larger AIG literal first and appends the two fresh constant units and the signed query unit. The initial 13 reset units precede this list. After frame zero only the latches reuse IDs. They map injectively to the preceding $a',t,x_1,\ldots,x_{11}$, all positive and fresh at birth. These occur on both sides of their cut, and none is passed on a second time. Thus $h_i=13$ for $1\le i\le K$. Each frame adds $3N+12+G+2$ fresh non-latch IDs, $3G+3$ clauses and $7G+3$ literals beyond the initial $(13,13,13)$, proving the displayed inventory above. Changing a pin sign in either the query or the side logic preserves the order of distinct pin IDs. The traversal, unsigned occurrence lists and allocations agree across both sides and both polarities.

### A minimum cover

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

### Counting clause pairs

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

## C32 · Comparison with Aligned

Changing one sign per gadget preserves all unsigned clause supports.
The strong Horn minimum increases by $NT$ and the merge count falls
from $NT$ to zero. Each double-pivot pair contributes once to $R$.
