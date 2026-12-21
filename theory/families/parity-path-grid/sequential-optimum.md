# C10 · Sequential optimum

For the main raw exports of Parity Path and Parity Grid ($p=3$), every $b\ge3,K\ge2$ satisfies
$$
\mu_{K-1}=c^*_{\mathcal A}=2^{2p-1}=32.
$$
Use the fixed partition and sequential optimum with $A_{t+1}$ equal to frame $t=0,\ldots,K$, including resets in $A_1$. Here $\mu_i$ minimizes CNF clauses at cut $i$ alone, while $c^*_{\mathcal A}$ minimizes the maximum across a sequence with no support cap. Starting with $I_0=\top$, each $I_i$ may use only variables shared by $I_{i-1}\land A_i$ and the remaining suffix $V_i$.

## Proof

**Raw clauses.** Use [the parity generator](../../../src/bmcbench/families/graphs.py) with `sat_control=False`. Each frame, including $K$, contains every update and output gate. Each signed AND $g=a\land u$ contributes $(g,\neg a,\neg u),(\neg g,a),(\neg g,u)$. These force its truth table and allow topological evaluation for arbitrary inputs and incoming state. Add fresh units $T_t,\neg F_t$ and the unit on $Y_t=e_t\land h_t$, negative before $K$, positive at $K$. There is no clock or further constraint.

Write $(s,d,h,f,v,Z)$ for started, closed, hit, first, valid and the stored row (only its last entry on Path). Initially only $v$ is true. Let $z$ be the last entry of $Z$, $x$ the new row, $c$ the close bit and $\pi$ bit parity. Each XOR forms $(a\land\neg u)\lor(\neg a\land u)$. Folding the coordinate XORs gives $\pi(a)\oplus\pi(u)$. Thus $E$ compares adjacent parities across $x$ (the extra Path rotations preserve parity), and $B$ compares $z$ to $x_0$ on Path or corresponding entries of $Z,x$ on Grid, all for parity equality. Directly from the ANDs and complemented wires,
$$
\begin{aligned}
s'&=1,&d'&=d\lor c,&z'&=x_{b-1},\\
f'&=(s\land f)\lor(\neg s\land x_0),\\
v'&=v\land(c\lor(E\land(\neg s\lor B))),\\
h'&=c\land\neg d\land s\land v\land(\pi(f)\oplus\pi(z)).
\end{aligned}
$$
The selector acts bitwise and Grid copies all of $x$.

At cut $i$ the signed state consists of frame $i-1$'s $T$, negated closed gate, hit gate, negated selector gates, valid gate and copied input bits. These are distinct local IDs up to sign. Each occurs in $A_i$ and is read in $A_{i+1}$ by the selector, close, output or bridge logic. All other nonlatch IDs are fresh per frame and no update aliases an incoming latch directly. Hence exactly these absolute IDs cross the cut, and even $A_i$ alone shares them with $V_i$.

**Compatible sequence.** At $1\le i<K$ take
$$
I_i=d_i\lor\neg v_i\lor[\pi(f_i)=\pi(z_i)],\qquad I_K=\neg h_K.
$$
For each odd assignment to the $2p$ endpoint bits, append the literals falsified by that assignment to $d_i\lor\neg v_i$. This gives $2^{2p-1}$ clauses on the signed aliases.

To check $I_{i-1}\land A_i\models I_i$ for $i<K$, suppose $d'=0,v'=1$. Then $d=c=0,v=E=1$. If $s=0$, including at reset, $f'=x_0$ agrees in parity with $z'$ by $E$. If $s=1$, the previous summary gives $\pi(f)=\pi(z)$. The bridge $B$ links $z$ to $x_0$ on Path or $x_{b-1}$ on Grid, so $E$ gives the desired equality with $f'=f$. This covers even a free $s$ in the local check. At $i=K$, $I_{K-1}$ rules out $h'=1$ directly. Finally $I_K$ contradicts $Y_K$. Chaining the implications from any cut gives $I_i\land V_i\models\bot$.

**Necessary clauses.** For any valid sequence, induction gives $U_i=A_1\land\cdots\land A_i\models I_i$ and $\operatorname{Var}(I_i)\subseteq\operatorname{Var}(U_i)\cap\operatorname{Var}(V_i)$ by the local variable rule. Together with suffix inconsistency this makes $I_i$ an ordinary cut interpolant. At $i=K-1$ restrict the entire signed interface to
$$
s=v=1,\quad d=h=0,\quad f=u,\quad z=y,\qquad
Z=(u,y,\ldots,y)\ \text{on Grid}.
$$
The $2p$ bits of $u,y$ are free. If their parities agree, repeat $(u,y,\ldots,y)$ for all $K-1$ prefix rows with closes and enables low. All horizontal and active bridge checks pass, realizing the restriction even at $K=2$. If parities differ, close immediately with enable low in frame $K-1$, then enable in frame $K$. This sets $h_K=1$. Arbitrary remaining inputs extend through all gates, including terminal updates.

Every cut interpolant therefore becomes exactly even parity on $(u,y)$. Substitution replaces each native variable by a constant or signed bit, so each original clause gives at most one surviving clause. Any clause false at an odd point must mention every bit, since flipping an omitted bit would falsify it at an even point. It excludes only that one point. All $2^{2p-1}$ odd points need clauses, proving both lower bounds.
