# Exact rank-one data shears and guarded signed transport

Given a public flag translation, one can deterministically
find whether it has a **rank-one data shear with a data
displacement** in the specified bounded-degree class.
The polar equations are linear, and on their exact solution
space the apparent quadratic dependence of the linear sign
coefficients becomes linear too. A related one-data-readout
test can find signed public translations on individual
fibres, even when none of the tested whole-chart shears works.
For both fixed H/CCZ echo charts this produces actual
signed orbit cancellation and further exact support
compression. The construction is restricted and does
not solve \(P\) versus \(BQP\).

## 1. Shear matching is a linear certificate after its polar stage

Use independent uniform \(y,z\), explicit bounded-degree
coefficient polynomials, and the notation
\(F(y,z)=c(y)+\ell(y)^\mathsf Tz+q_{B(y)}(z)\)
from [filtered Gaussian transport](FactorFilteredGaussTransport.md).
Here \(q_B(z)=\sum_{i<j}B_{ij}z_i z_j\) for an alternating
matrix \(B\). For a fixed public translation \(\lambda\)
and a fixed nonzero data covector \(v\), set \(B_+=B(y+\lambda)\)
and similarly \(\ell_+,c_+\). Seek bounded-degree vector
polynomials \(u(y),s(y)\) such that \(v^\mathsf Tu=0\)
as a Boolean function and
\[
   F(y+\lambda,\ (I+u(y)v^\mathsf T)(z+s(y)))
                         =F(y,z)+h(y),                            \tag{1}
\]
with \(h\) independent of \(z\). The degree bounds on
\(u,s\) are supplied constants. The pointwise shear is
an involutive bijection because \(v^\mathsf Tu=0\);
the additional displacement is also a bijection for
each \(y\). This is not a search over arbitrary
data basis changes.

Put \(a(y)=B_+(y)u(y)\). Before the displacement,
the polar of the sheared quadratic is
\(B_++v a^\mathsf T+a v^\mathsf T\).
The extra quadratic term \(u^\mathsf TB_+u\) is
zero by alternation. Thus imposing equality to
\(B(y)\), together with \(v^\mathsf Tu=0\), is an
explicit linear system on the coefficients of \(u\).
If inconsistent, reject this pair \((\lambda,v)\).

The sheared linear coefficient vector is
\[
 \ell^\sharp = \ell_+
       +v\bigl(q_{B_+}(u)+\ell_+^\mathsf Tu\bigr)
       +v\odot(B_+u),                                             \tag{2}
\]
where \(\odot\) is coordinatewise product. Indeed
\(q_{B_+}(z+u(v^\mathsf Tz))\) adds
\((v^\mathsf Tz)q_{B_+}(u)+(v^\mathsf Tz)B_+(z,u)\);
the diagonal of the latter product gives the last
term of (2) by \(z_i^2=z_i\).

Although (2) includes a quadratic in \(u\),
it is an affine-linear map on the polar-solution
space. Choose one solution \(u_0\).
For a difference \(w\) between solutions,
\(v^\mathsf Tw=0\) and \(v\wedge B_+w=0\)
pointwise. Since \(v\ne0\), \(B_+w\) is a
pointwise scalar multiple of \(v\).
Consequently \(B_+(u_0,w)=0\) and \(B_+(w,w')=0\)
for any two such differences \(w,w'\).
Thus \(q_{B_+}(u_0+w)+q_{B_+}(u_0)\)
is linear on that difference space, by the
quadratic polar identity. All claims here are
identities of Boolean functions, not only
equalities on some sample flags.

Using a basis of polar solutions, evaluate
the affine-linear map (2) on its basis differences.
The remaining condition
\[
                       \ell^\sharp+B(y)s(y)=\ell(y)
\]
is another linear system, now jointly in the
polar-solution coordinates and the coefficients
of \(s\). Solving it gives exactly all the
paired shear/displacement solutions in this
class for the specified \((\lambda,v)\).
The phase of a chosen solution in (1) is
\(h=c_++c+q_{B(y)}(s)+(\ell^\sharp)^\mathsf T s\).
Its data independence and sign are exact.
All computations take polynomial bit time at
fixed degree bounds, including direct checking
of (1) by explicit ANF substitution.
The earlier
[triangular affine pencil group](FactorTriangularPencilGroup.md)
has different assumptions: this shear can depend
on the public word and can change the data polar.

## 2. Find the relevant single data readout and keep its two fibres separate

For a fixed \(\lambda\) with nonzero
\(D_\lambda B=B(y+\lambda)+B(y)\), candidate
covectors \(v\) can be found without searching
all data directions. A nonzero coefficient
matrix in \(D_\lambda B\) must have rank two
and its column space must contain \(v\)
if the polar equation in §1 holds.
Intersect these two-dimensional column spaces
across the nonzero coefficient matrices.
There are at most three nonzero candidates
over \(\mathbb F_2\). Zero derivative is a
separate case and need not supply a covector;
the pure displacement search then already
applies without one.

The same test has a second exact interpretation.
The restriction of \(D_\lambda B\) to the
data direction space \(\ker v^\mathsf T\)
vanishes if and only if each nonzero coefficient
two-form is exterior-divisible by \(v\).
In adapted coordinates its terms then all
use the one \(v\)-coordinate. For a nonzero
alternating binary matrix this is equivalent
to rank two with \(v\) in the column space.
Hence the candidate list is complete for
the **polar** condition of this one-readout
test for each fixed \(\lambda\) of nonzero
derivative.

Now partition data words by \(v^\mathsf Tz=b\).
The two affine fibres have equal probability.
Within either, that particular \(\lambda\)
preserves the restricted polar. One may run
the [complete filtered displacement search](FactorFilteredGaussTransport.md)
in each fibre to find all usable public
translations there, not just the \(\lambda\)
used to suggest the readout. The two
sets of displacements and signs need not
agree. This is why fibre-by-fibre evaluation
can succeed even when (1) fails.

For example for one nonzero shift \(\lambda\)
in a data fibre, use a complementary public
representative \(y_0\) of each pair
\(\{y_0,y_0+\lambda\}\).
If its signed relation is
\(G_b(y_0+\lambda)=(-1)^{h_b(y_0)}G_b(y_0)\),
then the pair's contribution is
\({\bf1}_{h_b(y_0)=0}G_b(y_0)\).
This is an **exact signed cancellation**,
not a claim that both original terms are zero.
A compatible affine equation in this
representative space contributes its true
support probability \(1/2\) if independent.
The data split contributes its own \(1/2\).
No additional probability is charged merely
for passing from a two-element orbit to the
uniform representatives. If the other
data fibre has no such phase symmetry,
keep it intact. Radical zeros must also
be recomputed in a data fibre or checked
for preservation of the data guard: a
whole-chart zero can be caused by cross-fibre
cancellation and is not automatically a
zero of either restricted chart.

## 3. A genuine varying-polar physical test

Use three public bits \(t_0,t_1,t_2\) and
\(m+1\) matched data pairs
\((z_{2j},z_{2j+1})\), \(0\le j\le m\).
Start with \(Q(z)=\sum_j z_{2j}z_{2j+1}\).
The phase
\[
 F= Q(z)+t_0t_1 z_0\sum_{j=1}^m z_{2j+1}
                    +t_0t_2
\]
is \(Q\) in an invertible data shear chart
depending on \(t_0t_1\), plus the last term.
The public flip of \(t_0\) is transported
by the \(z_0\)-controlled data shear which
adds \(t_1z_0\) to every \(z_{2j}\) for
\(j\ge1\). Its phase difference is \(t_2\).
In the slice \(t_0=1\), the target of the
public flip has constant polar in \(t_1\)
but the required original polar varies.
No constant data linear change can transport
the flip there, regardless of an additional
data translation. This regression needs an
actual public-dependent shear.

The work phase for each public word is a
nondegenerate matching quadratic in that
invertible shear chart. It has normalized
Gaussian value \(2^{-(m+1)}\) with positive
sign. Use the coherent work identity from
[filtered Gaussian transport](FactorFilteredGaussTransport.md):
prepare work in plus, apply the conditional
phase, use Hadamards and the inverse-transpose
dual phase on every Fourier output, and reset
work to zero with Hadamards. These conditional
linear operations are controlled CNOTs with
bounded additional controls. There is no
postselection. The one-bit interference of
\(t_0t_2\) therefore has the displayed true
signed path representation at multiplier
\(2^{m+1}\), with physical value \(1/2\).
The structural recovery and physical
accounting do not make the deliberately
simple unitary fixture difficult.

## 4. Actual guarded signed contraction of the two fixed echoes

In the four forward/reverse orientations
of the
[signed echo census charts](FactorSignedGaussCensus.md),
test nonzero-polar coordinate flag flips
with the at-most-three candidate covectors
per flip and affine \(u,s\). The numbers
of candidate pairs are 36, 42, 48, 53
(nine forward/reverse then twelve
forward/reverse), and the numbers passing
the polar system are 0, 0, 0, 2.
None passes the full whole-chart shear
system in this class. This does not rule
out non-coordinate flag directions,
other data congruences, or a different
underlying chart.

Taking a **single data readout** does give
real additional signed cancellations.
In the nine-wire forward chart, select
data covector mask \(2^{16}\) in the
written data order; at its zero value the
public shift mask is \(2^{14}\) and the
sign phase in the written flag order is
\(1+y_{10}+y_{16}\), with zero-based bit
indices. In the twelve-wire forward chart,
select data readout mask \(20=2^2+2^4\);
at its one value the public shift mask is
\(1\) and the sign phase is \(y_4\).
The other value of each readout has no
shift in the affine displacement class.
These two chosen readouts arise from the
coefficient candidate test, but their
performance is not claimed optimal.

After exact folding and affine support
weighting in those fibres, recompute
degree-one and degree-two radical
constraints there, as in
[the previous refinement](FactorPfaffianRadicalLifts.md).
The entire signed contraction on the
remaining affine leaves is replayed:

| Echo and data value | Flag words visited | Maximum leaf free flags | Maximum leaf physical exponent | Exact signed contribution |
|---|---:|---:|---:|---:|
| 9, 0 | 10016 | 7 | 5 | \(2733/16384\) |
| 9, 1 | 44224 | 9 | 6 | \(3885/16384\) |
| 12, 0 | 2042640 | 13 | 9 | \(10223/65536\) |
| 12, 1 | 414144 | 12 | 9 | \(13979/131072\) |

Thus the new total flag domain is
54,240 and 2,456,784, versus 89,984
and 2,591,064 after the prior degree-two
support refinement. Maximum free flag
dimensions are 9 and 13, and maximum
leaf exponents are 6 and 9 (previously
9 and 13 for the exponents). The signed
totals remain \(3309/8192\) and
\(34425/131072\). All counts are for the
specified charts and proof trees, not a
running-time or general circuit claim.
Absolute mass is a representation-dependent
quantity; even in this new grouping it is
still substantially larger than the final
signed values. There is no argument that
a few such guard choices solve the signed
sum of every BQP circuit.

## Replay

Run `python3 verify_factor_signed_shear_guards.py` in the
full research directory in normal Python mode.
It compares the two linear systems against
complete constant or affine shear searches
in 72 small cases; checks four normalized
varying-polar examples through 50 data bits;
replays the four global coordinate-toggle
negative checks; and independently sums
the two new guarded signed contractions.
`--quick` skips the 12-wire final sum, and
`--skip-global` skips the separate negative
class check. All numerical assertions are exact.
