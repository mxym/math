# Multiplicative Mahler relations by factor-free divisor transfer

## 1. Exact relation and computation theorem

Let \(k=\mathbb Q\) or \(\mathbb F_p\), \(s\ge1\), and
\(K=k(t_1,\ldots,t_s)\). Let \(b\ge2\), let
\(\sigma=\sigma_b\) replace every \(t_i\) by \(t_i^b\),
and let the multipliers \(\tau_j\) be arbitrary positive
integers, not necessarily equal. Each \(A_j\in K\) has a
regular, nonzero value at the origin and \(A_j(0)=1\).
Let \(Y_j\) be the unique formal solution normalized at zero
of
\[
                      Y_j=A_j(\sigma Y_j)^{\tau_j}.
\]
Existence follows by iterating the product; the factor at
step \(n\) is \((\sigma^n A_j)^{\tau_j^n}\) and is one
modulo terms of total degree \(b^n\). If two such solutions
exist their quotient \(U\) satisfies \(U=(\sigma U)^{\tau_j}\).
If \(U-1\ne0\) has order \(v>0\), the right-hand side minus
one has order at least \(bv\), a contradiction. This also
proves uniqueness for signed products of labels of the same
weight.

Define the integer relation lattice
\[
               \Lambda=\{u\in\mathbb Z^m:Y^u\in K\}.
\]
Write \(c=b\) in characteristic zero and \(b=p^\nu c\)
with \(p\nmid c\) in positive characteristic.

**Theorem.** In the case \(c>1\), \(\Lambda\) is saturated
and is the direct sum of its restrictions to the sets of
coordinates with equal \(\tau_j\). The field \(K(Y_1,\ldots,Y_m)\)
is purely transcendental over \(K\): any integer basis
complementary to a basis of \(\Lambda\) gives a transcendence
basis by monomials. In the case \(c=1\) in positive
characteristic, with \(n_j=b\tau_j-1\),
\[
   \Lambda=\left\{u:\ -\sum_j \frac{u_j}{n_j}
                        \operatorname{div}(A_j)
                        \text{ is integral}\right\}.       \tag{1}
\]
All divisors in the paper are affine, unless the projective
closures used to compute degree are specified.
Here \(\Lambda\) has finite index, and the degree of the finite
separable field extension is exactly this index.

In both cases all Laurent polynomial relations over \(K\)
are generated, as an ideal, by \(X^u-R_u\), with \(u\)
running over an integer lattice basis and \(R_u=Y^u\in K\).
Their intersection with \(K[X_1,\ldots,X_m]\) is the ordinary
relation ideal; equivalently it is the saturation of the
denominator-free-in-\(X\) versions of the basis binomials by
\(X_1\cdots X_m\). Thus this is a compact presentation, not an
assertion that every expanded generator of the ordinary
ideal has polynomial length.

For fixed \(s\), given the dense numerator and denominator
polynomials of the normalized \(A_j\), and binary
\(p,b,\tau_j\) as applicable, there is a deterministic
bit-polynomial algorithm to compute an integer basis of
\(\Lambda\), its normalized rational binomial constants in
product-of-powers representation, and the indicated
transcendence basis or finite degree. Coefficients of the
input polynomials are given in the base field in standard
binary encoding. No irreducible factorization, extension of
the coefficient field, factorization of \(b,\tau_j\) or
factorization of the extension degree is needed. The bounds
allow the number \(m\) of supplied labels to vary. They do
not promise that expanding a product with binary exponents
is efficient, or that a sparse input with huge exponent gaps
can be read in its sparse size.

## 2. Uniform finite support and saturation when c>1

Use the free abelian group on irreducible affine
hypersurfaces, identified with the corresponding prime
polynomials up to nonzero constants. The divisor of a
rational function records its signed multiplicity at each
of these primes. Every divisor is that of a rational
function by unique factorization, unique up to a base-field
constant. A divisor whose support avoids the origin has a
unique representative with value one there.
A rational function that belongs to the formal power
series ring is regular in the local ring at the origin.
Indeed write it as \(P/Q\). By truncating the formal
series, \(P\in (Q)+\mathfrak m^a\) in that local ring
for every \(a\ge1\); the Krull intersection theorem
applied modulo \((Q)\) gives \(P\in (Q)\). In particular
a rational normalized formal unit has no divisor through
the origin.

The finite map \(f:(t_i)\mapsto(t_i^b)\) extends to
coordinatewise power on projective \(s\)-space. Its
separable-rate part is exponent \(c\). If a prime is
not a coordinate hyperplane, pullback of its reduced
divisor under the rate-\(c\) map is reduced: on the open
torus this map is finite étale, and each hypersurface
component projects onto the given prime and generically
meets that torus. Substitution multiplies its polynomial
total degree by \(c\). In positive characteristic the
additional \(p^\nu\)-power map over \(\mathbb F_p\)
multiplies its multiplicities by \(p^\nu\) without changing
the support. Thus the reduced pullback degree of each such
prime is \(c\) times its old degree, with no overlap between
pullbacks of distinct primes. A prime avoiding the origin
pulls back to primes avoiding the origin. Conversely, a
prime through the origin has all of its preimage components
through the origin: they map onto that prime by finiteness
and dimension, and the only point over the origin is the
origin. These assertions can also be checked after
extending the constant field; the affine prime-degree
formulations are over \(k\).

Consider a block with common weight \(\tau\), write
\(D_j=\operatorname{div}(A_j)\), and
\(D_A=\sum_j u_jD_j\). For a rational normalized witness
\(R=Y^u\),
\[
                       D_A=D_R-\tau f^*D_R.                \tag{2}
\]
Conversely any integral divisor \(D_R\) avoiding the origin
and solving (2) gives \(Y^u=R\): after normalizing the
rational representative \(R\), both sides of the
functional equation have the same divisor and value one,
and the normalized formal solution is unique.

Let \(E\) be the union of the supports of all the input
divisors and \(L=\deg E\), counting each prime only once.
For any signed candidate supported away from the origin
satisfying (2), let \(S_R=\operatorname{supp}D_R\).
The reduced pullback of \(S_R\) lies in \(S_R\cup E\).
Indeed outside that union no two different pullback
components can cancel and \(\tau\ne0\) as an integer
multiplicity. Consequently
\[
                         (c-1)\deg S_R\le L.               \tag{3}
\]
For \(L=0\), or \(c-1>L\), there is no nonempty witness
support. Otherwise take the least \(N\ge1\) with
\(c^N>L/(c-1)\) and form the reduced set
\[
                            S=\bigcup_{j=1}^N f^j E.       \tag{4}
\]
If a prime of \(S_R\) does not belong to (4), all of
its distinct reduced iterated preimages of depths
\(1,\ldots,N\) avoid \(E\), so they must remain within
\(S_R\), one level at a time by (2). At depth \(N\)
they have total degree at least \(c^N\), contradicting
(3). Hence \(S_R\subseteq S\). The same argument works
for rational divisor coefficients. It uses only support
and does not use a bound on \(\tau\), on the size of \(u\)
or on the multiplicities of a proposed witness.

Saturation is a second consequence of this same expansion.
If \(D-\tau f^*D\) is divisible by an integer \(q\) and
\(D\) is an integral finite divisor on primes avoiding the
origin, first consider \(q\) prime. If \(q\) divides
\(\tau p^\nu\) (read \(p^\nu=1\) in characteristic zero),
all coefficients of \(D\) are immediately zero modulo
\(q\). Otherwise the support of \(D\bmod q\) equals its
own reduced pullback support, impossible unless empty
because \(c>1\). Dividing by that prime and iterating
proves that \(D\) is divisible by any integer \(q\)
for which \(D-\tau f^*D\) is divisible by \(q\);
this is a proof, not a factoring operation of the
algorithm. If \(Y^{qu}\in K\) in a common-weight block,
(2) shows its divisor is divisible by \(q\).
Its representative is a \(q\)-th power of a
normalized rational function. A formal unit with
constant one whose power is one is itself one:
for \(q\) prime to the characteristic its lowest nonzero
term would survive, and the characteristic-power part is
injective. Thus \(Y^u\) is already rational. This proves
saturation on that block.

We will also need a point about rational solutions before
they are normalized. Any \(R\in K^\times\) satisfying
\(R=A^u(\sigma R)^\tau\) has no divisor through the origin
when \(c>1\). A coordinate-prime multiplicity \(v\) has
\((1-\tau b)v=0\), so vanishes. For the remaining through-
origin primes its nonempty support would have to equal its
own reduced pullback support, because the input divisor
avoids the origin and through-origin and other components
never mix. Expansion makes this impossible. Therefore
\(R(0)\in k^\times\) and \(R(0)^{\tau-1}=1\); dividing
\(R\) by \(R(0)\) leaves its equation valid.

## 3. Why varying weights separate, and why there are only binomials

We give the geometric step as a field-degree argument, so
that inseparability of coordinate power maps does not cause
a separable-degree assumption. Embed the formal fraction
field in an algebraic closure \(\Omega\), and let \(\bar K\)
be its subfield algebraic over \(K\). Extend \(\sigma\)
injectively to \(\Omega\). On \(\bar K\) this is an
automorphism: its image is algebraically closed and
contains \(\sigma K\), and every element of \(\bar K\)
is algebraic over \(\sigma K\) since \(K/\sigma K\) is
finite. Define
\[
   L_0=\bar K(Y_1,\ldots,Y_m),\qquad
   L_n=\bar K(\sigma^nY_1,\ldots,\sigma^nY_m)=\sigma^n L_0.
\]
Iteration gives \(Y_j=a_{j,n}(\sigma^nY_j)^{\tau_j^n}\)
with \(a_{j,n}\in K^\times\), so \(L_0\subseteq L_n\)
and this extension is finite. All statements refer to
the chosen copy in \(\Omega\); no separability of the
formal fraction field is assumed.

The algebraic matroid of the \(Y_j\) over \(\bar K\)
records which coordinate subsets are algebraically
independent. For any basis \(I\) of this matroid let
\(e_I=[L_0:\bar K(Y_i:i\in I)]\). Its transform has the
same degree \(e_I\), because the base transform on \(\bar K\)
is onto. Comparing the tower degrees through the coordinate
subfields gives
\[
    [L_n:L_0]\,e_I
       =[L_n:\bar K(\sigma^nY_i:i\in I)]
          [\bar K(\sigma^nY_i:i\in I):\bar K(Y_i:i\in I)]
       =e_I\prod_{i\in I}\tau_i^n.                         \tag{5}
\]
The last factor is the degree of independent variable
powers; a monomial basis in exponents \(0,\ldots,\tau_i^n-1\)
gives this full degree in every characteristic. Thus the
weight product is the same for every basis. For any distinct
\(i,j\) in a circuit, extend the circuit minus \(j\) to a
basis. The unique fundamental circuit on inserting \(j\)
is the original circuit; replacing \(i\) by \(j\) gives
another basis. Equation (5) forces \(\tau_i=\tau_j\).
A singleton circuit (an algebraic coordinate) has no
condition. Every circuit lies in one weight block, so
a union of independent subsets from the blocks is
independent and the total rank is the sum of block ranks.

Let \(V\) be the torus locus of \(Y\) over \(\bar K\):
its prime ideal is the evaluation kernel in
\(\bar K[X_1^{\pm1},\ldots,X_m^{\pm1}]\).
It is irreducible and its dimension equals the
transcendence degree. The torus closures of its projections
to the weight blocks are irreducible; their product is
irreducible over the algebraically closed field and contains
\(V\). By the rank equality this closed inclusion has
equal dimension, and is equality. We still need the
structure on each block and descent to \(K\).

Fix one block. In characteristic zero put \(r=\tau\).
In characteristic \(p\), write \(\tau=p^a r\), \(p\nmid r\).
The coefficient field is \(\mathbb F_p\), so replacing
\(\sigma_b\) by \(\sigma_{bp^a}\) changes the equation to
\(Y_i=A_i(\sigma_{bp^a}Y_i)^r\), with the same separable
rate \(c\). If \(r>1\), apply (5) to this block and these
rewritten equations. For \(d=\dim V\) within the block
it gives \([L_n:L_0]=r^{nd}\). This extension is obtained
by adjoining all the displayed coordinate \(r^n\)-th
roots, and the base already contains the roots of unity,
so it is finite Galois. Its automorphisms exactly multiply
the transformed coordinates by an element of
\(\mu_{r^n}^{m'}\) preserving the transformed variety
\(V_n\), where \(m'\) is the block size: a multiplier
preserving its Laurent ideal induces the automorphism of
the function field, and every such automorphism must be
one of these multipliers. The stabilizer is a closed
algebraic subgroup of the torus. For example translating
each of a fixed finite set of Laurent ideal generators
and testing membership in the constant finite-support
linear space of elements of the ideal gives closed
conditions; inclusion of translates of irreducible closed
sets of the same dimension is equality. Its connected
reduced identity component is a split subtorus of dimension
\(h\); the number \(C\) of components is finite. Both are
unchanged by coefficient conjugation. The intersection of
each component with the multiplier group has at most
\(r^{nh}\) points (a nonempty intersection is a translate
of the \(r^n\)-torsion in the identity component). Hence
\(r^{nd}\le C r^{nh}\) at every \(n\), giving \(h\ge d\).
A translate of this subtorus lies in \(V\), which forces
\(h\le d\) and then equality of the two irreducible closed
sets. Thus \(V\) is a torus coset. The subgroup here uses
only point stabilizers and reduced subgroups; no
smoothness of a nonreduced stabilizer scheme is required.

For descent, suppose a scalar \(Z=Y^u\) supported in
one weight block is algebraic over \(K\). With \(F=K(Z)\)
and \(d_0=[F:K]\), the equation
\(Z=A^u(\sigma Z)^\tau\) gives \(F\subseteq K(\sigma Z)\).
The latter field has degree at most \(d_0\) by base change
of \(\sigma F/\sigma K\); thus the fields agree and this
base change preserves degree. For clarity the multiplication
map \(K\otimes_{\sigma K}\sigma F\to K(\sigma Z)\) is
surjective (the finite-dimensional image domain
\(K[\sigma Z]\) is a field). Equal dimensions make it
an isomorphism. Norm as a determinant now gives
\[
               R=N_{F/K}(Z)=A^{d_0u}(\sigma R)^\tau.
\]
Indeed \(N_{F/K}(\sigma Z)=\sigma N_{F/K}(Z)\)
under that isomorphism, and the norm of a scalar is its
\(d_0\)-th power. This works equally for inseparable \(F\).
The last assertion of §2 normalizes \(R\) to an admissible
unit, and first-order uniqueness identifies this with
\(Z^{d_0}\). Saturation from §2 gives \(Z\in K\).

The character equations for a torus coset are generated
by \(X^u-Z\) for the lattice of characters trivial on
its subtorus. This follows by putting a basis of that
saturated character lattice into unimodular coordinates.
Those constants \(Z=Y^u\) are algebraic over \(K\)
because the coset is over \(\bar K\), hence rational by
the descent just proved. Conversely any \(Y^u\in K\)
is constant on the coset as a polynomial identity in its
coordinate ring. Thus the geometric Laurent ideal is
the extension of exactly the rational Laurent ideal
claimed in this block.

For \(r=1\) an elementary support argument avoids the
degree step. The saturated lattice already has an integer
complement by §2. Keep the corresponding complementary
monomials as coordinates; they satisfy first-order
weight-one equations after the possible Frobenius change
of base. If a Laurent relation over \(K\) exists among
them, take one with smallest support and normalize its
coefficient at \(u_0\) to one. Apply the base transform,
replace each transformed coordinate by the old
coordinate divided by its rational label, and multiply
by the product of labels at \(u_0\). Subtract the
original relation. A nonzero difference would have
smaller support, so for every other supported \(u\)
its coefficient \(p_u\) satisfies
\(p_u/(\sigma p_u)=A^{u_0-u}\) in these coordinates.
By the rational normalization in §2, this makes the
monomial \(Y^{u_0-u}\) rational by first-order uniqueness,
contradicting the complement. (A single nonzero monomial
cannot be a relation on a torus.) Thus these monomials
are algebraically independent over \(K\), hence over
\(\bar K\), since the base extension is algebraic.
Reinstating the rational monomials gives the same
coset description and Laurent ideal for this block.

Finally the geometric product identified with (5) has
the union of the block equations as its complete ideal.
All those equations are defined over \(K\). For example
unimodular changes on each block turn the quotient into
a Laurent polynomial algebra in the complementary
coordinates, with the other coordinates set to known
rational constants. It remains injective at \(Y\) using
the geometric product, so this is also the full ideal
over \(K\). It proves the direct-sum lattice and the
purity claim, without assuming equal weights across all
the inputs.

## 4. A finite push-forward solver without factorization when c>1

Write \(f_*\) for push-forward of affine divisors, using
residue-field degrees on prime components. The identities
\[
                   f_* f^*=b^s\,\mathrm{Id},\qquad
      \deg(f_* B)=b^{s-1}\deg B\quad(B\text{ effective})       \tag{6}
\]
include inseparable multiplicities. The first is the
finite map degree with the local ramification and residue
degrees; equivalently it is the divisor of the field norm
of a pulled-back rational function. For the second,
take projective closures and intersect with \(s-1\)
hyperplanes. The projection formula and \(f^*H=bH\)
give (6). No affine prime is sent to the hyperplane at
infinity, so this also measures affine polynomial degree.
For algebraic hypersurfaces the class computation counts
the push-forward multiplicity, which is important if
the map on a hypersurface has degree larger than one.

Let \(P_S\) keep only prime components in (4), and let
\(W=P_S f_*\) on rational divisors supported on \(S\).
With the weighted norm
\(\|D\|=\sum_P |\operatorname{coeff}_P D|\deg P\),
(6) gives \(\|W\|\le b^{s-1}<\tau b^s\). Pushing (2)
and projecting to \(S\) forces
\[
      (W-\tau b^s I)D_R=P_S f_*D_A.                         \tag{7}
\]
The operator on the left is invertible over \(\mathbb Q\).
This equation is only a necessary condition; it can miss
components discarded by \(P_S\) and cancellation among
different preimages under \(f_*\). Its solution is used
as a **candidate**, and (2) itself must then be checked.

### 4.1 A factor-free representation for each operation

A square-free polynomial describing a union of affine
prime hypersurfaces need not be factored: products with
separate integer exponent data describe divisors. For a
finite list of polynomial data, choose a *joint gcd-free
basis*. First give a divisor as a list of square-free
layers with multiplicities. This can be done by gcd
and differentiation in all variables. In characteristic
zero, the quotient of a polynomial by its gcd with all
its first partials is its radical. In characteristic \(p\)
this gives precisely the product of the factors whose
multiplicities are not divisible by \(p\), each once:
a nonconstant irreducible cannot have every partial
zero over the perfect field \(k\). Remove all powers of
these factors by repeatedly taking gcd with that product
and exact division, recording the removed square-free
layers. The remainder is a constant times a \(p\)-th power;
normalize away the constant and apply coefficientwise
\(p\)-root and exponent division, then recurse, scaling
the remaining multiplicities by \(p\). Each recursive step
reduces degree by at least \(p\), and each stripping step
reduces degree by at least one. When \(p\) exceeds the
degree the nonconstant root step cannot occur.

Process the resulting square-free polynomials one at a
time, splitting each current block by its gcd with the
new one and retaining any new factors as one further
block. Dividing the new polynomial by overlaps as they
are treated gives pairwise coprime square-free blocks.
Their multiplicities simultaneously represent every
original divisor. The blocks need not be irreducible;
all irreducibles in any one block have exactly the same
coefficient in each of the supplied divisors. The blocks
are linearly independent as divisor vectors. Arithmetic,
equality tests, and span computations on represented
divisors reduce to rational or integer linear algebra on
these block coefficients. Keeping only components in
\(S\) is implemented by including the polynomial for \(S\)
in a common refinement, or taking gcds with it.
All rational representatives of blocks avoiding the
origin are normalized to have value one there; their
constant factors do not affect any divisor calculations.

For the separate characteristic-prime-to part of push,
put \(L_c=k(t_1,\ldots,t_s)\) over \(k(t_1^c,\ldots,t_s^c)\).
For a polynomial \(B(\mathbf t)\), its field norm is
computable without extension or factoring. Use the
finite free \(k[\mathbf y]\)-algebra
\[
             k[\mathbf y][\mathbf x]/
                     (x_1^c-y_1,\ldots,x_s^c-y_s)
\]
with monomial basis \(0\le\deg_{x_i}<c\), and take the
determinant of multiplication by \(B(\mathbf x)\).
This agrees after taking fraction fields with the field
norm. The valuation-of-norm formula says its divisor
is \(f_{c*}\operatorname{div}B\). Multiplicities are
kept by square-free layers, and sign and integer powers
are handled linearly; no high powers of represented
polynomials are expanded. The same recipe with \(c^j\)
gives the rate-\(c^j\) forward images in (4), taking
only the support of the norm of the input radical.
In characteristic \(p\), the push-forward by the
\(p^\nu\)-power map fixes each prime over \(\mathbb F_p\)
as a subset, with push-forward multiplicity
\(p^{\nu(s-1)}\). Indeed it is the Frobenius map, and the
function field of a divisor has transcendence degree
\(s-1\) over a perfect field, hence degree
\(p^{\nu(s-1)}\) over its \(p^\nu\)-powers. (This is the
standard \(p\)-basis formula for finitely generated
fields over a perfect field.) Its pullback simply
multiplies the multiplicities by \(p^\nu\) without
changing support. Thus inseparable scales, even when
exponentially large in their written length, affect
only binary coefficient data.

### 4.2 Simultaneous solution and the final test

For each common weight block compute \(w_j=P_S f_*D_j\).
Let \(M=\deg S\), taking \(M=0\) if \(S\) is empty.
Instead of exposing the irreducible primes of \(S\),
generate the rational space
\[
                 \mathcal H=\operatorname{span}_{\mathbb Q}
                         \{W^i w_j : 0\le i\le M\}.
\]
Its dimension is at most \(M\), since each prime degree
is at least one. It is \(W\)-invariant by
Cayley--Hamilton on the full space of prime divisors
supported on \(S\). A single joint refinement of the
computed iterate vectors allows exact linear algebra to
pick a basis and write its \(W\)-action (one more
iterate may harmlessly be supplied). The invertible
operator in (7) restricts to an invertible operator on
\(\mathcal H\), so its unique solution for every column
and every combination is determined in this space.

Write \(B(u)\) for that unique rational divisor solution
of (7) with input \(D_A=\sum_j u_jD_j\); it is a linear
function of \(u\) over the rationals. Using a joint
refinement that includes the genuine pullbacks of its
polynomial blocks (rate \(c\) substitution plus the
\(p^\nu\) multiplicity scale), impose the full test
\[
                         D_A=B(u)-\tau f^*B(u).            \tag{8}
\]
This is a finite rational matrix equation. For integer
\(u\), no extra integrality constraint is needed after
(8): multiply by a common denominator \(a\) of \(B(u)\);
the integral divisor \(aB(u)\) then solves the
coboundary equation with right side \(aD_A\).
The prime-by-prime saturation statement of §2 forces
\(aB(u)\) divisible by \(a\), hence \(B(u)\) integral.
Conversely any true rational witness is in \(S\), has
to solve (7), and cannot be missed by (8).
Thus the integer kernel of this rational matrix is
exactly the block lattice. Exact integer matrix normal
forms yield its basis. Because it is saturated, a basis
can be extended to a unimodular basis of the ambient
integer group, giving the complement used in the theorem.
For each basis lattice vector, use the product of the
normalized polynomial blocks to its integral divisorial
powers to represent the rational constant \(R_u\).
For empty \(S\) this simply tests \(D_A=0\).

### 4.3 Bit bounds

In characteristic \(p\) remove the \(p\)-part of \(b\)
by repeated exact integer division. No factorization
of the remaining \(c\) is used. In (4), if nonempty
\(c\le L+1\) and \(c^N\le c\max\{1,L/(c-1)\}\);
\(N=O(\log(L+1))\). When \(c-1>L\), the zero-support
test does not form any degree-\(c\) substitution.
In the nonempty case relative norm matrices, their
entry polynomial degrees, and the degrees of their
determinants are polynomially bounded in the input
degree for fixed \(s\): a rate \(e\) matrix has size
\(e^s\) and each exponent in a multiplication entry
arises by reducing \(x_i^e=y_i\).
Equivalently (6) bounds the degree of the norm
of each forward image polynomial by
\(L(c^j)^{s-1}\); the reduced support from the
\(p\)-power part has the same degree as before it.
The joint envelope, its rate-\(c\) pullbacks, and
the polynomials describing the norm images of its
blocks therefore have polynomially bounded degrees.
All operations can allocate dense arrays at this
fixed variable count.

For precision in \(\mathbb Q\), determinant coefficients
have polynomial bit length: after a common-denominator
clear, a determinant of size \(d\) with degree-bound
entries has coefficient bits bounded by the sum of
the entry bit/degree bounds and the logarithm of the
number of determinant terms and monomial choices.
It is computable within those polynomial bounds by
fraction-free elimination over a polynomial ring
(nonzero pivots with row exchange), since intermediate
entries are minors or exact quotients of minors.
Coefficients of the normalized polynomial factors
produced by gcd splitting have polynomial bit bounds
in those of the polynomial being split. One way to see
the bound for fixed \(s\) is to clear denominators,
primitive-normalize over the integers, and use Kronecker
substitution of base greater than the total degree:
it embeds the coefficient array into a univariate
polynomial of degree \(O((D+1)^s)\), injective on the
relevant monomials, and each specialized primitive
factor (up to content) divides it. The standard
univariate coefficient bound follows from the
Mahler measure of a factor being at most that of the
product and the elementary symmetric expansion of its
roots; it gives only polynomially many bits here.
Dividing by a value at the origin to normalize costs
at most this bit bound. In a finite field the size
of each coefficient is already \(O(\log p)\).

For fixed dimension exact multivariate gcd and
division in these bounds can be implemented recursively:
take contents in the last variable by lower-dimensional
gcd, take the gcd of the primitive parts over the
fraction field of the other variables by subresultants
(or a Sylvester linear system), then clear denominators
and primitive-normalize. Subresultant coefficient
bits/degrees are bounded by minors of polynomial
size, and fraction-free computation, with lower-
dimensional content normalization, respects polynomial
bit bounds. The recursion depth is fixed. Final
refinements and each iterate only deal with divisors of
the already bounded normalized polynomials (the projection
returns blocks dividing \(S\)); they cannot require
successively taller representations of the same
support. The joint refinement creates at most the
total degree of the polynomials as blocks, each with
polynomial-length coefficient vector. The integer
multiplicities in the iterates also stay short:
\(\|W^i w_j\|\le b^{(s-1)i}\|w_j\|\) and \(i\le M+1\),
so their bit lengths are polynomial in the input.
Norms on blocks followed by projected linear arithmetic
thus never expand high multiplicities.

There are only polynomially many iterates and residual
columns, all linear algebra is on matrices of polynomial
size and bit length, and exact integer kernels and
basis completions can be computed by bit-polynomial
Smith/Hermite algorithms. The coefficients of
\(B(u)\) for basis vectors inherit these bounds.
This proves the full bit statement even for binary
large \(\tau\) (only \(\tau b^s\) is formed), and
explains the distinction between a computed relation
lattice and a potentially very long expanded expression.

## 5. Pure characteristic radix: a finite Kummer quotient

Now let \(k=\mathbb F_p\), \(b=p^\nu\), \(\nu\ge1\).
For every formal series with these coefficients,
\(\sigma_bY=Y^b\), so here
\[
                             Y_j^{n_j}=A_j^{-1},
                \qquad n_j=b\tau_j-1,\quad p\nmid n_j.
\]
Let \(N_0=\operatorname{lcm}_j n_j\).
For any integer vector \(u\), the divisor of
\((Y^u)^{N_0}\), which is in \(K\), is
\(-\sum_j (N_0/n_j)u_jD_j\). If \(Y^u\) is rational,
division by \(N_0\) gives the necessity in (1).
Conversely an integral divisor on the right of
(1) gives a unique rational representative \(R\)
normalized at zero. Then \((Y^u/R)^{N_0}=1\);
the normalized formal unit is one. This proves (1).

To see that the lattice captures even polynomial
relations that are not single binomials as written,
adjoin \(N_0\)-th roots of unity to the constant
field and write the resulting rational function
field as \(K'\). The lattice of rational monomials
relative to \(K'\) is unchanged. Indeed finite
constant extension is étale; irreducible polynomial
factors may split but none is repeated and all
new valuations in a given old prime get its same
coefficient. Divisorial integrality is therefore
unchanged, and if it holds the normalized witness
already lies in \(K\). Alternatively, when a
monomial is in \(K'\) the power identity directly
gives integrality after this split; sufficiency
over \(K\) then follows from the preceding argument.
The Kummer extension \(K'(Y)/K'\) is Galois,
since it is the splitting field of the displayed
power equations, separable by \(p\nmid N_0\).
Each monomial is an eigenvector with a character of
this Galois group. Two such characters agree exactly
when the ratio is fixed, that is, when the two
exponents are congruent modulo \(\Lambda\). Eigenvectors
with pairwise distinct characters are linearly
independent over \(K'\): a minimal linear dependence,
compared with its image under an automorphism
separating two characters, would give a shorter
dependence. One representative monomial per class
therefore remains linearly independent over \(K\).
They span by reducing by lattice binomials and
include all Laurent monomials. Their span is a
finite-dimensional domain over \(K\) and a subalgebra,
so it is a field and is exactly \(K(Y)\).
This proves the degree and the ideal assertion.

The finite computation uses one joint gcd-free basis
of the input divisors and tests (1) by congruences
after multiplication by \(N_0\). The binary length
of \(N_0\) is at most the sum of the lengths of the
\(n_j\). A kernel of homogeneous modular congruences
can be obtained by adjoining auxiliary integer
columns \(N_0 I\), taking a Smith/Hermite kernel,
and projecting to the \(u\)-coordinates. The
resulting lattice has full rank (it contains
\(N_0\mathbb Z^m\)). Its index is the product of
its integer invariant factors and has polynomially
bounded bit length; an explicit list of the cosets
is not computed. Rational binomial constants again
use the normalized gcd-free blocks with integer
exponents. The roots-of-unity extension in the
proof is not an algorithmic step.

The boundary \(c=1\) is real, not just failure of
the support proof. For example, with \(p=b=2\),
weights \(2,5\), and both labels \(1+t\), the
orders are \(3,9\) and \(Y_2^3=Y_1\), which mixes
different weights. The relation for the second
coordinate alone need not be saturated: its ninth
power is rational but its first power is not,
by the divisor at \(1+t\). This remains entirely
within the normalized abstract formal equations.

## 6. What the mechanism adds

The proof uses the same input invariant, expansion
of reduced pullbacks, both to bound every possible
witness support in advance and to force divisorial
integrality. Finite norm transfer produces a small
candidate-space linear inverse, and the original
divisor equation removes its false positives. The
separate degree-product argument says that different
growth weights cannot lie in one algebraic dependence
circuit once scalar algebraic constants descend.
Amou--Väänänen's univariate characteristic-zero
common-weight dependence criterion is a genuine
antecedent; see UPSTREAM. This note neither claims
that case as a new criterion nor makes an assertion
about values of these functions, higher-order systems,
or generic coefficient-dependent Mahler dynamics.
