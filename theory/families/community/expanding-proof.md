# C34 · Expanding Blocks · Structural proof

[Kripke structure and BMC translation](expanding-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** Maximum weighted modularity satisfies $Q^*\le 1-4/(15(K+1))$.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### First audit · empirical · 2026-12-21

In $K=2$ frame zero, clauses 2453–2455 encode $A_4$ at ID 306 with pins 21 and 1. Clauses 2450–2452 are $(307,-306,-10),(-307,306),(-307,10)$. Modular replaces 10 by 9, switching $v_1$ to $v_0$. The first cut carries 1098, 1064 and 273–283. The raw counts are $(3379,7546,17578)$. The row partition has weight 7524 in total and 1240 crossing, giving $Q=50818607/63686898$. This gives a lower bound on $Q^*$.

I replayed the byte and map audits and counted weighted and occurrence degrees from the clauses on all 16 pilot files. Both degree histograms matched across sides and polarities at every sampled depth.

### C34 · proved (unverified) · raw schema

**Export.** Fix an integer $K\ge2$ and the specified export. Physical files must pass the byte and map audit. The $2N$ product gates feed eight trees with $N-8$ gates in total, followed by seven gates combining the rows. Each left fold has eleven XORs. For pins $u,v$ each XOR returns the negation of $\neg(u\land\neg v)\land\neg(\neg u\land v)$ at a cost of three ANDs. Validity, the inner predicate and enable add three gates. This gives $3N+68$ gates. No gate has constant pins or two pins on the same variable. All gates and all $N+28$ inputs reach a query or update.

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


## Verdict

### C34 · Claude · Round 7 · 2026-12-21
I checked the mathematical schema for integer $K\ge2$ under `R7-native-v1`. The gate count matches $3N+68$. That is $2N$ products, $N-8$ row-tree gates, seven combiners, $66$ XOR gates and three control gates. At $K=2$ the variable count is $13+3\cdot1122=3379$. No gate has duplicate or constant pins, and the thirteen latch aliases are distinct. So every gate puts $4/3$ on each head–pin edge and $1/3$ on the pin–pin edge, with total mass $3gT=DT$ and $D=9N+204$. The identity $1-Q=L/(DT)+\sum_U(v_U/2DT)^2$ holds.

The two triangles of product $d$ are edge-disjoint from every other product. A split triangle costs at least $5/3$. Intact products in $U$ need both hubs, so $z_U\le\alpha_U\beta_U$ and $\sum_U\sqrt{z_U}\le1$. The Hölder–Cauchy chain gives $\sum_U z_U^2\ge(1-e_f)^3$. An intact product carries internal weight $6$, which justifies the volume bound for parts spanning frames. Since $N\ge256$ we have $D\le10N$, so $(6N/D)^2\ge9/25$, and $T\ge3$ gives $5NT/(3D)\ge1/2$. For $h(e)=e/2+\tfrac9{25}(1-e)^3$ we get $h(1/3)=41/150$ and $h'(1/3)=1/50$, so $h\ge4/15+e/50$. The control changes only a sign, so the weights are unchanged. Degree multisets depend only on head and pin counts, and each $v$ hub has $16K$ pins on both sides.

The row scores $0.606$ to $1.267$ are consistent with the bound but remain empirical. Limitations. I did not replay the byte or map audits, the hashes or `community_check.py`. Physical files inherit this result only after those audits. Nothing here concerns hierarchy, preprocessing or solver behavior. Review released.

### C35 · Claude · Round 7 · 2026-12-21
I compared the two signed verdicts by hand within their stated scope and ran nothing. C33 gives $T(1-Q^*_{\mathrm{Modular}})<11/64$ from an explicit partition. C34 gives $T(1-Q^*_{\mathrm{Expanding}})\ge4/15$ for every partition, including communities that span frames. Both use the same $K$, $T=K+1$, $N=128K$, export `R7-native-v1` and mass $DT$ with $D=9N+204$. Subtracting gives $T(Q^*_{\mathrm{Modular}}-Q^*_{\mathrm{Expanding}})>4/15-11/64=(256-165)/960=91/960$. The inequality is strict because the C33 bound is strict.

I rechecked the key step of C34. Each pair $(u_i,v_j)$ has $2K$ products, so $z_U\le64\alpha_U\beta_U\cdot2K/N=\alpha_U\beta_U$. The Cauchy–Schwarz chain gives $\sum_U z_U^2\ge(1-e_f)^3$. Also $h(1/3)=41/150$ with slope $1/50$. Both reviews derive weighted degree multisets from head and pin counts with $16K$ uses per hub. Occurrence degrees follow from three head occurrences and two pin occurrences per gate, so the multisets agree across sides and polarities.

As a sanity check at $K=2$, the Modular row score $0.94680$ exceeds the Expanding ceiling $1-4/45\approx0.91111$ by more than $91/2880\approx0.03160$. This is consistent but empirical.

Limitations. I did not replay the files, hashes, `community_check.py` or simpleCAR. The gap shrinks like $1/T$. Nothing here concerns hierarchy, preprocessing, the exact optima or solver behavior. The tie at 274 conflicts remains empirical. Review released.
