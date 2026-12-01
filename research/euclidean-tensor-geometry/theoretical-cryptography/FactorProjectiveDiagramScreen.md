# Projective leaf counts for exact weighted state diagrams

This is a different block-internal compression screen for the two
frozen words, rather than another coordinate-sector partition.
It asks whether a single current state could be stored exactly as
a small scalar-weighted, read-once binary decision diagram. We set
a budget of 2^(n-2) explicit nodes at an intermediate cut. There is
no computation of either full physical endpoint or of the bias
from such a diagram.

## Distinct residuals with an exact certificate

In a fixed product coordinate chart, regard the amplitudes as a function
of n bits. A scalar-weighted decision diagram has scalar edge weights,
a coordinate test at each internal node, and scalar terminals.
Along a path each coordinate may be tested at most once. Shared
nodes represent the same residual function up to one common scalar.
A diagram can skip a variable of a residual when the value does
not depend on it. It is not allowed to apply a fresh variable-dependent
weight or residual-basis transform on a scalar edge.

Removing the common powers-of-root-two normalization, every amplitude
after a literal sign-and-Hadamard prefix is an integer. A further
fixed partial Hadamard changes the common normalization but keeps
this property. Compute these integers modulo p. If two nonzero
residual vectors have distinct projective ratios in this field,
they are not proportional over the reals or complexes: proportional
integer vectors have all two-by-two minors exactly zero. Modular
collisions can only lower our counts. This is exact disagreement
evidence, not a claim that modular agreement proves equality.

For a **fixed variable order**, count distinguishable residuals at
the last single bit and at the last two bits. For the former, use
the ratio of the two residues and ignore zeros and plus/minus-equal
pairs. For the latter, use the two ratios to the base entry among
the first three entries of the four-entry residual. Require all
four residues to be nonzero, and the base to differ from its two
one-bit neighbors. This guarantees a real test of either possible
next bit; the node cannot be omitted. The counts at these two
levels require disjoint node labels. Minimize the sum over both
possible last bits in every last-two pair. This lower-bounds the
number of explicit nodes for **every** global variable order.

## Adaptive ordering: an edge-color bound

Now allow a different next variable at every node. Expand the
read-once paths to a decision tree and append missing coordinate
tests with identical amplitudes at any early scalar terminal.
The final sibling pairs form a perfect matching of the Boolean
hypercube. Each pair either comes from a true last-bit diagram
node, or has equal amplitudes because it comes from appended
tests. We allow all unresolvable, zero, and plus/minus-equal
pairs for free, which only weakens the screen.

Color each non-free undirected edge by its tested coordinate and
the pair of modular ratios, in the orientation zero bit to one
bit. Distinct colors cannot come from the same exact last-bit
node, even when the ancestors choose different variables.
If a color occurs on m edges of the entire cube, it can cover at
most m terminal pairs. This gives a first bound by putting the
largest color multiplicities together until they could cover
half the vertices minus all free edges.

A second bound uses the endpoints themselves. Give an edge of
multiplicity m weight at most 1/m, rounded down to an exact
multiple of 2^-20; free edges have weight zero. Any matching
using k distinct good colors has total weight at most k.
On the even vertices take the minimum incident edge weight as a
dual potential. On the odd vertices take the minimum difference
between the incident edge weight and its already assigned even
potential. These are feasible: the sum at either end of any
edge is no greater than its weight. Thus the sum of the vertex
potentials lower-bounds the weight of every perfect matching,
and therefore k. Check both orientations of the cube bipartition and take
the larger exact integer ceiling. This uses only a feasible
dual, not a claim to solve the minimum-color matching problem.

## Actual frozen checkpoints

Use true halfway cuts at eight banks for 15/16 and five banks for
18/10. Check both uniform physical coordinate charts and the
previously audited mixed chart at the corresponding cut. The mixed
18/10 halfway count is inconclusive, so the only additional cut
is bank six, still before the seven-bank state of that word's
compiled detector. The checked primes are 524287 and 524269.
All field and dyadic-potential arithmetic is exact.

| Word | Checkpoint | Chart | Fixed-order lower bound | Adaptive-order lower bound |
|---|---:|---|---:|---:|
| 15/16 | 8 | Z | 24,283 | 16,383 |
| 15/16 | 8 | X | 24,294 | 16,382 |
| 15/16 | 8 | mixed | 23,430 | 14,187 |
| 18/10 | 5 | Z | 179,200 | 83,303 |
| 18/10 | 5 | X | 181,279 | 128,645 |
| 18/10 | 5 | mixed | 55,008 | 5,597 |
| 18/10 | 6 | mixed | 129,962 | 37,537 |

The budget is 8,192 or 65,536 nodes, respectively. Thus the
materialized exact diagram fails that budget for both kinds of
ordering in all three examined 15-wire charts and in the uniform
18-wire charts. In the 18-wire mixed chart the fixed-order lower
bound crosses it by bank six, but the adaptive result remains
**unresolved**. The latter is not evidence that a small diagram
exists. For example, in the uniform 18-wire Z chart the dual
strengthens the capacity-only lower bound of 55,618 to 83,303.

The checker compares the modular evolution with a separate exact
integer Walsh implementation on 48 small programs and checks the
matching lower bound against 32 exhaustively enumerated four-wire
cases. The diagnostic itself uses individual residue arrays at
intermediate cuts, not a low-memory simulation. Counts are model
nodes, not byte or process-RSS measurements. This does not rule out
approximate sharing, non-coordinate subspaces, exact algebraic
circuits for the amplitudes, or direct scalar/readout contraction
that never materializes a state diagram.

~~~sh
node verify_factor_projective_diagram_screen.js
~~~
