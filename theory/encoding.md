# From a transition circuit to a bounded query

[Definitions](definitions.md) · [Families and results](theorems.md) · [Experiment guide](../experiments/README.md)

The [registry](../src/bmcbench/registry.py) selects a circuit and schedule
at depth $K$. The [AIGER writer](../src/bmcbench/core/aig.py) and
[unroller](../src/bmcbench/core/unroll.py) consume the same circuit.
AIG literals encode inversion in the low bit. DIMACS literals use a sign.

## First enabled hit

For state $s_t$, inputs $x_t$, next-state function $f$ and output $Y_t$,
the intended query is

$$
\operatorname{Init}(s_0)\land
\bigwedge_{t=0}^{K-1}\bigl(s_{t+1}=f(s_t,x_t)\land\neg Y_t\bigr)
\land Y_K.
$$

When $Y_t=e_t\land B_t$, an earlier low enable can mask a true $B_t$.
At depth two the output units are $\neg Y_0,\neg Y_1,Y_2$.
The terminal chunk still contains update gates. No extra state is queried.
SAT controls change the circuit as described by each family and retain
the same timing convention.

## Exact clause layout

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
compares raw CNF digests and can also invoke simpleCAR. The
[solver screen](../experiments/screen.py) validates concrete SAT witnesses
or DRAT proofs. The mathematical results retain the scope and audit
requirements in each family's review.
