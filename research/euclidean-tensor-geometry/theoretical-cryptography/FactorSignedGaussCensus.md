# Exact signed conditional Gauss census in two physical echo paths

The recently extracted Gaussian charts of the nine- and
twelve-wire H/CCZ echoes admit independent exact replay by
simultaneously tracking the signs, zeros and ranks of their
conditional quadratic sums. In these charts **even deleting
every zero exactly does not make an unsigned error certificate
small**, despite about 99% of flag words giving zero. At the
physical scale the unsigned masses are exactly \(104859/16384\)
and \(3231687/262144\), about 6.400 and 12.328. Their signed
difference is much smaller. This is a concrete stress-test of
the ongoing signed approach, not a new value of the known
echo biases, a universal approximation, or a proof of
\(P=BQP\).

## 1. What to count and why rank alone is not enough

Start from a justified signed identity
\(\beta=2^\gamma\mathbb E_{u,z}(-1)^{F(u,z)}\), with all variables
uniform and \(\mathbb F_2\)-valued. The public flag word \(u\)
has \(a\) bits and the data word \(z\) has \(d\) bits.
For each fixed \(u\), assume \(F\) is a Boolean quadratic in
\(z\), possibly with arbitrary dependence of the coefficients
on \(u\). Define \(g(u)=\mathbb E_z(-1)^{F(u,z)}\) and
\(k(u)=\operatorname{rank} B_{F(u,\cdot)}/2\).
For each \(j\), let \(p_j,n_j,o_j\) count respectively
\(g=+2^{-j}\), \(g=-2^{-j}\), and \(g=0\) among
those flag words with \(k(u)=j\). The zero entries can
occur at a high rank when the remaining affine
character is nontrivial on the polar radical.

The two distinct answers are
\[
 \beta=2^{\gamma-a}\sum_j2^{-j}(p_j-n_j),\qquad
 U=2^\gamma\mathbb E_u|g(u)|
      =2^{\gamma-a}\sum_j2^{-j}(p_j+n_j).                           \tag{1}
\]
Thus even an ideal conditional screen that knows every
nonzero magnitude, including every radical zero, but
applies a triangle bound instead of using signs,
certifies only \(|\beta|\le U\). The fact that \(U>1\)
does not contradict physical normalization: it is a
sum of intermediate absolute contributions, not a
probability or a fidelity. One could use additional
unitarity information to get \(|\beta|\le1\); neither
of these bounds alone gives a small additive error for
discarding the residual.

## 2. A synchronous exact pivot rule

Represent any coefficient of the current \(z\) phase
over a batch of flag words by its Boolean truth mask.
Store its constant, all linear terms, and its symmetric
zero-diagonal quadratic polar. Boolean XOR, AND, OR on
masks implement addition, multiplication and existence
of a nonzero coefficient pointwise. Exact population
counts read out the number of flag words in a mask.

For each still-live assignment, in the remaining
quadratic block choose the lexicographically first
nonzero polar edge. To do so across a batch:

1. Take the first endpoint by successively OR-ing each
   remaining row above its diagonal and intersecting
   with the not-yet-assigned mask. For each such
   disjoint mask, swap that endpoint into the first
   variable slot only there.
2. Among masks with an edge, take the lexicographically
   first neighbor in that row the same way. Swap it into
   the second slot. These swaps are exact Boolean
   variable permutations at each flag word; the
   coefficient exchange between \(a,b\) with mask \(m\)
   is to XOR \((a\mathbin{\mathrm{XOR}}b)\mathbin{\mathrm{AND}}m\)
   into both coefficients. The pivot is now one
   simultaneously in the first two slots at every
   live flag word.
3. Where there is no edge, finish immediately. The
   remaining phase is affine. A nonzero remaining
   linear coefficient makes the normalized sum zero;
   otherwise the constant sign decides positive or
   negative. Count these masks at the current number
   of completed pivots, then remove them from the
   live set.

For the still-live masks the phase has the form
\(xy+xL(z')+yR(z')+F_0(z')\) with \(L,R\) affine.
The exact two-bit identity is
\[
 \mathbb E_{x,y}(-1)^{xy+xL+yR+F_0}
                  =2^{-1}(-1)^{F_0+LR}.                           \tag{2}
\]
For example the constant gets \(L_0R_0\), a linear
coefficient \(i\) gets \(L_iR_0+R_iL_0+L_iR_i\), and
a quadratic coefficient \(ij\) gets \(L_iR_j+L_jR_i\),
with all arithmetic Boolean and \(z_i^2=z_i\).
These are again mask operations. The phase values
outside the new live set no longer affect any
decision, so the matrix updates there need not be
scrubbed. Each pivot contributes exactly a factor of
\(1/2\), removes two data variables, and removes
two units of polar rank by the usual Schur complement.
This inductively proves the entire rank-and-sign
census, including cases that terminate with a
nonzero linear term. No sign is assigned by a rank
calculation alone.

There are \(O(d^2)\) mask operations per stage:
the endpoint scan and all its conditional swaps,
the neighbor scan and its swaps, and the Schur update
each fit this bound. Thus there are \(O(d^3)\) mask
operations overall, plus construction of the coefficient
masks from the explicit ANF and the final mask counts.
A batch with \(2^b\) flag words needs
\(O(d^2 2^b)\) bits for current coefficients, plus
the input mask cache. Performing all
\(2^{a-b}\) batches still has an exponential flag cost;
there is no universal polynomial-time assumption.
Conversely the same Boolean proof applies to
genuinely compact exact mask representations, if
their operations and satisfying assignment counts
are efficient on every encountered mask. For
example an a priori small ordered decision diagram
execution would be an exact certificate, but is not
established for general circuits or for these echoes.
The ordinary signed quadratic identities are
related to the binary form description of stabilizer
circuits in [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125).
We claim no priority on these identities or on
bit-packing Boolean tables.

## 3. Full exact replay in the physical charts

Use the first two
[fixed Gauss charts](FactorConstrainedActivationHulls.md),
with their cubic supports independently checked in
[the two-direction supplement](FactorQuadraticOffsetGauges.md).
The original 69- and 86-variable phases are reconstructed
from the same H/CCZ source gates. Completing the fixed
nondegenerate 22- and 26-bit Gaussian work blocks
has positive factors \(2^{-11}\) and \(2^{-13}\).
Thus the residuals have \(a,d,\gamma=(21,26,19)\)
and \((27,33,24)\), with sparse signed ANFs of 77
and 97 monomials. The script checks the exact
Gaussian identity and the degree in each of the two
data/flag words before building the mask batches.

The complete counts are the following; ranks
not listed have zero flag words.

| Echo | Half-rank \(j\) | Positive \(p_j\) | Negative \(n_j\) | Zero \(o_j\) |
|---|---:|---:|---:|---:|
| 9 | 7 | 16 | 32 | 20256 |
| 9 | 8 | 468 | 331 | 350972 |
| 9 | 9 | 1766 | 1452 | 843426 |
| 9 | 10 | 5381 | 4871 | 663500 |
| 9 | 11 | 5267 | 5085 | 181553 |
| 9 | 12 | 1513 | 1494 | 9617 |
| 9 | 13 | 79 | 73 | 0 |
| 12 | 8 | 4 | 12 | 176112 |
| 12 | 9 | 252 | 248 | 3017484 |
| 12 | 10 | 2815 | 2506 | 15907575 |
| 12 | 11 | 14737 | 13702 | 34596449 |
| 12 | 12 | 52246 | 48768 | 40813896 |
| 12 | 13 | 115325 | 112829 | 27709173 |
| 12 | 14 | 161728 | 159506 | 9707368 |
| 12 | 15 | 95653 | 94833 | 1338179 |
| 12 | 16 | 18759 | 18563 | 39006 |

The exact zero counts are 2,069,324 of \(2^{21}\)
and 133,305,242 of \(2^{27}\), respectively. Formula
(1) gives
\[
\begin{array}{c|cc}
 \text{echo}&\text{signed physical bias}&\text{absolute physical mass}\\
 9&3309/8192&104859/16384\\
 12&34425/131072&3231687/262144
\end{array}
\]
The signed-to-absolute ratios are
\(6618/104859\) and \(68850/3231687\), approximately
6.31% and 2.13%. The signed entries agree with the
[independent triangular role contractions](FactorSignedRoleContraction.md).
The new information here is the conditional rank/sign
distribution and its exact mass. In particular
processing zeros, or narrowing the old rank envelope
to its exact mean magnitude in these fixed charts,
does not remove the need for signed cancellation.

## Replay and limits

Run `python3 verify_factor_signed_gauss_census.py`
from the full research directory without `-O`.
It exhaustively cross-checks 112 small instances against
scalar quadratic pivots and direct signed sums, then
checks all \(2^{21}\) and \(2^{27}\) flag words of the
physical charts. `--quick` skips the 12-wire chart.
`--cross-check` additionally repeats each selected
full census with reversed data-variable order and
a different batch size, changing the conditional
pivot sequence. No floating-point result is used in
any assertion. Timings, where printed, are diagnostics
only.

These fixed small-wire circuits also admit ordinary
dense simulation. No improvement over that method
is claimed. The census does not avoid the exponential
flag enumeration and does not address a different
choice of Gaussian gauge that might reduce the
unsigned mass. Its benchmark purpose is to require
any future deterministic compression to preserve
the cancellations in (1) at the *actual* acceptance
precision, not only classify polar ranks or estimate
an unscaled Boolean bias.
