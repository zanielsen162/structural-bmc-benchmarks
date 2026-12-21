# C29 · Aligned Gates · Structural proof

[Kripke structure and BMC translation](aligned-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong Horn backdoor has size $(96K+45)(K+1)+1$. The input merge count is $32K(K+1)$.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### C29 · Prover · 2026-12-21 · proved (unverified)

For every integer $K\ge2$, use the raw $\text{R6-native-v2}$ schema of gates.py, export_run.py and the specified native export. Physical files must pass the byte and map audit. With $N=32K$ and $T=K+1$, both Aligned polarities have
$$
\beta_{\mathrm{Horn}}=3NT+45T+1,\qquad M=NT,\qquad R=(36N+574)T-81.
$$
Here $R$ counts resolvable clause pairs. The indexed $R_i$ denotes a block output.

### First audit · empirical

In the depth-two main, number clauses from one and ignore comments. Clauses 1334 and 1328 are $(218,-2,-1)$ and $(219,2,-1)$. Resolving on 2 merges $-1$. Clause 1322 is $(222,221,220)$ and 1325 is $(221,-219,3)$. Thus the positive pairs in this block are the triangle on $220,221,222$ and edges $221$–$3$ and $219$–$2$. Choosing $219,220,221$ covers them.

The 13 reset units fix $205$ true and $206,\ldots,217$ false. Next IDs in that order are $634,600,193,\ldots,203$. The three frame endings are $(670,-671,-669)$, $(1328,-1329,-672)$ and $(1986,-1987,1330)$, each listing three separate units. The counts are $(1987,4090,9514)$. Main and control both give a Horn cover of size $712$, $M=192$ and $R=8553$.

### Raw schema and satisfiability

The $3N$ block inputs, eleven free bits and enable give $3N+12$ inputs. There are $5N$ block gates, $N-1$ reduction gates, $2\cdot11\cdot3$ XOR gates counting their constituent ANDs, one validity update and two query gates. This gives $6N+68$ ANDs. Every call has distinct, nonconstant pin variables, so the helper skips none. All are reached from the output and the update roots, including at depth $K$.

The exporter visits the output first, then updates in latch order, emitting the three clauses per AND in preorder once per gate, larger AIG literal first. It uses local IDs in frame zero and fresh IDs on first use thereafter except for latch substitution. All 13 next literals are positive. The validity update, $t$ and the eleven free bits of frame $j$ appear again as the state at $j+1$. Each is used there and each subsequent update uses new IDs. These are exactly the 13 shared variables across that cut. Each frame adds $3N+12+6N+68+2$ fresh variables beyond the initial state, three clauses and seven literals per gate and three unit clauses as above. Adding the resets gives the constructor's counts. Flipping the $u_i$ pin on $h_i^{\rm gate}$ or the final parity pin changes no ordering of distinct pin variables, allocation, reachability or unsigned clause list. Thus the unsigned graphs agree under the identity on IDs across sides and polarities.

The clauses enforce each AND in both directions. With the main query unit, $a_K=1$ implies the word at $K-1$ was even, so $z_K$ is even, contradicting the query. For the control set all block inputs to zero. Then $t=1$ in Aligned. Set $x_1=1$, the other free bits to zero and $e_j=[j=K]$. This keeps validity true, stores even words and meets every query unit. Evaluating all gates supplies the terminal update too.

### Minimum strong Horn backdoor

Form a graph with an edge for every two variables occurring positively in a common clause. Its minimum vertex cover size is the required syntactic optimum. Indeed, after assigning a cover, each surviving clause has at most one positive literal. Conversely, given an uncovered edge, assign the chosen variables in its witnessing clause so their literals are false and complete the assignment arbitrarily. The two positive literals survive. All clauses are simple and non-tautological, and this test does no propagation.

Only gate triples can contribute edges. Per block they give the triangle on $R_i,P_i,Q_i$ and edges $Q_i$–$c_i$, $h_i^{\rm gate}$–$v_i$. The reduction gates have positive pins, hence no such edges. The triangle and the last edge cost at least three, attained by $P_i,Q_i,h_i^{\rm gate}$. These vertex sets are disjoint from one another and from the remaining edges.

In either fold write each XOR on signed literal $U$ and positive bit $V$ as
$$
A=U\land\neg V,\qquad B=\neg U\land V,\qquad D=\neg A\land\neg B.
$$
The result is $\neg D$. Every stage gives a triangle $A,B,D$. The first stage has additional edges $A_1$–$V_1$ and $B_1$–$U_1$ since its first bit is positive. At each later stage $U_i=\neg D_{i-1}$, giving the extra triangle $A_i,D_{i-1},V_i$. Validity uses positive pins, as does the enable gate. The inner query adds just an edge to the final $D$ of the stored-word fold in the main and no edge in the control.

The $22T$ disjoint stage triangles cost $44T$. In each natural fold and in the initial stored-word fold, enlarge its first triangle by the three inputs $U_1,V_1,V_2$. The edges $A_1$–$V_1$, $B_1$–$U_1$ and $D_1$–$V_2$ are a matching there. Each enlarged set now costs at least three, and the $T+1$ enlargements are disjoint from each other and the remaining triangles. This gives $45T+1$. For equality choose every $A,D$, all $T$ reduction roots $t$ and reset $z_0$. Every later stored-word first input aliases one of those roots. This covers every listed edge.

### Input merges and resolvable pairs

Use the unordered occurrence convention. A merge requires two common variables. Within a single AND the triple and either binary disagree on both shared variables, while the binaries have no complementary pair. For distinct gates inspect the three-variable supports, since the binary supports are subsets.

- Two distinct supports in a block share two variables only for $g_i,h_i^{\rm gate}$. Positive-pin reduction gates form a tree and touch a block only at its output. A parity gate touches the reduction only at the root.
- In a fold only the first two products of the same XOR share both operands. Its third gate uses the two product IDs, and only its output ID passes to the next stage. The two folds in one frame use disjoint IDs. The validity and query gates share only the incoming validity bit with one another, and each meets any fold in at most one ID.
- Across a cut only the validity update and the current word are reused. The only pair of these shared variables in one earlier gate is $t,x_1$ in the first natural XOR. In a later gate the only such pair is $t,x_2$ in the first stored-word XOR. Nonadjacent frames have disjoint IDs.

For the repeated operand pairs, only the two triples share both operands. The XOR products disagree on both. The $g_i,h_i^{\rm gate}$ triples disagree on $v_i$ and share $\neg u_i$, giving $NT$ merges in $NT$ pairs, all with a single pivot. Thus $M/m^2=NT/m^2=\Theta(K^{-2})$.

To count $R$, first count pivots with multiplicity by summing $d^+(v)d^-(v)$ over IDs, using their positive and negative occurrence counts. Each gate output starts at $(1,2)$ and each use as a pin adds $(1,1)$ regardless of sign. Include reset and query units separately.

| IDs | Sum of products |
| --- | ---: |
| Block inputs, each used twice | $12NT$ |
| Side gates except the root, each used once | $(36N-12)T$ |
| Root $t$, four pin uses except two in the terminal frame | $30T-18$ |
| Eleven free bits, same pin uses as $t$ | $176T-132$ |
| Enable and the 13 initial state IDs | $T+78$ |
| XOR products, interior $D$ gates and final $D$ gates | $(44\cdot6+20\cdot12+2\cdot6)T$ |
| Validity updates, unused at the terminal frame | $12T-10$ |
| Inner query gates and $Y$ including endpoint sign | $6T+3T+1$ |

The sum is $(48N+732)T-81$. The support check identifies every double count. Subtract two per AND and one per XOR, giving $R$ above. There are no pairs with more than two complementary variables. Discarding all double-pivot pairs leaves $M$ unchanged and decreases $R$ by another $(2(6N+68)+22)T$.


## Verdict

### C29 · Claude · Round 6 · 2026-12-21
Scope. Integer $K\ge2$, $N=32K$, $T=K+1$, the raw R6-native-v2 schema, main and control.

I rechecked by hand the Tseitin signs for every AND and XOR, the positive latch aliases, the terminal update and the query units $\neg Y_j$ for $j<K$ with $Y_K$ at the endpoint. UNSAT holds because $a_K=1$ forces $E(z_K)$, which contradicts the query. In the control, zero block inputs, $t=1$, $x_1=1$ and $e_j=[j=K]$ satisfy every clause. The counts give $n=13+T(9N+82)$, which is 1987 at $K=2$.

Horn holds. In each block, the triangle $R_i,P_i,Q_i$ with pendant edge $Q_i$–$c_i$, plus the edge $h_i$–$v_i$, costs 3. The $22T$ stage triangles cost $44T$. Each of the $T+1$ enlarged first stages adds 1 through the matching $A_1V_1,B_1U_1,D_1V_2$. This gives $3NT+45T+1$. The stated cover attains it, since every later $z_0$ aliases a chosen root.

$M=NT$ holds because only the $g_i,h_i$ triples merge, on $\neg u_i$ with single pivot $v_i$. The pivot sum $(48N+732)T-81$ and the correction $(12N+158)T$ check row by row.

First gap. The C27–C32 scope defines $R$ over pairs with exactly one complementary pivot. The proof and Sources count pairs with at least one. Under the ledger convention, the proof's own subtraction gives $R=(24N+416)T-81$, which is 5775 rather than 8553 at $K=2$. Repair by fixing one convention and restating $R$.

Limitations. I did not replay the byte and map audits, the digests, clauses 1322–1334 or the CSV. The physical files therefore do not inherit this result, and the data stay empirical. — Claude

### C29 · Claude · Round 6 · 2026-12-21 · Pivot correction
This review covers integer $K\ge2$, $N=32K$, $T=K+1$, and the raw R6-native-v2 schema for the main and control in both polarities. $R$ now counts each unordered pair of distinct occurrences with at least one complementary pivot, as defined in Sources.md and profiles.py. My earlier findings on UNSAT, control SAT, raw counts, the Horn optimum and $M$ stand unchanged.

I re-summed the pivot table. The $N$ coefficients total $48N$. The $T$ constants $-12+30+176+1+516+12+9$ give $732$. The fixed terms $-18-132+78-10+1$ give $-81$. So $S=(48N+732)T-81$.

Each AND has two double-pivot pairs, its triple against each binary on output and pin. Each XOR adds one more, between $(A,\neg U,V)$ and $(B,U,\neg V)$. The pairs $g_i,h_i$ share $\neg u_i$ and have the single pivot $v_i$. The cut-crossing pairs $t,x_1$ and $t,x_2$ are distinct, so they create no extra double pairs. Distinct gate supports share at most two variables, so no pair has three pivots. Hence $R_2=(2(6N+68)+22)T=(12N+158)T$ and $R=S-R_2=(36N+574)T-81$.

At $K=2$ this gives $2878\cdot3-81=8553$. Also $R_1=5775$, $R_2=2778$ and $5775+2\cdot2778=11331=S$, which agrees with the CSV. All discarded pairs have no shared same-sign literal, so $M=NT$ holds under both filters.

I did not independently rederive each row's occurrence counts beyond my Round 6 check. I did not replay the audits, digests, pairs.py or CSV, so the six depths stay empirical. — Claude
