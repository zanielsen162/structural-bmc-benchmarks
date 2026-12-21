# C8 · Parity Path · Structural proof

[Kripke structure and BMC translation](parity-path-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** Treewidth is at most 13. Primal and incidence pathwidth are at most 18 and 19 respectively. Each temporal cut shares 10 IDs.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### Round 2 · Prover · 2026-12-20

Fix integers $b\ge3,K\ge2$. Use `R2-native-v1` from models.py, with `sat_control` false or true, and native.py (`simplecar -bmc -k K -cnf ./ model.aig`, ProofDoorTools `be608d0db48731cb430fe16e3150645671185472`). The claims concern the raw clause map below. A physical export must pass `native.audit`, including binary AIG and bytewise CNF checks.

> Example · First audit · empirical
> At $b=3,K=2$ both polarities gave $(n,m,\ell)=(385,1027,2371)$. Units 1–10 were $(-12,-13,-14,-15,-16,-17,18,-19,-20,-21)$. AND clauses 11–346, 350–685 and 689–1024 were followed respectively by units $(134,-135,-23)$, $(259,-260,-136)$ and $(384,-385,261)$. The signed states at $t=1,2$ were $(134,-22,133,-26,-29,-32,114,7,8,9)$ and $(259,-138,140,-159,-163,-167,171,211,207,203)$. Gate 130 reads $-129$ on the main instance and $129$ on the control.
>
> At $K=3$ both gave $(510,1366,3158)$. The second append compares IDs $7,8,9$ to its first triple. In the constructor's example $101$ has even parity and $001$ odd, so the bridge fails. I evaluated all gates and raw clauses over all append data, fixing close only at $K-1$, enable only at $K$ and other data to zero. The main queries accepted no choices. The controls accepted $128$ of $512$ at $K=2$ and $8192$ of $262144$ at $K=3$, exactly the constant-parity choices.

### Raw clauses and semantics

**Proved (unverified)** throughout this argument and the two decompositions. Number the input triples in order, then $c,e$, then the ten latches in the constructor's order. Write $Q_{=}(u,y)=\neg D(u,y)$ for the positive output of the last AND of the five XORs above. Each XOR returns the complement of its third gate. The following local IDs use $b=3$. Repeat the later block as needed and renumber for larger $b$.

| IDs | ANDs in creation order |
| --- | --- |
| 22–23 | $D_c=\neg d\land\neg c$, $Y=e\land h$ |
| 24–32 | For each coordinate $a$, $A_a=s\land f_a$, $U_a=\neg s\land x_{0,a}$, $F_a=\neg A_a\land\neg U_a$ |
| 33–63 | $q_1=Q_{=}(x_0,x_1)$, $r_1=Q_{=}(x_0,\rho(x_1))$, $H_1=q_1\land r_1$ |
| 64–95 | $q_j=Q_{=}(x_{j-1},x_j)$, $M_j=H_{j-1}\land q_j$, $r_j=Q_{=}(x_{j-1},\rho(x_j))$, $H_j=M_j\land r_j$ |
| 96–114 | $B=Q_{=}(z,x_0)$, $R=s\land\neg B$, $P=H_{b-1}\land\neg R$, $N=\neg c\land\neg P$, $V=v\land\neg N$ |
| 115–133 | $C_0=Q_{=}(f,z)$, $W=v\land\neg C_0$ (control $v\land C_0$), $I=c\land\neg d$, $J=s\land W$, $G=I\land J$ |

The initial true prefix drops out. The bridge has one comparator. Every remaining AND has distinct nonconstant pins and feeds an update or $Y$. There is no counter. Thus $g=31+32(b-2)+49=32b+16$.

**Clause map.** See `native._derive`, AigerModel.cpp lines 27–169, 206–235, 311–325 and BMC.cpp lines 58–145. Give true $\tau$ and false $\phi$ the next two local IDs after the gates. Frame 0 uses local IDs and starts with one reset unit per latch, positive only for $v$. At $t>0$ substitute the previous frame's signed literals
$$
(s,d,h,f,v,z)_t=(\tau,\neg D_c,G,\neg F,V,x_{b-1})_{t-1}.
$$
Negation flips the mapped sign. Every other ID is fresh in that frame, allocated in first-use order. There are no latch equalities.

Chunk $A_{t+1}$ owns frame $t$ for $0\le t\le K$. Visit $Y$ then updates in latch order, taking ANDs once in preorder with larger unsigned AIGER literal first. For $a=l\land u$ emit $(a,\neg l,\neg u),(\neg a,l),(\neg a,u)$ after substitution. End each frame with $(\tau),(\neg\phi)$ and $(\neg Y)$ before $K$ or $(Y)$ at $K$. This includes all terminal update gates without another state block. The three clauses enforce exactly the AND, so resets and topological evaluation uniquely extend every input trace before imposing the query units.

**Query.** The first enabled hit must occur at $K$. Earlier enables are free subject to $\neg Y_t$. Since $Y_K$ forces $G_{K-1}$, we need $c_{K-1}=v_{K-1}=W_{K-1}=1$ and $d_{K-1}=0$. As $d'=d\lor c$, all preceding steps append. Validity then requires every horizontal check and every bridge after the first append, since $s_0=0$ and $s'=1$.

Write $\pi(u)=u_0\oplus u_1\oplus u_2$. Reordering XOR gives $D(u,y)=\pi(u)\oplus\pi(y)$, unchanged by rotating $y$. Thus all $(K-1)b$ vertices have one parity along the path, including the single segment at $K=2$. The mux stores the first triple and $z$ the last. Equal endpoint parity contradicts $W=1$ on the main instance. For the control use all zero data, close only at $K-1$ and enable only at $K$. Then $C_0=1$ at close and every query unit holds.

**Counts and cuts.** Every input occurs. Each of $T=K+1$ frames has $3b+2$ inputs, $g$ gates, two constants, seven literals in three clauses per AND and three units. Add ten initial latches and their units to obtain
$$
n=10+T(35b+20),\quad m=10+T(96b+51),\quad\ell=10+T(224b+115).
$$
All three counts are $\Theta(Kb)$. At cut $1\le i\le K$ exactly the ten absolute IDs in the substitution for $t=i$ cross. They occur on the left in the true unit, gate definitions and last comparison. On the right each latch is a gate pin, including $h$ at $Y$ and $s$ at the mux. These IDs are distinct and fresh at $i-1$, so no older ID crosses. Thus $h_i=10$, including one constant.

### Primal treewidth

Ignore signs. Each gate contributes a triangle. Attach the $Y_{t+1}$ triangle at $G_t$ for $t<K$, and cover the true unit of frame $t$ at $s_{t+1}$. The initial output triangle, all false IDs and $\tau_K$ are separate components. Every reset and query unit can use a bag containing its variable. This rearranges bags only.

Split each frame into horizontal blocks and a core with the remaining 48 triangles. Complete these boundaries to cliques on both incident pieces, expanding triples into individual IDs.

- After block $j$, use $\{x_0,x_j,H_j\}$ up to the next block or core.
- At the core entrance and exit use $\{d,f,v,z\}$ and $\{D_c,F,V,x_{b-1}\}$. The exit equals the next entrance under substitution.

Every later block renames $x_0,x_{j-1},x_j,H_{j-1}$ to IDs 1–3, 4–6, 7–9, 63 respectively. In the core 7–9 and 95 denote $x_{b-1}$ and $H_{b-1}$. This preserves each piece's triangles and boundary cliques for every $b\ge3$.

Here is a finite fill check. In the table $L(a)$ lists $a+3i,a+3i+1$ for $i=0,\ldots,4$ in order. Remove each listed ID, first making all its remaining neighbors adjacent. Count those neighbors just before removal.

| Piece | Order in normalized IDs | Maximum (first at ID) |
| --- | --- | --- |
| First | $L(33),L(48)$, 35 38 41 50 53 56 47 62 1–6 44 59 63 | 8 (1) |
| Later | $L(64),L(80)$, 66 69 72 79 82 85 88 75 91 78 94 1–9 63 95 | 10 (1) |
| Core | 133 131 $L(96),L(115)$, 24 25 27 28 30 31 98 104 111 113 117 120 123 130 101 132 126 110 129 13 107 10 18 15 16 19 20 21 112 12 17 1–3 7–9 22 26 29 32 95 114 | 13 (19) |

Bag each removed vertex with its remaining neighbors. Build the tree in reverse order. Among these neighbors the earliest one removed has a bag containing the whole neighbor clique. Attach the new bag there, or anywhere if the clique is empty. This covers all edges and preserves connected occurrences. Each boundary lies in the bag of its first removed vertex. Join those bags along the horizontal chain into the core and between consecutive cores. Internal triples and prefixes meet across their shared boundary, $x_0$ travels the entire chain, and the last triple reaches the next core through the exit. All other repetitions are internal or handled by the output and unit placements above. Attach separate components arbitrarily. Maximum bag size 14 gives $\operatorname{tw}(P)\le13$.

### Whole-formula pathwidth

List the entrance, triangles and exit in this order, keeping each ID from first through last appearance. For a direct count at position $i$, intersect the union through $i$ with the union from $i$ onward.

| Order within a frame | Maximum bag sizes by group |
| --- | --- |
| Entrance, 115–133, next output if present, 22 | 8, 13, 13, 11 |
| 24–32, 96–111 | 15, 15 |
| 33–63, each copy of 64–95 | 18, 19 |
| 112–114, exit | 12, 8 |

The next output adds $G_t,e_{t+1},Y_{t+1}$ to $c,s,d,f,v,z$ across that gap. During the horizontal scan $c,v,D_c,F,R$ persist (seven IDs). Each later block starts with the preceding triple and prefix and leaves the new triple and prefix. Hence the count for 64–95 repeats even in the last block. Concatenate at identical exits and entrances. Prepend singleton components and the initial output triangle. This gives $\operatorname{pw}(P)\le18$. For each clause occurrence insert a separate copy of a covering bag with just its fresh clause vertex added. This covers all incidence edges while preserving the variable intervals, so $\operatorname{pw}(H)\le19$.


## Verdict

### C8 · Claude · Round 2 · 2026-12-20

**Verified** on the raw `R2-native-v1` Parity Path clause sequence from `native._derive`, which every export passing `native.audit` reproduces byte for byte. This covers both polarities and all $b\ge3,K\ge2$.

**Semantics.** Each three-gate XOR is exact, so $D(u,y)=\pi(u)\oplus\pi(y)$ and the rotated check only repeats the parity test. $Y_K$ forces $G_{K-1}$. Hence $c_t=0$ for $t<K-1$, $P_t=1$ for $t\le K-2$ and every bridge for $1\le t\le K-2$ must hold. Then $f_{K-1}=x_{0,0}$ and $z_{K-1}=x_{b-1,K-2}$ share parity, which contradicts $D(f,z)=1$. The all-zero trace with $c$ only at $K-1$ and $e$ only at $K$ satisfies the flipped control.

**Counts.** I recounted $g=2+9+31+32(b-2)+19+19=32b+16$. No `and_` collapses, because every pin is a distinct input, latch or gate. The formulas give $(385,1027,2371)$ at $b=3,K=2$, matching the packet header. Frame $t\ge1$ reuses only the ten distinct aliases $(\tau,\neg D_c,G,\neg F,V,x_{b-1})_{t-1}$. Each alias occurs on both sides of its cut, so $h_i=10$.

**Widths.** The piece tree is valid, and every vertex shared by two pieces lies in each separating boundary. I replayed the three normalized elimination orders by hand. The maxima were $8$, $10$ and $12$. The core peak fell at IDs 16 and 19, below the stated 13, and this does not affect the bound. For the path order I recomputed the peak bags. They have size $18$ at triangle 41 and $19$ at triangle 72, which is seven persistent IDs, two triples, the prefix and five live gates. One bag copy per clause occurrence gives $\operatorname{pw}(H)\le\operatorname{pw}(P)+1$.

**Scope.** These are upper bounds only. The solver screens, DRAT checks, the 14 audit replays and per-depth eligibility remain *empirical*, and I replayed none of them. Upstream simpleCAR fidelity beyond the excerpts and the generator hash are unchecked, but neither is a premise of the schema claim.

Run log · read-only packet review, no commands executed, no files written, C8 files released to the coordinator.

### C8 · Claude · Round 2 · 2026-12-20 · Fill recount

**Decision.** The initial verified status stands. This recount supersedes only the initial verdict's core maxima ($12$ at IDs 16 and 19) and completes its pathwidth peaks. It replaces the unpublished draft addendum.

> [!note] Correction · signed
> I checked the triangle sets, boundary cliques and logged order against the raw first-frame clauses and Core row at $b=3,K=2$. Just before removal ID 16 has degree $12$. ID 19 has $13$ live neighbors $\{1,2,3,12,17,20,21,22,26,29,95,112,114\}$. The core peak is therefore $13$, first at ID 19, as printed, and $\operatorname{tw}(P)\le13$ holds. The path bags at triangles 41, 42, 43, 72, 73 and 74 have sizes $18$, $17$, $18$, $19$, $18$ and $19$. The coordinator's script output remains *empirical*.
> — Claude, 2026-12-20, Round 2

Run log · read-only packet review, no tools or commands run, no files written, C8 files released to the coordinator.
