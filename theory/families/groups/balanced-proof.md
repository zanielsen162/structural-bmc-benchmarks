# C14 · Balanced Groups · Structural proof

[Kripke structure and BMC translation](balanced-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum maximum summary size for the complete-frame partition is $128K$ clauses.

## Proof and review record

**Historical submission. Read the final review and corrections below.**

## Proof

### Round 3 · Prover · 2026-12-20

> Example · First audit · empirical
> At $K=2$ I replayed `native.audit` on `balanced-k2` and `balanced-k2-sat`. The chunks span clauses 1–287, 288–557 and 558–827. In $(v,z)$ order the cuts are $(120,1,\ldots,16)$ and
> $$(172,231,230,227,223,219,215,211,207,203,202,199,195,191,187,183,179).$$
> I evaluated both gate maps and checked the defining clauses for all $2^{16}$ words $x_1=z_2$ with $x_0=x_2=0$ and enables $0,0,1$. Writing $D_j$ for DIMACS variable $j$, testing both incoming validity values separately in frames 1 and 2 gave $D_{172}=D_{120}\land D_{173}$ with $D_{173}=E(x_1)$. At $D_{172}=1$ the terminal gate $D_{234}$ accepted 49,152 words on main and the complementary 16,384 on control. All 256 words with one odd group and the other zero passed the main terminal test.

### Raw clauses · proved (unverified)

For every integer $K\ge2$ use `R3-native-v1`, families.py `groups` and native.py lines 87–208 with the Constructor's command. Physical files must pass the byte audit.

Each XOR uses $r=a\land\neg b$, $s=\neg a\land b$, $u=\neg r\land\neg s$ and returns $\neg u$. Thus the complemented fold tests even parity in either order. Every AND takes distinct, nonconstant underlying wires, so the AIG helper simplifies none. The $2K$ folds use $42K$ gates. Each conjunction tree makes $K-1$ pairings. The validity update, bad predicate and enabled output add three gates, giving $g=44K+1$. All feed an update or the output.

The signed triples above force each AND in both directions, so every incoming state and input extends uniquely through the gates. Add $q=8K+1$ reset units only in $A_1$. Each of the $K+1$ frames contributes $q$ inputs, $g$ gates and two fresh constant IDs, with $3g+3$ clauses and $7g+3$ literals including the constant and query units. This gives the displayed counts in both polarities. Frame $K$ still evaluates the update but imposes no successor test.

At cut $i$, $v_i$ aliases the positive validity gate of frame $i-1$ and $z_i$ aliases its $8K$ positive data inputs. All occur in $A_i$ and are read in $A_{i+1}$. All other nonlatch IDs are fresh per frame, and no incoming latch is itself an update wire. Hence precisely these $q$ IDs cross, even when intersecting $A_i$ alone with the suffix $V_i$.

### Last cut · proved (unverified)

The main unit $Y_K$ requires $v_K=1$ and $\neg E(z_K)$. Already $A_K$ forces $v_K=v_{K-1}\land E(x_{K-1})$ with $x_{K-1}=z_K$, a contradiction. On control the all-zero words preserve validity from reset and enabling only at $K$ satisfies every unit.

Use the fixed frame partition without a support cap. Take $I_0=\cdots=I_{K-1}=\top$. For every group and odd pattern on it, put in $I_K$ the clause $\neg v_K$ disjoined with the eight literals false on that pattern. Each choice of the first seven bits fixes the eighth for odd parity. This encodes $\neg v_K\lor E(z_K)$ in $128K$ clauses. All its IDs are shared locally. The update gives $A_K\models I_K$ and $I_K$ contradicts $A_{K+1}$. Every earlier suffix contains both chunks, so each empty CNF also separates its required sides.

Conversely, induction on the local implications and shared variables makes every sequence's last summary an interpolant for the full prefix against $A_{K+1}$. Fix $v_K=1$. Every all-even word extends left by taking earlier words zero, $x_{K-1}=z_K$ and earlier enables low. Every word with an odd group extends right by enabling and taking $x_K=0$. Hence every last-cut interpolant computes $E$ on this restriction.

Test each odd pattern in one group with all other groups zero. A clause falsified there must mention every bit of that group. Flipping any omitted bit gives an all-even word still falsifying it. Thus the clause fixes that entire odd pattern wherever it fails, excluding no second test word, even across groups. The $128K$ tests require distinct clauses. Restriction cannot increase their number.


## Verdict

### C14 · Claude · Round 3 · 2026-12-21
The scope is the raw main and control CNF schema for every integer $K\ge2$ under R3-native-v1 and simpleCAR be608d0. Summaries range over the $q$ cut IDs as the C14 scope states.

**Counts.** Each XOR costs three ANDs. The $2K$ folds give $42K$, the two trees give $2K-2$, and the update, bad conjunction and enable add three more, so $g=44K+1$. No helper simplification fires. At $K=2$ this gives $(n,m,\ell)=17+3(108,270,626)=(341,827,1895)$, which matches the record. Gates 120 to 123 in maps.json confirm $v'=v\land E(x)$ and $Y=e\land v\land\neg E(z)$ with correct signs.

**Cuts.** GetPrimeK maps each latch to the previous frame's positive gate or input. So exactly $q$ IDs cross each cut, and the constants are fresh in every frame.

**Satisfiability.** Since $v_K=1$ forces $E(z_K)$, main is UNSAT. Zero words with only $e_K$ raised satisfy the control.

**Summary bound.** The prefix projects onto $\neg v_K\lor E(z_K)$ and the suffix needs $v_K\land\neg E(z_K)$. These are complementary, so the last summary is this unique function. Taking $I_t=\top$ for $t<K$ and $128K$ guarded parity clauses at $K$ gives the upper bound. At each one-odd-group test point, a falsified clause must fix all eight bits of that group. So $128K$ distinct clauses are needed, and $\mu_K=c^*_{\mathcal A}=128K$.

**Limitations.** I ran nothing. The Sources definitions were not shown to me. Summaries using auxiliary variables fall outside this scope, because a Tseitin parity encoding would undercut the bound. Physical files inherit this verdict only after their byte and map audits. The pilot data remains empirical.

Signed Claude, Round 3, 2026-12-21. Review released.
