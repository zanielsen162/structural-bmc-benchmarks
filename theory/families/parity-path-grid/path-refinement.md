# C45 · Parity path refinement

**Unreviewed submission.**

Round 5 · C45 · Prover · 2026-12-21

**Proved (unverified).** The order of a decomposition can differ from the order in which a circuit evaluates its gates. By visiting the validity update **before** the horizontal comparisons, we can carry just six variables through the row. Also, a new elimination order for the core lowers the treewidth certificate.

| Whole raw graph | Previous upper bounds from C8 and C24 | C45 upper bounds |
| --- | --- | --- |
| Primal $P$ | Treewidth 13, pathwidth 18, branchwidth 14 | Treewidth 11, pathwidth 14, branchwidth 12 |
| Clause-occurrence incidence $H$ | Treewidth 13, pathwidth 19, branchwidth 14 | Treewidth 11, pathwidth 15, branchwidth 12 |

## First audit

**Empirical.** I replayed the archived $b=3,K=2$ main. Frame clause counts were $349,339,339$. After ten resets, clauses 11–13 on local IDs $23,14,11$ encode the first query gate. Clauses 14–16 on $22,13,10$ encode the done update. Both new decompositions cover all 1,027 clauses, including the terminal frame. The replay reproduces the same widths on the control.

## Export and boundaries

**Verified premises.** Fix integers $b\ge3$ and $K\ge2$, both polarities of C8 under `R2-native-v1`, $p=3$, with the second shifted check. Use models.py and the native exporter, simpleCAR `be608d0` with `-bmc -k K -cnf ./ model.aig`. A physical file requires the byte and map audit. This refinement concerns the raw formula.

**Proved (unverified)** through the comparison below. Use the C8 gate table with the normalized IDs at $b=3$. The head and two pins of each AND form a triangle covering its ternary and both binaries. Signs do not affect these supports. For the core, replace $7,8,9$ by the final triple $x_{b-1}$, and 95 by the final prefix $H_{b-1}$. The other labels $10$–$32$ shift by $3(b-3)$, and $96$–$133$ by $35(b-3)$. The two interfaces are
$$
A=\{13,15,16,17,18,19,20,21\},\qquad
Z=\{22,26,29,32,114,7,8,9\}.
$$
Under the signed latch substitution, the absolute IDs in $Z$ give $A$ in the next frame. The next started bit reads the current true constant. Put that unit wherever the next started bit occurs. Put the next output triangle $Y_{t+1}$ at the current hit gate 133, which supplies its only old ID. Omit this extra triangle in the terminal frame. The initial output triangle, every false constant and the last true constant are separate components. Place the reset and query units at their IDs. This accounts for the clock and all units.

## Tree decomposition

Use the C8 pieces with the same completed boundaries. The first and later horizontal pieces retain their elimination degrees at most 8 and 10 respectively. Their separator after step $j$ contains the triples $x_0,x_j$ and the prefix $H_j$. The last such separator is $B=\{1,2,3,7,8,9,95\}$.

For the remaining 48 core triangles (heads 22, 24–32 and 96–133) complete $A,Z,B$ to cliques. Use the following order from top to bottom. Here $L(a)$ lists $a+3i,a+3i+1$ for $i=0,\ldots,4$. Each time, take the union of the current sets containing the ID, discard those sets, remove the ID from their union and insert the remaining set. Its size gives the printed degree. This recurrence makes all surviving neighbors adjacent.

| IDs eliminated | Degrees in order |
| --- | --- |
| 133, $L(96)$, $L(115)$ | 2 followed by $4,3$ ten times |
| 131 24 25 27 28 30 31 98 104 112 117 120 123 126 129 132 101 113 | 3 4 4 4 4 4 4 4 4 4 4 5 4 7 8 4 5 5 |
| 7 8 9 22 95 114 26 10 29 32 12 111 | 11 10 9 10 11 10 11 11 11 11 11 10 |
| 3 19 13 15 1 16 2 17 20 21 107 110 18 130 | 11 11 11 10 9 8 7 6 5 4 3 2 1 0 |

For example, just before eliminating 7, its neighbors are $1,2,3,8,9,22,26,29,32,95,114$. The degree is 11. Its bag has 12 vertices.

Bag each eliminated vertex with those neighbors. In reverse elimination order attach that bag at the earliest eliminated of the neighbors, whose bag contains the entire remaining clique. Attach a bag with no remaining neighbor anywhere. This preserves connectedness for each surviving ID. The first elimination in each boundary clique supplies a bag containing it. Join the pieces there along the horizontal chain and between consecutive cores. An internal triple and prefix meet across their shared boundary, $x_0$ runs to the core along the entire chain, and the final triple continues to the next core. All overlaps therefore stay connected. The maximum bag size is 12.

## Path decomposition

In a list of sets $(S_i)$, replace entry $i$ with $(\bigcup_{j\le i}S_j)\cap(\bigcup_{j\ge i}S_j)$. Thus every variable lives from its first through last use. Use $A$ first, then list the indicated triangles by head, ending with $Z$. The next output triangle has two private IDs alongside 133. Each range is increasing.

| Entries | Peak size after closing intervals |
| --- | ---: |
| $A$ | 8 |
| 115–133 | 13 |
| Next output, if present | 13 |
| 22 | 11 |
| 24–32 | 15 |
| 96–111 | 15 |
| 112–114 | 12 |
| First horizontal block, then each later block | 15 |
| $Z$ | 8 |

Use the following permutations of triangle heads **inside** the horizontal scan.

| Block | Order in the C8 template |
| --- | --- |
| First | 33 34 35 36 37 38 42 43 44 48 49 50 45 46 47 41 39 40 51 52 53 54 55 56 57 58 59 60 61 62 63 |
| Later | 70 71 72 76 77 78 79 75 73 74 66 64 65 86 87 88 69 67 68 80 81 82 83 84 85 89 90 91 92 93 94 95 |

The first block receives the triple 1–3 and releases 4–6 and 63 to the next. Every later block receives 4–6 and 63 and releases 7–9 and 95, renaming to consecutive triples and the corresponding prefixes. To check the size bound within either block, prepend its received IDs and append its released IDs before closing the intervals. The first block peaks at nine, first at 38. Each later block peaks at nine, first at 77. For instance the local bag at 77 consists of $4,5,6,9,63,72,75,76,77$. The final block can be bounded by this same calculation.

Only six more IDs can persist through these blocks. The exit needs $22,26,29,32,114$ and triangle 112 already used $H_{b-1}$. The latter is the eventual head of the last triangle of the scan, so counting it twice there only increases the estimate. At $b>3$ the earlier copies of head 95 are distinct from $H_{b-1}$. No other overlap occurs. Concatenating at $Z=A_{\mathrm{next}}$ and prepending the separate components therefore gives pathwidth at most 14.

## Transfers and thresholds

Use the verified C24 and C24b transfers. For $H$, each clause occurrence needs only a leaf with its support in the tree decomposition or a copy of a covering bag with one extra vertex in the path decomposition. The respective bounds are 11 and 15. Both graphs contain a cycle from an AND, so branchwidth is at least two and C24 gives the upper bound $11+1=12$.

On the schedule $b=\max(3,K-1)$, C24b gives Grid lower bounds $3\min(K,b)-1$ on treewidth and pathwidth and $2\min(K,b)$ on branchwidth. Thus both treewidth gaps are strict from depth 6, both pathwidth gaps from 7 and both branchwidth gaps from 8.
