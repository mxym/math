# Six-layer fixed-error scaling with vectorized support buckets

This is a controlled fixed-depth benchmark, not a claim about every
24-wire circuit or arbitrary-depth BQP. On a predetermined 24-wire
echo, a certified approximate signed contraction reaches the
\(0.05\) physical-error budget faster than both implemented
same-machine reference methods, including a hard-pruned optimized
array state vector. At 18 and 21 wires it does not. The 21-wire
factorization is wider than the 24-wire one, so these observations
do not define a general crossover threshold.

## 1. Preserve exact supports; vectorize only the signed ratios

Use the [local support-normalized contraction](FactorSupportNormalizedBuckets.md),
on the same seeded families as the [original fixed-error pilot](FactorConstrainedSignedScaling.md).
Choose among the same 24 deterministic coordinate-isotropic
candidates by min-fill separator width and table entries.
Keep the local equations, not their fully inlined substitutions.
All of these steps preserve the physical scale \(\Gamma 2^{-m}\)
for the signed factor sum over the remaining \(m\) bits.

View a bucket's arrays as tensors. Their ordered axes align by
broadcasting, so each child requires no stored table of
projection indices. The support arrays use nonnegative integer
counts. An upper bound is twice the product of the child
maximum counts (replace zero caps by one when checking for
partial-product overflow). Use signed 64-bit integers only
when that bound is less than \(2^{63}\) and all its children
use that type; otherwise use exact Python integers. Therefore
the entire nonnegative support, including the scalar \(Z\),
is exact. This comparison tests the same bucket algebra and
a different implementation, rather than a new asymptotic
width theorem.

Suppose the two exact unsigned products at a bucket entry are
\(u_0,u_1\), their sum \(U>0\), and \(r_{i,\alpha}\) are the
stored signed ratios of the children on each cofactor. The
new exact local ratio before rounding is
\[
      r=\sum_{\alpha=0}^1 (u_\alpha/U)\prod_i r_{i,\alpha}.
\]
The stored ratios are dyadic grid points in \([-1,1]\).
In the implementation each count-to-float conversion,
division, multiplication, and addition is binary64 nearest
rounding. A certified pointwise local numerical budget is
\(\eta_j=(\ell_j+8)2^{-48}\), where \(\ell_j\) is the child
count. To see this, the conditional weights are nonnegative
and sum to one. Away from underflow, each weighted term has
relative error at most \(\gamma_{\ell_j+4}\), using the usual
\(\gamma_k=ku/(1-ku)\), \(u=2^{-53}\); the final addition
costs at most \(2u\) in absolute error. In the allowed binary64
range (counts at most \(2^{512}\), at most \(2^{20}\) children),
this is much smaller than the assigned budget. A subnormal
rounding error adds at most \(2^{-1074}\) in any one operation,
with subsequent multipliers bounded by \(1+O(u)\), also
absorbed by the same budget. At \(U=0\) set the signed
message to zero. Clipping the ratio to \([-1,1]\) cannot
increase its error. Then use binary64 nearest-grid rounding
to \(2^{-b}\) with \(b\le40\). These grid codes are exactly
representable. This contribution is at most \(2^{-b-1}\).
The final scalar product of the stored ratios is evaluated
as exact dyadic rational arithmetic.

Consequently the physical error is at most
\[
         |\Gamma|2^{-m}Z
                 \sum_j (2^{-b-1}+\eta_j).
\]
Choose \(b\) from this expression, not from a reference
answer. The checker rejects values outside its allowed
numerical range; there is no empirical tolerance for the
signed approximation. This uses the standard roundoff
model, as in [Higham, *The Accuracy of Floating Point
Summation*](https://nhigham.com/wp-content/uploads/2023/10/high93s.pdf).

## 2. Same-machine references and exact hard pruning

The state-vector reference applies contiguous binary64
Hadamard butterflies and diagonal CCZs on optimized
NumPy arrays. The readout is \(X_t\) just before the terminal
\(H_t\), equivalently \(Z_t\) after that Hadamard.
A backwards exact Pauli-type light cone removes gates
that certainly commute with the evolving observable.
Track bit masks of possible \(X\)- and \(Z\)-parts of its
Pauli expansion. An \(H\) swaps the two flags at its wire.
A diagonal CCZ is skipped if none of its three wires
has a possible \(X\)-part. Otherwise it leaves all
\(X\)-masks intact and may add \(Z\)-flags in its triple
(the other two coordinates suffice if the possible
\(X\)-part on this triple has just one wire). This follows
from the phase derivative of \(xyz\) under a binary
translation. It is a sufficient exact check, not an
approximate gate drop. Skipping a gate therefore preserves
the measured observable exactly.

The binary64 reference is not described as bit-exact.
For these sizes its roundoff enclosure is at most
\((2^n+8G+32)2^{-45}\), where \(G\) is the count of
remaining applied gates (the terminal \(H_t\) is evaluated
by the exact switch to \(X_t\)). In the proof, each
Hadamard butterfly has a componentwise relative rounding
error at most \(u\), with the same tiny absolute subnormal
allowance as above. Delaying the common \(2^{-h/2}\) scale
for a group of \(h\) Hadamards does not change the
corresponding relative norm estimate. Each group scale
has at most the single rounded \(1/\sqrt2\) constant
and a multiplication per entry. CCZ sign flips are
exact. Compounding these estimates bounds the norm error
by \(32u(G+1)\) for the stated ranges. The expected
observable changes by at most three times the norm
error, and ordinary summation of \(2^{n-1}\) products
with \(\sum|v_i v_{i\oplus2^t}|\le\|v\|^2\) is
well inside the displayed larger enclosure. No
cancellation in the floating answer is assumed.

The other reference is a greedy min-fill tensor-network
contraction of the hard-pruned raw, diagonal-compressed
path network, with no isotropic or Gaussian preprocessing.
No truncation is applied. It runs on integer sign tensors
modulo successive distinct primes below \(2^{15}\).
Reduce after every multiplication, so each intermediate
product fits a signed 64-bit integer. Chinese remaindering
recovers the exact scalar numerator once the modulus
exceeds \(2^{H/2+1}\), where \(H\) is the actual even
Hadamard count in the echo. This follows from the unitary
bound \(|\text{numerator}|\le2^{H/2}\). A predicted
separator above 24 or more than 20 million intermediate
entries per prime is reported as a resource stop before
allocation. This is a specified generic tensor-network
baseline, not a claim that an optimized package cannot
find a better contraction order. The faster hard-pruned
array state vector is shown separately.

## 3. Measurements

Each input has six forward CCZ layers, with the same
deterministic matching protocol as before and the output
wire \(t=\lfloor n/2\rfloor\). The approximate implementation
starts from the original unpruned echo; both references
are allowed the exact hard-pruning rule. A repeated
measurement uses one thread setting
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` and includes
the approximate algorithm's entire path conversion,
factor selection, support and signed contraction.
The tensor time includes raw path creation, planning and
all exact CRT rounds. Values below are from the same
comparison run, except separately labeled repeats.

| Width / depth | Raw path bits | Isotropic remaining variables | Bucket scopes / total entries per lane | Max separator | Certified physical error upper | Approx. s | Hard state vector s | Exact TN s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 / 6 | 200 | 61 | 61 / 259,311 | 15 | 0.038423 | 0.521 | 0.032 | 0.307 |
| 21 / 6 | 233 | 79 | 79 / 25,783,911 | 23 | 0.038320 | 3.031 | 0.347 | Capped (width 29) |
| 24 / 6 | 266 | 79 | 79 / 678,943 | 17 | 0.033579 | 2.076 | 5.287 | 3.992 |

The 18- and 24-wire exact tensor-reference biases are
\(26563/131072\) and \(3572201/16777216\).
The approximate estimate errors are about
\(0.00016247\) and \(0.00045266\), respectively.
For 21 wires the certified state-vector reference
enclosure bounds actual absolute approximation error
by \(0.000763\); there is no exact CRT result for that row.
The error certificates in the table are independent of
these reference comparisons. Hard pruning reduces the
24-wire forward sequence from 193 to 118 gates, including
48 to 28 CCZs, but leaves all 24 wires in the support.
It does not imply a smaller algebraic separator.

Two separate 24-wire repeats gave approximate times
1.096 and 1.055 s, hard state-vector times 7.129 and
6.029 s, and exact TN times 4.238 and 3.935 s; all
structural counts and signed estimates agreed.
Thus this fixed instance crosses both implemented
references end-to-end. On 18 and 21 wires the
approximation loses to the state vector, and no trend
through four integer widths is inferred. Preparation
dominates the 24-wire approximate run; on 21 wires
the unusually wide local scope makes the contracted
arrays dominate instead.

**Optional 27-wire run.** Under the same benchmark protocol
the signed method used 299 raw path bits, 90 remaining
factor variables, separator width 20 and 3,380,063 array
entries per lane. It took 1.588 seconds, compared with
68.225 seconds for the independent hard-pruned state vector.
Its physical error certificate was about \(0.04249\) and
the reference enclosure gives actual error at most
\(8.97\cdot10^{-5}\). The greedy exact TN plan has width
31 and was stopped before its main allocation; this is
not a comparison to every contraction order. A direct
30-wire state-vector timing was not attempted under
the memory budget of this benchmark.

For separating allocated slots from retained signed
values, the nonzero signed grid entries summed across
all stored message tables were \(63{,}192\),
\(1{,}070{,}608\), \(258{,}541\) and \(679{,}883\) on
18, 21, 24 and 27 wires. These are not a peak-memory
count; the vectorized implementation still materializes
the entire corresponding scopes.

Run `python3 verify_factor_vectorized_six_layer_scaling.py`
in the research directory with NumPy. It checks 108
random exact small factor networks, the reference
preprocessing and old exact small echoes, and the
fixed larger instances. Use `--extended` for the
27-wire run. Times are never asserted equal.
The next experiment is the operator-specific soft
exit: determine whether any coefficient weight on
a far site or coupling can be dropped with a valid
operator bound and reduce the **certified** scope,
rather than merely removing gates already outside a
hard light cone. These fixed-depth runs do not solve
the main construction problem for arbitrary BQP.
