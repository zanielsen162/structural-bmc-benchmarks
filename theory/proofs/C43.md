# C43 · Fresh control

**Unreviewed submission.**

Round 10 · C43 · Prover · 2026-12-21

**Proved (unverified).** The minimum weak UP backdoor of the raw Fresh Word control is $4K$. The backbone has $15K+73$ variables. The terminal word costs four more choices even though its update cannot feed the query.

## First audit

**Empirical.** At $K=2$, set the signed literals $(151,145,139,-125)$ in frame 1 and $(223,217,211,-197)$ in frame 2. In the archived control, gate 151 has clauses 364–366
$$
(151\lor\neg101\lor113),\qquad(\neg151\lor101),\qquad(\neg151\lor\neg113).
$$
Thus setting 151 true forces $101$ and $\neg113$. Those are $\neg u_1$ and $u_0$. UP from all eight choices satisfies the entire 576-clause file. Removing any one leaves at least 33 clauses. This tests one witness. The lower bound below ranges over all possible witnesses.

## Scope

**Verified premise.** Use the C13 SAT control for each integer $K\ge2$. The machine is `words(g,7,True,True)` in families.py. Use simpleCAR `be608d0`, `-bmc -k K -cnf ./ model.aig`, with the signed native map. Physical CNFs require the byte and map audit. All $9+72(K+1)$ occurring IDs are eligible, including gates.

> [!definition] Weak UP and backbone
> Let $\beta_{\mathrm{weak,UP}}$ minimize $\lvert B\rvert$ over sets of IDs admitting an assignment under which restriction and exhaustive unit propagation leave zero clauses without conflict. The backbone consists of IDs having the same value in every satisfying assignment.

Use the project conventions before any preprocessing. The control changes the alarm update and keeps the same enabled query.

## Proof · proved (unverified)

### Independent words

For an AND $g=l\land r$ on signed pins, the clauses are $(g\lor\neg l\lor\neg r),(\neg g\lor l),(\neg g\lor r)$. They enforce the gate and support both forward evaluation and propagation from $g=1$ to both pins. Reset $(s,a,z)=(0,0,0^7)$. For $0\le j<7$ the selector gates at local IDs $18+3j,19+3j,20+3j$ are
$$
A_j=s\land x_j,\qquad B_j=\neg s\land z_j,\qquad \neg u_j=\neg A_j\land\neg B_j.
$$
The two six-step parity folds on $u$ use gates 39–56 and 57–74 in the natural and even-then-odd orders. Their final values always agree, so the comparator's two mismatch products 75 and 76 are zero and its equality gate 77 is one. The control uses this equality to set $a'=a\lor1$. The local next literals are $80$ for $s'$, $-78$ for $a'$ and $-(20+3j)$ for $z'_j$. These literals replace the later latches directly. Both constants $80,\neg81$ are units in every frame, and there is no clock.

Hence $s_t=a_t=1$ for $1\le t\le K$. Gate 79 is $Y_t=e_t\land a_t$. Its negative units before $K$ and positive unit at $K$ allow arbitrary $e_0$, require $e_t=0$ for $1\le t<K$ and require $e_K=1$. Frame zero reads the reset word and ignores its fresh inputs. In every later frame $B_j=0$ and $u_j=x_j$. Arbitrary independent words $x(1),\ldots,x(K)$ therefore extend to models by evaluating the gates. The terminal gates are present in full.

### Four choices per word suffice

For a fold step with incoming parity $p$ and bit $u_i$, its three ANDs are
$$
P_i=p\land\neg u_i,\qquad Q_i=\neg p\land u_i,\qquad R_i=\neg P_i\land\neg Q_i.
$$
The output parity is $\neg R_i$. In each frame $1,\ldots,K$ set the signed local literals $(39,45,51,-7)$, meaning $P_1=P_3=P_5=1$ in the natural fold and $x_6=0$. These choices are consistent with $x=1000000$.

The first product forces $u_0=1,u_1=0$ and parity one. The third product forces the output of step 2 to one and $u_3=0$. At step 2 the incoming parity is one, so $Q_2=0$. Since $R_2=0$, the ternary clause forces $P_2=1$, hence $u_2=0$. Step 3 outputs one. Repeating the step-2 reasoning at step 4 with $P_5=1$ yields $u_4=0$, and $P_5$ gives $u_5=0$. The selector propagates $x_6=0$ forward and the other six bits backward through $B_j=0,s=1$. All fold and comparator gates now propagate.

In frame zero the reset and disabled fresh products similarly determine all gates. The alarm propagates high, and the query clauses fix the required enables. The values $s_0=A_j=0$ in frame zero satisfy every clause mentioning a free data input there. The values $a_0=Y_0=0$ satisfy those mentioning $e_0$. This gives the upper bound.

### Fewer choices cannot suffice

In any successful closure, each active input $x_j$ must be assigned. Indeed $s_t=1$ leaves the two implications of $A_j=x_j$. With $x_j$ unset, at least one of the two clauses lacks a true literal, whatever value $A_j$ takes. Every model extending the original choices must agree with every unit derived from them.

Fix a successful assignment and one model extending it. Classify IDs by their Boolean functions on the independent words. A variable that depends on an active word depends on just one such word. The disabled read $B_j=0$ stops dependence on the previous word, and the comparator and alarm are constant. Latch aliases count only once.

For any one active word, preserving a chosen ID at its value in this model costs at most two linear equations on its seven bits over $\mathbb F_2$.

- For a bit, its selected copies or a signed prefix parity, preserve the corresponding bit or parity.
- For a fold product, preserve both the incoming prefix parity and the new bit. This suffices even if the product is zero.
- All other IDs can be held fixed independently of this word.

If at most three chosen IDs depend on this word, these at most six consistent equations have a nonzero common homogeneous direction. Add that direction to the word, keep all other inputs fixed and reevaluate. This gives a second model satisfying all original choices and changing an active input. That contradicts the forced agreement above. The $K$ disjoint sets of word-dependent IDs each require at least four choices.

### Backbone

Per frame the seven disabled selector products, three comparator gates, gate 78, gate 79 and two constants are fixed. Count 14 IDs. Add nine resets once and $K$ fixed enables. Frame zero also fixes the seven selected products, seven selector outputs and 36 fold gates because it reads $0^7$. Hence the count is
$$
14(K+1)+9+K+50=15K+73.
$$
No other ID is fixed. The remaining inputs are free. Each active selector copy varies with its input. In either fold the incoming parity uses a nonempty set of earlier bits and the new bit is independent of it. All four operand pairs occur, so each mismatch product and the signed output can take both values.
