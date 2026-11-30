# Intrinsic affine activations for normalized signed paths

This note extends the [signed cubic telescope](FactorPhysicalSignedCubicTelescope.md).
A single product of independent linear readouts can look like many Boolean
monomials. Its signed correction is instead confined to one affine cell. We
give an exact, deterministic recognition procedure for a sum of independent
top-layer products, show that the procedure respects the public/data split
needed by conditional Gaussian summation, and evaluate the correction at the
actual Hadamard normalization. This is a structured reduction, not a general
simulation of BQP.

## 1. Detecting independent products

All vector spaces in this section are over \(\mathbb F_2\). Let \(F\) be
given in Boolean ANF, have total degree \(h\ge4\), and have degree at most
two in its data variables after fixing its public variables. Write \(V\)
for the joint space and \(W\le V\) for the data directions. The degree-\(h\)
symbol is \(T\in\bigwedge^h V^*\): repeated linear factors under
substitution contribute only to lower Boolean degrees. This identifies
\(T\) with an alternating \(h\)-linear form, with no division by \(h!\).

Let \(S\le V^*\) be the span of the \((h-1)\)-fold contractions of
\(T\). Then the radical is \(S^\perp\), \(T\in\bigwedge^h S\), and \(T\)
descends to a radical-free alternating \(h\)-form on \(U=V/S^\perp\).
These facts also follow by using a basis of \(U\) lifted to \(V\) and
completing with a radical basis: every coefficient using a radical
direction is zero. The span \(S\) is obtained from coordinate contractions;
a section, obtained by binary elimination, gives the quotient's symbol.

**Recognition.** One can determine whether \(T\) is a sum of nonzero
volume forms on complementary \(h\)-dimensional summands of \(U\), and
recover their linear readouts, in deterministic polynomial bit complexity
for each fixed \(h\). In particular, when \(\dim S=h\), there is one
product and any basis of \(S\) works. No supplied change of basis or
factorization is needed.

Here is a proof and an explicit algorithm. Compute the centroid
\[
 C=\{A\in\operatorname{End}(U):T(Au_1,u_2,\ldots)
       =T(u_1,Au_2,\ldots)=\cdots\}.
\]
The equations \(A^{\mathsf T}B_I=B_I A\) for all coordinate
\((h-2)\)-fold contractions \(B_I\) suffice. This follows by multilinearity
and by permuting argument slots. The centroid is an algebra: products
can be moved between slots by moving each factor; order can first be
resolved by using three slots. Indeed for \(A,B\in C\), with all other
arguments fixed,
\[
 T(ABx,y,z)=T(Bx,Ay,z)=T(x,Ay,Bz)=T(x,y,ABz),\qquad
 T(BAx,y,z)=T(Ax,y,Bz)=T(x,y,ABz).
\]
Radical-freeness implies \(AB=BA\). Now the movable product rule follows
directly. In characteristic two, \(A\mapsto A^2+A\) on the commutative
\(\mathbb F_2\)-algebra \(C\) is linear. Compute its kernel by writing
\(A_i^2+A_i\) for a centroid basis \(A_i\), flattening the matrices, and
eliminating. Its basis consists of idempotents and spans all idempotents.

Start with the projection \(I\). For each basis idempotent \(E\), split
each current projection \(P\) into \(PE\) and \(P(I+E)\), discarding zeros.
All are pairwise orthogonal projections, summing to \(I\). A mixed
tensor coefficient between the image and the kernel of any projection
vanishes: move that projection from a slot in its image to a slot in
its kernel. The final projections are primitive. Indeed any idempotent
is a binary linear combination of the chosen basis, hence acts on
each final summand as either zero or identity. Conversely any direct
sum decomposition gives movable projections, so the final summands
refine it. The restrictions are radical-free. A nonzero \(h\)-form
requires at least \(h\) dimensions and a nonzero one on dimension \(h\)
is the unique binary volume form. The test therefore accepts exactly
when every final block has dimension \(h\). In the implementation a
support dimension not divisible by \(h\) is rejected immediately. There
are at most \(\dim U\) nonzero final projections, not exponentially
many. Alternatively extract just the dimension-\(h\) summands and
leave the other symbols to a different exact rule. In that variant,
do not use the quick divisibility rejection. Matrices and explicit tensor coefficient arrays have size
polynomial in the joint dimension for fixed \(h\). This recognition is
an application of the familiar centroid/direct-sum theory, not a
novelty claim about that theory; see [Huang–Lu–Ye–Zhang, *On Centers
and Direct Sum Decompositions of Higher Degree Forms*](https://arxiv.org/abs/2009.12014).
The argument above is for the alternating Boolean symbol in
characteristic two and does not infer it by polarization of an
ordinary homogeneous polynomial.

**Data compatibility.** For a recovered volume summand \(U_i\), the
image of \(W\) under its projection has dimension at most two. Otherwise
choose three data directions with independent images in \(U_i\), and
complete to a volume basis by \(h-3\ge1\) directions supported only in
that summand, using their lifts to \(V\). The resulting value of \(T\)
is one: other summands vanish because of the pure argument. But
every input top monomial has at most two data factors, so the presence
of three data directions in its polarized multilinear coefficient
forces zero. Contradiction. Therefore a basis of the pulled-back
covector block can be chosen with at most two readouts involving
data: just eliminate data coordinates first. Their Boolean product
\(H_i\) still has data degree at most two and has symbol exactly the
recovered volume form. \(H_i\) may have lower Boolean terms; do not
discard them.

## 2. Signed, normalized removal

Assume the current contribution is \(w\,\mathbb E(-1)^F\), with \(w\)
already carrying the physical scale. For each recovered product \(H_i\)
of \(h\) independent linear readouts, \(H_i=1\) is an affine cell of
codimension \(h\). Thus
\[
 w\,\mathbb E(-1)^F
   =w\,\mathbb E(-1)^{F+H_i}
     -2w\,2^{-h}\mathbb E[(-1)^{F+H_i}\mid H_i=1].
\]
Apply to the main term sequentially, add the signed corrections, and
use the previous exact conditional Gaussian reduction on the
restricted phases. The phase restricted to a correction cell still
has conditional data degree two: solve the cell's linear equations
using data pivots first, then public pivots. Public coordinates depend
only on the new public variables; data coordinates depend affinely
on both, so no third data factor is introduced. Behind the main
term, the sum of the removed top symbols is the original top symbol.
In the new layer, recalculate the actual Boolean terms. On rejected
symbols one may still use the older coordinate-group telescope. The
same signed remainder bound, the sum of the absolute unresolved
physical coefficients, remains valid after exact coalescing. Neither
a polynomial number of stages nor a useful remainder bound for
arbitrary circuits has been shown.

## 3. True-scale parametric example

Let \(h\ge4\) be fixed and \(s\ge1\). Use \(h-2\) disjoint blocks of
\(s\) public bits and let \(\alpha\) be the product of their parities.
On \(m=2s\) work wires take disjoint support indicators \(p,q\) of size
\(s\), and \(A(z)=I+\alpha(z)pq^{\mathsf T}\). Since \(q^{\mathsf T}p=0\),
this reversible binary linear map is its own inverse. It has a
polynomial-size reversible realization: compute the public parities
and the applicable data parity, perform the controlled addition to
the disjoint target block, and uncompute. The transpose is implemented
the same way. Such controlled products can use reversible Toffolis
with clean workspace.

The [four-data-Hadamard echo](FactorConditionalGaussianSigns.md) places
the maps \(A^{\mathsf T},A\) before the second and third Hadamard layers.
Place linear phases on the three data paths \(x,v,w\) with characters
\(a,b,a\), and prepare/return the public register with Hadamards.
Setting \(u=x+w\) and summing the dummy gives the literal return
amplitude
\[
   2^m\mathbb E_{z,u,v}
     (-1)^{u^{\mathsf T}A(z)v+a^{\mathsf T}u+b^{\mathsf T}v}.
\]
For instance choose \(a=e_j\), \(j\in\operatorname{supp}q\), and
\(b=e_i\), \(i\in\operatorname{supp}p\). Orthogonality in \(u\)
makes the amplitude \(\mathbb E_z(-1)^{b^{\mathsf T}A(z)^{-1}a}
=1-2^{3-h}\). This is an ordinary return amplitude without
postselection; equivalently an identity-controlled interference
test reads its real part as a single measurement bias.

In the written ANF the highest layer has \(s^h\) terms. A coordinate
group with \(h-1\) fixed common symbols covers at most \(s\) of them;
the telescope of that kind needs \(s^{h-1}\) activations for this
top layer. That lower bound is attained by fixing the choice in the
first \(h-1\) blocks. The intrinsic method needs **one** activation:
\(H=\alpha(p^{\mathsf T}u)(q^{\mathsf T}v)\). It leaves the base phase
\(Q=u^{\mathsf T}v+a^{\mathsf T}u+b^{\mathsf T}v\), whose normalized
mean is \(2^m\mathbb E(-1)^Q=1\). On the activated cell its normalized
mean is \(4\): the two data readouts are enforced by a four-term
Fourier expansion, and for \(c,e\in\mathbb F_2\) each term before its
indicator character has sign
\((-1)^{(b+eq)^{\mathsf T}(a+cp)}=(-1)^{c+e}\).
The correction is therefore exactly \(-2^{3-h}\) at the full
Hadamard scale. This compares correction counts in two specified
representations, not lower bounds on computing the amplitude (the
direct orthogonality proof is also easy). The coordinate procedure
could separately use a better choice of coordinates.

## 4. Exact replay and limitations

Run `python3 verify_factor_intrinsic_path_activations.py` in the
research directory, optionally with `--quick` for the smaller
physical echo. The tests include 32 rotated direct sums (with
radicals), 90 independent exact signed means on small charts,
and six actual-scale parameters up to 1,296 top monomials. The
same nine- and twelve-wire echo ledgers used in the previous
note can also be replayed. In that comparison only the one-volume
screen is enabled, to avoid expensive general centroid calls on
the harder charts. The exact results are:

| Echo | Previous / intrinsic-enabled cubic terms | Previous / intrinsic-enabled final Gaussian terms | Exact bias |
|---|---:|---:|---:|
| 9 | 1,705 / 1,707 | 4,846 / 4,850 | \(3309/8192\) |
| 12 | 26,784 / 26,686 | 146,202 / 145,838 | \(34425/131072\) |

The twelve-wire absolute unresolved weight after round one is
\(591551/32768\), versus \(594035/32768\) before; after round three
both bounds are \(21/16384\). The nine-wire case slightly worsens.
Fewer correction groups therefore do **not** imply smaller
downstream signed cost. In these echoes the observed improvement
is modest and not monotone. The missing general step remains a
deterministic, normalized compression theorem for arbitrary
physical paths; non-volume top forms and term proliferation can
both prevent this structured rule from helping.
