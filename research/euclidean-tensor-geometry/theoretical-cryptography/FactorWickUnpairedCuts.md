# Arbitrary factor grouping still leaves wide Wick cuts on the frozen words

The [ordered Wick tree simulator](FactorWickFrontierTree.md)
has a useful small-width class, but the two frozen H/CCZ words
do not acquire a narrow interface merely by abandoning whole
banks. In the same **literal dual-rail factorization**, even an
arbitrary binary tree on individual even factors has a cut
rank at least **30** on 15/16 and **36** on 18/10, unless one
leaf is larger still. This includes trees that put an occurrence
and its adjoint on opposite sides. The screen uses only the
gate tables and the actual encoded input, not a computed state or
reference output.

## 1. A single wire contributes its cyclic cut count

Encode each logical qubit in two rails. In the encoded plus
input its two real single-particle modes \(p=(a+b)/\sqrt2\)
and \(f=(a-b)/\sqrt2\) are occupied and empty, respectively.
The literal diagonal CCZ decomposition contains a three-rail-Z
factor for each actual triple. In the interaction picture that
pushes the written Hadamards but does not recompile the diagonal
factors, its two Majorana directions on a given wire use:
* the mode \(b=(p-f)/\sqrt2\) in even banks;
* the mode \(f\) in odd banks.

We use only **these top-degree factors** and ignore the
singleton, pair and readout slots for this rank lower bound.
There is one top occurrence per wire per bank on each side of
the actual echo. In the ordered echo, the first \(d\) banks
ascend in their adjoint copy and the next \(d\) descend in
their forward copy. The first and last occurrence on every
wire therefore both use the even-bank mode. Within one bank
the order between different triples is irrelevant here.

Let \(i\) be an occurrence on the \(A\) side of any tree cut,
and \(j\) one on \(B\), both touching the same wire. Write
the rail mode for slot \(i\) as \(o_i p+e_i f\).
In the plane of the two Majoranas, the ordered two-point
block is
\[
 \operatorname{sgn}(j-i)(o_i o_j+e_i e_j)I_2
       +i(e_i e_j-o_i o_j)
                    \begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
Here the real part keeps the true occurrence order; the skew
covariance part does not acquire that order sign.
Since \(e_i\ne0\), diagonalize the common two-by-two axis
matrix over the fixed field and remove nonzero row/column
scalars. The cut rank on this wire is the sum of the ranks of
two small scalar matrices:
\[
 \begin{aligned}
 M_{+}(i,j)&={\bf1}_{i<j}-r_i r_j{\bf1}_{i>j},\\
 M_{-}(i,j)&=r_i r_j{\bf1}_{i<j}-{\bf1}_{i>j},
          \qquad r_i=o_i/e_i\in\{-1,0\}.
 \end{aligned}                                                  \tag{1}
\]
The value is \(-1\) for even banks. The Gaussian input is a
product of the encoded cells, so different wires give disjoint
cross blocks after selecting these slots.

For each chronological \(A\)-to-\(B\) change, select the last
\(A\) and next \(B\). The corresponding minor of \(M_+\)
has ones on and above its diagonal and nonpositive entries
below. Subtract each previous row from the next (from bottom
to top); the difference rows pivot at the immediately previous
column, with a nonzero negative entry. The original first row
then pivots in the last column. Thus each \(A\)-to-\(B\) change
contributes one to a rank lower bound. Interchanging the two
sides, or using \(-M_-^{\mathsf T}\), gives the corresponding
bound for \(B\)-to-\(A\) changes.

There is an extra contribution when the first and last sides
differ. Suppose the first is \(A\) and the last \(B\).
Use all \(m\) internal \(B\)-to-\(A\) changes in a minor of
\(M_-\), adding the first \(A\) as a row and the last \(B\)
as a column. The selected order is
\[
 i_0<j_1<i_1<\cdots<j_m<i_m<j_{m+1}.
\]
Both added endpoints are even. Subtract
\((r_{i_l}/r_{i_0})\) times row zero from row \(l>0\).
The result is triangular on the first \(m\) columns of the
lower rows, with respective diagonals \(-1-r_{i_l}r_{j_l}\).
The last column is zero there and is one in row zero.
The proof with first \(B\), last \(A\) is the transpose
version. Hence the one-wire rank is at least the number of
side changes in its **cyclic** occurrence list.

The argument applies to arbitrary regrouping of the factors;
the Wick matrix entries still use the original operator order,
as required for the physical contraction. It does not assert
that the underlying noncommuting gates can be rescheduled.

## 2. The resulting balanced-cut computation

Make vertices from the top occurrences, and edges along
consecutive occurrences of each wire in that cyclic order.
The central reflected half and the closure both join copies
of the same whole bank; use the genuine edge multiplicities.
If the sides of any cut are \(A,B\), the number of edges
crossing is the sum of cyclic changes just proved to be a
lower bound for the rank. For a cut respecting every
adjoint pair, the central and closure edges do not cross,
and the two half counts coincide. It suffices there to use
twice the number of edges in the forward **path** of banks.

To get a lower bound on *any binary factor tree*, count the
top factors as tags on its leaves, giving zero weight to
other factors. With \(v\) tags, there is a cut with between
\(v/3\) and \(2v/3\) on one side, unless a single leaf has more
than \(2v/3\) tags. To see this, descend a child containing
more than \(2v/3\) while it exists. If the final node is not a
leaf, one of its two children has the required count. If
it is a giant leaf, the simulator's leaf-slot parameter is
already bigger than 30 or 36.

The balanced path or cycle minimum is computed by an exact
row-layer dynamic program. For each bank subset \(s\), let
\(V_j(s)\) be the wire mask assigned to that side by the
chosen actual triples. The transition cost to subset \(t\)
in the next bank is
\[
                          |V_j(s)\mathbin\triangle V_{j+1}(t)|.
\]
Keep the last subset and the total number of chosen vertices.
For the cycle, fix each possible first subset successively
and charge the return edge. By complement symmetry only
total counts from \(\lceil v/3\rceil\) to \(\lfloor v/2\rfloor\)
are needed for the final minimum. The computation does not
enumerate all cuts at once. With \(m=n/3\) triples per bank,
the cycle takes \(O(d\,v\,2^{3m})\) elementary steps, with a
short exact traceback.

| Actual word | Paired tags | Balanced forward path minimum | Unrestricted tags | Balanced echo-cycle minimum | Width floor in either model |
|:---|---:|---:|---:|---:|---:|
| 15/16 | 80 | 15 | 160 | 30 | 30 |
| 18/10 | 60 | 18 | 120 | 36 | 36 |

The checker includes all 5,460 side assignments for single-wire
echoes of depths one through six, using exact modular matrix
rank, and four small exhaustive cut checks against the dynamic
program. The minima above are exact for the graph cost; the
**actual** Wick rank at a cut can still exceed that cost.

This is an offline obstacle to getting a small raw Wick
interface by changing the tree, even at the individual-factor
level in this literal expansion. It is not a lower bound on
the number of nonzero exterior messages, peak RSS, runtime of
every simulator using this encoding, or algorithms using a
different compilation or additional cancellation. No new
physical endpoint simulation is used, and no unrelativized
P versus BQP conclusion follows.

~~~sh
node verify_factor_wick_unpaired_cuts.js
~~~
