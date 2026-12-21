# C39 · Held learning

**Unreviewed submission.**

Round 9 · C39 · Prover · 2026-12-21

**Proved (unverified).** For every integer $K\ge2$ the raw Held Word main admits a first-UIP refutation using at most seven distinct decision variables. Restarts are optional. The same variables can be decided many times.

## First audit

**Empirical.** At $K=2$, native.audit on `held-k2` gives 225 IDs and 576 clauses. The last unit is $(154)$. The first two clauses of that frame are $(154,84,-155)$ and $(-154,-84)$, so the unit requires the alarm $-84$. Root UP stops with 439 clauses. Assigning all seven of IDs 1–7 gives a conflict by UP for each of 128 assignments. All 128 checks also passed at $K=3$.

**Empirical.** On these two files I also ran a small search under the policy below. Decide the least free ID from 1–7 false. After each assignment scan from the start, acting on the first falsified or unit clause in file order, with learned clauses appended in order. Assert immediately after a jump. Each run made 43 decisions, learned 43 distinct clauses and ended in a root conflict. Peak decision level was seven. These counts describe this search only.

## Which solver is quantified over?

**From later work.** [Zulkoski et al., arXiv:1706.08611v1, p. 4, Definitions 1–2](https://arxiv.org/pdf/1706.08611v1#page=4) give the existential LS and LSR conventions. The policy below fixes the choices left open in those definitions. See also B3.

> [!definition] Decision sets
> For the fixed solver policy, $\mathrm{LS}(F)$ minimizes $\lvert B\rvert$ over subsets of all occurring IDs for which **some** finite search without restarts decides only IDs in $B$ and refutes the UNSAT formula $F$. For $\mathrm{LSR}(F)$ allow restarts, including zero. Propagation and conflict analysis can use any ID.

Use exhaustive UP with one recorded reason per implication. Start at level zero. At a conflict-free fixed point decide a free variable at a new level. A root conflict ends the run. Otherwise start with a falsified clause. While at least two literals belong to the current level, resolve out the latest such assignment on the trail using its reason. Retain the resulting first-UIP clause. Backjump to the highest level of any remaining literal other than its single current-level literal, taking zero for an empty set. Assert that single literal immediately and propagate. In LSR one may return to level zero after propagation or conflict handling, keeping the database. There is no preprocessing, extra inference, clause minimization or deletion.

## Proof

**Verified premise.** C12 applies to words(g, 7, False, False) with simpleCAR `be608d0`, `-bmc -k K -cnf ./ model.aig`, conditional on the raw byte and signed-map audit. In particular the main is UNSAT and its first seven inputs $X_0$ form a strong UP backdoor.

**Proved (unverified) · upper bound.** For clarity, at reset $s_0=a_0=0$ and $z_0=0^7$. Each signed AND $g=p\land q$ contributes $(g\lor\neg p\lor\neg q),(\neg g\lor p),(\neg g\lor q)$. Hence one false pin forces a false gate, and two true pins force a true gate. With $X_0$ fixed, the selectors copy $X_0$ initially and the previous selected word thereafter because $s'=1$. Both XOR folds compute the same parity. Their comparator gives $D=0$, so $a'=a\lor D$ keeps the alarm false. This conflicts with $Y_K=e_K\land a_K$ required true. Earlier outputs are required false. The full terminal transition, fresh constant units and signed latch aliases are all present.

Choose any unset member of $X_0$ at each decision, with no restarts. At a consistent UP fixed point some member must remain unset. Otherwise the trail would extend a total assignment to $X_0$ that UP refutes. Induct along that UP derivation. Once the other literals of a reason are false on the trail, its conclusion must be true or there is a unit or conflict. The final conflicting clause is therefore false there too. Adding learned clauses cannot remove this obstruction.

**Why this search terminates.** At a nonroot conflict let $d$ be the current level and $P$ the prefix just before its surviving decision. Clauses already present at $P$ were satisfied or had at least two open literals then. Any clause added since $P$ also had at least two open literals under $P$. Indeed its jump retained the level-$d$ decision, so the jump target was at least $d$. Its asserting literal and a distinct literal at that target were both unset on $P$.

Consequently a falsified clause contains a current-level literal. During analysis the latest of two or more current-level assignments is implied, since the decision was first. Resolving it out replaces it only with literals falsified earlier on the trail. Thus each resolvent is falsified, contains no complementary pair, retains at least one current-level literal and strictly decreases the latest current-level trail position. Analysis stops with exactly one such literal. The learned clause is unit under $P$, so by the previous paragraph it is new. This also justifies the asserting jump used in the argument, inductively from the first conflict.

There are at most $3^n$ distinct nontautological clauses on $n$ variables. Between conflicts there are at most $n$ assignments. With no deletions or restarts the run must therefore end, and only a root conflict can end it. This proves $\mathrm{LS}\le7$. Using the same run gives $\mathrm{LSR}\le\mathrm{LS}$.

**Proved (unverified) · lower bound.** Here is a direct certificate that root UP stalls. Use the local IDs from Held Word, interpreting each through the frame's signed map. Keep the nine reset values and the true and false constants in every frame where they occur. Set $e_t=Y_t=[t=K]$. For each coordinate $j$, set the inactive product to zero, gate $19+3j$ at $t=0$ and $18+3j$ for $t>0$. Leave the active product, selected bit, all fresh data bits and both parity folds open. Leave comparator products 75 and 76 open and set gate 77 false. This makes the comparator output true, so set gate $78=77\land\neg a_t$ false, giving $a_t=[t>0]$. The next-word aliases remain open, and the next started bit aliases the true constant. Apply this even in the terminal frame.

Each active product and each selector's final gate leaves two binary clauses. Each of the twelve fold XORs leaves nine clauses. The two comparator products leave six more, and gate 77 leaves only $(75\lor76)$. All other clauses are satisfied. The $28+108+6+1=143$ surviving clauses per frame have length at least two. This partial assignment extends every root implication by induction, since otherwise its reason would be empty or unit under the assignment. There is no root conflict. Without a decision, restarts reproduce that same obstruction and no clause can be learned. Thus $\mathrm{LSR}\ge1$.
