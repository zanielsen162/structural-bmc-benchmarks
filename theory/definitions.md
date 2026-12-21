# Definitions

[Theorems by family](theorems.md) · [Encoding](encoding.md) · [Literature](literature.md)

Let $K\ge2$ be the queried depth and $T=K+1$ the number of complete frames.
The raw formula $F=A_1\land\cdots\land A_T$ retains repeated clause occurrences.
Variables are occurring DIMACS IDs. The highest allocated ID can exceed their count.

## Graphs and cuts

- The **primal graph** joins variables that occur together in a clause.
  The **incidence graph** has a vertex for each variable and each clause occurrence.
  Edges record membership, ignoring signs.
- A **tree decomposition** covers every vertex and edge by bags on a tree.
  Bags containing any one vertex form a connected subtree. Width is maximum
  bag size minus one. Treewidth minimizes this width. Pathwidth restricts the
  tree to a path.
- **Branchwidth** minimizes the largest boundary size over subcubic trees
  whose leaves represent graph edges. Cutting a tree edge partitions the
  graph edges. The boundary consists of vertices incident to both parts.
- The **interface** at cut $i$ contains IDs occurring in both the first $i$
  chunks and the suffix. Its size is $h_i$. The **chunk width** $w$ is the
  maximum incidence pathwidth of any one chunk, including its units.

The [graph pair](families/parity-path-grid/README.md) measures the whole CNF.
The [frame pair](families/frames/README.md) takes a maximum over separate graphs.

## Backdoors and propagation

Restriction removes satisfied clauses and falsified literals. A **strong
backdoor** to a class is a set of IDs whose every assignment leaves a
formula in that class. A Horn clause has at most one positive literal.
A 2-CNF clause has at most two literals. Both targets use restriction alone,
allowing gate IDs as well as inputs.

**Unit propagation** (UP) repeatedly satisfies unit clauses until conflict
or a fixed point. On these UNSAT mains a strong UP backdoor forces conflict
for every assignment to the selected IDs. On SAT controls a weak UP
backdoor permits some assignment after which UP satisfies the formula.
A backbone ID has the same value in every satisfying assignment. Learning
claims use the additional solver policies in the [word proofs](families/word/README.md).

## Sequential summaries

Set $I_0=\top$. For $1\le i\le K$ require
$I_{i-1}\land A_i\models I_i$ and use only IDs shared by the antecedent
and remaining suffix. Require $I_K\land A_T$ inconsistent. Summaries are
CNFs without fresh variables. Fix the complete-frame partition throughout.

- $\mu_i$ minimizes clauses in a separator for the prefix and suffix at cut $i$ alone.
- $c^*$ minimizes the largest summary clause count over compatible sequences.
- For each clause $D$ of $I_i$ with $i\ge2$, choose a support
  $S(D)\subseteq I_{i-1}$ with $A_i\land S(D)\models D$.
  Let $d$ be the largest support size, or zero if none are needed.
  $s^*$ minimizes $\max(d,\#I_K)$ over sequences and supports.

[Groups](families/groups/README.md) makes the final summary expensive.
[Cycles](families/cycles/README.md) makes support for a single clause expensive.

## Resolution and occurrence statistics

Binary resolution derives $C\lor D$ from $C\lor x$ and $D\lor\neg x$.
A refutation ends in the empty clause. **Length** counts lines including
used axioms. **Width** is the greatest line size. **Clause space** counts
the peak number of simultaneously stored clauses when axioms can be
downloaded and lines erased. Each optimum minimizes its own measure.
A DRAT file's byte length is a separate empirical statistic.

Occurrence degree counts clause occurrences containing an ID. For every
unordered pair of clauses containing a complementary pair, count the pair
once toward $R$ and the number of common signed literals toward $M$.
The profile reports $R/m^2$ and $M/m^2$ for $m$ raw clauses.

In the **weighted variable interaction graph**, each non-unit clause
distributes one unit evenly over unordered pairs of distinct variables.
For a partition, sum over parts the internal weight fraction minus the
square of the part's fraction of total weighted degree. This gives
modularity $Q$. Its maximum over partitions is $Q^*$. A measured partition
score supplies a lower bound.
