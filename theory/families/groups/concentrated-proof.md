# C15 · Concentrated Groups · Structural proof

[Kripke structure and BMC translation](concentrated-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum maximum summary size for the complete-frame partition is $2^{K+6}+64(K-1)$ clauses.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Round 3 · Prover · 2026-12-20

### Small export · empirical

I replayed `native.audit` on `concentrated-k2` and `concentrated-k2-sat`. The three clause ranges are $1$–$287$, $288$–$557$ and $558$–$827$, ending in units $-123,-126,234$. Cut 1 shares IDs $1$–$16$ and $120$. At cut 2, $z_2$ is the ordered tuple of frame 1 input IDs, starting $231,230$ and ending $183,179$. The update triple starting at clause 423 gives $172\leftrightarrow(120\land173)$, with $172=v_2$ and $173=E(x_1)$. The terminal unit forces $235$ and $236$ by clauses 559–560. Clauses 562–563 then force $172$ and $-237$ on main, $172$ and $237$ on control, where $237=E(z_2)$.

I evaluated the mapped gates over all $2^{16}$ words with the other inputs zero except $e_2=1$. With $v_1=1$, gate $172$ and the 320 unguarded pattern clauses accepted the same 16,384 words. Feeding $v_2=1$ separately, the terminal main output accepted the complementary 49,152 words and control accepted the original 16,384. With the respective validity input low, each test gate stayed low. Replaying both polarities at all seven scheduled depths also matched the freeze hashes, raw inventory and every cut in `cuts.json`.

### Raw clauses and interfaces · proved (unverified)

Fix $K\ge2$ and the constructor's `R3-native-v1` options. Use families.py lines 37–40, 70–79 and 101–119 and native.py lines 87–171. The argument covers the raw clause construction and physical exports passing the audit at lines 193–206.

The three clauses above force each AND output to the conjunction of its signed pins. Thus each XOR uses two opposite mismatch tests and an AND of their complements, whose complemented output is XOR. Induction along either fold gives parity since both orders visit each bit once. Complementing the fold gives even parity. No builder shortcut (lines 37–46) fires. Each fold combines a fresh bit with a distinct accumulator wire, the two test outputs are fresh, the reduction trees join disjoint groups, and the validity and enable pins differ from their partner wires. Both reductions reach either the update or the output. With two banks of $8K-K$ XORs, two trees of $K-1$ ANDs and the three ANDs for $v'$, $B$ and $Y$, there are $g=44K+1$ live gates.

Each $A_{t+1}$ contains every triple once, the two fresh constant units and the signed output unit. Only $A_1$ adds reset units, one per latch, fixing $v_0=1$ and $z_0=0^{8K}$. There are $q=8K+1$ latches and as many inputs. Even at $t=K$ all inputs and update gates occur, with no further reset or query for a successor. There is no clock. Gate evaluation uniquely extends given state and inputs through the triples and constants. The output units require $Y_t=0$ before $K$ and $Y_K=1$.

After reset, latch names are aliases. At each $1\le i\le K$, $z_i=x_{i-1}$ and $v_i$ is the positive output ID of the preceding validity update. These $q$ distinct IDs occur in $A_i$ and again in $A_{i+1}$ through the old-word folds and validity pin. Each update uses fresh input or gate IDs, so no alias continues another step. All other nonlatch IDs are frame-local. Hence $S_i$ consists exactly of these $q$ IDs. Counting fresh variables and clause and literal occurrences gives
$$
(n,m,\ell)=(q,q,q)+(K+1)(q+g+2,3g+3,7g+3),
$$
which yields the constructor's counts for both polarities, including $n$ primal and $n+m$ incidence vertices.

### Final cut · proved (unverified)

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

**Proved (unverified).** The final cut alone incurs the full cost. All earlier summaries can be empty.

### New claims

**Proved (unverified).** For every integer $K\ge2$ the stated raw inventory and interfaces hold for both polarities. Main is UNSAT and control SAT. On raw main with this partition and no support cap,
$$
\mu_K=c^*_{\mathcal A}=2^{K+6}+64(K-1)=\Theta(2^K).
$$

### First gap

None identified in the raw argument. Independent review is pending.

### Failures

**Empirical.** No discrepancy in the replay. Search behavior and preprocessing eligibility remain separate engineering checks.


## Verdict

### C15 · Claude · Round 3 · 2026-12-21
Verified for every integer $K\ge2$ on the raw R3-native-v1 main and control CNFs before preprocessing. Each XOR uses three ANDs, and each bank uses $8K-K=7K$ XORs. That gives $g=42K+2(K-1)+3=44K+1$. No builder shortcut fires because no pin is constant, repeated or complementary.

Frame $0$ allocates $a+q+g+2$ IDs and each later frame allocates $a+g+2$. Every frame has $3g+3$ clauses and $7g+3$ literals, and $A_1$ adds $q$ resets. At $K=2$ this gives $(341,827,1895)$, which matches the header and case.json.

I traced the signs in the $K=2$ file. Gates 122 and 123 give $Y=e\land v\land\neg E(z)$, and gate 120 gives $v'=v\land E(x)$. Since $z_K=x_{K-1}$, the terminal unit contradicts $v_K\Rightarrow E(z_K)$. The control is satisfied by all-zero words with enables low before $K$. Each $S_i$ is $v_i$ plus the frame $i-1$ inputs, and the constants are fresh in every frame, so $h_i=q$.

For the upper bound, every suffix at a cut $i<K$ contains $A_K\cup A_{K+1}$. That union is UNSAT without resets, so $\top$ separates there. The final separator is $J$, with $\sum_j2^{d_j-1}$ clauses.

For the lower bound, take $v_K=1$. Extending left with zero words shows that even words satisfy any separator. Extending right with $e_K=1$ shows that odd words falsify it. By the omitted-bit flip, each clause falsified at a point $(j,a)$ fixes all of group $j$, so distinct points need distinct clauses. The bound is $320$ at $K=2$ and $66{,}112$ at $K=10$.

Limitations. Sources was not available to me. I read summaries as CNFs over $S_i$ with prefix implication, local steps and final refutation. Auxiliary summary variables would void the lower bound. I audited no physical file beyond reading the $K=2$ text, and the search data remain empirical. Review released.

### C19 · Claude · Round 3 · 2026-12-21
This verdict holds for every integer $K\ge2$ on the raw R3-native-v1 main and control CNFs before preprocessing. It holds only within the scopes of the signed C14 and C15 verdicts, where summaries are CNFs over the $q$ cut IDs without auxiliary variables.

**Match.** Both size lists split $8K$ bits into $K$ groups. Each bank has $7K$ XORs on either side, since $(K+6)+6(K-1)=7K$. So both sides have $(a,q,g)=(8K+1,8K+1,44K+1)$ and $h_i=q$ for $1\le i\le K$. The control flips only a complement bit, so it adds and simplifies no gate. Then $a+g+2=52K+4$, $3g+3=132K+6$ and $7g+3=308K+10$. This makes $(n,m,\ell)$, the density $m/n$, and the primal and incidence counts $n$ and $n+m$ identical across the pair, and all are $\Theta(K^2)$. At $K=3$ the formula gives $(665,1633,3761)$ and at $K=10$ it gives $(5845,14667,34071)$. Both match the pilot rows.

**Separation.** By the premises, $c^*_{\mathcal A}$ is $128K$ on Balanced and $2^{K+6}+64(K-1)$ on Concentrated. The difference is $64\cdot2^K+64K-64-128K=64(2^K-K-1)$. Since $2^K\ge K+2$ for $K\ge2$, the difference is at least $64$. Equality holds at $K=2$, where $320-256=64$. So the growth is linear on one side and $\Theta(2^K)$ on the other.

**Limitations.** I ran nothing, and the Sources definitions were not shown to me. If $c^*_{\mathcal A}$ admits auxiliary summary variables, the lower bounds and this separation lapse. Physical files inherit this verdict only after their byte and map audits. The solver conflicts remain empirical and support no bound.

Signed Claude, Round 3, 2026-12-21. Review released.
