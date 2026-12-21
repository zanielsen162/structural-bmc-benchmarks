# From a Kripke structure to a BMC instance

[Family index](README.md) · [Definitions](definitions.md) · [Theorems](theorems.md)

## 1. The safety property

Let $M=(S,S_0,\delta,L)$ be a Kripke structure over $AP=\{p\}$.
Here $S$ is the set of states, $S_0$ is the set of initial states,
$\delta\subseteq S\times S$ is a total transition relation, and
$L:S\to 2^{AP}$ assigns the propositions true at each state.
Write $p(v)$ for $p\in L(v)$ and $B(v)=\neg p(v)$ for the bad-state predicate.
We check $\varphi=\mathbf G p$. A single reachable bad state refutes this property.

## 2. Unroll the transition relation

Introduce $K+1$ copies $v_0,\ldots,v_K$ of the state. At depth $i$, $v_i$
records the state **after** $i$ transitions. Let $I(v)$ mean $v\in S_0$
and $R(v,w)$ mean $(v,w)\in\delta$. A length-$K$ path satisfies

$$
P_K=I(v_0)\land\bigwedge_{i=0}^{K-1} R(v_i,v_{i+1}).
$$

The bounded counterexample formula for steps 1 through $K$ is

$$
\mathrm{BMC}^{M,\varphi}_{\le K}=P_K\land\bigvee_{i=1}^{K} B(v_i).
$$

All main queries have safe initial states. Some SAT controls already
satisfy the bad predicate at reset. To include such violations, start
the disjunction at zero. Totality lets a shorter counterexample extend
to a path of length $K$. For a fixed machine, the formula is satisfiable
exactly when some path violates safety by the bound.

## 3. Specify the query exported by this library

Each family describes a transition by choosing a fresh input $x_i$ and
updating all latches simultaneously. In the Kripke relation the choice is
existential, $R(v,w)\iff\exists x\;(w=f(v,x))$. In SAT, the bits of $x_i$
are free variables. Introduce an independent enable $e_i$ and output
$Y_i=e_i\land B(v_i)$. The exported query is

$$
F_K=I(v_0)\land
\bigwedge_{i=0}^{K-1}
  ((v_{i+1}=f(v_i,x_i))\land\neg Y_i)
\land Y_K.
$$

For a given path, set earlier enables low and $e_K=1$. The query then
checks $B(v_K)$ regardless of earlier labels. An earlier violation that
disappears before $K$ suffices for the bounded disjunction but may fail
this endpoint check. For the same machine, disjoining endpoint queries
at depths 1 through $K$ recovers the bounded reachability test. Rebuilding
a different machine at each depth can change the question.

### Example at depth two

In [Original Pigeonhole](families/pigeonhole/original-kripke.md), choose
$C=3$. The path begins at $(0,\varnothing,1)$. Choosing holes 1 and 2
successively gives $(1,\{1\},1)$ and $(2,\{1,2\},1)$. Validity holds,
but the final occupied set exceeds $[1]$, so $p$ holds. Choosing hole 1
twice keeps the occupied set small but clears validity. Neither path can
make $Y_2$ true. The SAT control allows $[2]$ and accepts the first path.

## 4. Translate the Boolean machine into CNF

The [registry](../src/bmcbench/registry.py) fixes the parameters before
unrolling. Each state bit becomes a latch and each choice bit a primary
input. The [AIGER writer](../src/bmcbench/core/aig.py) encodes negation
in the low bit. The [unroller](../src/bmcbench/core/unroll.py) represents
negation by the sign of a DIMACS literal.

1. Reset units occur only at the start of the first chunk. Traverse output
   logic then next-state logic in latch order. Shared gates are visited once.
2. For each AND $g=a\land b$ with signed pins emit
   $(g\lor\neg a\lor\neg b)$, $(\neg g\lor a)$ and $(\neg g\lor b)$.
   The first clause forces the output when both inputs hold. The other two
   enforce each input when the output holds.
3. Later latch reads reuse the prior signed next-state literal. For example,
   if a latch updates to $\neg g$ and the prior gate has ID 17, a positive
   read becomes $-17$. A negated read becomes $17$. There is no equality gate.
4. Each chunk ends with two constant units and its signed output unit.
   The raw export preserves the native order and frame comments.

The [case bundle](../src/bmcbench/artifacts.py) records the signed maps,
one-based clause ranges, gate order and interface IDs in `frame-map.json`.
Comments and the header do not count as clauses. Proofs depend on this
representation. Preprocessing can change the graph, supports and cuts.

### Why the translation preserves the query

Given a path and its choices, evaluate the gates in topological order.
The AND clauses force their values. Reset units fix the first state and
the signed substitutions carry each update into the following frame.
Conversely, reading any satisfying assignment in that order reconstructs
a path and the required output values. The terminal update gates also
have a consistent evaluation, although their results need no successor.
Thus the raw CNF and the endpoint query agree on satisfiability.

## 5. Read the structural proof

At depth two, chunks $A_1,A_2,A_3$ contain the logic at times 0, 1, 2
and output units $\\neg Y_0,\\neg Y_1,Y_2$, respectively. At the first cut,
count actual variable IDs shared by $A_1$ and $A_2\\land A_3$. A stored
bit can be an alias of a gate or input. Counting state components alone
can miss that distinction.

Two circuits can implement the same transition relation with different
graph widths or propagation behavior. Each construction note therefore
specifies the Boolean wiring used by its companion proof.

## Shared parity machine

[Sharing](families/sharing/README.md), [Signs](families/signs/README.md),
[Community](families/community/README.md) and [Frames](families/frames/README.md)
use the same [12-bit machine](../src/bmcbench/families/wiring.py).
One bit comes from the pair-specific circuit and eleven are free inputs.
The machine starts with a valid flag and a zero word. It stores the new
word and keeps validity only if the word is even. The main output checks
validity and odd parity of the stored word, recomputed in a different order.
This is impossible. The control checks even parity. A free input can
balance the first bit on every step and the enable can stay low until $K$.

## What the checks establish

`verify` regenerates canonical files. The [catalogue check](../benchmarks/check.py)
compares raw CNF digests and can also invoke simpleCAR.
The [measurement command](../experiments/README.md) computes structural
statistics on the saved files. SAT and UNSAT labels are predictions from
the construction. The bounds assume the specified raw clauses and signed
frame maps. A matching hash alone does not establish a structural bound.
