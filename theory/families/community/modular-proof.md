# C33 · Modular Blocks · Structural proof

[Kripke structure and BMC translation](modular-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** Maximum weighted modularity satisfies $Q^*>1-11/(64(K+1))$.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### First audit · empirical · 2026-12-21

In `modular-k2` the first product uses $A_0=298$ and $B_0=299$. The one-based clause numbers 2486 and 2483 start their triples with $(298,-17,-1)$ and $(299,-298,-9)$. The first gate joining two rows starts at 1916 with $(1058,-487,-392)$. All three variables belong to different parts of the proposed partition. In frame one the ternaries at 2597 and 2594 are $(1171,274,-1064)$ and $(1170,-274,1064)$. They read $z_2,z_0$ via the previous $x_2,t$. Here both pins belong to the same earlier part.

The partition record gives mass $7524$, crossing weight $120$ and $Q=60298847/63686898$ at this depth. Replaying the byte and map audit and summing weights directly over variable pairs in each clause reproduced the formulas below on both polarities at all four sampled depths.

### C33 · proved (unverified) · Prover · 2026-12-21

Use the specified raw export for every integer $K\ge2$. A physical file requires the corresponding byte and map audit. The constructor's proposed counts hold, and both polarities satisfy
$$
T(1-Q^*)<\frac{11}{64}<0.21.
$$
It suffices to exhibit one partition with this score. We count the cost of crossing between rows and the cost of crossing between frames separately.

**Export.** Each row has $2N/8$ product gates and $N/8-1$ row reduction gates. Each pairing reduces the list length by one, including under odd carries. The final reduction costs seven more gates. Each XOR uses $p=u\land\neg v$, $q=\neg u\land v$, $r=\neg p\land\neg q$ and returns $\neg r$. The two folds use $22\cdot3$ gates. The validity update, bad predicate and enable add three. This gives $g=3N+68$. There are $N+16+11+1=N+28$ inputs. All pins have distinct nonconstant underlying IDs within each gate, so the builder's shortcuts never apply.

The output and latch updates reach all gates. The preorder traversal in `native._derive` visits each gate once, in every frame including $K$. Its three clauses force the output to be the conjunction of its signed pins. The first frame adds the 13 reset units and IDs. Later latches reuse the previous $a',t,x_1,\ldots,x_{11}$, all positive. These 13 IDs occur on both sides of the cut. They are distinct, and none is passed onward unchanged to a third frame. All other IDs are fresh, including the two constants per frame. Their two units and the signed query unit give three extra clauses and literals per frame. Substituting $g$ into the per-frame increment $(N+28+g+2,3g+3,7g+3)$ proves the displayed counts and $h_i=13$. The same argument applies to the second-hub rewiring.

The endpoint requires $a_K=1$, hence even parity on $x$ in frame $K-1$. The stored word at $K$ is exactly that word, contradicting the main's odd test. In the control, all side inputs zero give $t=1$. Pairing this bit with $x_1=1$ and all other bits zero preserves validity. Enabling only at $K$ satisfies every query unit. All terminal gates extend by evaluation.

**Weights and degrees.** In the weighted VIG, each AND contributes $4/3$ to each output–pin pair and $1/3$ to the pin pair, for total weight three. Contributions add even for repeated pairs. Thus the total mass is $DT$ with $D=3g=9N+204$. An output contributes $8/3$ to its own weighted degree, each pin contributes $5/3$ to its variable's weighted degree, and units contribute zero. Changing $v_i$ to $v_j$ still uses each $v$ hub exactly $16K$ times per frame. Matching by frame and local input or gate name preserves all head and pin counts, including later reads through aliases. This proves equality of weighted degree multisets, including the two isolated constants per frame. Occurrence degrees also match since each head occurs three times, each pin twice and all unit supports correspond.

**Partition.** For each frame make eight parts, one for each row's hubs, private inputs, products and row reduction gates. Put the seven final reduction gates and all remaining fresh IDs into that frame's core part. Keep reset IDs in frame zero and each reused ID in its birth frame.

- The four gates joining pairs of row roots have both pins and output in three different parts. Their entire weight crosses, giving $12$ per frame. The remaining three reduction gates are internal to the core.
- Each later frame reads the preceding core's IDs. The first stored XOR has two product gates with both pins in the preceding core, so only their output–pin edges cross, adding $2(8/3)$. The other ten stored XORs each read one old bit in two products. Validity is read twice, once for its update and once for the bad predicate. Each of these 22 gates has one old pin and contributes $5/3$ across the boundary. Thus each boundary costs $42$. Frame zero reads its own resets and there is no read after frame $K$.

The total crossing weight is $C_{\rm cut}=12T+42K$. Write $b_U$ for half the sum of weighted degrees in part $U$. Each row has internal mass $9N/8-3$ and one external pin of degree $5/3$. Its half-volume is
$$
x=9N/8-13/6,\qquad H=D-8x=664/3.
$$
To obtain core half-volumes, first count each gate's degree contributions in its frame, temporarily crediting latch reads to the local core. This gives $H$ per frame after subtracting the eight rows. At each boundary transfer $d=26(5/3)/2=65/3$ back to the preceding core, once for each of the 26 pin uses in total. Interior transfers cancel. The first and last cores have half-volumes $H+d$ and $H-d$, respectively.

**Score.** The internal weights sum to $DT-C_{\rm cut}$. For this partition $\mathcal P$ the modularity formula therefore gives
$$
\begin{aligned}
T(1-Q(\mathcal P))
&=\frac{C_{\rm cut}}{D}+\frac{8x^2+H^2+2d^2/T}{D^2}\\
&=\frac{11}{64}+\frac{39/16-H/4}{D}
  +\frac{9H^2/8+2d^2/T}{D^2}.
\end{aligned}
$$
Here $C_{\rm cut}=54K+12=3D/64+39/16$ and $8x=D-H$. The middle numerator is below $-52$. The last numerator is below $56{,}000$ since $T\ge3$. As $D\ge2508$, the two terms sum to a negative number. Maximizing over partitions can only decrease the deficit.


## Verdict

### C33 · Claude · Round 7 · 2026-12-21
I checked the argument by hand against the supplied blocks.py, gates.py, the AIG class and the native schema. I ran nothing. Gate inventory is $8(3N/8-1)+7+66+3=3N+68$. No shortcut in and_ applies and nothing is hashed. With $a=N+28$ this gives $(n,m,\ell)=(13,13,13)+T(4N+98,9N+207,21N+479)$, which equals $(3379,7546,17578)$ at $K=2$. Both latches and the $13$ aliases come from the schema, so $h_i=13$. UNSAT follows because $a_K=1$ forces even $x$ at $K-1$, and that word is $z_K$. The control witness also checks, since $t=1$ and $x_1=1$ keep even parity. Each AND gives pair weights $4/3,4/3,1/3$, so $D=9N+204$. Per frame, four root-joining gates cut $12$. At each boundary, the two $(z_0,z_2)$ products cut $16/3$ and $22$ one-old-pin gates cut $110/3$, for a total of $42$. Then $C_{\rm cut}=54K+12$, which matches $120$ at $K=2$. Also $x=9N/8-13/6$, $H=664/3$ and $d=65/3$. The modularity expansion is exact, and it reproduces $0.159596$ at $K=2$. The correction term is negative because $D>1048$. Polarities differ only in one sign, so the VIG is identical. The weighted degree multisets also match, because each hub has $16K$ pin uses.
Limitations. I did not replay the files, the hashes or the simpleCAR binary. For physical files this result applies only after their audits pass. Solver counts remain empirical. The bound is a lower bound on $Q^*$ only. It says nothing about C35 or the true optimum.
