# C23 · Pigeonhole comparison

**See the paired decision in C21.**

Original and Theorem 5 · Capped companion · C21–C23 · Case profiles · Resolution proofs · #Replay

**Empirical · 2026-12-20.** The original `occupancy_php(C,1)` reproduces the capacity-24 split-occupancy AIG and the native depth-3, 5 and 8 CNFs byte for byte. The depth-8 rerun matches as well. Of those historical depths, **keep 8** for the search comparison. The preprocessing pass decides 3 and 5. The nine byte comparisons include the separate AIG in the split-workflow download. The similarly named 553-input machine in the code inventory belongs to a different construction.

**Review complete · 2026-12-20.** See the signed decisions and summary, including the small-depth correction. The labels below record the submissions before independent review.

## Proof submissions

**Proved (unverified) · C21 and C22.** Let $W$ minimize maximum clause width and $L$ minimize the number of lines of a DAG resolution refutation, including used axioms. Both measures apply to the raw exported CNF. The matching schedule $C=K+1$ gives the following proposed bounds.

| Family | Holes permitted at $K$ | $W$ | $L$ | SAT control |
| --- | --- | --- | --- | --- |
| Original · C21 | $K-1$ | $\Theta(K)$ | $2^{\Theta(K)}$ | Set the deficit to zero. This adds one physical hole. |
| Capped · C22 | $\min(5,K-1)$ | $3\le W\le5$ | $\Theta(K)$ | Flip each nonterminal suffix test. |

The original submission covers **every** $C\ge K\ge2$. The capacity-independent exponential lower bound in depth was the goal of Theorem 5, pp. 15–17. The new argument also gives $\log_2 L=\Theta(K+\log_2 C)$. The companion allows every fixed cap $B\ge1$ and gives $L=\Theta_B(C)$ for $2\le K<C$. At $K=C$ the terminal flag bypasses the suffix test. Only the original and its deficit-zero control are included there.

### What repairs the proof

**C21 · proved (unverified).** Once pigeon 1 occupies hole $K-1$, every endpoint suffix is constant under the sparse restriction. A prefix or occupancy history changes only at an incident edge. This leaves at most $24(K-1)$ names in $Q$ even for large $C$. Substituting constants and signed literals transforms each surviving proof line into a derivable subclause of its image. This costs at most one line per original line.

The width lower bound counts the rows needed to imply a line. A line near the middle of the proof in this measure has to read many distinct holes. The argument gives linear width on the small formula $Q$, where the variable count makes the size–width bound useful. **From later work.** The needed inequality is [Ben-Sasson and Wigderson, *Short Proofs are Narrow*, Theorem 3.5 and Corollary 3.6, pp. 8–9](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/B-SW99/final.pdf#page=8).

**C21 · proved (unverified).** The separate repair of the transfer proves $W(J\text{-PHP})\le128W(Q)$ for the specified restriction. The proof derives a blocking subclause for each falsifying assignment to a line's support and resolves away extra variables at every inference. The report's version with additional gate names is addressed separately. This second translation can increase length. The original C5 entry remains historical.

### What matches

**Conjectured · C23.** Both main machines share the same transition circuit. Changing the suffix input of a selector changes which holes can still be occupied at the endpoint. It leaves the gates reachable because the depth-2 selector still uses the entire required suffix chain. At $2\le K<C$ both have $H=C-1$ physical holes, $KH$ checked placement bits and
$$
a=C,\quad q=2C+1,\quad G=10C-11,\quad g=G-1
$$
inputs, latches, stored ANDs and live ANDs respectively. The proposed counts are
$$
(n,m,\ell)=(q,q,q)+(K+1)(a+g+2,3g+3,7g+3),\qquad
h_i=q-\max(0,2-K+i).
$$
Use occurring IDs for the $n$ primal vertices and $n+m$ incidence vertices. The header bound is $n+1$. The fixed-capacity machines have constant increments in $K$ until they reach capacity. The growing schedule has quadratic raw counts.

At $B=5$ and $K\ge6$, C22 gives $L_{\rm cap}\le636C+15K-265$. C21 gives $L_{\rm orig}\ge(K-1)(C-1)$ from mandatory clauses alone. Subtracting gives a gap of at least $(K-637)C-16K+266$, positive for $C>K\ge653$. The stated width estimates separate at $K\ge41985$. These are sufficient thresholds. **No pilot reaches either threshold.**



See C21 for the paired decision and boundary addendum.

[Paired decision and boundary addendum](original-proof.md)
