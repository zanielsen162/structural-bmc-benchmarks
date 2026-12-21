# C13 · Fresh Word · Structural proof

[Kripke structure and BMC translation](fresh-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong UP backdoor has size $7(K-1)$.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Round 3 · Prover · 2026-12-20

**Small audit · empirical.** I replayed native.audit on both polarities at $K=2,3$ in the frozen pilot. At $K=2$ the raw main has $(n,m,\ell)=(225,576,1320)$, query units $-79,-82,154$ and $a_2=-84$. Frame 1 maps equality gate 77 to ID 85. Setting it false leaves $(86\lor87)$ from its definition. omitted_block left 59 free IDs, 105 binary clauses and 38 ternaries here and at either omission at $K=3$. At $K=2$ neither sign of any single free ID caused a UP conflict in that residual. All 128 assignments to the seven frame 1 data inputs caused conflicts on the full main.

### Raw formula · proved (unverified)

Use words and the signed AND clauses and flags for `R3-native-v1`, all integers $K\ge2$. Physical files require byte agreement with `native._derive` before simplification. In local positive IDs, inputs are 1–8 and latches 9–17 in constructor order. For $0\le j<7$, the triple starting at $18+3j$ computes $s\land x_j,\neg s\land z_j,\neg u_j$. Each XOR $p\oplus x$ uses three ANDs giving $P=p\land\neg x$, $Q=\neg p\land x$, then $\neg P\land\neg Q$. The two folds use 39–56 and 57–74. Their comparison uses 75–77, ending at $\neg D$. Gate 78 gives $\neg a\land\neg D$ (control $\neg a\land D$), gate 79 gives $Y$. Each AND has distinct, nonconstant pins before substitution and feeds an output or update.

Reset 9–17 false in $A_1$. For $g=v\land y$ use $(g\lor\neg v\lor\neg y),(\neg g\lor v),(\neg g\lor y)$ with signed pins. Each $A_{t+1}$, $0\le t\le K$, contains the 62 triples, local units $80,-81$ and the signed unit on 79, negative before $K$ and positive at $K$. The next latch literals are $80,-78,-20,-23,\ldots,-38$ in the previous map. These nine distinct IDs all occur on both sides of cut $i=t+1\le K$, even the word pins in disabled branches. All other IDs are fresh per frame and no update aliases an older latch. Thus $h_i=9$. Each gate contributes three clauses and seven literals, giving the constructor counts including the complete terminal frame. Changing selector or control signs preserves unsigned supports since pin order is by distinct absolute ID and the traversal is unchanged.

**Semantics and upper bound.** The AND clauses enforce the gate and UP computes its output from two known pins or one false pin. Both folds compute the same sum modulo two. Hence $a_t=0$ throughout the main, contradicting $Y_K$. In the control $a_1=1$ persists. Use zero data and $e_t=[t=K]$ and evaluate every gate to satisfy the first enabled hit query. For UP on the main, fix all $7(K-1)$ data inputs in frames $1,\ldots,K-1$ arbitrarily. Reset forces the frame 0 word to zero even with unknown inputs. Thereafter $s=1$ selects the assigned data. UP computes each comparison, then $a_{t+1}=0$ through $t=K-1$, conflicting with $Y_K$ independently of terminal data.

### One decision per comparison · proved (unverified)

For $1\le t<K$ let $I_t$ contain the mapped IDs of local inputs 1–7, gates $18+3j,20+3j$ for $0\le j<7$, and gates 39–76. These sets are disjoint. Fix everything outside $I_t$ by setting the other frames' data to zero, $e_r=[r=K]$, resets and constants as specified, and evaluating all possible gates except that we **set 77 false** in frame $t$. This sets $a_r=[r>t]$ through the endpoint. Both at $t$ and at $t+1$ the old-word branch has a false pin and output zero, satisfying all three clauses even with its data unknown. This covers $t+1=K$ too.

Inside $I_t$ the selected gates give two signed equivalences per bit. The 38 free ANDs in 39–76 retain their triples, and gate 77 leaves $P\lor Q$ on 75 and 76. No clause is empty or unit. Whenever such a partial assignment covers a candidate $B$, its restriction to $B$ defeats strong UP. Indeed every propagated unit must already be assigned true by the partial assignment, since otherwise a unit or empty clause would survive. Inductively a conflict is impossible. Thus every strong set meets every $I_t$, giving $K-1$ independently of the next argument.

### Seven decisions per comparison · proved (unverified)

Suppose $B$ meets some $I_t$ in at most six IDs. Extend the preceding partial assignment to cover those IDs. Make one vertex per XOR, including the comparator. Each bit joins its two uses in the folds, and each fold output, including every intermediate XOR prefix, joins its producer to its consumer. This gives 13 vertices and $7+12=19$ edges. We will leave the wires on one cycle unknown.

**Exclude edges from the cycle.** Charge at most one deletion per chosen ID.

- For a data input or either selected path gate delete its bit edge. For a fold XOR's third AND delete its output edge.
- For a chosen fold product $P$ or $Q$, request $x=1$ or $x=0$ respectively on the newly added bit, disabling that product. For each requested bit delete its edge and honor the first request. For each incompatible later request delete the incoming prefix edge of that XOR too (the first bit for the first XOR). Both pins of that product will be known. The bit deletion was already paid for by its first request.
- If either comparator product is chosen, delete one comparator input edge. Its degree drops to at most one, so it lies on no cycle.

At least 13 edges remain, so there is a simple cycle since a forest on 13 vertices has at most 12 edges. Leave exactly those edge signals unknown, including all copies along each unknown bit's selected path. Give the other bits their requested values or zero by default. Every visited XOR has exactly two unknown incident signals.

**Fill the gates.** Evaluate off-cycle XORs normally. With one unknown input and unknown output, set the product disabled by the known pin to zero. The other product and the output stay free, linked by signed equivalences to the free input. With both inputs unknown we can prescribe the XOR output either way. For zero set both products false, leaving two binary clauses. For one leave both products free, retaining their triples and $P\lor Q$. Each rule leaves no unit or conflict.

If the cycle visits the comparator, prescribe $D=1$. Otherwise the cycle meets both folds since each alone is a path. In each fold the last XOR on the cycle in computation order has its output edge off the cycle, hence both inputs unknown. Choose its output as the target parity XOR the parity of the fixed suffix. Target zero in the first fold and one in the second. This gives $D=1$ by evaluation. In either case all other visited fold gates with two unknown inputs can take output zero. The deletion rules ensure every chosen product is assigned and all other chosen IDs are known. The restriction argument applies again. Hence $|B\cap I_t|\ge7$ is necessary at every $t$.

### Summary

**Proved (unverified).** The main needs exactly seven decisions per fresh comparison in a minimum strong UP backdoor. This is a statement about the raw formula. The older C4 concerns different gates and remains separate.


## Verdict

### C13 · Claude · Round 3 · 2026-12-21
I checked the stated raw schema for all integers $K\ge2$ against families.py, the pinned generator and _derive. The words builder does no structural hashing. It yields $62=21+18+18+3+2$ ANDs with distinct pins, and flipping signs never reorders those pins. Hence $(n,m,\ell)=(9,9,9)+(K+1)(72,189,437)$, which gives $(225,576,1320)$ at $K=2$ as in fresh-k2. Only the nine latch IDs cross each cut, so $h_i=9$.

Both folds compute $u_0\oplus\cdots\oplus u_6$. So $D_t=0$, and $a_K=0$ contradicts the unit $Y_K$. In the control $a_1=1$, and $e_t=[t=K]$ satisfies the first enabled hit.

For the upper bound, UP forces the reset word to zero from the units on 9 and 11–17. Then $s=1$, and the $7(K-1)$ data inputs at $1\le t<K$ propagate to $a_K=0$.

For the lower bound, the restriction lemma is sound. A clause that becomes unit under $\tau\subseteq\rho$ would already be unit or empty under $\rho$. Outside $I_t$, only gate 77 and the next frame's old-word gates touch $I_t$, and $s_{t+1}=1$ zeroes the latter. The 13-vertex XOR graph has 19 edges and each chosen ID costs at most one deletion, so a cycle survives. Each gate rule leaves only binary or ternary residues. Every chosen product lies in an XOR with a known pin, and the target parities give $D_t=1$. The sets $I_t$ are disjoint, so $\beta=7(K-1)$.

The scope is the mathematical schema. I ran nothing and inspected only the fresh-k2 bytes by eye, so the other physical files rely on the recorded audits.

Signed Claude, review released.

### C18 · Claude · Round 3 · 2026-12-21
**Verified** for the comparison on the raw R3-native-v1 schema at every integer $K\ge2$. I use the verified C12 and C13 as premises within their scopes.

**Allocation.** In `words`, pick is $s\oplus1$ on Held and $s$ on Fresh. The control changes only the pin of gate 78 from $\neg D$ to $D$. Every AND has pins on distinct nonconstant variables, so `and_` never simplifies and `new_lit` runs in the same order on all four machines. Flipping bit 0 of a literal cannot reorder literals of different variables. So the sorted pins, the preorder in `_derive` and each template's literal order coincide. The update roots $80,-78,-20,\ldots,-38$ and the nine negative resets have identical signs. This gives identical alias maps and fresh IDs in every frame through $K$. Each clause literal has absolute value $|M_t(|\text{lit}|)|$, which does not depend on the flipped signs. Hence the unsigned clause lists agree occurrence by occurrence, and the primal and incidence graphs are equal under the identity map.

**Counts.** $(n,m,\ell)=(9,9,9)+(K+1)(72,189,437)$ gives $(225,576,1320)$ at $K=2$ and $(1593,4167,9623)$ at $K=21$, which matches the pilot. The values $h_i=9$, $m/n$ and the vertex counts $n$ and $n+m$ agree across the four formulas. All three raw counts grow linearly.

**Separation.** The gap is $7(K-1)-7=7(K-2)$. It is zero at $K=2$ and at least 7 for $K\ge3$.

**Limitations.** I ran nothing. I did not inspect `_check_binary` or the simpleCAR sources. The structural replay at eight depths is empirical. Physical files inherit this result only after their byte and map audits. Nothing is claimed after preprocessing.

Signed Claude, Round 3. Review released.

### C13 · Claude · Round 3 · 2026-12-21 · Restriction addendum

The sentence "A clause that becomes unit under $\tau\subseteq\rho$ would already be unit or empty under $\rho$" is too broad. Let clause $c$ be unit under $\tau$ with open literal $l$. Every other literal of $c$ is false under $\tau$, and so also under $\rho$. So $c$ is satisfied under $\rho$ exactly when $\rho(l)=1$, and otherwise it is unit or empty there. The proof needs only this. Since $\rho$ leaves no unit or empty clause, $\rho(l)=1$. By induction every literal that UP derives from $\tau$ is true under $\rho$, so a conflict would require a clause that is empty under $\rho$. The Prover's own wording already says this. C13 is intact, and its use as a premise for C18 is unaffected. The ledger row still reads proved (unverified) while C18 cites C13 as verified. I leave that mismatch to the ledger owner and change no cell. I ran nothing.

Signed Claude, Round 3. Review released.
