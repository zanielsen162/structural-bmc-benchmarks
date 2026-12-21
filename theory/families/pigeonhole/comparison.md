# C23 · Pigeonhole comparison

## Resolution bounds

**C21 and C22.** Let $W$ minimize maximum clause width and $L$ minimize the number of lines of a DAG resolution refutation, including used axioms. Both measures apply to the raw exported CNF. The matching schedule $C=K+1$ gives the following proposed bounds.

| Family | Holes permitted at $K$ | $W$ | $L$ | SAT control |
| --- | --- | --- | --- | --- |
| Original · C21 | $K-1$ | $\Theta(K)$ | $2^{\Theta(K)}$ | Set the deficit to zero. This adds one physical hole. |
| Capped · C22 | $\min(5,K-1)$ | $3\le W\le5$ | $\Theta(K)$ | Flip each nonterminal suffix test. |

The original construction covers **every** $C\ge K\ge2$. The argument also gives $\log_2 L=\Theta(K+\log_2 C)$. The companion allows every fixed cap $B\ge1$ and gives $L=\Theta_B(C)$ for $2\le K<C$. At $K=C$ the terminal flag bypasses the suffix test. Only the original and its deficit-zero control are included there.

### Transferring the lower bound

**C21.** Once pigeon 1 occupies hole $K-1$, every endpoint suffix is constant under the sparse restriction. A prefix or occupancy history changes only at an incident edge. This leaves at most $24(K-1)$ names in $Q$ even for large $C$. Substituting constants and signed literals transforms each surviving proof line into a derivable subclause of its image. This costs at most one line per original line.

The width lower bound counts the rows needed to imply a line. A line near the middle of the proof in this measure has to read many distinct holes. The argument gives linear width on the small formula $Q$, where the variable count makes the size–width bound useful. The needed inequality is [Ben-Sasson and Wigderson, *Short Proofs are Narrow*, Theorem 3.5 and Corollary 3.6, pp. 8–9](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/B-SW99/final.pdf#page=8).

**C21.** The width transfer proves $W(J\text{-PHP})\le128W(Q)$ for the specified restriction. The proof derives a blocking subclause for each falsifying assignment to a line's support and resolves away extra variables at every inference. This second translation can increase length.

### What matches

**C23.** Both main machines share the same transition circuit. Changing the suffix input of a selector changes which holes can still be occupied at the endpoint. It leaves the gates reachable because the depth-2 selector still uses the entire required suffix chain. At $2\le K<C$ both have $H=C-1$ physical holes, $KH$ checked placement bits and
$$
a=C,\quad q=2C+1,\quad G=10C-11,\quad g=G-1
$$
inputs, latches, stored ANDs and live ANDs respectively. The proposed counts are
$$
(n,m,\ell)=(q,q,q)+(K+1)(a+g+2,3g+3,7g+3),\qquad
h_i=q-\max(0,2-K+i).
$$
Use occurring IDs for the $n$ primal vertices and $n+m$ incidence vertices. The header bound is $n+1$. The fixed-capacity machines have constant increments in $K$ until they reach capacity. The growing schedule has quadratic raw counts.

At $B=5$ and $K\ge6$, C22 gives $L_{\rm cap}\le636C+15K-265$. C21 gives $L_{\rm orig}\ge(K-1)(C-1)$ from mandatory clauses alone. Subtracting gives a gap of at least $(K-637)C-16K+266$, positive for $C>K\ge653$. The stated width estimates separate at $K\ge41985$. These are sufficient thresholds.

For Original, the width bound valid also at $K=2,3$ is
$$
\max(3,\lfloor(K-1)/1024\rfloor/8)\le W\le\max(3,K-1).
$$
The length difference above increases with $C$ for $K\ge638$.
At $C=K+1$ it reduces to $K^2-652K-371$, positive from $K=653$.

See [Original](original-proof.md) and [Capped](capped-proof.md).
