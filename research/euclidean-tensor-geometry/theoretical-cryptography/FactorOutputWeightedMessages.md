# Output-weighted compression of signed path messages

The [support-normalized bucket bound](FactorSupportNormalizedBuckets.md)
measures each local signed ratio error uniformly. This note gives each
separator assignment its exact weight in the **final** nonnegative
support. It permits omission of unimportant separator information
even when pointwise approximation would fail, without assuming that
the signs later cancel. The support calculation remains a bottleneck.

## 1. Exact adjoints of the nonnegative support

Use the same signed factor contraction as in the preceding note.
Each original factor has signed value \(s_i\) and nonnegative envelope
\(u_i\) with \(|s_i|\le u_i\). The physical scale is
\(\Gamma 2^{-m}\) for summation over \(m\) remaining bits. In the
unsigned run let \(U_j(y)\) be the exact bucket message on its
separator assignment \(y\), and let \(Z\) be the final unsigned sum.
We treat distinct factors as distinct, even when their values happen
to agree. Each message is consumed once.

Cut the unsigned computation at message \(j\). The rest is linear in
its table entries, with nonnegative coefficients \(W_j(y)\).
Equivalently \(W_j(y)\) is the derivative of \(Z\) with respect to
that table entry, holding the rest of the finite unsigned
arithmetic circuit fixed. In particular
\[
             \sum_y U_j(y)W_j(y)=Z.
\]
Compute these weights by a reverse pass through the same
sum/product operations. A sum passes its adjoint to both inputs;
a product passes its adjoint multiplied by the other inputs.
Prefix/suffix products handle exactly zero factors without
division. With explicit tables the reverse pass has cost
polynomial, and linear in the number of traced scalar arithmetic
operations up to integer bit complexity. This is the familiar
differential marginal calculation; see [Darwiche, *A Differential
Approach to Inference in Bayesian Networks*](https://people.cs.pitt.edu/~milos/courses/cs3710/readings/differential-darwiche.pdf).

In a signed run, let \(S_j\) be the unrounded message from its
current signed inputs, including earlier approximations, and
replace it by \(\widetilde S_j\) with
\(|\widetilde S_j(y)|\le U_j(y)\). Different buckets may use
different replacements. Then
\[
 |B-\widetilde B|
 \le |\Gamma|2^{-m}
       \sum_{j,y} W_j(y)|S_j(y)-\widetilde S_j(y)|.
 \tag{1}
\]
For each hybrid, keep the earlier signed substitutions and use
exact contraction after the chosen substitution. Above the cut,
other signed messages or leaves are dominated by their precise
unsigned envelopes. The absolute coefficient of a local signed
entry is therefore at most \(W_j(y)\). Replace the current
message and telescope over all substitutions. This proves (1)
even when every approximation choice depends on the preceding
approximations. It also shows that \(U_j(y)W_j(y)/Z\) takes the
place of a uniform distribution in deciding which ratios matter.
The zero case \(Z=0\) is exact. Assignments of weight zero can be
coarsened freely subject to the envelope bound.

## 2. Reducing which separator bits are carried

Seek \(\widetilde S_j(y)=U_j(y)c(\pi(y))\), where \(c\) has
dyadic values in \([-1,1]\) and \(\pi\) reads only selected
separator bits. For each selected value \(a\), one candidate
coefficient is the nearest permitted dyadic value to
\[
       \frac{\sum_{\pi(y)=a} W_j(y)S_j(y)}
            {\sum_{\pi(y)=a} W_j(y)U_j(y)} .
\]
Use zero if the denominator is zero. This weighted mean is
not asserted to minimize absolute error; accept the fit only
after computing its exact cost in (1).

The implementation first restricts attention to
\(\mathcal S_j=\{y:U_j(y)W_j(y)>0\}\). Gaussian elimination on
differences of its enumerated points gives a coordinate
projection injective on its affine hull. This loses no
supported information. Try coordinate prefixes of these
coordinates, accepting the shortest that satisfies the local
error allowance at a guaranteed sufficient grid resolution.
At that prefix also try coarser grids by exact comparison.
The safe grid bound follows because at full supported
resolution nearest dyadic rounding gives at most
\(2^{-b-1}\sum_y U_j(y)W_j(y)=2^{-b-1}Z\). No statistical test
is needed. The variable-grid convention devotes half the total
allowance equally to messages and half in proportion to their
dense table sizes; these local allowances sum exactly to \(0.05\).
Input factors are not rounded. All costs, shifts and rounding
are performed with exact integers and rational comparisons.

The signed coefficient table can thus be smaller than its
separator scope. This does not in itself shrink the needed
unsigned messages or the time to build exact adjoints. Nor
does the method guarantee a short projection for arbitrary
sign functions.

## 3. Physical full-support example that defeats uniform coarsening

Take \(m\) work wires and uniform exposed flags \((a,z)\), where
\(a\) has \(r\ge6\) bits and \(z\) has \(m\). Put
\(f(a,z)=(\prod_i a_i)z\). Let \(H(v)\) be an explicit nonconstant
polynomial-size reversible Boolean phase on \(m\) bits.
In the [four-data-Hadamard echo](FactorConditionalGaussianSigns.md),
use the linear characters \(f(a,z)\) on the first and third
internal paths and the phase \(H(v)\) on the middle path. The
flags are prepared and returned uniformly; the controlled
characters are reversible phase operations. Fusing the first
and third internal words into their sum \(u\) gives the actual
return
\[
   2^m\mathbb E_{a,z,u,v}
       (-1)^{u\cdot(v+f(a,z))+H(v)}.
\]
Averaging \(u\) pays the entire \(2^m\) and enforces
\(v=f(a,z)\) on the original physical expression. This is a
real amplitude of an ordinary unitary, which a coherent
interference test can read; no postselection is applied.

At the exposed signed message \((-1)^{H(v)}\), the normalized
weight in (1) is a point mass \(1-2^{-r}\) at zero plus
\(2^{-r}\) times uniform measure. Every \(v\) has positive
weight, so no affine-hull reduction or exact zero-region
argument applies. Replacing the whole signed message by
\((-1)^{H(0)}\) nevertheless costs at most \(2^{1-r}\), less
than \(0.05\). For nonconstant \(H\), a pointwise bound cannot
justify any constant approximation at this accuracy: the
original ratios take both signs. The power of the example is
the output-dependent weighting, not hardness of the circuit
family.

## 4. Replay on the existing four-width pilot

On the same four six-layer echo circuits and the same local
factor/order choices as the previous bucket pilot, the
variable-grid approximation gives:

| Width | Signed coefficient slots before / after | Coefficient bits before / after | Messages dropping a separator bit | Actual error |
|---:|---:|---:|---:|---:|
| 6 | 1,855 / 1,855 | 27,825 / 19,233 | 0 | \(2625/2097152\) |
| 9 | 11,663 / 11,123 | 198,271 / 157,524 | 5 | \(5/8192\) |
| 12 | 215,103 / 213,638 | 3,871,854 / 2,890,577 | 7 | \(13431/268435456\) |
| 15 | 378,631 / 368,237 | 7,193,989 / 5,305,045 | 9 | \(1825379/2147483648\) |

Bits here count a sign bit and \(b+1\) magnitude bits
for each grid numerator, including the endpoints. This is a
fixed-length coefficient count, not total or peak memory.
No support affine hull shrank on these four circuits, and the
largest signed scope widths remained \(8,10,15,16\). The
variable-grid physical certificates are approximately
\(0.02088,0.02136,0.02001,0.02262\), all strictly below \(0.05\).
A separate fixed-grid weighted variant, also replayed,
certifies about \(0.00425,0.00744,0.01002,0.00383\) while
using the original grid precision. Those are certificates
for that different compression, not errors of the variable
grid above. The reverse pass plus adaptive fits add runtime,
rather than beat the unweighted pilot on these sizes.

Run `python3 verify_factor_output_weighted_messages.py`.
It checks the adjoint normalization on every message,
200 small exact comparisons, eight true-scale full-support
families (including direct small raw-path sums), and the
independent exact gate-sequence reference at all four widths.
Use `--quick` for the two smaller echoes. The unresolved
general issue is whether an arbitrary BQP circuit has a
compact computable nonnegative envelope and a compact
enough weighted signed projection. No such theorem is shown.
