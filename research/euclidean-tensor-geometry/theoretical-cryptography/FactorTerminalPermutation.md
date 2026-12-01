# An exact permutation detector for the last three banks

On the original frozen **18-wire, 10-bank** word, two audited partial
Fourier charts turn the last three banks and the true one-bit detector
into one explicit classical permutation observable. The first seven
banks still use a full amplitude array. This is an exact end-to-end
scalar speedup on that fixed word, not an exponential-space reduction.
The independent 15-wire/16-bank fixture does not admit the same
continuously monomial pullback.

## Block test for a monomial detector

In the alternating Fourier frame, fix a partial Fourier mask h.
A proper two-coloring of the triple matching tables assigns either one
or two Fourier axes to every gate (the complement mask is used for the
opposite orientation). A gate with one Fourier axis is a Toffoli
permutation. A gate with two is controlled by its untransformed wire;
it is identity on guard zero and is a flat 4-by-4 real matrix on
guard one. The latter is H tensor H times CZ times H tensor H.
Its entry for x,y is (1/2)(-1)^Q(x+y), with Q(x)=x1*x2.
Within one bank the gates are disjoint. Strip the Toffoli part M
by ordinary permutation conjugation, then let C be the product of
the guarded flat matrices. C is block diagonal, with each block
indexed by its fixed coordinates and its set of free two-bit pairs.
Within a block of r free bits the flat entries are
2^(-r/2)(-1)^Q(x+y), with Q the sum of the paired products.

For a signed permutation P, when is C^T P C still monomial?
For an input block A and an output block B let k be the number of
nonzero entries of the partial signed permutation P_(B,A). The
conjugated submatrix has squared Frobenius norm k. Any entry has
absolute value at most k/sqrt(|A|*|B|). Since k is at most the smaller
block size, if the block sizes differ or k is strictly smaller than
their common size, every entry is smaller than one. For k>0 this
contradicts monomiality. Thus the underlying permutation must carry
every block onto exactly one equal-size block.

In one matching pair of blocks write this bijection as p and its sign
bit as s. At input x the normalized column of the result is a Walsh
transform over the output block: removing its common quadratic phase
multiplies its entries by (-1)^Q_B. It is a signed basis vector exactly
when the remaining phase is an affine character. For input x=0 this
requires the corrected sign
s(u)+Q_A(u)+Q_B(p(u)) to be affine (in the output block coordinates).
As x varies, the remaining factor is
(-1)^(J_A x . p^(-1)(v)), up to a constant, where J_A is the
nondegenerate polar of Q_A. Since J_A x spans every linear functional,
the ratios require p^(-1) to be affine. Conversely, an affine
p(u)=b+Lu and an affine corrected sign c+ell.u make every transformed
column monomial. In these coordinates the new output y solves

~~~
L^T J_B y = ell + J_A x,
sign(x) = c + Q_A(x) + Q_B(y) + (J_B y).b .
~~~

This proves necessity and sufficiency; global nonlinear dependence on
the fixed coordinates is allowed. The formula also gives the new
classical permutation without building a dense matrix.

## Actual three-bank detector

Auditing the true readout from the end yields the following counts of
the **first** bank where the monomial pullback fails. Both choices for
the readout wire's partial Fourier basis are included.

| Original word | Proper masks | Bank 1 | Bank 2 | Bank 3 | Bank 4 |
|---|---:|---:|---:|---:|---:|
| 15/16 | 428 | 41 | 306 | 81 | 0 |
| 18/10 | 1,544 | 182 | 1,104 | 256 | 2 |

The two three-bank survivors are h=53186 and h=53194 (little-endian
bit masks). Both give the same all-positive permutation pi. For
input bit string x, put

~~~
g = x10 XOR ((x16 XOR x6*x9) * (x12 XOR x11*x14))
f = g * (x0 XOR x1*x15)
~~~

where products are Boolean ANDs. The output differs from x only by
flips at bits 9, 11, 12, 16, 17, with respective flip indicators
1, f, f*x14, x6, g. The checker derives the three-bank operator and
checks this formula on every basis input of its 15-wire causal support.
The written formula uses only 11 of those wires. It is an involution
and always flips bit 9. The first fourth-bank failure for the two
masks is certified respectively by a block-size mismatch and a split
of a flat block. This does not exclude a nonmonomial intermediate
representation, a different/local moving basis, or monomiality
returning at a still earlier endpoint.

## Exact scalar and same-machine cost

Transform the seven-bank prefix into either chart, with real
unnormalized state v initialized as a uniform unit-entry vector on
the computational support of the transformed plus input. The remaining
physical bias is

~~~
b = 2 * sum_(x: x9=0) v[x] * v[pi(x)] / ||v||^2 .
~~~

In both supported runs the amplitude arithmetic is exactly dyadic
binary64. The prefix denominator exponents q are 21 and 22; the
constant squared-norm exponents f0 are 9 and 8. The scaled dot sum
and its partial sums fit because 2q+f0 <= 52 and their absolute
magnitude is bounded by the squared norm via Cauchy-Schwarz.
The prefix gate sums also fit with q+ceil(f0/2)+3 bits.
The resulting exact physical bias is
**42647995605099/281474976710656**, agreeing with an independent full
integer Walsh computation in the original frame.

The specialized implementation applies 42 local kernels and then the
permutation dot, rather than 54 kernels and the final one-bank readout.
The working amplitude array still has 262,144 entries. On one Xeon
Platinum 8573C core (Node 24.22.3), 35 rotated timed calls per method
after warmup gave these three reproducible-process medians in ms:

| Repeat | Specialized h=53186 | Same h, one-bank detector | Fastest prior complete-frame control |
|---|---:|---:|---:|
| 1 | 6.627 | 7.893 | 8.209 |
| 2 | 6.720 | 8.052 | 8.058 |
| 3 | 10.772 | 12.715 | 13.682 |

This is about 15–17% less time than the exact same-chart one-bank
detector and 16–22% less than the fastest of the three older-frame
controls on those runs. The measurements include recognizing the fixed
table, allocating and initializing the state, building the local
kernel plan, propagation and the dot. They are for an audited,
**precompiled** detector: the one-time exhaustive chart discovery
and proof replay are not timed per call. This is not a claim that
first-time discovery repays itself on a single arbitrary circuit.

## Reproduce

~~~sh
python -B verify_factor_terminal_permutation.py
python -B verify_factor_terminal_permutation.py --full-reference
node verify_factor_terminal_permutation.js --benchmark
~~~

The Python checker includes 64 independent six-wire exact matrix
checks of the flat-block criterion, uses local witnesses for the failed
actual charts, and checks both actual positive permutation formulas.
Only the optional full reference runs the independent original-frame
18/10 state; it does not simulate the 15/16 endpoint. The JavaScript
benchmark is restricted to the audited 18/10 input and includes a
same-gauge control with a correct one-bank permutation detector, not
a slower full final-bank fallback.
