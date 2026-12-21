# C17 · Cylinder · Structural proof

[Kripke structure and BMC translation](cylinder-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum resolution width is between $\lceil K/2\rceil$ and $3b$.

### Raw formula

Use the raw Cylinder clauses for both polarities before preprocessing. Fix any integer $K\ge2$ and $b=3\max(2,\lceil K/2\rceil)$.

For $t<K$ write $x_{t,i}$ for the edge from column $i$ to $i+1\bmod b$ in row $t$, and $y_{t,i}=z_{t+1,i}$ for its downward input at column $i$. For a pair of signed wires $a,u$ the XOR uses
$$
p=a\land\neg u,\qquad r=\neg a\land u,\qquad h=\neg p\land\neg r
$$
and returns $\neg h$. Folding left, up, right, down in this order makes the ninth AND at each vertex the **positive** even test $E_{t,i}=\neg D_{t,i}$. Adjacent pairs are ANDed, carrying any unpaired wire, to reduce the $E_{t,i}$ and separately the $b$ signed literals of $[z_t=d]$. The remaining gates form $v_{t+1}=v_t\land\bigwedge_i E_{t,i}$, $B_t=v_t\land[z_t=d]$ and $Y_t=e_t\land B_t$. Only the first endpoint pin changes sign for the control. Inputs within each AND have distinct underlying IDs and are nonconstant, so the builder's simplifications never fire. Every gate feeds the output or an update. The $2b+1$ inputs, $q=b+1$ latches and $g=9b+2(b-1)+3=11b+1$ ANDs all grow linearly.

Put the $q$ reset units $v_0,\neg z_{0,i}$ first in $A_1$. Chunk $A_{t+1}$ includes all of frame $t$, $0\le t\le K$. In the map's zero-based `gate_order` position $j$, gate $G=a\land u$ contributes three clauses starting at global clause $q+1+t(3g+3)+3j$,
$$
(G\lor\neg a\lor\neg u),\qquad(\neg G\lor a),\qquad(\neg G\lor u).
$$
Use the signed frame map on all pins. The traversal visits the output then the updates in latch order, visiting each gate once in preorder with the larger AIG literal first. These clauses force the AND truth table, so arbitrary input and state values extend uniquely through the gates by evaluation. Each frame ends with fresh true and negated false units and the query unit $\neg Y_t$ before $K$, $Y_K$ at $K$. There is no clock. This is the first enabled hit. Setting earlier enables low masks any earlier $B_t$. Frame $K$ computes its updates but has no subsequent state constraint.

For $t>0$ the latch names are aliases of the preceding validity gate and $b$ preceding $y$ inputs. Each of these distinct IDs occurs on both sides of that frame boundary. Each update uses a fresh ID, so no other ID crosses it. Thus the interface at cut $t$ is exactly $(v_t,z_t)$ with $h_t=q$, shared even by $A_t$ alone with the suffix. All nonlatch IDs are fresh per frame. Counting the two constants, three final units and seven literal occurrences per gate gives, on either polarity,
$$
(n,m,\ell)=(q,q,q)+(K+1)(13b+4,33b+6,77b+10).
$$
Each coordinate grows as $\Theta(K^2)$.

### The parity obstruction

On the main formula $Y_K$ forces $v_K=1$ and $z_K=d=10^{b-1}$. Unwinding validity forces all $E_{t,i}=1$ for $0\le t<K$. XORing a row's equations cancels every horizontal input twice, giving $\pi(z_t)=\pi(y_t)$ for word parity $\pi$. The initial word is even and the target odd, proving UNSAT. On the control, zero $x,y$ throughout and $e_t=[t=K]$ preserve validity, meet the zero target and satisfy all query units after gate evaluation.

With the two boundary words fixed, the $K$ checked rows give a connected graph $P_K\square C_b$ with $N=Kb$ vertices and $Kb+(K-1)b$ internal edges. These are the $x$ inputs for $t<K$ and the $y$ inputs for $t<K-1$. Write $Q_u$ for the equation that the internal bits incident to vertex $u$ XOR to 0, except at $(K-1,0)$ where they XOR to 1. This is precisely $E_u=1$ with the two boundary words plugged in. The full set is inconsistent by summation. Every proper subset has a model. Root a spanning tree at an omitted vertex, set nontree edges to zero and work from leaves toward the root, choosing each parent edge to satisfy its child's equation.

### Why some raw line has width at least $K/2$

The earlier endpoint trees are present even where $e_t=0$. To limit the number of edges a single gate can read, fix one column per complete block of four, also fixing one in a final group of three if present. Put
$$
J=\{4j\mid j\in\mathbb Z_{\ge0},\ 4j+3\le b\},\qquad
y_{t,i}=1-d_i\quad(0\le t<K-1,\ i\in J).
$$
Let $H$ retain all horizontal edges and only the vertical edges outside $J$. Since the groups are disjoint and each has at least three columns, $|J|\le b/3$. Thus at least $2b/3$ entire vertical paths remain and $H$ stays connected. Move the fixed contributions in each $Q_u$ to its right side, obtaining $Q'_u$ on $H$. The right sides still XOR to 1 because each fixed edge contributes at both ends. The spanning-tree construction on $H$ gives satisfiability of every proper subset, while all $N$ equations together remain inconsistent.

Interpret each native variable as a Boolean function of the free edges of $H$, using the same function at every occurrence of an ID.

- Apply the fixed columns above. Keep the other internal edges free. Fix $z_0=0^b$, $y_{K-1}=d$, $v_0=1$, the constants as prescribed and $e_t=[t=K]$.
- At a checked vertex $u$ with inputs $L,U,R,D$ in order, assign the three ANDs of the first XOR by evaluation on $(L,U)$. Its signed output remains $L\oplus U$ everywhere. Assign the **values of the next three ANDs** by evaluating the second XOR on the pair $(R\oplus D,R)$. Its signed output is then $D$. Evaluate the last XOR on $(D,D)$, making the positive even root 1. Evaluate all validity gates normally, so every validity bit is 1.
- Evaluate the endpoint trees, $B_t$ and $Y_t$ normally. In frame $K$ set fresh $x_K,y_K$ to zero and evaluate every update gate normally, with incoming $(1,d)$.

The first three gates use only $L,U$ and the next six use only $R,D$. The validity trees are constant. For $0<t<K$ the first two layers of the endpoint tree join adjacent pairs and then consecutive pairs of pairs, carrying odd leftovers. Each resulting group of size three or four has a false comparison at its first column, so its conjunction is zero. There can be just one smaller group. At $b=6$ it is the pair at columns 4 and 5. Thus each first-layer gate reads at most two bits, and each higher gate is constant or depends on at most the leftover pair. At $t=0,K$ the endpoint and output gates are constant. Thus **every ID depends on at most two free edges**.

Resets, constants, queries and every normally evaluated gate clause hold identically. The only possible exceptions are clauses defining the second XOR at a checked vertex. Whenever $Q'_u$ holds we have $L\oplus U=R\oplus D$. The values assigned to these ANDs then agree with their actual signed pins. Thus each axiom has a justification from at most one vertex.

For a raw proof line $C$, let $f_C$ be its Boolean value after this substitution. A width-$r$ line depends on at most $2r$ edges. Measure the line by
$$
\lambda(C)=\min\left\{|S|\ \middle|\ S\subseteq V(H),\quad\bigwedge_{u\in S}Q'_u\models f_C\right\}.
$$
The full set always works. Axioms have measure at most 1 and the empty clause has measure $N$. If $C$ resolves $C_1,C_2$, any edge assignment induces consistent values for the raw variables, including the pivot. Hence $f_{C_1}\land f_{C_2}\models f_C$. Taking the union of minimizing sets gives $\lambda(C)\le\lambda(C_1)+\lambda(C_2)$. This uses semantic implication throughout. It requires no resolution simulation on the edge variables.

In a topological ordering take the first line with $\lambda(C)\ge N/3$. Since $N\ge12$ it has two parents, each of measure less than $N/3$. Its minimizing set $S$ has size between $N/3$ and $2N/3$. For any edge $uv$ leaving $S$, with $u\in S$, minimality gives an assignment satisfying the equations of $S\setminus\{u\}$ and falsifying $f_C$. It must violate $Q'_u$. Flipping just $uv$ repairs that equation and changes no other equation in $S$, so $f_C$ becomes true. Every edge leaving $S$ is thus a variable on which $f_C$ depends.

It remains to count these edges **in $H$**. A row is partial if it meets both sides of the cut.

- With a full and an empty row, every surviving vertical path crosses the cut, giving at least $2b/3\ge K$ edges.
- If at least $K/2$ rows are partial, their cycles each contribute at least two horizontal edges.
- In the remaining case choose the side having no full row. It has at least $Kb/3$ vertices, all in $p<K/2$ partial rows, so $p\ge K/3$. Some row contains at least $Kb/(3p)>2b/3$ vertices of this side and another row is empty on this side. At least $2b/3-b/3$ of the occupied columns retain their vertical paths to the empty row. Adding the horizontal crossings gives at least $2K/3+b/3>K$.

Here $b\ge3K/2$ throughout. Thus $2r\ge K$ for this line of every refutation.

### Width at most $3b$

Work with the original raw clauses, leaving all internal edges free. Use binary resolution with clauses as sets, counting used axioms and allowing reuse without weakening. Resolving a positive AND unit with its two binary clauses gives its signed input units. Apply this to $Y_K$, $B_K$, the endpoint tree, then backward through validity and the row reductions. This derives $z_K=d$ bitwise and every checked $E_{t,i}$ as units.

Fix a vertex and any odd assignment to its four input IDs. Let $D$ contain the four literals false under the assignment. Propagating the assignment through its nine ANDs would force $\neg E_{t,i}$. We can record that propagation without assuming the assignment as axioms. For each gate in creation order derive its evaluated output literal joined to a subset of $D$. For a true gate start from the ternary clause, and for a false gate start from the binary clause of a false pin. Each pin literal in this clause is false under evaluation. Leave input literals in place and resolve earlier gate literals against their already derived evaluated signs. Throughout, each clause has at most three starting literals and four members of $D$. Resolving the final negative sign against the positive $E_{t,i}$ unit yields a subclause of $D$ at width at most 7. Such a subclause excludes that assignment, which suffices below.

Induct over rows. At $t=0$ we have the reset units for $z_0$. For $t>0$ we have, for each odd incoming word, a clause on $z_t=y_{t-1}$ falsified by that word. Fix an odd outgoing word $y_t$ and branch on all $z_t,x_t$. Each leaf falsifies a reset unit, a previous exclusion or a local exclusion, since otherwise the incoming word would be even and the vertex equations would force $y_t$ even.

Return a falsified clause at each leaf. At a branch, if one child clause omits the branch variable, return it unchanged. Otherwise the two clauses contain opposite signs of that variable, so resolve and return the resolvent. In either case the partial assignment already falsifies the returned clause. All lines at this stage use only the $3b$ IDs of $z_t,x_t,y_t$, with at most one sign per ID. At the root we get an exclusion on $y_t$ alone. Repeat for every odd word. At the last row the exclusion for $d$ resolves with the target units to the empty clause. The maximum width is at most $\max(7,3b)=3b$.

### Fixed frame optimum

Use the fixed $K+1$ chunks above with no support cap. Start with $I_0=\top$. At each cut $1\le j\le K$ express $v_j\Rightarrow\pi(z_j)=0$ as one clause per odd word $a$,
$$
\neg v_j\ \lor\ \bigvee_{i=0}^{b-1}[z_{j,i}\ne a_i].
$$
Each bracket is a single signed literal. These $2^{b-1}$ clauses use only IDs shared by $A_j$ and the remaining suffix. If $v_j=1$, validity requires $v_{j-1}=1$ and all row checks. Parity is preserved from the reset or the previous summary. Thus $I_{j-1}\land A_j\models I_j$. The terminal $Y_K$ contradicts $I_K$. Chaining from any cut gives suffix inconsistency and chaining from reset gives prefix entailment.

To see necessity, fix $v_j=1$ at any cut $1\le j<K$, in particular the first. One valid row can move from any word $a$ to any word $u$ of equal parity. Set $y=u$, start with $x_{b-1}=0$ and compute $x_i=x_{i-1}\oplus a_i\oplus u_i$ for $i=0,\ldots,b-2$. The last equation holds because $\pi(a)=\pi(u)$. A word can also be repeated with $x=0^b$.

Every even $z_j$ extends through the prefix by routing from reset in the first row and repeating. Every odd $z_j$ extends through the suffix by routing to $d$ in the next row and repeating until $K$. Set earlier enables low and the terminal enable high, and evaluate all gates, including the unused final update. At $K=2$ each side needs exactly one checked row.

Every compatible sequence has prefix entailment by induction and suffix inconsistency at each cut. Since $(v_j,z_j)$ is the whole interface, each such summary, and even each single-cut interpolant, restricts to exactly even parity on $z_j$. Any clause false at an odd point must mention all $b$ bits, since flipping an omitted bit would yield a falsified even point. One clause excludes at most one odd point. Restriction cannot increase the clause count. Thus $\mu_j=2^{b-1}$ for $1\le j<K$ and $c^*_{\mathcal A}=2^{b-1}$.

## C20 · Comparison with Rings

Since $\lceil K/2\rceil>5$ for $K\ge11$, the lower bound here exceeds
the [Rings upper bound](rings-proof.md) throughout that range.
