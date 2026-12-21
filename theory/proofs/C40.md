# C40 · Fresh learning

**Unreviewed submission.**

Round 9 · C40 · Prover · 2026-12-21

**Proved (unverified).** Every successful search in the model below must make a decision inside each of $K-1$ separate comparisons, even with restarts. Learning can transfer information between frames through the alarm. The proof checks whether a conflict can draw on a comparison that has never received a decision.

## First audit

**Empirical.** In the frozen pilot at $K=2$, comparator gates 75, 76 and 77 of frame 1 map to $P=87$, $Q=86$ and $E=85$. Clauses 205–207, numbered from one, are
$$
(85\lor86\lor87),\qquad(\neg85\lor\neg86),\qquad(\neg85\lor\neg87).
$$
Setting $E$ false leaves a binary clause on the products. Setting $E$ true forces both products false. Then clause 208, $(86\lor88\lor\neg89)$, becomes binary and clauses 209–210 are satisfied. The two fold outputs remain unset. The same test works for product 87. In the terminal frame, clauses 448–449 read the old word bit with ID 113. The true start flag 152 and false old-word selector 189 satisfy both.

**Empirical.** I ran the byte and map audit on the eight Fresh mains at $K=2,3,5,8,9,12,16,21$. At each of the 68 choices of $1\le t<K$, the interior below agreed with omitted_block. Removing its 173 touching clauses left a satisfiable CNF in pycosat. On just those 173 clauses, set the start flags high and old-word selectors low at $t,t+1$. With $E$ false, UP left 105 binary and 38 ternary clauses. With $E$ true, it left 102 binary and 36 ternary clauses.

## Model and statement

**From later work.** [Zulkoski et al., arXiv:1706.08611v1, p. 4, Definitions 1–2](https://arxiv.org/pdf/1706.08611#page=4) distinguish learning-sensitive backdoors without and with restarts. Fix the following policy for this submission.

> [!definition] Decision sets for an UNSAT formula
> Use exhaustive UP to a conflict or fixed point. At a conflict-free fixed point decide a free variable at a fresh level. At a nonroot conflict, resolve the conflict clause with the reason of its latest assigned current-level variable until exactly one current-level literal remains. Keep the resulting first-UIP clause, backjump to the highest level of its other literals (zero if absent), and assert the remaining literal. Keep level-zero literals and all learned clauses. Use no preprocessing, minimization, inprocessing or other inference. A root conflict ends the refutation. Minimize the size of a set of occurring IDs containing every decision of some finite refuting run. Write $\mathrm{LS}$ for this minimum without restarts and $\mathrm{LSR}$ when a return to level zero after propagation or conflict handling with the database retained is optional. Propagation and reason choices may break ties arbitrarily.

**Verified premise.** Use C13 including the restriction addendum on the raw Fresh main $F_K$ at every integer $K\ge2$. The machine and signed map are unchanged. Use simpleCAR revision `be608d0` with `-bmc -k K -cnf ./ model.aig`, conditional on the physical byte and map audit.

**C40 · proved (unverified).**
$$
K-1\ \le\ \mathrm{LSR}(F_K)\ \le\ \mathrm{LS}(F_K)\ \le\ 7(K-1).
$$

## Upper bound

Choose the seven data input IDs at each frame $1,\ldots,K-1$. C13 gives a UP conflict under every complete assignment of these IDs, computing the two equal parities, propagating a false alarm through the last update and contradicting the positive query. Hence a consistent UP fixed point always leaves some chosen ID unset. Otherwise it would extend a complete choice and would contain every implication of that conflicting UP run, by induction on its reasons. Adding sound learned clauses preserves this argument.

Always decide on such an unset ID and never restart. At a nonroot conflict look back to the fixed point immediately before the surviving decision at level $d>0$. All lower-level assignments are unchanged. Every clause already present then was satisfied or had at least two unset variables. For any clause learned **since** that decision, the earlier jump target was at least $d$, or that decision would have disappeared. Thus both its asserting variable and a distinct variable at the jump target were unset on the prefix.

So a conflict clause has at least one current-level literal. While two or more remain, the latest assignment has a reason because the decision was first. Resolving it out preserves a falsified clause with another current-level literal and replaces the pivot only with literals falsified earlier. This terminates with one current-level literal. The resulting clause would be unit on the prefix, since its unique level-$d$ variable was then unset and every other literal was false. Hence the clause is new.

There are finitely many clauses over the exported IDs and no deletions. Between conflicts the trail can grow only finitely often. Thus this search ends in a root conflict. The same run is allowed with optional restarts.

## Lower bound

Fix any $1\le t<K$. Use the mapped absolute IDs in frame $t$ of the following local wires as $I_t$.

- Inputs 1–7 are the fresh data.
- Gates $18+3j,20+3j$ for $0\le j<7$ are the selected data products and complemented word bits.
- Gates 39–74 compute the two folds, and gates 75–76 are the final comparator products $P,Q$.

The 59 IDs include no latch IDs. Local gate 77, $E=\neg P\land\neg Q$, lies outside. The $I_t$ are pairwise disjoint by fresh allocation. The next frame reads the signed word bits through its old-word products, whose heads also lie outside.

### A satisfiable subformula

Let $H_t$ retain exactly the input clauses avoiding $I_t$. Give all other frames zero data, enable only at $K$, and use the prescribed resets and constant units. Evaluate the circuit except for the interior, setting $E=0$ at $t$. This gives $a_r=[r>t]$ through the endpoint. The next old-word products are zero from their false select pin, so evaluation resumes even at $t+1=K$. The three defining clauses for $E$ have been removed. Every retained clause holds, including the terminal update clauses that remain, so $H_t$ is satisfiable.

### Which clauses can supply a reason?

Suppose a run never decides on $I_t$. We show inductively that all learned clauses avoid $I_t$ and follow from $H_t$. The 57 IDs in $I_t\setminus\{P,Q\}$ stay unassigned. Either product can only be propagated false, with $E$ already true.

First consider the initial root sweep, before any decision. As long as exterior propagations use only $H_t$, they agree with its displayed model. Thus the start flags $s_t,s_{t+1}$ can only be true or unset, and the old-word products at those frames false or unset. At closure the flags are true by the previous frames' constant units and all those products false by their exterior binary clauses. These root values persist thereafter. The following check proves the induction even before the sweep finishes.

1. For $A=s_t\land x$ the clauses either have two unset interior variables or are $(\neg A\lor s_t)$, which is satisfied or binary. For $\neg u=\neg A\land\neg B$, with $B$ the old-word product, the only clause containing just one interior variable is $(u\lor\neg B)$. It too is satisfied or binary.
2. At $t+1$ the only clauses mentioning the old bit $z=u$ are $(B'\lor s_{t+1}\lor\neg z)$ and $(\neg B'\lor z)$. They are satisfied or have at least two unset variables. This checks the signed latch boundary.
3. Every fold clause has at least two unset variables. Each defining clause of $P,Q$ is satisfied or still has at least two unset variables even if a product is false, since both fold outputs are unset.
4. The three clauses of $E$ are as in the audit. With $E$ unset or false, both products are unset. With $E$ true, only the two binaries can propagate, each forcing a product false. Neither can conflict. Backtracking cannot retain a propagated product while losing its earlier reason assignment $E=1$.

This exhausts the removed clauses. It validates the root sweep by induction on individual propagations. After that sweep, arbitrary exterior decisions may disagree with the displayed model, but the two start flags and the disabled products remain fixed. The same four checks therefore continue to hold.

### Why learning and restarting cannot circumvent the bound

Any conflict clause avoids $I_t$. Every propagated **exterior** literal has a reason avoiding $I_t$. In particular the two binary reasons in step 4 propagate only interior literals. Starting from a conflict and resolving backwards therefore never reaches either of these reasons. Every resolution parent is in $H_t$ or was learned from it earlier. The new clause avoids $I_t$ and follows from $H_t$, as required. The assertion is exterior and the induction survives backjumps and restarts.

A root conflict would now refute the satisfiable $H_t$, since all exterior root propagations follow from it and the conflict is exterior. Thus every refuting run must decide inside $I_t$. This applies separately to each of the $K-1$ disjoint interiors.
