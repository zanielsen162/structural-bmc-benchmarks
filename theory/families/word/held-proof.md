# C12 · Held Word · Structural proof

[Kripke structure and BMC translation](held-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong UP backdoor has size 7.

### Signed clauses and cuts

Fix $K\ge2$ and use the raw encoding with signed latch substitution.

Local IDs 1–8 are the inputs and 9–17 are $(s,a,z)$. For each $j$, gates $18+3j,19+3j,20+3j$ compute $\neg s\land x_j$, $s\land z_j$ and the AND of their negations. Thus $u_j$ is the **negative** last gate. Each XOR of $v,y$ uses three consecutive ANDs
$$
P=v\land\neg y,\qquad Q=\neg v\land y,\qquad R=\neg P\land\neg Q
$$
and returns $\neg R$. The two folds occupy 39–56 and 57–74. The comparator occupies 75–77, giving $D=-77$ in local literals. Gate 78 conjoins $\neg a$ with $+77$ on main and $-77$ on control. Gate 79 gives $Y$. All pins have distinct nonconstant IDs within each AND before unrolling. Every gate feeds an update or $Y$, so none disappears.

Write $M_t$ for the signed literal map of frame $t$. Frame 0 uses the identity and starts with nine negative resets. For $t>0$ allocate fresh nonlatch IDs on first use and substitute
$$
M_t(9,\ldots,17)=M_{t-1}(80,-78,-20,-23,-26,-29,-32,-35,-38)
$$
componentwise. Each of these nine distinct IDs occurs in the preceding chunk and is read in the next one. No update is itself a latch, so no other ID crosses the cut and $h_i=9$ for $1\le i\le K$.

Visit $Y$ then updates in latch order, in preorder with the larger AIG literal first, skipping repeats. In $A_{t+1}$ the constructor's three clauses for zero-based visit $j$ start at clause $10+189t+3j$ after applying $M_t$. Finish with $M_t(80),M_t(-81)$ and the signed query unit. Frame $K$ includes every update gate. There is no clock or frame $K+1$. Each frame adds $8+62+2$ IDs, $3\cdot62+3$ clauses and $7\cdot62+3$ literal occurrences, giving the stated counts with the initial nine resets.

### Seven decisions suffice

The two XOR orders sum the same seven bits modulo two, hence $D=0$ on any complete evaluation. The main alarm stays zero, contradicting $Y_K=1$. The control alarm becomes one after one step. Zero words and $e_t=[t=K]$ satisfy the first enabled hit query, even though the alarm rises earlier.

Write $X_t,U_t,Z_t$ for the input, selected and stored words at frame $t$. Fix any assignment to $X_0=(x_{0,0},\ldots,x_{0,6})$. A false AND pin forces the gate false by a binary clause and two true pins force it true by the ternary. Thus UP computes $U_0=X_0$ at reset. For $t>0$, $s_t=1$ disables the fresh input branch regardless of $X_t$. The other branch copies $Z_t=U_{t-1}$ through the signed gates. Inductively UP evaluates both folds, forces $D_t=0$ and carries $a_{t+1}=0$ for $t<K$, unless it conflicts sooner. The terminal positive output unit forces $a_K=1$ by a binary clause.

### No set of six is a strong UP backdoor

Fix any set $B$ of at most six exported IDs. We construct a partial assignment $\rho$ covering $B$ under which every clause is satisfied or has at least two unassigned literals. UP from $\rho|_B$ then cannot conflict. Inductively each unit must agree with a value already in $\rho$, since otherwise its clause would be empty or unit under $\rho$.

Use the same partial word in every frame. Let $m_j\in\mathbb F_2$ be 1 if coordinate $j$ is left unknown and 0 if it is fixed. Give each fold prefix the sum of its coordinate marks modulo two. These marks specify which wires stay unknown, independently of their Boolean values. Process each ID of $B$ in its allocation frame, adding at most one homogeneous equation.

- For $x_j$ or any of its three selector gates require $m_j=0$.
- For the third gate of a fold XOR require its output mark to vanish.
- For a product $P$ or $Q$ of a fold XOR with right input $y=u_j$, require $m_j=0$ and choose $y=1$ for $P$ or $y=0$ for $Q$ to disable that product. If an earlier product already requested the opposite value, retain it and require the mark of the left input $v$ to vanish instead. Then both inputs will be fixed. At the first XOR the left input is the initial single bit.
- For either comparator product require $\sum_j m_j=0$. All remaining IDs will be assigned regardless of the marks.

The system has rank at most six in seven variables, so take a nonzero solution. For each fixed coordinate use its requested value, or zero if no value was requested. Evaluate each XOR as follows.

1. With both inputs fixed, evaluate normally.
2. With one unknown, set the disabled product to zero and leave the other product and the output unknown. The surviving clauses express copies up to sign by binary clauses.
3. With two unknowns, choose the output freely. For output zero set $P=Q=0$, leaving one binary per product. For output one leave both products unknown. Their defining clauses remain intact and the last gate leaves $P\lor Q$.

These cases realize the prefix marks and assign every selected fold gate. Both final marks equal $\sum_jm_j$. If this is one, use case 3 at the comparator to set $D=1$. Neither comparator product was selected. If it is zero, each order contains a positive even number of unknown bits. The last unknown in each meets an unknown prefix. Choose that XOR's output to make the first fold end at zero and the second at one, compensating for the fixed suffix. This fixes both comparator products and again gives $D=1$.

Take $X_0$ to be the partial word and all later words $X_t$ zero. Respect resets and constant units. In every selector set the disabled branch to zero and evaluate fixed coordinates normally. On an unknown coordinate the enabled branch and final gate remain unknown, leaving signed binary copies through the latch aliases. Repeat the chosen XOR assignments through frame $K$. With $a_0=0$, $a_t=1$ for $t>0$ and $e_t=[t=K]$, all alarm updates, outputs and query units are satisfied. This covers $B$ and proves the lower bound.

### Summary

The first word supplies a minimum strong UP backdoor on the raw main query. Its size is independent of depth, even when arbitrary gate decisions are allowed.
