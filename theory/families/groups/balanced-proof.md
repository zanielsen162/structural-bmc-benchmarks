# C14 · Balanced Groups · Structural proof

[Kripke structure and BMC translation](balanced-kripke.md) · [Pair comparison](README.md)

**Result for the raw main query.** The minimum maximum summary size for the complete-frame partition is $128K$ clauses.

## Proof

### Raw clauses

Use the raw Balanced Groups construction for every integer $K\ge2$.

Each XOR uses $r=a\land\neg b$, $s=\neg a\land b$, $u=\neg r\land\neg s$ and returns $\neg u$. Thus the complemented fold tests even parity in either order. Every AND takes distinct, nonconstant underlying wires, so the AIG helper simplifies none. The $2K$ folds use $42K$ gates. Each conjunction tree makes $K-1$ pairings. The validity update, bad predicate and enabled output add three gates, giving $g=44K+1$. All feed an update or the output.

The [signed gate clauses](../../encoding.md) force each AND in both directions, so every incoming state and input extends uniquely through the gates. Add $q=8K+1$ reset units only in $A_1$. Each of the $K+1$ frames contributes $q$ inputs, $g$ gates and two fresh constant IDs, with $3g+3$ clauses and $7g+3$ literals including the constant and query units. This gives the displayed counts in both polarities. Frame $K$ still evaluates the update but imposes no successor test.

At cut $i$, $v_i$ aliases the positive validity gate of frame $i-1$ and $z_i$ aliases its $8K$ positive data inputs. All occur in $A_i$ and are read in $A_{i+1}$. All other nonlatch IDs are fresh per frame, and no incoming latch is itself an update wire. Hence precisely these $q$ IDs cross, even when intersecting $A_i$ alone with the suffix $V_i$.

### Last cut

The main unit $Y_K$ requires $v_K=1$ and $\neg E(z_K)$. Already $A_K$ forces $v_K=v_{K-1}\land E(x_{K-1})$ with $x_{K-1}=z_K$, a contradiction. On control the all-zero words preserve validity from reset and enabling only at $K$ satisfies every unit.

Use the fixed frame partition without a support cap. Take $I_0=\cdots=I_{K-1}=\top$. For every group and odd pattern on it, put in $I_K$ the clause $\neg v_K$ disjoined with the eight literals false on that pattern. Each choice of the first seven bits fixes the eighth for odd parity. This encodes $\neg v_K\lor E(z_K)$ in $128K$ clauses. All its IDs are shared locally. The update gives $A_K\models I_K$ and $I_K$ contradicts $A_{K+1}$. Every earlier suffix contains both chunks, so each empty CNF also separates its required sides.

Conversely, induction on the local implications and shared variables makes every sequence's last summary an interpolant for the full prefix against $A_{K+1}$. Fix $v_K=1$. Every all-even word extends left by taking earlier words zero, $x_{K-1}=z_K$ and earlier enables low. Every word with an odd group extends right by enabling and taking $x_K=0$. Hence every last-cut interpolant computes $E$ on this restriction.

Test each odd pattern in one group with all other groups zero. A clause falsified there must mention every bit of that group. Flipping any omitted bit gives an all-even word still falsifying it. Thus the clause fixes that entire odd pattern wherever it fails, excluding no second test word, even across groups. The $128K$ tests require distinct clauses. Restriction cannot increase their number.
