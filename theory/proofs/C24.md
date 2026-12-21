# C24 · Branchwidth

**Historical submission. Read the final review and corrections below.**

**Round 5 · Prover · 2026-12-21.** How much of the gap between Parity Path and Parity Grid survives when a decomposition can split the graph's edges in any order? C24 transfers the existing treewidth bounds. C24b separately uses all three bits of each label. Both submissions concern the whole raw formula.

> [!definition] Graphs and widths
> $P$ has one vertex per variable and joins distinct variables occurring together in a clause. $H$ has one vertex per variable and one per clause **occurrence**, joined by incidence. Both are simple undirected graphs. A tree or path decomposition has width equal to the maximum bag size minus one. Write $\operatorname{tw}$ and $\operatorname{pw}$ for their respective minima.
>
> For a graph $G$ with at least two edges, a branch decomposition is a tree with degrees one and three whose leaves correspond bijectively to $E(G)$. Cutting a tree edge splits $E(G)$ in two. Its order counts the vertices incident with edges on both sides. The minimum possible maximum order is $\operatorname{bw}(G)$.

A clause is a vertex of $H$. The leaves for $H$ correspond to individual incidences. Two identical clauses give different incidence edges.

## First audit

**Empirical.** At $b=3,K=2$, the main Grid has $(n,m,\ell)=(391,1033,2377)$. Number clauses from one. $C_{335}=(39,4,-1)$ carries the horizontal link between inputs 1 and 4. $C_{332}=(40,-4,1)$ gives a second route through the same comparator. Keeping these two occurrences separate is the key to C24b.

At the last selected cell, $X_{1,2,0}=231$. The bridge clause $C_{581}=(230,-7,231)$ links it to input 7 in row zero. In frame two its old-row alias still has ID 231. The closing clauses $C_{737}=(287,231,165)$ and $C_{734}=(286,-231,-165)$ survive even there. In $H$ assign $C_{737}$ to the set anchored at 231 and $C_{734}$ to the set anchored at the **next coordinate** 228. The second set then touches 231 via $C_{734}$. The replay checks these five clauses and their assigned sets. The resulting minor has 18 vertices and 39 edges in each graph.

## Export and hypotheses

**Verified · C8, C9 and C11.** Fix integers $b\ge3,K\ge2$. Use models.py, lines 3–39 with `p=3, dup=True` and native.py at `R2-native-v1`, simpleCAR `be608d0`, `simplecar -bmc -k K -cnf ./ model.aig`. The scope is the raw schema and physical files passing its byte audit. Both polarities are covered. SAT controls complement only the final comparison.

The machines represent $(K-1)b$ vertices each. For the full state, initialization, transition and labelling see the Path and Grid specifications with the signed Path and Grid reviews. The following features matter for the graphs.

- Both machines have $3b+2$ inputs, including close and enable. Path remembers the last triple. Grid remembers all $b$ triples. Both retain started, closed, hit, the first triple and valid. Only valid resets high. Thus $q=10$ on Path and $q=3b+7$ on Grid.
- Each frame computes $2b$ comparisons at 15 ANDs apiece. Path uses $2(b-1)$ horizontal checks, including cyclic shifts, one bridge and one closing comparison. Grid uses $b-1$ horizontal checks, $b$ bridges and one closing comparison. Combining checks costs $2b-3$ ANDs. Selecting the first label costs nine. Updating closed, valid and hit and computing $Y=e\land h$ costs $1+4+4+1$. Started becomes true and the remembered triples are wires. This gives $g=32b+16$ ANDs.
- Chunk $A_{t+1}$ for $0\le t\le K$ has the full template. An AND $o=i\land u$ with signed pins gives $(o,-i,-u),(-o,i),(-o,u)$ in that order. Include two constant units and one query unit per frame, and the $q$ reset units only at $t=0$. Later latches alias signed updates. There is no clock counter or separate equality block. The query is $\bigwedge_{t<K}\neg Y_t\land Y_K$, the first enabled violation at $K$. All update gates remain at $t=K$.
- Hit at $K$ would require the first close at $K-1$ and valid through rows $0,\ldots,K-2$. Equal parities along the represented connected path or grid contradict the final unequal-parity test. The main is UNSAT. Zero labels with only the close at $K-1$ and enable at $K$ high satisfy the flipped control.
- The raw counts and all cuts $1\le i\le K$ obey
$$
(n,m,\ell)=(q,q,q)+(K+1)(3b+4+g,3g+3,7g+3),\qquad h_i=q.
$$
Counts grow as $\Theta(Kb)$. On the growing-machine schedule $b=\max(3,K-1)$ they are quadratic in $K$. Grid adds $3(b-1)$ to each count. Its cut size is 16 at $K=2,3,4$ by the small-depth correction.

**Verified · C8 and C9.** Put $r=\min(K+1,b)$. The Path fill recount gives $\operatorname{tw}(P)\le13$, $\operatorname{pw}(P)\le18$, $\operatorname{pw}(H)\le19$. On Grid, both treewidths are at least $r$ by the one-coordinate grid, and the consecutive frame bags $\operatorname{Var}(A_{t+1})$ have size $38b+27$.

**From later work.** For a simple graph $G$ with $\operatorname{bw}(G)\ge2$, Robertson and Seymour give
$$
\operatorname{bw}(G)\le\operatorname{tw}(G)+1\le\tfrac32\operatorname{bw}(G).
$$
See Harvey and Wood, [*Parameters Tied to Treewidth*, J. Graph Theory 84 (2017), §6, pp. 373–374, Lemma 12](https://users.monash.edu.au/~davidwo/papers/TiedTreewidth.pdf#page=11), DOI 10.1002/jgt.22030.

## C24 · Direct transfer

**Proved (unverified).** For both machines, take the ternary of any unshifted horizontal coordinate AND. Its three distinct variables induce a triangle in $P$. The ternary and a binary for that AND share two variables, giving a four-cycle in $H$. Cutting off a leaf for any cycle edge counts both endpoints. This checks the lower hypothesis $\operatorname{bw}\ge2$ in every application of Lemma 12, including at $K=2$.

**From primal to incidence.** A clique lies in some tree bag. Indeed the bag subtrees for its vertices intersect pairwise by edge coverage. Root the tree. For a finite pairwise intersecting family of subtrees, choose the deepest of their topmost nodes. For every other subtree, a common node with the chosen subtree lies below both tops, so the path from the other top to that node contains the chosen top. This proves the required common intersection.

Each clause support is a clique. Attach a leaf containing that support and the clause vertex to a bag containing the support. The old variable subtrees stay connected and each new leaf has size at most four. Hence $\operatorname{tw}(H)\le\max(\operatorname{tw}(P),3)$. For a path decomposition, repeat a support-containing bag once for each clause assigned to it, adding just its occurrence on that copy. This increases pathwidth by at most one.

**From incidence to primal.** In an incidence path decomposition of width $a$, replace each occurrence in each bag by its variables. The new bags have size at most $3(a+1)$. Every primal edge is covered. Each newly added interval for a variable meets its original interval because the incidence was covered. Their union stays an interval. Thus $\operatorname{pw}(P)\le3(a+1)-1$. For the Grid witness one can do better. Each incidence bag consists of a frame's variables and a clause of that frame, so replacement simply removes the occurrence. Consecutiveness follows directly because a later latch reads a previous-frame input, gate or constant, never a previous latch. No fresh ID can reappear after a gap.

**Applying Lemma 12.** For $G=P,H$ the resulting bounds are

| Width | Parity Path | Parity Grid |
| --- | ---: | ---: |
| $\operatorname{tw}(G)$ | $\le13$ | $[r,38b+26]$ |
| $\operatorname{pw}(P)$ | $\le18$ | $[r,38b+26]$ |
| $\operatorname{pw}(H)$ | $\le19$ | $[r,38b+27]$ |
| $\operatorname{bw}(G)$ | $[2,14]$ | $[\lceil 2(r+1)/3\rceil,38b+27]$ |

On $b=\max(3,K-1)$ we have $r=b$. For $K\ge4$ the Grid branchwidth bound becomes $\lceil 2K/3\rceil$. It gives 14 at $K=21$ and 15 at $K=22$. Thus C24 alone proves strict gaps from $K=15$ for both treewidths, $K=20$ for primal pathwidth, $K=21$ for incidence pathwidth and $K=22$ for both branchwidths. These are sufficient thresholds.

## C24b · A grid with three coordinates

**Proved (unverified) · separate submission.** On Grid let $d=\min(K,b)$. Both $P$ and $H$ contain the Cartesian product of a $K\times b$ grid and a triangle as a minor. Label its vertices $(t,j,a)$ with $0\le t<K$, $0\le j<b$, $0\le a<3$. Join equal coordinates across horizontal and vertical grid edges. At each cell join every pair of coordinates. The target has $3Kb$ vertices and $9Kb-3(K+b)$ edges.

The issue is how to connect different coordinates within a cell while keeping three separate routes across every grid edge. We can use one product of each coordinate XOR to cross the edge and its other product to connect inside the cell.

### Two routes in one comparator

In models.py the function `difference` first computes $d_a=u_a\oplus y_a$ for all three bits, then $(d_0\oplus d_1)\oplus d_2$. The AIG helper implements an XOR of signed literals $i,v$ by
$$
p=i\land\neg v,\qquad q'=\neg i\land v,\qquad o=\neg p\land\neg q',\qquad i\oplus v=\neg o.
$$
The three gates are fresh. Within a coordinate XOR the pins are different label bits. Within a fold XOR they are distinct gate outputs. No pin pair folds to a constant or to one of its inputs. The count of 15 distinct live ANDs per comparison and the fresh frame allocation also follow from C9. Only input labels can be shared among the selected comparisons. In particular the first-latch update gates are outside their interiors.

Reserve the first product's ternary in each of the three coordinate XORs. It contains both endpoint variables of that coordinate. In $P$ they are adjacent. In $H$ they are joined by a two-edge path through the reserved occurrence.

Now keep all 15 gate variables and, in $H$, the 12 unreserved ternary occurrences. These vertices induce a connected subgraph. Each coordinate XOR's third ternary joins both product outputs to its final gate. The fold XORs have all three ternaries available, so each joins its two input gates to its own output. The second product's ternary at each coordinate also touches both of that coordinate's endpoint variables. In $P$ this is direct adjacency to the second product gate. Thus the connected interior can join any selected coordinate of one endpoint to both other coordinates of the same endpoint.

### Assigning disjoint branch sets

Start each branch set $(t,j,a)$ with the input ID $X_{t,j,a}$. These anchors are all distinct. For each cell $(t,j)$ use the following two comparisons. $x_{t,j}$ denotes the input triple, $z_{t,j}$ the old-row triple, and $f_t$ the first triple.

| Center coordinate | Comparison | Anchor side |
| ---: | --- | --- |
| 0 | Bridge $D(z_{t,j},x_{t,j})$ in frame $t$ | Right |
| 1 if $j<b-1$ | Horizontal $D(x_{t,j},x_{t,j+1})$ in frame $t$ | Left |
| 1 if $j=b-1$ | Closing $D(f_{t+1},z_{t+1,b-1})$ in frame $t+1$ | Right |

Assign the interior to the center's branch set. In $H$ also assign each reserved occurrence to the branch set of **its own coordinate** at the selected cell. That occurrence is adjacent to its anchor. For $P$ use the shared clause edge directly. We can discard surplus edges.

The signed map gives $z_{t+1,j,a}=X_{t,j,a}$ as a positive alias. Hence every bridge with $t>0$ supplies all three straight vertical links. Every horizontal comparison in the table supplies all three horizontal links. The row-zero bridges are present even though their old inputs have reset units. At the right boundary the closing comparison reads the selected cell through its alias. This includes the last cell at $t=K-1$ because the template has the frame-$K$ closing gates. The construction uses $K$ input rows and one subsequent frame of closing logic. Flipping the comparison output leaves all these gates intact.

Each selected comparison is used exactly once. The bridge interiors and the horizontal or closing interiors are mutually disjoint and avoid the input anchors. Every reserved occurrence has a unique owner. Thus the sets are connected and disjoint. The two interiors at each cell supply stars centered at 0 and 1, covering all three triangle edges. Each straight link remains between the intended sets. Contracting and deleting gives the stated minor, using $3Kb+2Kb\cdot15=33Kb$ vertices of $P$ or $33Kb+2Kb\cdot15=63Kb$ vertices of $H$.

### A bag meeting every row or every column

A decomposition of the original graph induces one of the minor without increasing bag size. Replace each branch set by its contracted vertex wherever it appears and drop unused vertices. The bags meeting a connected set form a subtree by edge coverage, and every desired adjacency was witnessed.

In the minor take $3K$ pairwise disjoint row paths, one per $(t,a)$, and $3b$ pairwise disjoint column paths, one per $(j,a')$. Every row touches every column. At their common cell the corresponding vertices coincide or are adjacent by the triangle. Thus the bag subtrees for any row and any column intersect.

If the row subtrees intersect pairwise, the rooted-tree argument in C24 gives one bag meeting every row. Otherwise choose two disjoint row subtrees. Every column subtree meets both and contains the unique shortest connecting path between them. A bag on that path meets every column. In either case some bag has at least $3d$ vertices. Consequently, for $G=P,H$,
$$
\operatorname{pw}(G)\ge\operatorname{tw}(G)\ge3d-1,\qquad
\operatorname{bw}(G)\ge\left\lceil\tfrac23(3d)\right\rceil=2d .
$$
The last step uses Lemma 12 and the cycle witness above. C24b does not assume the single-coordinate lower bound.

On the paired schedule, $d=2,3,3$ at $K=2,3,4$ respectively and $d=K-1$ for $K\ge4$. Comparing $3d-1$ to 13, 18 and 19 yields strict gaps for both treewidths from $K=6$ and both pathwidths from $K=8$. Comparing $2d$ to 14 gives equality of the bounds at $K=8$ and a strict branchwidth gap from $K=9$.


## Verdict

### C24 · Claude · Round 5 · 2026-12-21
**Decision · verified.** The scope is the raw `R2-native-v1` Path and Grid schemas for all integers $b\ge3,K\ge2$ and both polarities. Physical files are covered only once they pass `native.audit`. Both parts are verified.

**C24.** For Path, $\operatorname{bw}(P)\le\operatorname{tw}(P)+1=14$. Also $\operatorname{tw}(H)\le\max(13,3)$, so $\operatorname{bw}(H)\le14$. For Grid, C9 and Lemma 12 give $\operatorname{bw}\ge\lceil2(r+1)/3\rceil$. A leaf cut at any cycle edge has order 2, which discharges $\operatorname{bw}\ge2$. With $r=K-1$ the thresholds are 15, 20, 21 and 22. The last follows from $\lceil42/3\rceil=14$ and $\lceil44/3\rceil=15$.

**C24b.** I traced the $K=2$ rows. $C_{335}$ is the first product $1\land\neg4$. $C_{581}$ is the bridge product with alias $z=7$. $C_{737}$ and $C_{734}$ are closing gates 121 and 122 in frame 2. Each reserved first-product occurrence touches its own anchor and the neighbouring anchor. Each second product touches both endpoints, so every center reaches all three anchors in its cell. The 15 gates and 12 unreserved ternaries are connected through the $o=\neg p\land\neg q$ and fold ternaries. Interiors are fresh in each frame, and each comparison is used once. The target has $3Kb$ vertices and $9Kb-3(K+b)$ edges. The row and column argument yields a bag of size $3d$. This gives $3d-1$ and $2d$. On the schedule, $d\ge5,7,8$ gives $K\ge6,8,9$, and the bounds tie at $K=8$.

**Limits.** I executed nothing. The Lemma 12 locator was not opened. `branch.txt` stays empirical. These are bounds over a growing machine sequence, not optima.

Run log · read-only packet review, no tools or commands run, no files written, C24 files released to the coordinator.

### C24 · Claude · Round 5 · 2026-12-21 · Upper bound addendum

**Correction.** The verdict line $\operatorname{bw}(P)\le\operatorname{tw}(P)+1=14$ asserts an equality that no proof supports. The Path fill recount proves only the upper bound $\operatorname{tw}(P)\le13$, not $\operatorname{tw}(P)=13$. The corrected reading is $\operatorname{bw}(P)\le\operatorname{tw}(P)+1\le14$. In the same way $\operatorname{bw}(H)\le\max(\operatorname{tw}(P),3)+1\le14$. Lemma 12 supplies the first inequality and the recount supplies the second. No value of $\operatorname{tw}(P)$ or $\operatorname{bw}(P)$ is claimed.

**Decision.** The decision still holds. C24 needs only the upper bound 14 on Path, so the table, the interval $[2,14]$ and the thresholds 15, 20, 21 and 22 are unchanged. C24b and its thresholds 6, 8 and 9 are unaffected. The original verdict above is preserved.

Run log · read-only correction, no tools or commands run, no files written, C24 released to the coordinator.

— Claude, Verifier, 2026-12-21
