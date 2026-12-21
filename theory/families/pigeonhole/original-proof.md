# C21 · Pigeonhole · Structural proof

[Kripke structure and BMC translation](original-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** On $C=K+1$, resolution length is exponential and width is linear in $K$. See also the [clause-space proof](clause-space.md).

## Proof

**C21.** Everything below through the summary concerns the **original** machine and the raw clause construction above, with the external theorem labelled separately. All asymptotic constants below are independent of $C$.

#### From gates to frames

Take $2\le K\le C$. The output and all next functions are traversal roots. The gate collector and signed substitution (lines 73–238, 311–325) and BMC loop (lines 58–137) give the following construction. Visit the output first, then updates in latch order, taking larger AIG literals first and emitting each reachable AND once. Frame zero uses the original IDs plus two constant IDs. In later frames a latch reads the signed previous update recursively. Every other encountered local ID gets a fresh ID on first use. In `maps.json`, entry $j$ of `gate_order`, starting at zero, has its triple at `first_and` $+3j$ in each one-based clause range after applying `maps[t]` with signs. The final three units fix true, false and the signed output. The last frame includes every update gate and introduces no separate state at $K+1$.

The prefix, multiple-choice, collision, occupancy and violation-reduction costs are $H-1,H-1,H,2H,2H-2$ ANDs. Indeed the first multiple-choice term vanishes, leaving $2H-1$ terms to combine. Add one for $D'$, three for $V,D\lor V,v'$, two for the last output conjunctions, and $C-2$ each for selectors and their OR with $D$. The $H-1$ suffix ANDs start with $T_{H-2}$ and end with $T_0$. The live ones have $2-d\le r\le H-2$ for $T_r$. This gives exactly $G,g$ above, including $C=2$. Every input occurs, every initial latch has a reset and each live AND contributes three clauses with seven literal occurrences. Only the first frame reserves the unused gate IDs. This proves the count table for the two original exports.

At the cut just before frame $i$ the exact number of shared IDs is
$$
h_i=q-\max\{0,\min(2,C-1)-(K-i)\},\qquad 1\le i\le K.
$$
Indeed $D,v,o_1,\ldots,o_H$ are distinct previous gate IDs up to sign and are read in frame $i$. The clock wire $s_j$ there is the initial $s_{j-i}$ for $j\ge i$ and the false ID from frame $i-j-1$ otherwise. These are distinct and occur in the prefix. Direct clock reads are precisely indices $\min(2,C-1)$ through $C-1$, including the last step in $D'$. Lower indices enter this range only if enough frames remain to shift them there. No other ID crosses, since all later references to earlier frames pass through latch updates.

The three clauses of each AND are its full equivalence. Inducting over gates and then frames forces the machine values for any inputs. At frame $t$ we have $s_j=[t=j]$ and $D=[t=C]$ through $K$. Thus $Y_K$ forces validity through all $K$ rows and occupancy inside $[K-d]$, with the latter automatic at $K=C$. The prefix and multiple-choice tests enforce exactly one selection per valid row, and collision gates force it to be fresh. Hence $K$ occupied holes must fit in $K-1$ on main, impossible. For $d=0$ use the control trace above, terminal choices zero and the induced gate values. Earlier negative outputs are compatible with zero enables. The export fixes those outputs, leaving earlier enables free whenever the state test already fails.

#### A refutation from occupied sets

Write $b=K-1$ on main and $x_{t,h}$ for the input in frame $t-1$. Unit propagation here means successive resolutions with units, using at most a constant number of lines per touched clause. Resets and clock updates imply every clock value. For $K<C$, all final selectors except the $K$th are false, so the forced output propagates through their OR to $\neg T_b$. Unfolding the suffix gives $\neg o_{K,h}$ for $h>b$. Working backwards through occupancy updates with $D=0$ forces all such choices false. For $K=C$ there are no such holes. Working backwards from $v_K$ forces $V$ high on every checked row, hence all violations low and $u_H$ high. The false high choices then force $u_b$ high.

For each checked row this gives the following clauses on $[b]$ in total $O(CK)$ lines and width at most $\max(3,b)$.
$$
\bigvee_{h=1}^b x_{t,h},\qquad
\neg x_{t,h}\lor\neg o_{t-1,h},\qquad
\neg o_{t-1,h}\lor o_{t,h},\qquad
\neg x_{t,h}\lor o_{t,h}.
$$
Expand the positive prefix by resolving $u_j$ against $\neg u_j\lor u_{j-1}\lor x_{t,j}$ down to $u_1=x_{t,1}$. Use each false collision gate in its ternary clause. Persistence is an OR implication and the last clause follows through the active-choice AND using $\neg D$.

For $1\le t\le b+1$ and $S\subseteq[b]$ with $|S|=t-1$, derive $B_{t,S}=\bigvee_{j\in[b]\setminus S}o_{t,j}$. Replace each choice outside $S$ in the row clause by its new occupancy via resolution. For each $h\in S$, resolve $B_{t-1,S\setminus\{h\}}$ on $o_{t-1,h}$ with the collision clause. Carry the other occupancy literals forward by persistence. The result $\neg x_{t,h}\lor B_{t,S}$ removes that choice from the row clause. This starts with $S=\varnothing$ and ends at the empty clause for $S=[b]$. Each intermediate line has width at most $b$ after the row clauses are available. Reusing earlier lines costs $O(b^2)$ per subset.

Conversely the unary and binary clauses alone are satisfiable. Respect reset and constant units. Set all underlying AND IDs low except the $v'$ gates and the final $e\land v,Y$ gates. Set $e_K$ high. The high $v'$ gates have both pins high since $D\lor V$ is a negated AND. The final selector disjunction is also a negated AND, or $D_K$ itself when $C=2$, again a negated AND. All binary implications hold. Thus
$$
3\le W(F)\le\max(3,b),\qquad L(F)=O(CK+b^2 2^b).
$$

**Mandatory axioms.** Fix any row $1\le t<K$ and any physical hole $h\in[C-1]$. Place row $t$ in $h$ and let the other $K-1$ rows fill $[K-1]$ bijectively. If $h\le K-1$, give it to row $K$ in that bijection. Evaluate the circuit with only the final enable high and zero terminal choices, except force the updated occupancy $o_{t,h}$ to remain zero. All later gates use this altered value. Thus row $t$ is invisible to later placements. Every row now looks fresh and the final selector succeeds. In the update $o_{t,h}=o_{t-1,h}\lor(\neg D_{t-1}\land x_{t,h})$, the first input is false and the second true. Exactly one clause fails, the implication from that second input to the output. All other clauses hold, including those using the altered signed alias. Every refutation must use this clause or it would refute a satisfiable subset. These clauses are distinct for each $(t,h)$, giving $L(F)\ge(K-1)(C-1)$.

#### A sparse restriction independent of capacity

The size–width theorem loses a factor equal to the number of variables in the exponent. We first compress the extra $C$-dependent wires by **literal substitutions**. Only after that do we interpret the remaining names as Boolean functions to lower-bound width.

Let $m=K-1$ and $r=\lfloor m/1024\rfloor$. Suppose $r\ge3$. There is a bipartite graph $J$ on pigeons $2,\ldots,K$ and holes $1,\ldots,K-2$ of maximum degree eight on both sides in which each set of $1\le s\le r$ pigeons has at least $2s$ holes adjacent to exactly one member.

To see this, first take eight independent uniformly random perfect matchings between two sets of size $m$. For fixed $s$ the probability that some $s$ pigeons have at most $5s$ neighbors is at most
$$
\binom ms\binom m{5s}
\left(\frac{\binom{5s}s}{\binom ms}\right)^8
\le \left[e^6 5^3(s/m)^2\right]^s.
$$
This sums to less than one over the range since $e^6 5^3/1024^2<1/2$. Fix a successful outcome. If there are $N>5s$ neighbors, at least $2N-8s\ge2s+2$ are hit just once counting multiplicities. Merge parallel edges and delete one hole. At most one of those witnesses is lost.

Construct $Q$ as follows. Evaluate substitutions on **signed wires**, complementing the assigned literal or constant when the wire is inverted. Apply the map to every clause, dropping true clauses and false literals, removing duplicates and dropping tautologies.

1. Fix row 1 to the single hole $h^*=K-1$. In the other checked rows keep one variable $z_{t,h}$ per edge of $J$ and set all other choices low. Set terminal choices low. Use the forced clocks, including the terminal update, and set $e_t=[t=K]$.
2. Use one name for each distinct nontrivial OR of edge variables encountered in a row prefix or in the history of a single hole. Use zero for the empty OR and the edge itself for a singleton. The active-choice AND copies its input before $K$. Occupancy starts empty, adds the current choice, and copies itself on the terminal update. The reserved hole is occupied from frame 1 onward. Higher holes are always empty. Thus every suffix is constant, false at frame zero and thereafter true exactly when its index is below $h^*$. All selector gates and output gates now have constant values once $v_t$ is fixed.
3. Set every $v_t$ through $K$ high. Set checked-row $V$ and $D\lor V$ high, each violation product and every OR of violations low. **Keep the resulting clauses**, including those requiring a nonempty prefix and forbidding collisions or multiple choices. At the terminal frame all violation products and $V$ are zero, so $D\lor V$ and the unused $v'$ equal $D_K$. The value of each carried wire agrees with its signed update. The absent suffix IDs require no clauses.

An OR name is a single propositional variable here. The number of nonempty distinct prefixes in a row is at most its degree, and the same holds for occupancy histories at each graph hole. Hence $|\operatorname{Var}(Q)|\le3|E(J)|\le24m$ and all clauses have width at most three.

**Why length and width cannot increase.** For every proof line with a nontrue image, maintain a derived subclause of that image. Input images are available. In a resolution step with surviving conclusion, the two nonpivot remainders map into that conclusion. For a constant pivot use the parent whose pivot becomes false. For a literal pivot, a tautological parent image must have the opposite pivot in its remainder, so the other parent already maps inside the conclusion. Otherwise reuse a maintained parent subclause if it lacks its pivot, or resolve the two subclauses on the mapped pivot. Weakening, if allowed, just reuses a subclause. There is at most one new line per old line. The last subclause must be empty. This proves
$$
L(Q)\le L(F),\qquad W(Q)\le W(F).
$$
In particular $Q$ is unsatisfiable. The argument also works if explicit enable units are added, since they map to true.

#### Width directly on the restricted clauses

Interpret each remaining name by its OR on the $z$ bits. Fix as background the pairwise exclusions within each row and within each hole. Write $P_t$ for the clause requiring at least one edge in row $t$. Each interpreted input clause follows from the background and at most one $P_t$. The occupancy and prefix definitions hold identically. The forced-zero violation products follow from the exclusions, and the high $V$ requires the nonempty row. All other clauses hold by the constant choices above.

For a proof line $A$, minimize the number $\lambda(A)$ of rows whose $P_t$, together with the background, entail its interpretation. This minimum exists since the full system asks for $m$ distinct choices in $m-1$ holes. Each set of at most $r$ rows can be matched. Remove a row with a unique neighboring hole relative to the set, recursively match the remainder, then give the removed row that unused hole. Set all other edges low. Thus $\lambda(\bot)>r$. Input measures are at most one, and resolution is subadditive by taking the union of the two witnessing row sets. The first line with measure at least $r/2$ has a minimizing set $S$ with $r/2\le |S|<r$.

For each hole $h$ unique to a row $t\in S$ within $S$, minimality gives an assignment satisfying the background and all rows in $S\setminus\{t\}$ while falsifying the line. Row $t$ must be empty, or this would contradict entailment by $S$. Clear column $h$ and set its edge from $t$ high. This preserves the background and all other rows in $S$, so the line becomes true. Its interpretation must read a bit in column $h$. This works separately for at least $2|S|\ge r$ different columns. Each literal reads at most eight bits. Hence $W(Q)\ge r/8$, even allowing weakening.

#### Direction of the width transfer

The direct argument above suffices for C21. Here is also a syntactic simulation for the graph PHP argument. Ordinary graph PHP uses $P_t(y)$ and within-hole exclusions only. The same minimum-rows argument applied to its own lines gives width at least $r$ for $J$, since one literal reads one column and the repair still works without row exclusions.

To simulate $Q$ in ordinary graph PHP interpret
$$
z_{t,h}=y_{t,h}\land\bigwedge_{j<h,\ (t,j)\in E(J)}\neg y_{t,j}.
$$
This selects the first true edge of each nonempty row. Each name now depends on at most 64 edge variables. Every interpreted axiom follows locally from the current pigeon clause and the within-hole exclusions at its neighboring holes, or is identically true. These local source axioms use at most 64 variables altogether. In particular a collision would require two true $y$ edges at the same hole.

For each line in a width-$U$ proof, use as support the union of the fixed supports of its interpreted variables. For **each** assignment to that support making the line false, derive a subclause of the clause blocking the assignment (one literal per bit, false at its assigned value). At an input extend the assignment over all remaining local source variables. Every extension falsifies some local axiom, itself a subclause of the full blocking clause. At an inference extend instead to the union of the two parent supports. Every extension falsifies a parent, giving such a subclause by induction. Fold the branches back one bit at a time. Resolve the opposite literals if both occur, and otherwise reuse the subclause missing the bit. This derives the required subclause on the smaller support. The empty line gives the empty clause. The two union bounds on width are $64U+64$ and $128U$ respectively. Thus for $U=W(Q)\ge1$,
$$
W(J\text{-PHP})\le128W(Q).
$$

The same simulation covers the extended gate encoding **with the following explicit convention**. Keep $v_t=1$ through $K$ and use names for the actual Boolean functions of the free $z$ bits at violation, reduction and $V$ gates, instead of pinning these gates. Identify equal functions with consistent signs. Use the terminal convention above. With left degree at most $\Delta$ and right degree at most $\Delta^2$, the extra names in a row read at most $\Delta^3$ choices, all incident to its neighboring holes. They therefore read at most $\Delta^4$ edge bits after first-choice interpretation. Equal functions remain equal under interpretation. Now the update requiring $v'=1$ follows from the same local axioms, with at most $\Delta^3$ source variables. The identical blocking argument gives $W(J\text{-PHP})\le 2\Delta^4(W(Q_{\rm table})+1)$. This is a width simulation only. It need not preserve length.

#### Length

Ben-Sasson and Wigderson, [*Short Proofs are Narrow*, author PDF dated 25 April 2002, §2 and Thm. 3.5, Cor. 3.6, pp. 8–9](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/B-SW99/final.pdf#page=8), bound general resolution width by initial width plus $O(\sqrt{n\ln L})$ for an unsatisfiable CNF with $n$ variables. Their system permits weakening.

**C21.** For sufficiently large $K$, the width lower bound exceeds three, so $Q$ has at least one variable. Its width excess is $\Omega(K)$ even in that system and $n\le24(K-1)$. The theorem gives $L(F)\ge L(Q)\ge \exp(\Omega(K))$ for general resolution, hence also without weakening. No step counts CDCL conflicts as proof lines.
