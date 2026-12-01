# Joint elimination in the two-copy difference path

This is an exact cross-layer scalar reformulation of the single-bit
physical bias, independent of forward conditional-state branching. It
eliminates all common coordinates of the two paths first, and then sums
whole interleaved difference banks by constrained binary Gaussians. A
gate-only screen on the two original frozen words rejects **literal
enumeration of the fixed parity**, unless one can first aggregate or
eliminate many parity assignments. No complete frozen output is computed.

## Eliminate the common path first

Let f_j(x) be the XOR of the CCZ monomials in bank j,
for j=0,...,d-1. In the original frame, start all qubits in plus,
apply those sign banks with full Hadamards between consecutive banks,
and measure X_t at the end (a final H_t converts this to a physical
Z_t read). The two conventional amplitude paths x and y are
identified at the terminal bank by y_(d-1)=x_(d-1)+e_t.
Both paths have normalization 2^(-nd/2), including the initial plus
state.

Write y_j=x_j+delta_j. The difference endpoints are
delta_(-1)=delta_d=0 and delta_(d-1)=e_t. The two Hadamard phases on an
edge give, modulo two,

~~~
x_j . delta_(j+1) + delta_j . x_(j+1) + delta_j . delta_(j+1).
~~~

Thus the common variables x_j separate completely by space and time:
each local triple can sum its three bits exactly. Write a for the
three-bit difference on that triple and h for the restriction of
delta_(j-1)+delta_(j+1) to that triple. The cubic derivative is zero for
a=0, and for a!=0 is the indicator of the two points 111 and 111 XOR a.
Its normalized local transform is

~~~
T(0,h) = I[h=0]
T(a,h) = I[h=0] - (1/4)(-1)^wt(h)(1+(-1)^(a.h)),    a!=0.
~~~

The supported cells satisfy a.h=0, including those with a=0. Summing
over the triples in a bank, all consecutive difference dot products
are therefore equal; the zero boundaries force them to be zero. This
removes the remaining two-path Hadamard edge signs. Factoring the local
(-1)^wt(h) signs leaves only the telescoped sign
(-1)^(wt(delta_0)+wt(e_t)). In this gauge the kernel is exactly:

| Cell | Condition | Weight |
|---|---|---:|
| a=0 | h=0 | 1 |
| a!=0 | h=0 | 1/2 |
| a!=0 | h!=0, a.h=0 | -1/2 |
| otherwise | | 0 |

The resulting signed difference-path sum is the normalized physical
bias, not a comparison of phases and not a probability of individual
difference paths.

## Joint Gaussian contraction across alternating times

Specify all difference labels on one temporal parity, or more
generally fix enough labels that no two unassigned banks are adjacent.
At a fixed nonzero a, impose the linear relation a.h=0. After solving
for one coordinate where a has a one, two other coordinates u,v of h
are free. The sign of its kernel is (-1)^(u+v+uv). A fixed zero a
imposes h=0. The different temporal layers' unknown bits can thus
be eliminated jointly, rather than expanding a readout Pauli table or
propagating conditional stabilizer states.

At an unassigned a its h is already fixed. The same kernel becomes

~~~
h=0:    (1/2)(1 + I[a=0])
h!=0: -(1/2) I[a.h=0] (1 - I[a=0]).
~~~

Expand each of these zero-pin corrections into its two terms, discarding
a pin known impossible from supplied affine constraints. For a chosen
set of pins, all constraints across all unknown layers are linear; the
remaining sign is one binary quadratic polynomial, including the boundary
sign. Gaussian elimination solves the affine equations. Within their free
coordinates, eliminating an edge term uv of the quadratic uses
sum_(u,v) (-1)^(uv+uL+vM)=2(-1)^(LM). This evaluates the whole cell
exactly by binary elimination. If p pin corrections remain, the
conditional contraction costs at most 2^p Gaussian calls of polynomial
bit complexity in the space-time word size. It does not enumerate the
affine solutions inside each cell. This is an algorithm for a
**conditional** scalar, not a claim that the unrestricted number of
conditions is small.

## Actual parity cost screen

For each temporal parity, the checker provides a literal backward tail
from the true endpoint, ending at a difference a whose support meets
all triples of the relevant early banks. On one parity, repeat this
a in the early banks. Every intervening free bank then has h=0 and
arbitrary local a, while the fixed banks impose their one linear
orthogonality equation per active triple. At the initial boundary,
if delta_0 is unassigned, h can be nonzero. On each such triple impose
one independent unit-bit equation to ensure its difference is nonzero,
and the required orthogonality equation. These additional equations
only restrict the witness family. Verify the fixed tail, all equations,
and the rank (including affine consistency) directly from the actual gates.

| Original word | Free even-parity dimension in witness | Free odd-parity dimension in witness |
|---|---:|---:|
| 18/10 | 25 | 19 |
| 15/16 | 51 | 46 |

Each witness gives at least 2^dimension **distinct feasible fixed-parity
assignments** if an algorithm enumerates that parity and then eliminates
the other one. Each has a supported completion. Both orientations
already exceed the dense frame's 2^n entry count, and hence the
preflight budget of 2^(n-2) raw conditioning assignments. This is a
lower bound on *raw feasibility*, not on how many conditional signed
scalars survive cancellation. In particular it is not a time or
complexity lower bound on joint algorithms that aggregate the conditions
before materializing them.

For a positive example of joint elimination on the actual 18/10 word
without pretending to compute the endpoint, the checker also integrates
over each **restricted** witness box while fixing the rest of the word.
Only 12 pin corrections can contribute in either box. The signed
contributions to the true physical scalar are respectively 589/2^44
(19 free bits) and 69/2^41 (25 free bits). Of the at most 4,096 cells,
684 and 568 satisfy the affine constraints, and 289 and 12 have nonzero
Gaussian sums. The unpinned cell vanishes in both boxes, so the signed
pin corrections cannot be inferred from raw path support. These are
individual signed contributions, not the full scalar, a bias
approximation, or a guarantee of speed. The actual long-word
parity-expanded endpoint is not run.

## Reproduce

~~~sh
python -B verify_factor_two_copy_parity_gauss.py
~~~

The standard-library checker verifies all 64 local three-bit derivative
transforms, 120 constrained Gaussian sums against direct Boolean
tables, 36 independent small signed-walk enumerations against
original-frame integer simulation, and 501 exact parity-conditioned
scalar comparisons. It also checks the actual fixture equations and the two
18-wire restricted Gaussian contributions. No large frozen trajectory
or reference endpoint enters any bound.
