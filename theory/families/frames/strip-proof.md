# C36 · Frame Strip · Structural proof

[Kripke structure and BMC translation](strip-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The maximum incidence pathwidth of a single frame is between 6 and 12.

## Proof

### Raw schema · C36

Let $c=K^2$ denote the column count here. Both dimensions are at least four. The vertical and horizontal forward products enumerate $2N$ distinct undirected edges. Each product has two distinct inputs. The first conjunction with true returns the complemented product. Each later fold combines a fresh complemented product with a distinct previous wire. This gives $2N+(2N-1)$ ANDs.

Each XOR uses the two products $P=u\land\neg v$, $Q=\neg u\land v$ and the gate $R=\neg P\land\neg Q$, returning $\neg R$. Its operands are distinct, with a new data bit at each step. The two folds cost $2\cdot11\cdot3$ ANDs. Validity, $B$ and $Y$ cost three more, giving $g=4N+68$. The control flips one pin of $B$. No further gate simplifies in either polarity.

The exporter visits $Y$ and then the updates in latch order, emitting each reachable AND once. All gates and all $N+12$ inputs are reached. The three clauses per gate force exactly its AND value on the signed pins. Frame zero has the 13 reset units $a_0,\neg z_{0,0},\ldots,\neg z_{11,0}$, writing the bit index first on $z$. At cut $i$ the 13 reads alias the preceding $a',t,x_1,\ldots,x_{11}$. These IDs are distinct and read on the right, and every next update uses fresh outputs or inputs. No older ID persists. Thus $h_i=13$.

Each frame adds two fresh constant IDs with units forcing true and false, and one signed query unit. Even frame $K$ includes all gates, with no extra state block. Beyond the 13 initial IDs and units, the contribution per frame is $(N+12+g+2,3g+3,7g+3)$, proving the displayed counts. Gate triples and their binary clauses are distinct because each has a fresh head, distinct earlier operands and the head is recoverable in construction order. Unit variables within a chunk are distinct. This gives the same counts for clause sets.

The unit $Y_K$ forces $a_K=1$, hence $E(x_{K-1})$. The aliases give $z_K=x_{K-1}$, and permuting the bits preserves parity. The main requires $\neg E(z_K)$, a contradiction. On the control take the proposed all-zero vertex assignment at every frame. Then $t=x_1=1$ with other free bits zero. This preserves validity, and enabling only at $K$ gives all required query values. The terminal updates extend the assignment.

### A path decomposition of each chunk · C36

Work within one frame. Group the three clauses of each gate in **creation order**, put each reset unit with its first gate, the query unit with $Y$, and each constant unit in a separate final group. Retain a variable from the first through the last group using it. For each clause in a group use one bag containing the retained variables and just that clause vertex. Each incidence is covered, and each vertex has an interval of bags. Width is the maximum number of retained variables, since each bag adds one clause vertex.

At row $i$ in column $j$, allow $r$ variables for all of column zero until wraparound. In the current column the suffix $i,\ldots,r-1$ and row zero suffice. Earlier positive rows have finished all their incident products, except for the reserved first column. In the next column allow the prefix of rows already reached horizontally. Counting overlapping columns twice is safe.

- At the vertical product, the prefix has length $i$. This gives at most $r+(r-i)+1+i=2r+1$ vertex variables, including the bottom-to-top edge. The following fold uses no additional vertex variable.
- At the horizontal product, the prefix grows to $i+1$, giving at most $2r+2$. At its fold, drop row $i$ from the current-column count if $i>0$. It has finished, with any first-column reservation still allowed. For $i=0$ the suffix already includes row zero. Either way the fold keeps at most $2r+1$.

A product needs at most the old accumulator and the product head beyond these variables. Its fold needs at most those two and the new accumulator. The first product itself serves as the complemented accumulator. Consequently the scan uses at most $2r+4=12$ variables.

Only $t$ carries over to the natural fold. During an XOR, the successive live sets are contained in $\{u,v,P\}$, $\{u,v,P,Q\}$ and $\{P,Q,R\}$, ignoring signs. The validity gate uses the final parity wire, $a$ and $a'$. The latter has no further use within the chunk. Retain $a$ through the stored-word fold for $B$, costing at most one extra variable throughout that fold. The $B$ and $Y$ groups each need only three variables. Reset and query units add no variables to their groups. Thus the remaining groups need at most five.

### A lower bound from the wraparound edges · C36

For each product keep its ternary clause vertex and its two edges to the vertex inputs. This is a subdivision of the torus. Removing other vertices and edges cannot increase pathwidth. Contracting one edge on each subdivided path also cannot increase it, since the two endpoint intervals overlap and their union is an interval. It suffices to lower-bound the torus.

In any torus path decomposition, order vertices by increasing last bag, breaking ties arbitrarily. For a nonempty prefix $U$, every vertex outside $U$ adjacent to $U$ occurs in the last bag of the final vertex of $U$. Indeed, it appeared with a neighbor by that bag and its own interval ends no earlier. Since the final vertex also occurs there, the number of these exterior neighbors is at most the width.

Stop as soon as a row or column cycle has all but one of its vertices in $U$. Say its length is $L\ge r$. The $L-1$ perpendicular cycles through its included vertices are disjoint. All have at least two vertices outside $U$, except possibly the cycle through the last added vertex, which still has at least one. On a cycle meeting $U$, two or more outside vertices give at least two distinct exterior neighbors, by considering the endpoints of the outside runs. A sole outside vertex gives one. The missing vertex of the original cycle is another exterior neighbor on a different perpendicular cycle. Thus the width is at least $2(L-1)-1+1\ge2r-2=6$.
