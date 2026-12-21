# C26 · Support

Balanced and Concentrated Groups separate the minimum proofdoor parameter $s$ even though every backward dependency can be empty. Rings and Cylinder separate it even when the last summary consists of one clause. On Cylinder that one clause can require exponentially many earlier clauses.

## What $s$ measures

Use the raw main formulas for every integer $K\ge2$. Fix $\mathcal A$ with $k=K+1$ complete frames, including the terminal update. Keep the first enabled hit at $K$, signed latch substitution and resets in $A_1$. Use CNF summaries on shared IDs alone, with no fresh variables.

> [!definition] Fixed-partition optima
> For a valid sequence $I_1,\ldots,I_K$, choose for each $D\in I_j$, $2\le j\le K$, a set $S(D)\subseteq I_{j-1}$ such that $A_j\land S(D)\models D$. Let $d$ be the maximum size of these sets, taking zero for an empty maximum. Minimize $\max(d,\#I_K)$ over all such sequences and choices to obtain $s^*_{\mathcal A}$. Minimize $d$ alone to obtain $d^*_{\mathcal A}$. Neither optimization caps $c$ or $w$.

**From paper.** [Singh et al., v4, Definitions 6–7](https://arxiv.org/html/2603.26286v4) impose the backward condition in item 2 and the last-summary condition in item 3. The two minima above are project quantities. We fix the chunks and permit any sufficient incidence pathwidth bound.

## C26 · Cost of the last summary

For any such partition, with the project's cut and sequential optima,
$$
\mu_K\ \le\ s^*_{\mathcal A}\ \le\ c^*_{\mathcal A}.
$$
Inducting on the local implications gives $A_1\land\cdots\land A_K\models I_K$. Since $I_K\land A_{K+1}$ is inconsistent, $I_K$ is a separator at cut $K$, so $\mu_K\le\#I_K\le s$. Conversely take a sequence attaining $c^*_{\mathcal A}$. Choosing $S(D)=I_{j-1}$ works by the local implication, and both these sets and the last summary have at most $c^*_{\mathcal A}$ clauses.

C14 and C15 give equality of the two outer quantities on each Groups main. C19 gives the matching claim and gap.

To see why the backward cost vanishes, write $E(z)$ for even parity in each group. In the raw clauses of $A_K$, $z_K=x_{K-1}$ by aliasing and $v_K=v_{K-1}\land E(x_{K-1})$ by the update gates. Thus $A_K$ alone implies $J=\neg v_K\lor E(z_K)$. The terminal output unit forces $v_K\land\neg E(z_K)$. Take $I_j=\top$ for $j<K$ and $I_K=J$ in CNF, guarding one clause excluding each odd pattern in each group by $\neg v_K$. All its IDs occur on both sides. Every earlier suffix contains the inconsistent last two chunks, so each empty CNF works. Every last clause follows from $A_K$ alone. Thus $d=0$ simultaneously with the optimal $c$ and $s$.

## C26b · Cost of one backward step

### Raw transition

Let $b=3\max(2,\lceil K/2\rceil)$ and use cycles of length $r=3$ on Rings and $r=b$ on Cylinder. Write $p(i)$ for the previous column on the same cycle and $a=10^{b-1}$ for the target.

Reset $(v,z)=(1,0^b)$. Fresh inputs $x,y,e$ give horizontal edges, the outgoing word and the enable. Each AND $g$ with signed pins $u,w'$ has clauses $(g\lor\neg u\lor\neg w'),(\neg g\lor u),(\neg g\lor w')$, so gate evaluation is forced. Each XOR complements the AND of the negations of the two mismatch products. The four pins of each parity fold are distinct since $r\ge3$. The folds, reductions and output have distinct, nonconstant operands at every AND. The output and next-state traversal includes all gates. Hence in every full frame
$$
\begin{aligned}
z'&=y,\\
v'&=v\land\bigwedge_i [x_{p(i)}\oplus x_i=z_i\oplus y_i],\\
Y&=e\land v\land[z=a].
\end{aligned}
$$
There is no clock. The two fresh constant units constrain only their own IDs. Earlier output units are met by $e=0$. Each later latch aliases the previous $y$ or validity gate, with all other new IDs fresh. These $b+1$ IDs occur in both adjacent frames and no others cross the cut. The last unit forces $(v_K,z_K)=(1,a)$, and this assignment extends through the entire terminal chunk by taking $e_K=1$, choosing arbitrary terminal $x,y$ and evaluating the gates. No successor unit constrains the update.

**Routing.** With $v=1$, a transition $z\to y$ keeps $v'=1$ exactly when $z$ and $y$ have equal parity on each cycle, allowing a choice of $x$. Necessity follows by XORing the equations on each cycle. For sufficiency choose one horizontal edge freely, then use each succeeding equation to determine the next edge. Equality of parities makes the closing equation hold. Thus the prefix reaches only words even on the first cycle when valid. This proves UNSAT and makes
$$
D_0=\neg v_K\lor\bigvee_i[z_{K,i}\ne a_i]
$$
a one-clause last separator. The terminal chunk is satisfiable alone, so $\mu_K=1$.

### Upper bound

For $1\le j<K$ let $I_j$ say that if $v_j=1$, the first cycle has even parity. Guard one clause per odd pattern on those $r$ bits by $\neg v_j$. Put $I_K=\{D_0\}$. All variables used are shared by the current frame and suffix. Reset and routing prove the local implications, including the implication to $D_0$ since $a$ has odd first-cycle parity. The last summary contradicts the terminal unit via its gates. Chaining these implications gives suffix inconsistency at every cut. Taking the entire preceding summary as support gives $d,s\le 2^{r-1}$ and $c=2^{r-1}$.

### Lower bound for every sequence

Take any valid sequence. Some clause $D\in I_K$ must be false at $(1,a)$, since this assignment extends through $A_{K+1}$ and the final summary uses only the shared IDs. Take any support $S(D)\subseteq I_{K-1}$ satisfying $A_K\land S(D)\models D$. Fix $v_{K-1}=1$ and the bits outside the first cycle to zero. Let $u$ vary over the first $r$ bits of $z_{K-1}$.

- For even $u$, use zero words until the last transition of the prefix through $A_{K-1}$, then route from zero to $(u,0^{b-r})$. This works even at $K=2$. Each prefix output can be disabled. By prefix entailment every clause of $S(D)$ holds.
- For odd $u$, route from $(u,0^{b-r})$ to $a$ in $A_K$ with $e_{K-1}=0$. This keeps $v_K=1$ and falsifies $D$. Thus some clause of $S(D)$ must fail at this predecessor.

Consequently $S(D)$ under this restriction represents even parity. Any clause false on an odd word must mention all $r$ bits, since flipping an omitted bit would leave it false on an even word. Such a clause excludes at most one odd word. Hence $\lvert S(D)\rvert\ge 2^{r-1}$ for every choice of support, regardless of the sizes or forms of the other summaries. This uses $K\ge2$ so the backward condition applies to $I_K$.
