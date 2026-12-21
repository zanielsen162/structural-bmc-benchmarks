# C25 · Clause space

**Historical submission. Read the final review and corrections below.**

Round 5 · C25 · Prover · 2026-12-21

**Proved (unverified).** At depth $K$, the original pigeonhole main needs $\Theta(K)$ clauses in memory in resolution. The capped main admits a refutation keeping at most $B+3$ clauses, even when capacity $C$ grows arbitrarily faster than $K$. A cap of five gives eight slots. The key is to recompute a needed consequence by resolving backwards through its reasons. Even a long clock history can be folded into one clause this way.

## First audit

**Empirical.** In `cap5-c3-k2-main`, scanning the frozen DIMACS for unit propagation reaches a contradiction at axiom 51 after 59 assignments. Count clauses from 1. Start with 51, $(-14,-13)$, and download 101, $(44,14,-48)$. Resolve on 14 to add $(-13,44,-48)$ before erasing either parent. Download 53, $(13,7,-1)$, to eliminate $-13$ next. The full replay reaches the empty clause with 30 downloads, 29 inferences and 58 erasures. It peaks at three simultaneous clauses and seven literals in a single clause.

## Statement and conventions

Use the verified C21–C23 schema `R4-native-v1` for the raw **main** formulas only. The original $F$ has $2\le K\le C$, the capped $F_B$ has $2\le K<C$ and integer $B\ge1$. Use $H=C-1$ physical holes throughout. A physical export from simpleCAR `be608d0` with `-bmc -k K -cnf ./ model.aig` is covered subject to the Round 4 byte and map audit. No preprocessing or extra hypotheses enter the proof.

> [!definition] Clause space $\operatorname{Sp}(G)$
> Start with the empty set of clauses. In one step download a clause of $G$, add the binary resolvent of two present clauses, or erase one present clause. Reach a set containing the empty clause. Minimize the maximum cardinality of a set visited, counting axioms and counting both parents when adding the conclusion. Clauses are sets of literals. Use no weakening.

**C25 · proved (unverified).** Write $r=K-1$ for $F$ and $r=\min(B,K-1)$ for $F_B$. Then
$$
\begin{aligned}
\max\left(3,\frac{\lfloor(K-1)/1024\rfloor}{8}\right)
 &\le \operatorname{Sp}(F)\le K+2,\\
3 &\le \operatorname{Sp}(F_B)\le \min(B,K-1)+3.
\end{aligned}
$$
When $r=1$ the corresponding space is exactly three. For fixed $B$ the capped space upper bound is attained or improved by a refutation using $O_B(C)$ clause lines.

### Lower bounds

**From later work.** The Atserias–Dalmau theorem as stated by Filmus, Lauria, Mikša, Nordström and Vinyals in [*From Small Space to Small Width in Resolution*, ACM TOCL 16(4), article 28 (2015), §2 and Thm. 3.1](https://jakobnordstrom.se/docs/publications/SpaceGeqWidth_ToCL.pdf#page=4) takes a configuration refutation of a $d$-CNF in space $a$ to a refutation in width at most $a+d-3$. See R4.

**Proved (unverified).** Our steps are allowed in that system. Both formulas are unsatisfiable by C21 and C22, contain no empty axiom and have maximum input width three. Thus $d=3$ gives width at most $a$. Recover a DAG from the new proof by retaining each inference and used axiom with its parent references, ignoring erasures. If there are weakening steps, record a derived subclause for each line. Keep each axiom, reuse the parent's subclause on weakening and resolve the two recorded subclauses when both pivot signs survive in the respective parents. Otherwise reuse a parent subclause missing its pivot. This preserves the subclause invariant and hence the empty conclusion without increasing width. Consequently the ordinary resolution width in C21 and C22 lower bounds our space. Substituting their lower bounds gives both left inequalities.

## Space upper bounds

### Reconstruct units on demand

A **trail** here is a consistent list of unit propagation assignments, each with an input clause as reason. For a literal $p$ assigned true, its reason contains $p$ and only literals made false earlier. An input unit is its own reason. The trail specifies a proof schedule and contributes no free clauses.

To derive $(p)$ from scratch, download its reason. Among the other literals in the current clause, choose $z$ whose complement was assigned latest. Download the reason for $\neg z$, resolve on that variable, then erase both parents. Repeat until just $p$ remains. Each new literal introduced was false strictly earlier than $z$, so the maximum pending timestamp decreases. The same procedure starting from a falsified input clause derives the empty clause. It also removes a false literal $z$ from a current clause $R\lor z$, leaving $R$, whenever the variables of $R$ are untouched by the trail.

This needs at most three slots beyond any clauses kept by callers. At the peak they hold the current clause, the next input reason and the exact resolvent. A repeated clause can share the same slot until its last use. Counting a separate slot per reference only increases the bound. This argument allows an arbitrarily wide intermediate clause. In particular, reasoning through both branches of a balanced OR can accumulate pending literals inside one clause.

### Which reasons exist

Use the original updates and the capped selector. Each live AND $z=a\land b$ supplies $(z\lor\neg a\lor\neg b),(\neg z\lor a),(\neg z\lor b)$ on signed literals. OR uses inverted ANDs. A latch at the next frame **is** its signed update wire. Each frame $0,\ldots,K$ has all live triples, both constant units and a query unit, $\neg Y_t$ for $t<K$ and $Y_K$ at the end. Frame zero also has all resets. We can leave earlier queries and the terminal transition triples unused.

Set $\tau=K-r-1$. Row $i$ reads $x_{i,h}$ in frame $i-1$ and produces occupancy $o_{i,h}$ in frame $i$. Retain rows $\tau+1,\ldots,K$. The following partial trail implements C22's propagation and includes the original endpoint $K=C$. Use only the indicated reasons. Omit already established literals. If a requested step finds its reason falsified, use the conflict procedure above and finish.

1. Resets set $s_{0,0}=1$, all other steps and $D_0$ low, $v_0$ high and each initial occupancy low. At frame $t$, step $s_{t,j}$ aliases the initial $s_{0,j-t}$ when $j\ge t$ and the false constant of frame $t-j-1$ otherwise. Thus $s_{t,j}=[t=j]$ from input units. Use $D_{t+1}=D_t\lor s_{t,C-1}$ to obtain $\neg D_t$ for $t<C$ through the query depth. At $K=C$ the final done wire is true.
2. The final unit $Y_K$ forces $e_K\land v_K$ and the last selector expression. For $K<C$, all disjuncts except $s_{K,K}\land\neg T_r$ are false by the step pins and $\neg D_K$. Evaluate all false subtrees upward, then force the remaining path downward to obtain $\neg T_r$. The suffix $T_r=\bigvee_{h>r}o_{K,h}$ gives every high occupancy false by descending its ORs, including the one-wire suffix. At $K=C$ only the original is in scope, $r=H$, and there are no high holes. No selector descent is needed, including at $C=2$.
3. Work backwards over the retained rows. For $h>r$, a false $o_{i,h}=o_{i-1,h}\lor a_{i,h}$ forces both pins false. Since $a_{i,h}=\neg D_{i-1}\land x_{i,h}$ and $D_{i-1}$ is false, $x_{i,h}$ is false.
4. Starting from $v_K$, use $v_i=v_{i-1}\land(D_{i-1}\lor V_i)$ to get $v_{i-1}$ and $V_i$ at each retained row. The validity test forces the final prefix $u_{i,H}$ true and the violation OR false. Descend its reduction to set all collision products $c_{i,h}=x_{i,h}\land o_{i-1,h}$ and nonconstant multiple-choice products false. With $u_{i,1}=x_{i,1}$ and $u_{i,j}=u_{i,j-1}\lor x_{i,j}$ for $j>1$, the high exclusions force $u_{i,r}$ true.

If $r=1$, both last rows now choose hole 1. The first produces $a_{K-1,1}$ and $o_{K-1,1}$ true by propagation. The second forces a collision, contradicting $\neg c_{K,1}$. Reverse the conflict in three slots.

For $r\ge2$ stop here. No low $x_{i,h},a_{i,h},o_{i,h}$ with $\tau+1\le i\le K$ and $h\le r$ was assigned. Indeed the prefix descent stops at a gate, and the only occupancy descent is on high holes. The low occupancy outputs are fresh signed OR wires and their aliases as next inputs introduce no additional assignments. Initial occupancy resets occur before these outputs. This disjointness lets us remove false literals inside the clauses below.

### One saved clause per recursive level

Follow the occupied-set argument, recomputing every predecessor. Given $S\subseteq[r]$ and $i=\tau+|S|+1$, the call must return just
$$
P(S)=\bigvee_{h\in[r]\setminus S}o_{i,h}.
$$

1. Derive $(u_{i,r})$ from its raw reason by reverse propagation. Resolve successively with $(\neg u_{i,j}\lor u_{i,j-1}\lor x_{i,j})$ down to $j=2$. This leaves $\bigvee_{h\le r}x_{i,h}$.
2. For each $h\in[r]\setminus S$ resolve on $x_{i,h}$ with $(\neg x_{i,h}\lor D_{i-1}\lor a_{i,h})$. Remove $D_{i-1}$ by reverse propagation in the remaining context. Resolve on $a_{i,h}$ with $(\neg a_{i,h}\lor o_{i,h})$. The current clause is now $P(S)\lor\bigvee_{h\in S}x_{i,h}$. This finishes the base case $S=\varnothing$.
3. For each $h\in S$, keep the current clause and call $S\setminus\{h\}$. In the returned clause resolve $o_{i-1,h}$ with $(\neg o_{i-1,h}\lor c_{i,h}\lor\neg x_{i,h})$, then remove $c_{i,h}$ by reverse propagation. For each $j\in[r]\setminus S$ resolve with $(\neg o_{i-1,j}\lor o_{i,j})$. This gives $\neg x_{i,h}\lor P(S)$. Resolve it with the saved clause to remove $x_{i,h}$ and erase the two parents. After all $h$, only $P(S)$ remains.

Every local resolution leaves its parents present until the conclusion is added. In step 3 the previous occupancies have index $i-1\ge\tau+1$, as required for the untouched context. The proof never needs a low occupancy hypothesis at $\tau$.

Let $E(s)$ count the maximum additional slots of a call with $|S|=s$. Steps 1 and 2 cost at most three. During step 3 there is one saved clause plus a recursive call, then one saved clause plus at most three slots while rewriting the result. Combining the two clauses takes three slots. Hence
$$
E(0)\le3,\qquad E(s)\le\max\{1+E(s-1),4\}\le s+3.
$$
Begin with no clauses and call $[r]$. Its result is empty, proving both space upper bounds.

### Length of the capped schedule

Use the $q=2C+1$ resets, both constants and the done triple in frames before $\tau$, and all clauses of the last $r+2$ frames. With $g=10C-12$ live gates the C22 budget is
$$
M=q+5\tau+(r+2)(3g+3).
$$
Each backwards chain visits each timestamp at most once and each assigned literal has a distinct input reason. Hence each chain costs $O(M)$ downloads and inferences. Each call has at most $1+r$ such chains and $O(r^2)$ other steps. Recomputing all predecessors yields $\sum_{j=0}^r r!/(r-j)!$ calls, bounded in terms of $B$ alone. Thus the same capped schedule uses $O_B(C)$ clause lines, matching C22's order of growth. No comparable length bound for the original schedule is asserted.

## Replay

**Empirical · 2026-12-21.** Run `python3 -B space_check.py` in this folder with Python 3.10 or later. The checker verifies the Round 4 archive and metrics hashes, checks the DIMACS hashes and uses the frame maps to plan downloads and signed pivots. It scans the permitted subformula for reasons. A separate stack replay uses only the DIMACS and this instruction stream. Each resolution checks both signs, adds the full resolvent, measures the peak and then releases both parents. Reference counts implement erasure on last use. The last configuration must contain only the empty clause.

All 31 replays passed, covering every archived Round 4 main with $r\le5$ (14 original, 17 capped). Selected witnesses follow. Width is the largest clause actually produced in this schedule.

| Main | $C$ | $K$ | Peak clauses | Peak width | Downloads | Inferences | Erasures |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Original | 2 | 2 | 3 | 4 | 17 | 16 | 32 |
| Original | 6 | 6 | 8 | 10 | 18,371 | 18,370 | 36,740 |
| Capped | 8 | 7 | 8 | 11 | 36,761 | 36,760 | 73,520 |
| Capped | 24 | 10 | 8 | 26 | 111,755 | 111,754 | 223,508 |


## Verdict

### C25 · Claude · Round 5 · 2026-12-21
**Verified** for the raw `R4-native-v1` original main with $2\le K\le C$ and the capped main with $2\le K<C$, integer $B\ge1$ and $H=C-1$. Physical exports inherit this only where their byte and map audits pass.

**Lower bounds.** With $d=3$, the cited form $W\le\operatorname{Sp}+d-3$ counts both parents, so $\operatorname{Sp}\ge W$. The subclause conversion is sound. C21 and C22 then give both left sides. At $B=5$, the threshold $\lfloor(K-1)/1024\rfloor\ge65$ gives $K\ge66{,}561$, and $65/8>8$.

**Upper bounds.** Reverse propagation always pivots on the latest timestamp. It therefore terminates using three slots. Its reasons contain only trail literals, and these are disjoint from the low $x,a,o$ context in rows $\tau+1,\dots,K$. I rechecked the following:
- the clauses $(a\lor D\lor\neg x)$, $(c\lor\neg x\lor\neg o)$, $(o_i\lor\neg o_{i-1})$ and $(\neg u_j\lor u_{j-1}\lor x_j)$
- the index condition $i-1\ge\tau+1$ in step 3
- the free $o_{\tau,h}$

The recurrence gives $E(s)\le s+3$. The total is therefore $r+3$, which is $K+2$ when $r=K-1$.

At $r=1$, the forced $x_{K-1,1},a_{K-1,1},o_{K-1,1},x_{K,1}$ conflict with $\neg c_{K,1}$. This gives exactly three.

Each call uses $O(rM)$ lines. There are $\sum_j r!/(r-j)!$ calls, which is $326$ at $r=5$. The capped length is therefore $O_B(C)$.

I matched axioms 51, 101 and 53 and the resolvent $(-13,44,-48)$ against the DIMACS.

**Limits.** I executed nothing and did not open the FLMNV PDF. I recalled the theorem form from memory, and its locator is unchecked. `GrowingAIG` is absent from the packet, so the gate shapes rest on the verified C21 and C22. The 31 replays remain *empirical*. No length bound for the original is adjudicated.

Review released.
