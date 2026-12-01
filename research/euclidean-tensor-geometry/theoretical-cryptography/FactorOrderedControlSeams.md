# Ordered control flags with coherent wide-label seams

This is an exact deterministic simulation class, not a refinement of the
fixed 18-wire memory constants. There are exponentially many static label
sectors and the seams mix them coherently, but the scalar only needs
prefix-to-seam and source-to-readout kernels. Those kernels admit a
short transfer computation when the chronological control order matches
the order of the label bits.

## Model

The label register has k bits b, and the separate payload has dimension D.
The chronological block-diagonal controls are A_r(b), r=0,...,k-1.
Each is a real dyadic orthogonal payload matrix, chosen using the two
neighboring label bits (b_r,b_(r+1)); fix the nonexistent last neighbor
to zero. The global gate is diagonal *in the label* but can implement
genuinely different payload actions in every sector.

At marked times s_j, after that many controls, insert the coherent
shallow-in-payload seam

~~~
I - 2 |chi_j><chi_j| tensor P_j .
~~~

Here P_j is a real dyadic orthogonal payload projector, and the label
state is

~~~
< b | chi_j > = 2^(-k/2) (-1)^( l_j . b + sum_r e_(j,r) b_r b_(r+1) ).
~~~

The initial state is chi_0 tensor v_0, before all controls, with
s_0=0. Read a fixed payload Hermitian effect O, in particular the
physical Z on one output qubit. The label phases may vary at every
seam and the projectors do not have to commute. A bounded window
larger than two can be used in place of nearest neighbors, provided
all label phase interactions and chronology-aligned control scopes
fit within that window.

## Stream only the injected payloads

A seam adds a new product term, rather than requiring a new copy for
each previous sector. Keep one payload vector v_i per past injection.
At time t the actual state is the sum over those i of

~~~
sum_b <b|chi_i> |b> tensor A_(t-1)(b) ... A_(s_i)(b) v_i .
~~~

This follows inductively: a block-diagonal control advances each
suffix product, and a seam adds a single term with label chi_j and
payload

~~~
v_j = -2 P_j sum_(i<j) K_(j,i) v_i
K_(j,i) = 2^(-k) sum_b (-1)^(q_i(b)+q_j(b))
          A_(s_j-1)(b) ... A_(s_i)(b) .
~~~

Here q_i is the displayed unary-plus-nearest-neighbor exponent.
Only the product applied to v_i is needed; the full K matrix
need not be stored. After all injections, form one scalar
contribution per ordered pair (i,j):

~~~
2^(-k) sum_b (-1)^(q_i(b)+q_j(b)) Tr[ O L_i(b) v_i v_j^T L_j(b)^T ],
~~~

where L_i is the tail from s_i through the last control. These
include all interference between different injections.

## Chronological transfer, not an enumeration of static sectors

The pair of label phases contributes only unary signs and
nearest-neighbor signs. A left-to-right transfer can remember the
current bit and choose the next. For a seam kernel, the messages
are payload vectors; at stage r apply A_r if it is in the required
interval, multiply the local sign, and add into the next-bit
message. The update preserves true chronological order even when
the matrices do not commute. Sum the final message and divide
by 2^k.

For a readout pair, the messages are D-by-D matrices. Initialize
with v_i v_j^T. At stage r multiply by A_r on the left if r is
in the i-tail, and on the right by A_r^T if r is in the j-tail.
Finally take the trace against O. The transfer can accumulate
one pair at a time; it does not materialize the state over all
label assignments, nor a table of all pair kernels.

For m seams and a width-w label window, this yields
O((m+1)^2 k 2^w D^3) arithmetic and
O((m+1)D + 2^w D^2) coefficient working storage, excluding
the circuit description. With real dyadic data, exact bit lengths
are polynomial: each transfer adds at most k plus the sum of
its gate denominator exponents, and only m such increments can
nest. Numerator growth is bounded by the finite summation and
matrix products, or by the norms of the actual unitary states
and injection vectors. Thus bounded window and logarithmic
payload width give a uniform polynomial-time exact simulation
class even when the rank of all used label coordinates is k.
The theorem is a sufficient structured-circuit result, not a
claim about general quantum circuits.

## A long physical instance

The standalone checker treats k=96 labels and two payload qubits.
Stage r flips the second payload qubit exactly when
b_r=1 and b_(r+1)=0. This is a physical Toffoli with one negative
control (a CNOT for the final one-variable stage). There are at
least 2^48 distinct static control histories: set each odd-indexed
label bit to zero and vary every even-indexed bit. Each individual
control truth table depends on all its indicated bits and has no
nontrivial translation period; collecting them uses all 96 labels.

Insert a seam every four control stages, 24 in total, using payload
ray |+,0> and distinct label rays with a single quadratic edge at
positions (0,1), (3,4), ..., (69,70). Each label ray has full
support over the 2^96 labels. Distinct rays here have overlap 1/4,
so the associated rank-one joint projectors do not commute.
Their preparation is a Clifford circuit, and a reflection about
the prepared product can be implemented with a
multi-controlled phase and polynomially many clean-ancilla
Toffolis, followed by uncomputation. No exponential gate table
is supplied in the instance.

Initial label and payload are |+>^96 and |00>. The true first
payload Z expectation, including all seams, is

~~~
2718575411811398133353949600718975497724467
 / 5575186299632655785383929568162090376495104
~~~

(about 0.48762). Removing the seams leaves the same controls but
gives bias exactly one. This is a genuine physical effect of the
seams, not only a representation count. The solver uses 300
vector transfer calls and 325 matrix transfer calls using
real symmetry. It also agrees with independent exact
full-sector simulations on 48 smaller randomized circuits.

## Gate-only applicability screen on the original frozen words

Do not infer a simulation of the original 15/16 and 18/10 circuits.
There is a direct obstruction to the raw fixed product split in
the original alternating frame with only two payload wires and a
small number of global rank-one label terms per reflected bank.

Give the representation a free arbitrary label-block-diagonal
term. A complete reflected bank has an all-label triple disjoint
from the two payload wires. Fix unequal input and output labels
on that triple, and fix both payload indices to the same
computational value. The diagonal summand contributes nothing to
this submatrix. The chosen triple contributes a nonzero scalar,
and all other triples act as a tensor product. For a remaining
triple with r payload pins, its projected matrix on the
3-r labels is I minus 2^(1-r) times the projector onto their
normalized all-minus state. Its rank is full except for
r=1, when it is 3 of 4. Consequently the off-sector submatrix
rank is at least (3/4)^2 2^(k-3), where k=n-2. Each global
rank-one label term tensored with a payload operator has rank at
most one in that submatrix, so at least that many terms are needed
even after grouping the entire bank.

On the two actual gate tables the minimum of this rank over
the reflected colors and all two-wire payload choices is 576
and 4,608, respectively. This exceeds a low-rank seam budget
already at one bank; neither original full endpoint is run.
The screen is for this raw product split and rank-one correction
format, not for recoding, state-specific cancellation, or other
simulators.

~~~sh
python -B verify_factor_ordered_control_seams.py
~~~
