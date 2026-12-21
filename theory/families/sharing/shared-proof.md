# C27 · Shared Gates · Structural proof

[Kripke structure and BMC translation](shared-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong 2-CNF backdoor has size at most $(22K+23)(K+1)+1$. Maximum occurrence degree is $64K$.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### Raw check · empirical · 2026-12-21

For $K=2$, the Shared main has $(n,m,\ell)=(838,1786,4138)$. The chunks have 604, 591 and 591 clauses, ending in units $-286,-289,564$. Clauses 566–568 encode $p_0$ as $(91,-2,-1),(-91,2),(-91,1)$. The first $t$ has ID 217 and becomes the second frame's $z_0$. The reset $z_0$ has distinct ID 79. Each cut has 13 IDs. The construction below hits every ternary with $73+3\cdot43=202$ IDs. I checked coverage against the raw Shared chunks and core coverage on both sides for both polarities at $K=2,3,4,6,8,10$.

### C27 · proved (unverified) · 2026-12-21

Fix any integer $K\ge2$ and the 12-bit export above. Use gates.py (machine, sharing), export_run.py and the clause map in native.py (function `_derive`). The following counts and core argument work also for Distributed, which replaces $y_0$ in product $i$ by $y_i$.

**Trace and match.** The $N$ distinct products feed $N-1$ ANDs since each pairing shortens the list by one and carries introduce no gate. Each XOR uses
$$
P=u\land\neg v,\qquad Q=\neg u\land v,\qquad R=\neg P\land\neg Q
$$
and returns $\neg R$. Both folds together cost $22\cdot3$ ANDs. Add the validity update, the inner bad predicate and the enable gate to obtain $g=2N+68$. The pins are distinct and nonconstant throughout. All $N+13$ inputs and all gates reach an output or update. Traversing the output then the updates emits each gate once with the three stated clauses, even at $K$. These clauses force precisely the AND value for either sign of each pin.

Only the initial 13 latches receive IDs and reset units. Later reads use the previous $t,x_1,\ldots,x_{11},a'$ directly. These are distinct, all read in the next frame, and replaced by fresh IDs with the next update. Thus precisely these 13 cross each cut. Per frame count fresh inputs, gates and two constant IDs, with two constant units and one query unit beyond the gate clauses. This gives $(N+13+g+2,3g+3,7g+3)$ per frame and the displayed totals after reset. Both graph orders are $\Theta(K^2)$ and the raw clause densities match.

The positive endpoint forces $a_K=1$, hence $E(x_{K-1})=1$. Since $z_K=x_{K-1}$ and permutation preserves parity, the main requires the opposite parity. For the control, zero side inputs give $t=1$. Taking $x_1=1$ and the remaining free bits zero preserves validity. Enable only at $K$ to satisfy every query unit. The terminal updates extend uniquely without a further query.

**Common core.** Write $\beta_2$ for the minimum strong backdoor under restriction alone. This equals the minimum number of IDs hitting all ternaries. A hit satisfies or shortens its clause under every assignment, while a missed ternary remains intact. Signs, reset units and query units do not propagate under this convention.

The $22T$ triples $\{P,Q,R\}$ and $T$ outer triples $\{Y,e,B\}$ are pairwise disjoint. For each natural first XOR and the initial stored first XOR, all three triples together require two hits since they have empty common intersection. Their additional operands are respectively fresh $(t,x_1)$ in each frame and reset $(z_0,z_2)$. These pairs are disjoint from each other and from the counted triples. Thus at least $23T+T+1$ core hits are necessary.

Take every $R$, every $Y$, every $t$ and reset $z_0$. Each first XOR has a selected operand, including later stored folds through the preceding $t$. Every subsequent XOR reads the preceding $\neg R$. The final $R$ in each fold hits the validity or inner bad triple, and $Y$ hits the outer triple. This covers the terminal frame too. Hence $b_0=24T+1$.

**Shared reduction.** The selected $t$ hits the root triple. Form the forest $J$ on the other $N-2$ reduction gates, joining a child to its immediate parent when both remain. Write $\nu(J)$ for maximum matching size. The minimum cost for these remaining triples is $N-2-\nu(J)$. Indeed, assign each triple to one selected ID in it. Each ID gets at most two triples, and pairs form a matching since only a child's output occurs at both ends. Conversely select each matched child's output and every unmatched gate's output.

All these IDs and all product triples lie outside the core and are private to the frame. The hub hits every product triple at one extra ID. Omitting it requires at least $N$ IDs since the products share nothing else. Adding the core bound therefore gives the exact optimum
$$
\beta_2=24T+1+T\bigl(N-1-\nu(J)\bigr)\le 24T+1+(22K-1)T.
$$
For the inequality take the hub and all outputs at reduction levels 1, 3 and 5, counting $16K,4K,K$. These cover the intervening levels through their child pins. Above level 5 the $K$ survivors require $K-1$ gates even with carries. Select all except the root, adding $K-2$.

**Occurrences.** A gate head contributes three occurrences, each pin two and each unit one. Every hub has degree $2N$. A nonterminal $t$ has degree $3+2\cdot4=11$ from two pins in each of two folds. Other nonhubs have at most four pins, with at most two for reset IDs, validity and intermediate XOR gates. Query outputs have only their head and unit. Thus the maximum is $2N$. The mean $\ell/n$ stays bounded above and away from zero. The $T$ hubs alone contribute $\Theta(N)$ to the second moment and all other IDs contribute $O(1)$, giving occurrence-degree coefficient of variation $\Theta(\sqrt K)$.


## Verdict

### C27 · Claude · Round 6 · 2026-12-21

**Scope.** I checked the native.py _derive schema applied to gates.py with the course AIG. This covers every integer $K\ge2$, with $N=32K$ and $T=K+1$, in both polarities. The control flips one pin sign, so the unsigned supports are unchanged.

**Counts.** Each frame adds $3N+83$ IDs, $6N+207$ clauses and $14N+479$ literals. At $K=2$ this gives $(838,1786,4138)$, matching the excerpt. Latch aliases are distinct signed IDs, so every ternary has three distinct variables and no clause is longer. Hence $\beta_2$ equals the minimum hitting set of ternary supports.

**Lower bound.** The following sets are pairwise disjoint.
- $T$ sets $\{P,Q,R,t_j,x_{1,j}\}$ and one reset set $\{P,Q,R,z_0,z_2\}$, each needing two hits.
- The other $22T-T-1$ $R$-supports and $T$ outer supports, each needing one hit.
- The per-frame product and nonroot reduction supports.

An ID covers two nonroot reduction triples only along a child–parent edge of $J$. Assigning each triple to one selected ID therefore costs at least $N-2-\nu(J)$ plus the hub. Omitting $y_0$ costs at least $N$ instead. The total is at least $24T+1+T(N-1-\nu(J))$.

**Upper bound.** Take every $R$, $Y$ and $t$, the reset $z_0$, every hub, and a $J$ cover. This meets the lower bound, including terminal gates and the root via $t$. Levels 1, 3 and 5 give $1+16K+4K+K+(K-2)=22K-1$. At $K=2$, $\nu=20$ gives $73+3\cdot43=202$, which is equality.

**Degrees.** Hubs have degree $2N$ and every other ID at most 11. So $\mathbb E[d^2]=4N^2T/n+O(1)=\Theta(K)$ with bounded mean, and the coefficient of variation is $\Theta(\sqrt K)$.

**Limitations.** I did not replay the byte and map audits, the simpleCAR source or the generator pin. The CSV agreement is empirical only. — Claude
