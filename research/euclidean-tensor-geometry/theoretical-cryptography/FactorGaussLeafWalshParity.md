# Walsh residue degree bounds adaptive exact Gaussian leaves

The two fixed signed H/CCZ residual phases need guards
of maximum codimension **21 and 27 even in arbitrary
disjoint affine partitions with quadratic leaves**.
Thus an adaptive affine decision tree cannot lower
the worst exact Gaussian-leaf depth on these particular
residual ANFs. The obstruction uses the algebraic degree
of the least significant bit of the full Walsh spectrum,
not merely a degree count or exact output denominator.
It is sharp on physically constant-gap families as
well as on the two finite phases. It is only a lower
bound on this **exact representation template**, not
on approximation, alternate phase encodings, or \(P\)
versus \(BQP\).

## 1. A dyadic invariant and the degree of its odd residue

For a sign \(f:\mathbb F_2^n\to\{-1,1\}\), define the
normalized Walsh coefficients
\[
               \widehat f(\xi)=
                   2^{-n}\sum_x f(x)(-1)^{\xi^\mathsf T x}.
\]
Let \(g\) be the least integer for which every
\(2^g\widehat f(\xi)\) is integral, and form the
Boolean function
\[
                            \chi(\xi)=2^g\widehat f(\xi)\pmod2.
\]
It is not identically zero. \(g\) is the ordinary
Fourier granularity; see
[Chistopolskaya–Podolskii](https://arxiv.org/abs/1810.08668)
for the use of granularity in ordinary parity
decision trees with **constant** leaves.
Here leaves can retain an arbitrary quadratic
phase, and the algebraic degree of \(\chi\)
is an additional invariant.

Suppose the entire cube is partitioned into
disjoint affine sets, and \(f\) is a quadratic
sign on each set. Let \(k\) be the largest leaf
codimension. Then
\[
                     \boxed{k\ \ge\ 2g-n+\deg_{\mathbb F_2}\chi.}   \tag{1}
\]
Every affine parity decision tree with such leaves
gives one of these partitions, and its worst depth
is at least the largest resulting codimension.
Thus (1) also applies to adaptive trees. No tree
structure is assumed in the proof.

## 2. Per-leaf divisibility and how sums retain it

A leaf \(a+W\) of codimension \(c\) has density
\(2^{-c}\). Write its signed phase on \(W\) as
\((-1)^{q(w)}\), with polar rank \(2r\).
Its contribution to \(\widehat f(\xi)\) is
\[
   2^{-c-r}(-1)^{Q(\xi)}{\bf1}_{H\xi=b},
                       \qquad d:=\operatorname{rank}H=n-c-2r.    \tag{2}
\]
Indeed the restriction of \(\xi\) to the
\(d\)-dimensional radical of the leaf polar
must cancel the radical's linear character.
Those \(d\) conditions are independent on the
ambient frequency space. On their solution
space, completing the square on a nondegenerate
complement gives magnitude \(2^{-r}\) and
quadratic sign. Its sign has a quadratic
extension \(Q(\xi)\) to the whole frequency
space, including the affine-offset factor
\((-1)^{\xi^\mathsf Ta}\). This is the same
signed Gaussian fact used in
[the public dual calculation](FactorDualGaussBlocks.md).
The factor \(2^{-c}\) in (2) is the leaf weight,
not a free numerical normalization.

Here is the extra divisibility fact. Let
\(A(\xi)=(-1)^{Q(\xi)}{\bf1}_{H\xi=b}\)
as in (2). Regard this integer-valued
function as its unique integer multilinear
polynomial on the Boolean cube. A coefficient
of degree \(m\) is divisible by
\[
                          2^{\max(0,\lceil(m-d)/2\rceil)}.         \tag{3}
\]
For one affine parity indicator, expanding
\((1\pm\prod_{i\in I}(1-2\xi_i))/2\)
shows that a nonconstant degree-\(u\)
coefficient is divisible by \(2^{u-1}\).
The constant needs no divisibility.
For the sign of \(Q\), expand it as a product
of factors \(1-2\xi^T\) for the nonconstant
monomials of \(Q\), with a possible overall
minus sign. Each selected factor contributes
a factor of 2 and at most two degrees.
Multiply by the \(d\) parity indicators.
In any product term, each of the latter
can contribute one degree for free, and
each further degree costs at least one
factor of 2. The total degree is therefore
at most \(d+2v\) for a term divisible by
\(2^v\) as witnessed by this expansion.
Reducing \(\xi_i^2=\xi_i\) only decreases
degree. Summing terms proves (3) for
every final coefficient.

Now let \(N=\max_{\rm leaves}(c+r)\).
The integer-valued function
\(P(\xi)=2^N\widehat f(\xi)\) has a leaf
term \(2^{N-c-r}A(\xi)\) from (2), and
\(g\le N\). For a monomial degree
\(m>n+k-2g\), put \(\ell=c+r\)
on any one leaf. If \(\ell<g\)
its coefficient already has at least
\(N-g+1\) factors of 2 from the
outside factor. If \(\ell\ge g\),
observe
\[
                  m>n+k-2g
                       \ \ge\ d+2(\ell-g)
                  \quad(d=n+c-2\ell).
\]
Then (3) gives at least \(\ell-g+1\)
factors of 2 inside \(A\), with the same
total \(N-g+1\) after the outside factor.
Thus all such high-degree coefficients
of \(P\) are divisible by \(2^{N-g+1}\).
Every Boolean evaluation of \(P\) is
already divisible by \(2^{N-g}\) by
definition of \(g\). Integer Möbius
inversion on the Boolean cube expresses
each multilinear coefficient as an
integer sum of evaluations, so that
division is valid **coefficientwise**.
Reducing \(P/2^{N-g}\) modulo two now
gives \(\deg\chi\le n+k-2g\),
which is (1). This argument allows
cancellation of the higher denominators
of individual leaves; it does not assume
they are separately at most the final
granularity.

## 3. Exact minima in the two fixed physical phases

Use the [two exact signed Gaussian census charts](FactorSignedGaussCensus.md),
with respectively \(a,d,\gamma=(21,26,19)\)
and \((27,33,24)\): \(a\) public bits,
\(d\) data bits, and physical multiplier
\(2^\gamma\). The underlying sign is
quadratic in the data word conditional
on a public word. Walsh probes simply
insert the indicated linear signs before
the same exact signed census.
The values in this section are **raw**
normalized Walsh coefficients of that
fixed Boolean sign, not rescaled circuit
probabilities. Data coordinate indices
below are zero-based within the written
data word.

### Nine-wire phase

Scale by \(2^{a+d/2}=2^{34}\).
For any data linear frequency the full-rank
conditional Gaussians have values
\(\pm2^{-13}\) and are all nonzero;
there are exactly 152 such public words.
Their even count forces every scaled
Walsh numerator to be even, since all
other ranks contribute multiples of two.
This proves \(g\le33\) for **all** frequencies,
including both public and data signs.

The small set of exact probes is
\[
 \widehat f(0)=3309/2^{32},\qquad
 \widehat f(e_7)=\widehat f(e_8)=-185/2^{31},\qquad
 \widehat f(e_7+e_8)=901/2^{33}.
\]
Thus \(g=33\); the odd residue has
nonzero second difference on those two
data frequencies and degree at least two.
In fact its degree is exactly two.
To see the upper bound, in the scale
\(2^{34}\) reduce the signed numerator
modulo four. Each full-rank conditional
sign is \(1-2Q_y(\xi)\) modulo four
for a Boolean quadratic \(Q_y\),
including the public character.
The 152 constant terms sum to an even
number. Rank 24 in the data word
contributes twice a two-affine-equation
support indicator modulo four; its
sign does not matter at that modulus.
All still lower ranks disappear.
Dividing this residue by two and
reducing modulo two therefore gives a
quadratic Boolean function on frequencies.
Then (1) for \(n=47\) gives
\(k\ge66-47+2=21\).

### Twelve-wire phase

Every Walsh coefficient has denominator
dividing \(2^{a+\lfloor d/2\rfloor}=2^{43}\)
by the largest possible conditional rank.
The exact probes are
\[
          \widehat f(0)=34425/2^{41},\qquad
          \widehat f(e_9)=37717/2^{43}.
\]
Thus \(g=43\), and the odd residue is
nonconstant. In fact it is affine: only
rank-32 data Gaussians contribute at
the top parity bit, and each has one
radical constraint, an affine indicator
in the data frequency. The public
character does not affect the parity.
So \(\deg\chi=1\). Equation (1) for
\(n=60\) gives \(k\ge86-60+1=27\).

In both cases the original fixed public
guards supply exactly that upper bound,
since every corresponding data fibre is
quadratic. Hence the exact minimum
possible maximum codimension over
**all disjoint affine partitions** is
21 and 27. Their optimal worst depth
among adaptive affine parity trees
with quadratic sign leaves is the same.
These conclusions strengthen the
[earlier fixed-guard minima](FactorFixedAffineGuardSearch.md)
without reusing a fixed-list assumption in
the lower bound.

## 4. An infinite physical constant-gap sharp family

On \(m\) disjoint blocks of \(D\ge3\)
bits take the sign of the sum of
their full \(D\)-bit monomials.
For one block the sign is
\(1-2{\bf1}_{x=\mathbf1}\).
Every normalized Walsh coefficient
has an odd numerator over \(2^{D-1}\)
(including the constant coefficient).
Tensoring the blocks gives \(g=m(D-1)\)
and a constant odd residue.
Equation (1) therefore requires
\(m(D-2)\) guards in the worst leaf,
attained by fixing \(D-2\) coordinates
per block. This remains exact even
for arbitrary adaptive affine leaves.

Now enable the entire phase with one
additional independent fair bit \(t\).
The raw and physical signed bias
in its diagonal phase interference are
\[
     \frac12+\frac12(1-2^{1-D})^m>\frac12.
\]
The absolute prefactor is one; the
sign is readily implemented with
reversible bounded-degree products,
one-bit phase control and uncomputation.
A known sign flip gives the opposite
gap. When the block frequency is nonzero,
adding the enabling bit halves a
nonzero coefficient up to a sign.
At zero block frequency the extra
constant term preserves the odd
numerator there as well. Thus the
new granularity is \(m(D-1)+1\)
with constant odd residue, on
\(n=mD+1\) bits. Equation (1)
requires \(m(D-2)+1\); query \(t\)
and, when necessary, the former
block guards to attain it.

This exact affine-Gaussian template
lower bound grows linearly in the
input even at a genuine constant
decision gap. It is **not** a
hardness bound for bias approximation:
the displayed product formula is easy,
and the delicate Fourier residue can
change under small additive errors.

## Replay

Run `python3 verify_factor_gauss_leaf_walsh_parity.py`
in the full research directory without `-O`.
It checks 240 integer coefficient divisibility
instances, 160 actual adaptive affine quadratic
partitions on small cubes, eight sharp block
family parameter pairs, and the exact Walsh
probes on the two fixed echo phases. The
12-wire exact probes still enumerate the
public word; use `--quick` to skip them.
No floating estimate is used in an assertion.
