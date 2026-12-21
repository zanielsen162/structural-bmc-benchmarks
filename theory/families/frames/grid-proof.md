# C37 · Frame Grid · Structural proof

[Kripke structure and BMC translation](grid-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The maximum incidence pathwidth of a single frame is between $4K-2$ and $4K+4$.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### First audit · empirical · 2026-12-21

In `grid-k3`, number clauses from 1. The first vertical and horizontal products at $(0,0)$ occur in clauses 614 and 611, $(62,-2,-1)$ and $(63,-7,-1)$. Clause 608 is $(64,63,62)$ because the first accumulator was the signed wire $-62$. Frame zero ends with $(274),(-275),(-273)$. Its update IDs $238,204,37,\ldots,47$ become the next validity bit and stored word. In the last frame ID 915 for $y_{0,0}$ still meets four distinct product clauses, numbered 2168, 2474, 2528 and 2531. The last unit is $(800)$. The width replay found 72 product paths and layout width 16 in each of the four chunks.

### Raw schema · C37 · proved (unverified)

Use the `R8-native-v1` construction above with the frozen driver and `native._derive`. The proof covers both query polarities at every integer $K\ge2$. Physical files must pass the byte and map audit.

**Inventory.** Since $r=c=2K\ge4$, each undirected torus edge occurs once in the scan. All $2N$ products have distinct nonconstant pins. After the first update from true, each accumulator uses the previous signed result and the negation of a fresh product. This gives $2N-1$ accumulator gates. Each parity fold uses 11 XORs, with three ANDs per XOR including the inverted OR implementation. The update of $a$, the bad predicate and its enable cost three more. No further constant, repeated-pin or complementary-pin simplification applies. Thus all $g=4N+68$ gates are present. Every gate and all $N+12$ inputs feed the output or an update.

The export visits the output then the updates in latch order, with larger AIG literal first, and emits each gate's three clauses once. They force its output to be the conjunction of the signed pins. Each frame allocates fresh inputs, gates and two constant IDs. The constants have two units and the query contributes one. The first frame adds 13 latch IDs and their reset units. Hence the increments in $(n,m,\ell)$ are $(N+12+g+2,3g+3,7g+3)$ per frame, giving the displayed counts. At a later frame, the latch reads are exactly the previous $a',t,x_1,\ldots,x_{11}$. These 13 IDs are distinct and used on both sides of the cut. All other dynamic IDs are local. In particular $h_i=13$ even just before the terminal frame.

**Endpoint.** The output unit at $K$ forces $a_K=1$. This requires $E(x_{K-1})=1$, and $z_K=x_{K-1}$. Permuting the XOR order preserves parity. The main requires $\neg E(z_K)$, a contradiction. On the control, setting every $y$ to zero gives $t=1$. Choose $x_1=1$ and the remaining free bits zero in every frame, so validity stays high. Enable only at $K$. The terminal update has its forced extension and no following query.

### Lower bound in every chunk · C37 · proved (unverified)

Each product $d=y\land y'$ contributes the clause $(d,\neg y,\neg y')$. Its positive head distinguishes it from every other product clause. These vertices therefore survive passage to the clause set. Keep only the $y$ vertices, those clause vertices and the two incidences to each pair of endpoints. This gives a subdivision of the torus, including both wrap directions. Deleting vertices from bags and contracting each two-edge path onto one endpoint cannot increase pathwidth. Indeed the two intervals merged in each edge contraction overlap in an edge bag.

Deleting the wraps gives a quick bound of $r-1$. The union of any row and column is connected, so its bags form an interval. The crosses pairwise intersect and hence their intervals share one bag. A bag of fewer than $r$ vertices misses some row and some column, contradicting that it meets their cross.

**Keeping the wraps gives $2r-2$.** Take any path decomposition of the torus and order vertices by increasing last bag, breaking ties arbitrarily. For any nonempty prefix $S$, let $b$ be the last bag of its last vertex. Each neighbor outside $S$ of a vertex in $S$ has already appeared by $b$ in an edge bag, and ends no earlier than $b$. Thus $b$ contains every exterior neighbor and the last vertex of $S$. The width is at least the number of exterior neighbors.

Stop at the shortest prefix in which some row or column has $r-1$ vertices. By symmetry take such a row. Every column meeting $S$ has at least two vertices outside $S$, except possibly the column of the latest vertex, which still has at least one. In a cycle with both colors present, if at least two vertices lie outside $S$, at least two distinct outside vertices have a neighbor in $S$. Take the ends of any outside run of length at least two, or two singleton runs. Distinct columns count disjoint neighbors.

If all columns meet $S$, this gives at least $2r-1$. Otherwise exactly $r-1$ columns meet $S$, contributing at least $2(r-1)-1$. The missing position in the chosen row lies in the untouched column and has a horizontal neighbor in $S$. This contributes one more, giving $2r-2=4K-2$ in every case.

**From later work · context.** For the underlying square torus, [Kiyomi, Okamoto and Otachi, *On the treewidth of toroidal grids*, Discrete Applied Mathematics 198 (2016), p. 303, abstract](https://www.sciencedirect.com/science/article/pii/S0166218X15003133) report treewidth in $\{2r-2,2r-1\}$. The pathwidth argument here is self-contained.

### Upper bound in every chunk · C37 · proved (unverified)

Order gates by **creation**, using the map to locate their clauses in the file. Keep a variable from its first through its last gate in this chunk. Place each reset unit at first use, the query unit at its output and the two constant units separately. Give each clause its own bag consisting of the live variables and that clause vertex. Each incidence is covered and every variable occupies an interval. The width is at most the largest number of live variables. Deleting duplicate clause vertices would preserve the bound.

**Products.** Reserve space for at most $r$ variables in column zero for the wrap. At row $i$ of column $j$, the current column needs only the suffix $i,\ldots,r-1$ and possibly row zero for the vertical wrap. The next column needs at most the prefix $0,\ldots,i$. Thus at most $r+(r-i+1)+(i+1)=2r+2$ vertex variables are live, counting any coincident columns generously. The only other variables needed at a product are the previous accumulator and the new product.

**Accumulator.** A fold gate uses up to three nonvertex variables. After a vertical product the next column needs only rows $0,\ldots,i-1$. After a horizontal product the current column needs only rows $i+1,\ldots,r-1$ and possibly row zero. Each case saves at least one slot in the preceding count, so the total is at most $2r+4$.

**Parity and units.** Only $t$ leaves the side calculation. Process the natural fold, validity update, stored fold, inner predicate and output in order. Within one XOR, the two operands and the first two ANDs use at most four slots. Its last AND needs only the two products and its own output. The incoming validity bit persists across the stored fold, giving a peak of at most five. The three remaining gates and all units fit within that budget. No next-frame read extends a variable's interval in the current chunk. Hence every chunk has width at most $2r+4=4K+4$.


## Verdict

### C37 · Claude · Round 8 · 2026-12-21

I checked the mathematical schema against `frames.py`, `gates.py`, the AIG helper and `native._derive` as excerpted. I found no gap. All counts below are mine.

**Inventory.** There are $2N$ products and $2N-1$ accumulators, plus $2\cdot33$ XOR gates and three more gates. This gives $g=4N+68$. Because $r=2K\ge4$, no simplification fires and every edge appears once. Each frame then adds $(5N+82,12N+207,28N+479)$. At $K=3$ this gives $13+4\cdot262=1061$ variables and $13+4\cdot639=2569$ clauses.

**Signs and endpoint.** The fold returns odd parity, so the main output is $e\land a\land\neg E(z)$ and the update is $a\land E(x)$. Frame $K$ needs $E(x_{K-1})$ and $z_K=x_{K-1}$, which contradicts $\neg E(z_K)$. The control witness with $t=1$, $x_1=1$ and only the last enable high is valid. The aliases are distinct, giving $h_i=13$.

**Lower bound.** Each torus edge has a distinct positive-headed product clause, which yields a subdivided torus minor. My check of the prefix argument found every bag containing at least $2r-2$ exterior neighbours plus the last vertex. That gives width at least $2r-2$ in both cases.

**Upper bound.** Product gates hold at most $r+(r-i+1)+(i+1)$ vertex variables plus the accumulator and $d$. Accumulator gates save one slot. The parity stages peak at five. Each bag is the live variables plus one clause, so width is at most $2r+4$.

**Limitations.** I ran nothing. The fidelity of `native.py` to simpleCAR `be608d0` is assumed. I did not replay the byte audits, map audits or `width.csv`, which remain empirical. Exact optima, residual structure after preprocessing and C38 are outside this scope.

Review released.
