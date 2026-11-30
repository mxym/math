# Support-normalized signed bucket contraction

The [fixed-error echo benchmark](FactorConstrainedSignedScaling.md)
found its biggest cost after substituting nonlinear triangular
equations everywhere. Those substitutions paid the correct physical
scale but made the remaining phases nonlocal. Here the same four
circuits are instead kept as local signed factors. A separate
nonnegative support message carries the normalization and lets us
round **only the signed ratio**. The resulting physical bounds are
independent of cancellations being typical.

## 1. Round relative to the successful path volume

After an exact initial path rewrite, write the contribution as
\[
 B=\Gamma 2^{-m}\sum_{x\in\mathbb F_2^m}\prod_i s_i(x_{S_i}),
                   \qquad |s_i|\le u_i,\quad u_i\ge0 .
\]
In the echo application the \(s_i\) are the signs of individual
phase monomials and the zero/one validity equations obtained by
averaging an isotropic multiplier set. Use \(u_i=1\) for a phase
sign and its exact validity indicator for a zero/one equation.
Do not substitute nonlinear pivot right sides into other rows.
The factor graph keeps equalities and shared data as local
dependencies. The product retains all signs.

Run variable elimination, consuming the factors containing a
variable once and producing their product summed over that variable.
Let \(U_j\) be its exact nonnegative envelope message, obtained
from the corresponding \(u\)-messages. Apply the same recurrence
to the signed messages. Before rounding, the new signed message
\(S_j\) obeys \(|S_j|\le U_j\). Set it to zero wherever \(U_j=0\)
and otherwise round \(S_j/U_j\) to a multiple of \(2^{-b}\) in
\([-1,1]\). Keep the exact \(U_j\). If the largest ratio error
on this message is \(\delta_j\), its local signed error is
bounded **pointwise** by \(\delta_j U_j\). In particular one
can take \(\delta_j\le2^{-b-1}\); the implementation also records
the actual maximum with exact rational comparisons.

For a fixed elimination forest, the total output error satisfies
\[
 |B-\widehat B|
     \le|\Gamma|2^{-m} Z \sum_j\delta_j,\qquad
 Z=\sum_x\prod_i u_i(x_{S_i}).
\]
Proof: products of exact and approximate signed children are each
bounded by the product of the \(U\)-children. Telescope the product
between exact and approximate children to bound the propagated local
error by that product times the sum of child errors in relative
units. Sum the two entries for the eliminated variable and add the
new local rounding error. The invariant is therefore an absolute
signed error bounded by \(U_j\) times the sum of errors of the
descendant messages and of \(j\) itself. The child computations use
disjoint source factors: each message is consumed once, even when
some variables appear in both child scopes. At the final product of
scalar messages, the same invariant gives the displayed result.
Thus no bound on unsigned versus signed cancellation ratios is
needed. Exact triangular pivots, even if not inlined, can
independently prove \(Z\le2^{m-h}\) when \(h\) variables are
uniquely constrained by the others. Here we compute \(Z\) exactly
in the support pass and use \(b\) such that
\(|\Gamma|2^{-m} Z\,m\,2^{-b-1}\le1/20\).

The nonnegative envelope pass can itself cost exponentially
much at unbounded width. Standard bucket elimination is due
to [Dechter](https://ics.uci.edu/~dechter/publications/r76A.pdf).
The point here is the support-relative *signed* certificate at
the physical scale, and its separation from large intermediate
degrees produced by inlining.

## 2. Two exact-arithmetic implementations of the same approximation

The dense implementation stores \(U_j\) as integer counts and
a signed ratio as an integer on the common denominator \(2^b\).
Suppose the bucket has \(l>0\) signed children. Multiply the
integers \(U_i a_i\), where \(a_i\) is a stored signed grid
numerator. After summing both values of the bucket variable,
divide that signed numerator by \(U_j2^{b(l-1)}\) and round
to the nearest integer. This is the new grid numerator \(a_j\).
A truly empty bucket contributes unsigned count two and ratio
one. Ties round away from zero.
No floating-point arithmetic enters the sign, the rounding
decisions or the certificate. Time is polynomial in the table
entry counts and the bit lengths of their integer weights.

The second implementation uses canonical ordered algebraic
decision diagrams for the two lanes \(U_j\) and \(U_j a_j\).
Use the bucket order as the decision order, identify equal
nodes, and memoize addition and multiplication of node
pairs. The support/sign terminal-pair rounding uses the same
integer division, only on reachable terminal pairs. If a
diagram skips the current variable, its two cofactors are
identical, and the sum still counts both assignments. This
implementation does not form the dense *intermediate* scope
tables; its work is governed by the visited diagram node and
node-pair counts. Explicit input factors in the echo tests
have small scopes. Neither diagram size nor induced width
is asserted polynomial on arbitrary circuits. For the
standard diagram representation see [Bahar et al.,
*Algebraic Decision Diagrams and their Applications*](https://doi.org/10.1023/A:1008699807402).

## 3. Same four circuits, fixed physical error 0.05

The circuits are the original six-CCZ-layer width \(6,9,12,15\)
pilot with the same seeds and output wire. Before any rounding
choose among the same 24 coordinate sets by minimum predicted
induced width and cells, not by the answer. For each selected
set the table also records what happens if we instead carry
out the full greedy triangular substitution on that **same**
input factorization. That alternative is a locality diagnostic,
not used for the rounded estimates.

| Width | Effective original factor variables | No-inlining bucket width | Table entries per lane | Same factors after full inlining: width |
|---:|---:|---:|---:|---:|
| 6 | 31 | 8 | 1,855 | 12 |
| 9 | 45 | 10 | 11,663 | 21 |
| 12 | 52 | 15 | 215,103 | 24 |
| 15 | 59 | 16 | 378,631 | 27 |

The largest explicit uncontracted terminal charts from the
earlier activation route had 16, 21, 25 and 26 free variables.
These are different per-route work measures, but the comparison
above within identical factors shows why not inlining matters.
The raw nonnegative physical path masses \(|\Gamma|2^{-m}Z\)
are \(4201/256,\ 64,\ 524279/8192,\ 7722699/65536\). They need
not be at most one. All four certificates use these measured
masses, not a guessed cancellation factor.

| Width | Signed ratio bits \(b\) | Rounded messages changing at least one entry | Certified error (rounded display) | Actual error vs exact gate sequence |
|---:|---:|---:|---:|---:|
| 6 | 13 | 16 | 0.012439 | \(197/262144\) |
| 9 | 15 | 22 | 0.020317 | \(3/8192\) |
| 12 | 16 | 31 | 0.013531 | \(497417/536870912\) |
| 15 | 17 | 33 | 0.013188 | \(421183/8589934592\) |

The two implementations agreed exactly, including their
rational error certificates. The maximum numbers of distinct
reachable nodes from a pair of rounded-support/weighted-sign
diagram roots were 649, 572, 8,053 and 26,672; the 15-wire
diagram arena allocated 185,969 distinct nodes in total,
including intermediate nodes. This is not a peak-memory
comparison. In one executor run the 15-wire selection and
diagnostic preprocessing took 1.26 seconds, the dense
two-pass contraction 0.41 seconds, and the diagram two-pass
contraction about 0.60 seconds in a separate run. The diagram
version is not faster at this size. The earlier activation
pipeline was about 46 seconds, while direct exact state-vector
evolution of this small circuit is still faster than either
new complete pipeline. None of the measured timings is
used in the proof or the accuracy checks.

Run `python3 verify_factor_support_normalized_buckets.py`
from the research directory. It checks 96 small signed error
systems, 80 dense-versus-diagram cases, and all four original
gate sequences; `--quick` keeps only widths 6 and 9. The main
open question remains how to find a contraction whose support
and signed intermediate complexity both stay polynomial on
general BQP inputs. Small rounding error and an ordinary
low-treewidth implementation are not evidence of that general
property.
