# Parity-constrained rank-one hulls for actual quartic Gauss residuals

A residual's written activation matrices no longer have to be
rank one. Embed their binary span in a readily computed space
with a rank-one basis and regard the original activations as
uniform bits subject to linear relations. Eliminating the
dependent bits and averaging suitable **data** readout fibres
preserves a physical rank screen. There is no factor \(2^c\)
from Fourier-expanding \(c\) relations. The result is sharp for
the given certificate size and loss parameter. It extracts
explicit charts from the existing nine- and twelve-wire
H/CCZ tests, but their present certificates do not close the
numerical simulation bounds. No general circuit compiler or
resolution of \(P\) versus \(BQP\) is claimed.

## 1. Arbitrary written activation matrices

Let \(y,z,w\) be independent uniform binary words. After
a justified Gaussian step suppose
\[
 \beta=\Gamma'\mathbb E(-1)^F,\qquad
 F=q\left(Mz+\sum_j y_j K_jz+\ell(y,w)\right)+R(y,z,w),             \tag{1}
\]
where the outer \(q\) is quadratic with alternating polar \(A\),
\(M,K_j\) are fixed binary matrices, the offset \(\ell\) is
independent of \(z\), and \(R\) is cubic. For the high-rank
bound suppose \(R\) has no pure \(zzz\) monomial. For the cubic
reduction assume \(\ell\) is affine instead; that reduction does
not require excluding the pure \(zzz\) monomials. The physical multiplier \(\Gamma'\) is
supplied by the true signed circuit identity; none of the
changes of variables below postselects an output.

Let \(\mathcal T=\operatorname{span}_{\mathbb F_2}\{K_j\}\).
Take a containing matrix space \(\mathcal S\) with an
explicit linearly independent rank-one basis
\(u_i v_i^\mathsf{T}\), \(i=1,\ldots,l\).
Write \(c=\dim\mathcal S-\dim\mathcal T\).
Such a hull is always computable: for each coordinate
column \(j\), find a binary basis of the space of possible
\(j\)-th columns of matrices in \(\mathcal T\).
Give each of its basis vectors \(u\) a separate matrix
\(u e_j^\mathsf{T}\). These matrices are independent
and contain \(\mathcal T\) in their span.
The analogous independent row hull is equally easy;
use whichever is smaller. A more economical supplied
hull can be used instead. The ambient ranks of the written
\(K_j\)'s need not be bounded.

In basis coordinates of \(\mathcal S\), the map
\(y\mapsto\sum_j y_j K_j\) has image defined by a full-row-rank
parity check \(H t=0\) of rank \(c\). Binary elimination
gives an invertible linear change of the original \(y\)
into the independent free coordinates of this image and
kernel spectators: select a right inverse on the image
and a basis for the kernel. The image is uniform and
independent of these spectators. The other occurrences
of \(y\) in \(\ell,R\) are substituted with that explicit
linear change; degrees do not increase. This step does
**not** divide by a probability of \(2^{-c}\).

## 2. Rescreen at the true scale after conditioning data readouts

Choose any pivot index set \(P\subseteq[l]\) of size \(c\)
for \(H\), so \(H[:,P]\) is nonsingular. Conditional
activation coordinates in \(P\) are linear functions of the
remaining single-bit coordinates \(t_{[l]\setminus P}\).
Those free coordinates are independent and fair. Let
\(r=\dim\operatorname{span}\{v_p:p\in P\}\le c\).
Condition on all responses \((v_p^\mathsf{T}z:p\in P)\),
equivalently on \(r\) independent responses. The remaining
data direction space \(Z_0\) is the annihilator of the
selected span. All its \(2^r\) affine fibres have equal
weight \(2^{-r}\). Crucially these are data parities
independent of the original activations.

In each fibre the terms \(t_p u_p(v_p^\mathsf{T}z)\)
for \(p\in P\) are affine offsets in the activation
coordinates and independent of the free data word.
They therefore leave **no** polar contribution in that
word. The other maps are now rank-one flagged maps
\(u_i(v_i|_{Z_0})^\mathsf{T}\), with genuinely
independent free flags. Any homogeneous linear data
change of coordinates keeps \(R\) cubic; if pure \(zzz\)
monomials were absent initially, it also keeps them
absent in the new free data coordinates, since the
change uses neither flags nor spectator variables.
Affine representatives can add lower terms, which are
already allowed by the previous bound. Thus each fibre
is precisely in the
[overlapping rank-one setting](FactorPairedActivationCertificates.md).

In particular let \(I\) be any original hull witness of
size \(2k\): its \(v_i\)'s are independent and its Gram
\(C[I,I]\), \(C_{ij}=u_i^\mathsf{T}A u_j\), is nonsingular.
In the quotient by \(\operatorname{span}\{v_p:p\in P\}\),
choose a basis subset \(I'\subseteq I\) of the image.
It contains no pivot index (those have zero image)
and deletes at most \(r\) indices. Hence
\(\operatorname{rank} C[I',I']\ge 2k-2r\), since deleting
an index deletes one row and one column. A largest
nonsingular principal submatrix of this alternating
Gram gives a new witness \(J\subseteq I'\) with
\(|J|/2\ge\max(k-r,0)\). All calculations are binary
linear algebra. One may also search the new chart
directly for a larger witness. Applying the conditional
rank screen uniformly to each fibre and averaging gives
\[
       |\beta|\ \le\ |\Gamma'|(7/8)^{|J|/2}
                \ \le\ |\Gamma'|(7/8)^{\max(k-r,0)}.                \tag{2}
\]
No cost \(2^c\) is needed in this inequality or in its
certificate. Weight loss depends on the rank of pivot
**data covectors**, rather than the mere number of
relations. For an exact rational upper bound on
\(|\Gamma'|\) and a written rational error target,
screening is an exact polynomial-bit comparison.

If the data fibres can be enumerated, there is also
direct [terminal cubic descent](FactorTerminalCubicBlocks.md)
after this elimination. The remaining projected \(v_i\)'s,
\(u_i\)'s and Gram are the same on every fibre, so choose one
terminal witness of size \(m\) and use it throughout.
This gives at most \(2^{r+2m}\) explicit cubic phase
averages, with total unscaled coefficient \(\ell_1\)-norm
at most \(2^{m/2}\): the \(2^r\) outer fibre weights sum to
one. The physical multiplier does not change. For example
if the subset of resulting cubic phases admits the exact
conditional Gauss evaluation there, this reduces the
physical error problem at cost depending on the actual
small \(r,m\). No such exact cubic contraction is implied
for all of (1), or at an arbitrary numerical normalizer.

## 3. Sharpness and why the added representation matters

Take \(\mathcal S\) to be the diagonal maps on \(2k\) data
coordinates with canonical \(u_i=v_i=e_i\), and
\(q(u)=\sum_{j=1}^k u_{2j-1}u_{2j}\).
The whole basis is a \(2k\)-element witness. Impose
\(c\le k\) disjoint relations \(t_{2j-1}=t_{2j}\),
\(1\le j\le c\). On these same pairs add a fixed diagonal
shift \(z_{2j}\) to the even target coordinate via \(M\).
Their quadratic terms vanish because \(t(t+1)=0\) for
a bit. The other \(k-c\) independent pairs each average
to \(7/8\). Both columns in a tied pair still occur in
the coordinate hull of the original activation span.
Here \(r=c\) with a pairwise pivot choice, and (2)
is equality with \(\Gamma'=1\).

A separate test is the codimension-one space of
even-parity diagonal words on \(2k\) coordinates.
It contains **no** nonzero rank-one matrix. A procedure
insisting on a rank-one basis of the original space cannot
even start, but the diagonal hull presents it with one
relation. With no shift and the same matching \(q\), the
actual bias is
\[
                 (7/8)^k+(-1/8)^k .
\]
Indeed a pair of independent raw flags gives sign mean
\(7/8\) after data integration, or \(-1/8\) with the
extra odd-parity character on that pair; then use the
identity for a uniform word conditioned to have even
parity. These phases are physically implementable by
the [coherent quadratic work gauge](FactorQuarticPrincipalRank.md):
prepare the independent original flags, compute any
dependent flag reversibly, and use the same coherent
phase correction with no postselection. They therefore
do not rely on assigning an arbitrary physical scale.

## 4. Extraction on the already pinned echo paths

For clarity these are extraction certificates, not a
new calculation of a previously known answer. Start with
the [fixed physical H/CCZ residuals](FactorSignedRoleContraction.md)
of the nine-wire regular echo and the asymmetric
twelve-wire regular echo. Their starting cubic phases
have respectively 69 and 86 variables and physical exponents
30 and 37. Choose disjoint Gaussian and data coordinate
sets \(W,Z\) as in the verifier, and let the other original
coordinates be \(Y\). The verifier reconstructs these
cubics from the actual gates and checks:
 
1. Every cubic monomial meets \(W\) in at most one
   variable, and the constant quadratic \(WW\)-polar
   \(B\) is nonsingular.
2. A cubic meeting \(W\) has at most one \(Z\) variable,
   and a cubic outside \(W\) has at most two \(Z\)
   variables.
3. The signed Gauss factor on \(W\), all \(Y\)-flag
   coupling matrices to \(Z\), the independent hull basis,
   parity ranks, and paired certificates are checked
   exactly.

To see the normalization, write the phase
\(Q_W(w)+w^\mathsf{T}L(y,z)+R(y,z)\), taking
\(Q_W(0)=0\). Complete the quadratic by
\(h=B^{-1}L(y,z)\): the normalized work average is
\(\mathbb E_w(-1)^{Q_W(w)}\cdot (-1)^{Q_W(h)}\).
The first factor has magnitude \(2^{-|W|/2}\), with
known sign. The outer quadratic on \(L\) has polar
\(B^{-1}\). The monomial conditions give
\(L=Mz+\sum_j y_j K_j z+\ell_0(y)\).
Here \(\ell_0\) can include quadratic \(yy\) terms, not
necessarily affine as in (1). The **screen** remains
valid because it depends on no \(z\)-polar contribution
from this offset. We do **not** assert cubic descent on these echo charts:
quadratic offsets can create additional quartic terms in
its orthogonal complement.

The fixed certificates for the high-rank step are:

| Echo and chart | Work, flag, data counts | Physical exponent | Actual and hull dimensions | \(c,r\) | Witness before, after |
|---|---:|---:|---:|---:|---:|
| 9, column hull | 22, 21, 26 | 19 | 20, 22 | 2, 2 | 22, 20 |
| 12, column hull | 26, 27, 33 | 24 | 26, 27 | 1, 1 | 26, 24 |
| 12, alternative row hull | 26, 28, 32 | 24 | 27, 27 | 0, 0 | 26, 26 |

Those coordinates are witnesses, not claims about greatest
possible \(|W|\), least \(c\), or best global frame.
The upper bound (2) is still above one for every
one of the three charts, so it provides **no new numerical
decision** on these echoes. What succeeds here is
representation extraction with a directly verified
physical normalizer and at most two extra data readout
directions from the relations. A general proof is still
missing for choosing such useful simultaneous gauges,
for controlling the remaining normalizer, and for solving
the genuinely signed residual at the needed physical precision.

## Verification and references

Run `python3 verify_factor_constrained_activation_hulls.py`
in the full research directory in normal Python mode,
without `-O`. It checks 180 exact binary spaces/phases
(4,216 conditioned rank-tail comparisons), three
actual echo charts, 15 sharp tied-flag cases, and seven
correlated-diagonal cases. The independent signed direct
enumerations are for the small phases and regressions;
the large echo checks reconstruct the Gauss chart and
its rank data but do not resimulate the whole echo.
 
Finding a low-rank basis *inside* a given matrix space
is studied, for example, by
[Nakatsukasa–Soma–Uschmajew](https://arxiv.org/abs/1503.08601).
We do not assume their numerical method or solve that
basis problem: the elementary hull uses a containing
space, with the resulting loss paid via public data
coordinates rather than by ignoring correlations.
Ordinary Gaussian elimination, coherent quadratic
Fourier duality, and the earlier Pfaffian footprint
bound are used as prior ingredients.
