# Why moving K − 1 bits changes the summary size

Both machines read 8K bits per step. Balanced uses K groups of eight.
Concentrated moves one bit from each later group to the first, giving sizes
K + 7, 7, …, 7. At K = 3 the group sizes change from (8,8,8) to (10,7,7).
The optimal maximum summary grows from 384 to 640 clauses.

Write E(x) for even parity in every group. The state starts with v true
and z all zero. Each step stores z′ = x and v′ = v ∧ E(x). The main
output is enable ∧ v ∧ ¬E(z). Whenever v holds, the stored word passed
the preceding check, so the main output cannot fire. The SAT control
uses E(z) instead. Choose zero words and enable only the terminal frame.

## Counting clauses at the last cut

Use complete frames and CNF summaries on shared IDs only, without new
variables. At the final cut these IDs represent v and z. Fix v true.
Every word satisfying E is reachable by choosing zero earlier words and
then that word, with earlier enables off. Every word violating E permits
the terminal output. A separator must therefore compute E on this slice.

For a group of size d, take each odd assignment with all other groups zero.
A clause falsified by this assignment must mention every bit of that group.
Otherwise flipping an omitted bit gives an even word that still falsifies
the clause. Thus each clause excludes at most one of these test words,
including across groups, since the other groups are zero. This requires
at least 2^(d−1) clauses per group.

For the upper bound, take true at earlier cuts. At the last cut use one
clause per odd group assignment, with the literal ¬v added to each.
The preceding update alone implies these guarded clauses, and they rule
out the terminal output. The maximum is exactly the sum of 2^(d−1) over
all groups. Substitution gives 128K and 2^(K+6) + 64(K−1).

See [groups](../../../src/bmcbench/families/parity.py) for the two XOR orders
and [the registry](../../../src/bmcbench/registry.py) for group sizes.
