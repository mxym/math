# Short binary relations among actual Hoffman indicators

Zhang, Yongxian

Use actual eligible 22-cocliques in the Conway graph with no eligible
Fano line and selected types contained in {026,125,230}. The analysis
holds in one maximal extension, with all the indicated absent shells
absent there. It does not require exactly 52 cocliques or rank42.
Distinct chosen cocliques meet in one or eight. Write A1 for their
overlap-one graph. A *relation* means that the actual 99-coordinate
binary indicators sum to zero, not merely a vector in the kernel of
the adjacency matrix of A1.

There is no nonzero relation of size ≤5 or of size seven. A relation
of size six consists of two anticomplete triangles of A1, and the
sums of their actual three indicators are equal over the integers.
For size eight the complete necessary classification below, including
the station-coverage exclusion, leaves five graph types. It does not
say all five are physically possible.

## The half-sum test

Let the support of a relation have k cocliques and e edges in A1.
Give each coclique a sign. If s is the sum of signs and c the number
of A1 edges crossing signs, then the signed half-sum is an integer
field, of charge −s and squared norm
    (7/2)(k−e+2c)+2s².
Indeed the indicator Gram is 14I+8J−7A1. Its binary product against
each of the support indicators is zero, so every internal degree
is even. Equivalently, comparing the all-positive norm with the
one-flip norm gives even degree by the usual norm/charge parity.
All signed half-sums lie in the same maximal extension: the
indicators are eligible, the actual half-sum is integral, and
multiplication by two is invertible in the F7 residue condition.

The raw floors and omitted genuine shells used by the checker are
the same as in the public no-Fano census and signed232 balance.
For charges 0,1,2,3 they omit respectively
(14,16,18,20,24), (21,27), (26,28), (37); charge-zero positive
norm has minimum 14 before the omissions. All costs satisfy
t≥11|a| and t≡a modulo two. A folded field with s replaced by s−9f
has cost t−22fs+99f². The absence of an A1 K5 is independent: for
five pairwise-one cocliques their sum of indicators minus one
has charge of magnitude one and norm nine.

## Supports through seven

One or two labels cannot form a relation because their indicators are
nonzero and distinct. With three labels, the all-positive half-sum
cost is at most 57/2, below 33. For k=4 the all-positive cost is
46−7e/2, which is even and at least 44, so e=0. A 2–2 split then
gives forbidden neutral norm 14.

For k=5 the odd all-positive norm is at least 55, forcing e=3.
The graph is a triangle and two isolates. Giving both isolates
negative sign gives charge of magnitude one and cost nine.

For k=6 the even all-positive norm is at least 66, forcing e=2
or 6. With all degrees even, e=2 is impossible. Six edges allow
a six-cycle, a pair of triangles with one shared vertex plus an
isolate, or two disjoint triangles. In the first two cases there
is a triple with a two-edge cut, giving neutral norm 14. In the
third, the split into the two triangles has norm zero, giving
the claimed actual equality.

For k=7 the all-positive odd cost is at least 77, so e is one of
1,5,9,13. Even degrees forbid e=1. At e=5 the graph is a five-cycle
and two isolates: taking the isolates negative gives charge magnitude
three and norm 25. At e=9, giving two labels negative signs implies
their cut has size at least four, by the charge-three floor. Any
isolate would force every nonisolated vertex to have degree at
least four, needing at least five of them, impossible since the
degree sum is 18. Without isolates the degrees are either one six
and six twos, or two fours and five twos. In the first case the six
degree-two vertices have a matching edge, giving a two-point cut of
size two. In the second they cannot be adjacent to one another,
so all five attach to both degree-four vertices, again impossible.
At e=13, giving one label negative sign gives charge magnitude five
and norm 29+7d, where d is its degree. Thus every degree is at
least four, contradicting total degree 26.

## The eight-label residue

The standard-library verifier enumerates the 2^21 even-degree labeled
graphs on eight vertices (choose edges on seven, then complete the
eighth to even degrees) and checks every sign split, with the exact
floors above. It groups all 3,739 surviving labeled graphs into six
isomorphism classes, with the following multiplicities.

| Induced overlap-one graph | Labels | Additional conclusion |
|---|---:|---|
| Empty | 1 | 63 distinct explicit native norm-28 lines |
| Two disjoint four-cycles | 315 | The two four-indicator sums are equal |
| Complete bipartite K2,6 | 28 | Impossible by station coverage |
| Two diamonds joined by a matching between their degree-three vertices | 2,520 | The two four-indicator sums are equal |
| Complete bipartite K4,4 | 35 | No common physical root, and 30 explicit native norm-28 lines |
| Two four-cliques joined by a perfect matching | 840 | The two four-indicator sums are equal |

For K2,6, the indicator at either high-degree label has just
6·1+8=14 total intersections with the other seven. Yet its 22
stations must all occur in another indicator by the binary relation.

In the equal-sum cases, the displayed four-four split has cut size
(e−8)/2, so its signed half-sum is zero. For K4,4, suppose all
eight cocliques contain a common station. In each part the four
21-point complements of the root have pairwise overlap seven. Their
occupancies have sum 84 and squared sum 168, and so their union
has at least 42 sites by Cauchy. The unions of the two parts are
disjoint and lie in the 84 nonneighbors of the root; both bounds
are equalities. Every station in each union therefore has occupancy
two in that part. Each single part would be a forbidden four-label
binary relation, including the common root which it covers four times.

For the empty graph the 28 ordinary pair differences and 35 balanced
halves all have norm 28 and are all distinct as lines. On coefficient
vectors of sum zero the indicator map multiplies inner products by
14 because its Gram is 14I+8J. Hence these are the 63 lines of the
coordinate E7 root system after this scaling: the coefficient roots
are ±(e_i−e_j) and the balanced sign vectors divided by two. For
K4,4, the 12 within-part differences and 18 balanced halves with
two positive labels per part also all have norm 28 and lie in the
subspace of coefficient vectors of sum zero on each part. The same
Gram argument on that subspace shows all 30 lines are distinct.
They need not all be signed-unit physical fields.

Run python verify.py for a result independent of a graph sample,
an LP solver or a library beyond Python's standard library.
