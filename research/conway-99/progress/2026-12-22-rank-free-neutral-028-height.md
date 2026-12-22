# Outer height at most five for a unit neutral 028 mark

**Zhang, Yongxian · 2026-12-22**

In an SRG(99,14,1,2), let $f$ be a vector satisfying $Hf=-4f$, where
$H$ is the adjacency matrix, and suppose $f$ takes the values +1 and
−1 at fourteen vertices each and 0 at the other 71 vertices.
This is a unit neutral 028 mark. Every zero vertex $v$ has equally
many positive and negative neighbors, say $h$ of each. Then $h\le5$.
This necessary condition does not assume any rank or marking absence.

## Proof

Within $N(v)$ the induced graph is a perfect matching, since every
edge incident with $v$ lies in exactly one triangle. Write $A$ and
$B$ for the positive and negative neighbors of $v$, respectively.
Let $j_A$ be the sum, over vertices of $A$, of their degrees into
the entire positive shore (not just $A$). Each positive vertex has
four more negative than positive neighbors, by $Hf=-4f$. Since
each vertex of $A$ has at most one neighbor in $B$, there are at
least $3h+j_A$ edges from $A$ to the $14-h$ negative vertices
outside $N(v)$.

For a vertex $u\ne v$, let $d_A(u)$ be its number of neighbors in
$A$. Every pair in $A$ already shares $v$, so
$\sum_{u\ne v}\binom{d_A(u)}2\le\binom h2$. Summing even over only
the $14-h$ outer negative sites gives a necessary constraint.
The minimum of $\sum_i\binom{x_i}2$ for a fixed sum of nonnegative
integers is obtained by values differing by at most one, by moving a
unit from any larger value to any value smaller by at least two.
The same argument applies to the opposite shore with $j_B$.

* If $h=6$, the eight outer opposite sites need at least
  $18+j_A$ edges. For sum 18, 19 or 20, the respective lower bounds
  on their pair contribution are 12, 14 or 16. The available pair
  budget is 15. Thus $j_A\le1$, and likewise $j_B\le1$.
  Neither $A$ nor $B$ can have an internal edge, as each such
  edge would contribute two to its own $j$. The number of edges
  from $A$ to the 70 zeros other than $v$ is $54-2j_A$;
  the loss from counting distinct zero neighbors instead of edges
  is at most $15-12$ if $j_A=0$, or $15-14$ if $j_A=1$.
  Here a site of degree $d\ge1$ causes loss $d-1\le\binom d2$.
  Consequently each shore touches at least 51 distinct other
  zeros, and at least 32 zeros touch both shores. But the matching
  on $N(v)$ has at least five cross edges between $A$ and $B$:
  the two zero neighbors can consume at most two of its seven
  edges, and neither shore has an internal edge. Each adjacent
  cross pair has no common neighbor other than $v$; each of the
  other cross pairs has at most one. Therefore at most $36-5=31$
  other zeros touch both shores, a contradiction.

* If $h=7$, the seven outer opposite sites need at least
  $21+j_A$ edges. Sum 21 already uses all 21 pair slots, whereas
  sum 22 needs more, so $j_A=j_B=0$ and each shore touches
  exactly 63 distinct other zeros (the repeated-neighbor budget
  there is zero). At least $63+63-70=56$ other zeros then touch
  both. The matching on $N(v)$ consists of seven cross edges,
  leaving at most $49-7=42$ pairs that could give such a zero.
  This is again a contradiction.

Since $2h\le14$, these are the only cases above five.
