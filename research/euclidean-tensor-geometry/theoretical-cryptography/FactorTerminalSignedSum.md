# Ten signed permutations and one guarded factor for the actual 15/16 detector

The last three banks of the original **15-wire, 16-bank** word cannot
be fused into one signed permutation by the audited fixed partial
Fourier charts. The next test is exact, allows up to ten signed
permutations, and uses a stricter evaluation representation: after
extracting a single monomial, allow only one guarded local reflection
with active rank at most one eighth of the dense state width. A
separate benchmark gate asks for a consistent 10 percent end-to-end
time gain against the fastest existing control. The mathematical
operator and precision gates pass; the wall-time gate does not.

## Derive the detector without a chart search

In the fixed proper chart h0=6756 the last two banks give a signed
permutation. Three gates of the preceding bank can also be absorbed,
leaving triples {0,1,12} and {4,5,14}. The absorbed monomial is independent
of bit 1 and never changes it. Consequently a single Fourier transform
on that spectator preserves the monomial while changing the
{0,1,12} residual from a two-Fourier-axis Clifford to a one-axis
Toffoli. This picks h=6758 constructively, not by another enumeration
of charts. The new Toffoli is absorbed exactly. The sole remaining
nonmonomial gate is the guarded reflection R on axes 4 and 14,
controlled by bit 5.

Write x_i for the input bits and put

~~~
alpha = x0 XOR x1*x12
r = x11 XOR alpha*x14
u = x4*r
~~~

The signed monomial P flips bits 0, 10, and 12 with indicators
x1*u, x6, and u. Its sign bit is x7 XOR x2*r. The actual three-bank
effect is O=R P R. The operator construction uses no final state or
bias. It can be checked in the support of the local detector, 11 wires
in total.

## Exact permutation sum and smaller factorization

The integer matrix 4O in its local 2,048-label support has 1,280
columns with one nonzero, 256 with four, and 512 with eight. Its
maximum absolute row/column sum is ten. All its row sums of absolute
values are even; they agree with the respective column sums because
O is symmetric. Form a signed bipartite multigraph by writing an
integer entry z as |z| parallel edges of sign sign(z). At each
diagonal, add opposite-sign pairs to pad the row and column degrees
to ten. This preserves the actual matrix, and is possible because
the degrees are even and match on the two sides. The resulting
10-regular bipartite multigraph splits into ten perfect matchings,
one at a time by Hall's condition. The independent checker constructs
these matchings and resums all signed entries.

Thus O is exactly one quarter of the sum of **ten full signed
permutation matrices**, tensored with the identity on the omitted
wires. Ten is optimal for this equal-coefficient 1/4 format by the
absolute row sum bound. This does not claim optimality over arbitrary
real weights. Evaluating ten dense permutation dots is not the fast
implementation; use the factorization instead.

The factorization itself can be further restricted. Both R and P
preserve alpha, x11, and x5. In sector (alpha,x11)=(0,0), P is just
the independent bit-10 toggle and bit-7 phase; there it commutes with R.
Replace R by the identity in that sector, leaving R' elsewhere.
Then R' P R'=O exactly. The active rank of R'-I is 3*2^15/32=3,072,
since only three quarters of the enabled four-element blocks remain,
and each is rank one. This meets the 4,096 budget. The compiled
computation propagates the first 13 banks and the rank-limited R', then
evaluates one signed pairing. The kernel traffic proxy is 197 units
(194 prefix plus three residual), versus at least 222 units for the
15-bank proper-chart one-bank-detector baseline. The full 32,768-entry
amplitude array is retained.

## Full independent reference and precision

The independent integer implementations, one for the compiled factor
and one for the literal original-frame Walsh circuit, give the same
exact full-word bias:

**265563071560977371675/2361183241434822606848**.

The benchmark uses binary64. Its prefix amplitudes are exact: the
common dyadic denominator is 2^33, the initial unnormalized squared
norm is 2^8, and every intermediate butterfly sum fits below the
mantissa bound. For the final signed pairing, the sum of the
absolute summands is at most the squared norm, by Cauchy-Schwarz.
This also holds when paired terms are replaced by twice one term.
Round-to-nearest with u=2^-53 therefore gives normalized absolute
bias error at most gamma_(32769)=32769/(2^53-32769), strictly below
2^-37, independent of any reference output. No physical truncation is
used.

## Measured cost and limit

One Xeon Platinum 8573C core, Node 24.22.3, 20 warmups and 41 rotated
measurements per method; times below are process medians, in ms.

| Repeat | Compiled detector | Same chart, old detector | Fastest existing control |
|---|---:|---:|---:|
| 1 | 1.246 | 1.279 | 1.222 |
| 2 | 1.230 | 1.270 | 1.261 |
| 3 | 1.207 | 1.246 | 1.197 |

The comparison includes fixed-table recognition, local kernel plan,
initialization, contraction and readout. The one-time proof/discovery
is not charged per call, and the comparison still does not meet the
time gate. Lower kernel traffic does not imply a faster full scalar
here. The exact decomposition and rank certificate are the result;
this is not a new end-to-end 15-wire speed claim or a generic
complexity-class result.

~~~sh
python -B verify_factor_terminal_signed_sum.py
node verify_factor_terminal_signed_sum.js --benchmark
~~~

The Python verifier reuses the two preceding terminal-block theorem
implementations, not their chart enumeration routines. It does not
perform a new mask search.
