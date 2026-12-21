# C28 · Distributed Gates · Structural proof

[Kripke structure and BMC translation](distributed-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum strong 2-CNF backdoor has size $(32K+23)(K+1)+1$. Maximum occurrence degree is 11.

## Proof

### C28

Fix an integer $K\ge2$, $N=32K$ and $T=K+1$.

**Trace and counts.** All $N$ product gates have distinct nonconstant pins. Their inverted outputs enter a full binary reduction with $N-1$ ANDs, since each pairing consumes two terms and returns one. Carries add no gates. Each of the 22 XORs uses three ANDs
$$
P=u\land\neg v,\qquad Q=\neg u\land v,\qquad R=\neg P\land\neg Q
$$
and returns $\neg R$. Each fold starts with distinct IDs and then combines a new gate with a fresh operand of that fold. Add the validity update, inner predicate and enable gate. Their pins are also distinct and nonconstant. Thus no simplification fires and $g=N+(N-1)+66+3=2N+68$ ANDs survive. The output and updates reach all inputs and gates. Each AND contributes exactly the three clauses above, forcing its truth table even for signed pins.

There are $N+13$ fresh inputs per frame. Only the initial frame receives 13 latch IDs and the 13 reset units. All later latch reads use the preceding frame's $t,x_1,\ldots,x_{11},a'$ directly. These 13 distinct IDs are read in the next chunk, then replaced by fresh ones, so exactly 13 cross each cut. Each frame, including the terminal one, adds its own inputs, gates, two constant IDs, two constant units and one signed query unit. The contribution is $(N+13+g+2,3g+3,7g+3)$, giving the displayed counts for either polarity. The primal and incidence orders are $\Theta(K^2)$.

The positive endpoint requires $a_K=1$, forcing even parity of $x_{K-1}$. Permuting the stored copy $z_K$ leaves that parity unchanged, contradicting the main query. For the control, zero side inputs yield $t=1$. Setting $x_1=1$ and all other free word bits zero preserves validity, and enabling only at $K$ satisfies the query units. The terminal updates extend this assignment without another query.

**Core cost.** Write $\beta_2$ for minimum strong 2-CNF backdoor size under restriction alone. This equals the minimum number of IDs hitting every ternary. A hit satisfies or shortens its clause on every branch. An unhit ternary survives intact, even if a different clause becomes empty. No propagation occurs in this test.

In the parity, validity and output logic, the $22T$ triples $\{P,Q,R\}$ and $T$ triples $\{Y,e,B\}$ are disjoint. For the first XOR of each natural fold and the first XOR of the reset stored fold, the three triples $\{P,u,v\},\{Q,u,v\},\{R,P,Q\}$ have empty common intersection. Each requires a second hit beyond the one counted for $\{R,P,Q\}$. Their operand pairs $(t,x_1)$ in each frame and reset $(z_0,z_2)$ are mutually disjoint and avoid every counted triple. Hence $b_0\ge 23T+T+1$.

Select every $R$, every $Y$, every $t$ and reset $z_0$. The first XOR in each fold has a selected operand, since later stored folds start with the preceding $t$. Every subsequent XOR has the previous $R$ as a signed operand. The final $R$ of each fold hits the validity or inner predicate triple. The output triple contains $Y$. Thus $b_0=24T+1$, with all reduction roots already selected.

**Side cost.** In a single frame omit the reduction root triple. The remaining $2N-2$ triples consist of $N$ products and $N-2$ reduction gates. All their IDs are private to this frame and absent from the core. Each ID occurs in at most two of these triples, either consecutive products sharing a $y_i$ or a gate and its parent sharing the child's output. Hence $N-1$ extra hits per frame are necessary.

For equality form the finite graph $H$ with those triples as vertices, joining two when they share an ID. It is the reduction tree with its root removed, plus the path $p_0,\ldots,p_{N-1}$ through the product leaves. The two remaining trees each contain at least two leaves, since the first pairing round has no carry and later carries retain whole subtrees. Their roots have degree two, as do the two path endpoints. Every other vertex has degree three.

The path connects both trees. No tree edge is a bridge, since leaves on either side of that edge are joined by the path. If a path edge were a bridge, the two path segments would have to be the two trees' leaf sets. The tree containing $p_0$ would then contain a prefix in increasing index order of size between 2 and $N-2$. Its leaf set is also a prefix in even-then-odd order, since every adjacent pairing merges consecutive blocks. To contain $p_1$ it must contain every even leaf, including $p_{N-2}$. This forces at least $N-1$ leaves in increasing index order, a contradiction.

[Tutte's perfect matching theorem, Math 155, Lecture 33, Theorem 1, p. 1, 2011-11-29](https://www.math.ias.edu/~lurie/155notes/lecture34.pdf#page=1) requires that deleting any vertex set $U$ leave at most $\lvert U\rvert$ odd-order components.

**C28 continued.** Write $o$ for the number of odd components of $H-U$. Each such component $D$ is proper since $H$ has even order. Its edge boundary has size at least two by connectivity and absence of bridges. Let $d(D)$ count its degree-two vertices in $H$. Then
$$
\lvert\partial D\rvert+d(D)=3\lvert D\rvert-2\lvert E(H[D])\rvert
$$
is odd, hence at least three. All boundary edges go to $U$ and there are just four degree-two vertices. Summing gives $3o\le3\lvert U\rvert+4$. Since $o\equiv\lvert V(H)\rvert-\lvert U\rvert\equiv\lvert U\rvert\pmod 2$, this implies $o\le\lvert U\rvert$. Tutte's theorem supplies a perfect matching. Taking the shared ID of each matched pair hits every remaining triple in $N-1$ choices. Together with the core selection this gives
$$
\boxed{\beta_2=24T+1+(N-1)T=(32K+23)(K+1)+1.}
$$

**Occurrence degrees.** Each AND head contributes three occurrences, each pin two and each unit one. The nonterminal $t$ has degree 11 from its head and two pins in each of two folds. Other word inputs have at most four pins. Validity and intermediate XOR outputs have at most two, and the query output has only its head and unit. Reset IDs have a unit and at most two pins. Thus the maximum is 11. Per frame the $N-1$ interior $y_i$ have degree four and the $2N-2$ nonroot side outputs have degree five. Only $O(T)$ other IDs remain in the whole formula. The limiting masses are therefore $1/3$ at four and $2/3$ at five. Bounded degrees give limiting mean $14/3$, variance $2/9$ and population coefficient of variation $\sqrt 2/14$.

## C31 · Comparison with Shared

The exact minimum exceeds the [Shared upper bound](shared-proof.md)
by $10K(K+1)$. Thus the gap is at least this large.
