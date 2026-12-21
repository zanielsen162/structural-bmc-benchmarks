# C13 · Fresh Word · Structural proof

[Kripke structure and BMC translation](fresh-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong UP backdoor has size $7(K-1)$.

### Raw formula

Use words and the signed AND clauses and flags for all integers $K\ge2$. In local positive IDs, inputs are 1–8 and latches 9–17 in constructor order. For $0\le j<7$, the triple starting at $18+3j$ computes $s\land x_j,\neg s\land z_j,\neg u_j$. Each XOR $p\oplus x$ uses three ANDs giving $P=p\land\neg x$, $Q=\neg p\land x$, then $\neg P\land\neg Q$. The two folds use 39–56 and 57–74. Their comparison uses 75–77, ending at $\neg D$. Gate 78 gives $\neg a\land\neg D$ (control $\neg a\land D$), gate 79 gives $Y$. Each AND has distinct, nonconstant pins before substitution and feeds an output or update.

Reset 9–17 false in $A_1$. For $g=v\land y$ use $(g\lor\neg v\lor\neg y),(\neg g\lor v),(\neg g\lor y)$ with signed pins. Each $A_{t+1}$, $0\le t\le K$, contains the 62 triples, local units $80,-81$ and the signed unit on 79, negative before $K$ and positive at $K$. The next latch literals are $80,-78,-20,-23,\ldots,-38$ in the previous map. These nine distinct IDs all occur on both sides of cut $i=t+1\le K$, even the word pins in disabled branches. All other IDs are fresh per frame and no update aliases an older latch. Thus $h_i=9$. Each gate contributes three clauses and seven literals, giving the constructor counts including the complete terminal frame. Changing selector or control signs preserves unsigned supports since pin order is by distinct absolute ID and the traversal is unchanged.

**Semantics and upper bound.** The AND clauses enforce the gate and UP computes its output from two known pins or one false pin. Both folds compute the same sum modulo two. Hence $a_t=0$ throughout the main, contradicting $Y_K$. In the control $a_1=1$ persists. Use zero data and $e_t=[t=K]$ and evaluate every gate to satisfy the first enabled hit query. For UP on the main, fix all $7(K-1)$ data inputs in frames $1,\ldots,K-1$ arbitrarily. Reset forces the frame 0 word to zero even with unknown inputs. Thereafter $s=1$ selects the assigned data. UP computes each comparison, then $a_{t+1}=0$ through $t=K-1$, conflicting with $Y_K$ independently of terminal data.

### One decision per comparison

For $1\le t<K$ let $I_t$ contain the mapped IDs of local inputs 1–7, gates $18+3j,20+3j$ for $0\le j<7$, and gates 39–76. These sets are disjoint. Fix everything outside $I_t$ by setting the other frames' data to zero, $e_r=[r=K]$, resets and constants as specified, and evaluating all possible gates except that we **set 77 false** in frame $t$. This sets $a_r=[r>t]$ through the endpoint. Both at $t$ and at $t+1$ the old-word branch has a false pin and output zero, satisfying all three clauses even with its data unknown. This covers $t+1=K$ too.

Inside $I_t$ the selected gates give two signed equivalences per bit. The 38 free ANDs in 39–76 retain their triples, and gate 77 leaves $P\lor Q$ on 75 and 76. No clause is empty or unit. Whenever such a partial assignment covers a candidate $B$, its restriction to $B$ defeats strong UP. Indeed, if a clause is unit under a subassignment, every literal except its open literal remains false under the partial assignment. The open literal must therefore be true there, since otherwise a unit or empty clause would survive. Inductively a conflict is impossible. Thus every strong set meets every $I_t$, giving $K-1$ independently of the next argument.

### Seven decisions per comparison

Suppose $B$ meets some $I_t$ in at most six IDs. Extend the preceding partial assignment to cover those IDs. Make one vertex per XOR, including the comparator. Each bit joins its two uses in the folds, and each fold output, including every intermediate XOR prefix, joins its producer to its consumer. This gives 13 vertices and $7+12=19$ edges. We will leave the wires on one cycle unknown.

**Exclude edges from the cycle.** Charge at most one deletion per chosen ID.

- For a data input or either selected path gate delete its bit edge. For a fold XOR's third AND delete its output edge.
- For a chosen fold product $P$ or $Q$, request $x=1$ or $x=0$ respectively on the newly added bit, disabling that product. For each requested bit delete its edge and honor the first request. For each incompatible later request delete the incoming prefix edge of that XOR too (the first bit for the first XOR). Both pins of that product will be known. The bit deletion was already paid for by its first request.
- If either comparator product is chosen, delete one comparator input edge. Its degree drops to at most one, so it lies on no cycle.

At least 13 edges remain, so there is a simple cycle since a forest on 13 vertices has at most 12 edges. Leave exactly those edge signals unknown, including all copies along each unknown bit's selected path. Give the other bits their requested values or zero by default. Every visited XOR has exactly two unknown incident signals.

**Fill the gates.** Evaluate off-cycle XORs normally. With one unknown input and unknown output, set the product disabled by the known pin to zero. The other product and the output stay free, linked by signed equivalences to the free input. With both inputs unknown we can prescribe the XOR output either way. For zero set both products false, leaving two binary clauses. For one leave both products free, retaining their triples and $P\lor Q$. Each rule leaves no unit or conflict.

If the cycle visits the comparator, prescribe $D=1$. Otherwise the cycle meets both folds since each alone is a path. In each fold the last XOR on the cycle in computation order has its output edge off the cycle, hence both inputs unknown. Choose its output as the target parity XOR the parity of the fixed suffix. Target zero in the first fold and one in the second. This gives $D=1$ by evaluation. In either case all other visited fold gates with two unknown inputs can take output zero. The deletion rules ensure every chosen product is assigned and all other chosen IDs are known. The restriction argument applies again. Hence $|B\cap I_t|\ge7$ is necessary at every $t$.

### Summary

The main needs exactly seven decisions per fresh comparison in a minimum strong UP backdoor. This is a statement about the raw formula.

## C18 · Comparison with Held

The selector changes only its sign, preserving every unsigned support.
The two minima are $7$ and $7(K-1)$, equal at $K=2$ and distinct for $K\ge3$.
