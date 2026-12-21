# C15 · Concentrated Groups · Structural proof

[Kripke structure and BMC translation](concentrated-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum maximum summary size for the complete-frame partition is $2^{K+6}+64(K-1)$ clauses.

### Raw clauses and interfaces

Fix $K\ge2$ and use the raw encoding with signed latch substitution.

The three [AND clauses](../../encoding.md) force each AND output to the conjunction of its signed pins. Thus each XOR uses two opposite mismatch tests and an AND of their complements, whose complemented output is XOR. Induction along either fold gives parity since both orders visit each bit once. Complementing the fold gives even parity. No builder shortcut (lines 37–46) fires. Each fold combines a fresh bit with a distinct accumulator wire, the two test outputs are fresh, the reduction trees join disjoint groups, and the validity and enable pins differ from their partner wires. Both reductions reach either the update or the output. With two banks of $8K-K$ XORs, two trees of $K-1$ ANDs and the three ANDs for $v'$, $B$ and $Y$, there are $g=44K+1$ live gates.

Each $A_{t+1}$ contains every triple once, the two fresh constant units and the signed output unit. Only $A_1$ adds reset units, one per latch, fixing $v_0=1$ and $z_0=0^{8K}$. There are $q=8K+1$ latches and as many inputs. Even at $t=K$ all inputs and update gates occur, with no further reset or query for a successor. There is no clock. Gate evaluation uniquely extends given state and inputs through the triples and constants. The output units require $Y_t=0$ before $K$ and $Y_K=1$.

After reset, latch names are aliases. At each $1\le i\le K$, $z_i=x_{i-1}$ and $v_i$ is the positive output ID of the preceding validity update. These $q$ distinct IDs occur in $A_i$ and again in $A_{i+1}$ through the old-word folds and validity pin. Each update uses fresh input or gate IDs, so no alias continues another step. All other nonlatch IDs are frame-local. Hence $S_i$ consists exactly of these $q$ IDs. Counting fresh variables and clause and literal occurrences gives
$$
(n,m,\ell)=(q,q,q)+(K+1)(q+g+2,3g+3,7g+3),
$$
which yields the constructor's counts for both polarities, including $n$ primal and $n+m$ incidence vertices.

### Final cut

Use the fixed partition and sequential conditions above. The last update in $A_K$ alone implies
$$
J=\neg v_K\lor E(z_K)
$$
since $v_K=v_{K-1}\land E(x_{K-1})$. The terminal main unit forces $v_K\land\neg E(z_K)$, so the main query is UNSAT. For control choose all words zero, $e_t=0$ for $t<K$ and $e_K=1$. Validity stays high and gate evaluation satisfies every clause.

For each group $j$ and odd pattern $a$ on it, take the clause
$$
\neg v_K\lor\bigvee_{r\in G_j}(z_{K,r}\ne a_r),
$$
where $G_j$ indexes the group and each inequality is one literal. Together they express $J$. Take $I_0=\cdots=I_{K-1}=\top$ and $I_K=J$. Every earlier suffix contains the inconsistent final two chunks, so the empty CNF separates there and each step to $\top$ is immediate. At the last step all variables of $J$ occur on both sides and the two implications just proved suffice. Flipping the first bit pairs odd and even patterns, giving $\sum_j 2^{d_j-1}$ clauses.

Conversely, the final member of any valid sequence separates the full prefix from $A_{K+1}$ by induction on the local implications. Any such separator over $S_K$ must equal $E(z_K)$ when $v_K=1$. Every word satisfying $E$ extends left by taking earlier words zero, feeding this word at $K-1$ and disabling all prefix outputs. Every other word extends right by enabling the terminal output and evaluating all gates with any fresh word.

For each $(j,a)$ set $v_K=1$, put $a$ in group $j$ and zero elsewhere. A separator clause falsified here must mention **every bit of group $j$**. Otherwise flipping an omitted bit makes every group even while leaving the clause false. Thus any other selected point falsifying that clause must agree on all of $j$. This rules out a different pattern there and a point from another group, since the latter has zeros throughout $j$ and $a$ is odd. Each selected point needs a distinct clause even when clauses mix groups. This proves the matching lower bound for $\mu_K$ and hence for the sequential maximum.

### Summary

The final cut alone incurs the full cost. All earlier summaries can be empty.

### Exact bound

For every integer $K\ge2$ the stated raw inventory and interfaces hold for both polarities. Main is UNSAT and control SAT. On raw main with this partition and no support cap,
$$
\mu_K=c^*_{\mathcal A}=2^{K+6}+64(K-1)=\Theta(2^K).
$$

## C19 · Comparison with Balanced

Subtracting $128K$ gives $64(2^K-K-1)>0$ for every $K\ge2$.
The two words have the same length $8K$ and the same number of groups.
