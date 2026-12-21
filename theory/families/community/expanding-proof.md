# C34 · Expanding Blocks · Structural proof

[Kripke structure and BMC translation](expanding-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** Maximum weighted modularity satisfies $Q^*\le 1-4/(15(K+1))$.

## Proof

### C34 · raw schema

**Export.** Fix an integer $K\ge2$ and the specified export. The $2N$ product gates feed eight trees with $N-8$ gates in total, followed by seven gates combining the rows. Each left fold has eleven XORs. For pins $u,v$ each XOR returns the negation of $\neg(u\land\neg v)\land\neg(\neg u\land v)$ at a cost of three ANDs. Validity, the inner predicate and enable add three gates. This gives $3N+68$ gates. No gate has constant pins or two pins on the same variable. All gates and all $N+28$ inputs reach a query or update.

The output-first traversal followed by updates emits each gate once. Its three clauses force the AND of the signed pins. The only reset units set $a=1,z=0$ initially. At every cut the next frame reads the previous validity update, $t$ and the eleven free data bits by positive alias. All 13 are distinct, each occurs on both sides, and none is carried further as the same ID. All other newly allocated IDs are fresh. With two fresh constant units and one signed query unit per frame, each frame adds $(N+28+g+2,3g+3,7g+3)$ for $g=3N+68$, beyond the 13 initial IDs and units. This yields the stated counts and growth, including the terminal updates.

**Semantics.** The final unit forces $a_K=1$, hence $E(x_{K-1})$. Since $z_K=x_{K-1}$, permuting the XOR inputs leaves the same even parity, contradicting the main query. On the control the proposed trace has $t=x_1=1$ and all other data bits zero. Validity persists, only the final enable is high, and the terminal gates extend the assignment.

**Weights.** One AND contributes $4/3$ from its head to each pin and $1/3$ between pins. Thus each head contributes $8/3$ and each pin $5/3$ to its own weighted degree. Total weight is $DT$ with $D=9N+204$. Every $v$ hub still appears on $16K$ pins, since every ordered pair occurs $2K$ times. All other head, pin and unit counts are unchanged under the correspondence by input name, gate construction order and frame of allocation. The control changes only a sign. This proves equality of the weighted and occurrence degree multisets, including the isolated constants.

#### An upper bound for every partition

Fix any partition $\mathcal P$ of all raw variables. Write $L$ for crossing weight and $v_U$ for the sum of weighted degrees in part $U$. Then
$$
1-Q(\mathcal P)=\frac{L}{DT}+\sum_U\left(\frac{v_U}{2DT}\right)^2.
$$
Splitting many products costs crossing weight. Keeping many intact forces the hubs, and thus much of the volume, into a few parts.

In frame $f$, call a product intact if $u_i,w_d,A_d,v_j,B_d$ all lie in one part. Let $e_f$ be the fraction split. The two gate triangles meet at $A_d$, so a split product splits at least one triangle, costing at least $4/3+1/3=5/3$. Contributions add even when pairs of variables recur. Thus $L\ge(5N/3)\sum_f e_f$.

Within this frame let $z_U$ be the number of intact products in $U$ divided by $N$. Let $\alpha_U,\beta_U$ be the fractions of the eight $u$ and eight $v$ hubs in $U$ respectively. Uniform multiplicity gives $z_U\le\alpha_U\beta_U$. By Cauchy–Schwarz, $\sum_U\sqrt{z_U}\le1$. Two further applications give
$$
\left(\sum_U z_U\right)^2
\le\left(\sum_U\sqrt{z_U}\right)\sum_U z_U^{3/2}
\le\sqrt{\left(\sum_U z_U\right)\left(\sum_U z_U^2\right)}.
$$
Hence $\sum_U z_U^2\ge(1-e_f)^3$, also when no product is intact.

Restore the frame index $z_{fU}$. Each intact product contributes six internal units of edge weight, so $v_U/2\ge6N\sum_f z_{fU}$. Squaring and discarding nonnegative cross terms covers even parts spanning multiple frames. Since $D\le10N$ and $T\ge3$,
$$
T(1-Q(\mathcal P))\ge
\frac1T\sum_f\left[\frac{5NT}{3D}e_f+
\left(\frac{6N}{D}\right)^2(1-e_f)^3\right]
\ge\frac1T\sum_f\left[\frac{e_f}{2}+\frac9{25}(1-e_f)^3\right].
$$
The last summand is convex on $[0,1]$. Its tangent at $1/3$ is $4/15+e_f/50$, proving the bound for every partition and therefore for an optimizer.

## C35 · Comparison with Modular

Subtracting the Expanding upper bound from the [Modular lower bound](modular-proof.md)
gives $4/(15T)-11/(64T)=91/(960T)$. The actual difference is strictly larger.
