# Contracting monomial bases without spectral or rank restrictions

## 1. Results

Let \(B\in\operatorname{Mat}_s(\mathbb Z_{\ge0})\) have
every row sum at least two. Its monomial substitution
\(\sigma=\sigma_B\) on \(k[[\mathbf t]]\) is defined by the rows:
\(t_i\mapsto\prod_j t_j^{B_{ij}}\). This may be **noninjective**
and may have eigenvalues of modulus one or below one.
Let \(k=\mathbb Q\) or \(\mathbb F_p\), \(K=k(\mathbf t)\).
For arbitrary signed integer \(M\), consider the unique
normalized formal solution of
\[
                     Y=A\,\phi_M(\sigma Y),                         \tag{1}
\]
with normalized rational labels, meaning units at the ambient
formal origin with constant term one. The row-sum hypothesis alone
gives existence and uniqueness in formal total degree, regardless
of either matrix's rank.

**Theorem.** For each fixed \(B\) as above, and variable signed
binary \(M\), in deterministic polynomial bit time one can
compute the full algebraic and rational monomial lattices
\[
       \Gamma=\{u:Y^u\text{ algebraic over }K\},\qquad
       \Lambda=\{u:Y^u\in K\},
\]
their finite index \([\Gamma:\Lambda]\), and normalized compact
rational constants for a basis of \(\Lambda\). We use dense
polynomials in the fixed input dimension, or compact products
of explicitly written such units with binary multiplicities.
Output may use such products and compact substitutions, not
dense expansion. The whole Laurent relation ideal over \(K\)
is the lattice basis ideal of \(\Lambda\) with those constants.
For a chosen compatible embedding in the ambient algebraic
closure, the ideal of relations with coefficients in \(\bar K\)
is the coset ideal of the saturated lattice \(\Gamma\). This
chosen ideal is not in general the scalar extension of the
\(K\)-ideal: the latter splits into all conjugate cosets when
the relative degree exceeds one. The finite relative algebraic
field is \(K(Y^\Gamma)\) of degree \([\Gamma:\Lambda]\); it is
tame Kummer after extending constants in positive characteristic.
A unimodular complement to \(\Gamma\) gives the independent
transcendental coordinates over that field.

Over the stable input torus, the new basic ingredient also
describes the formal fixed field and all formal homogeneous
solutions. Write \(T=B^{\mathsf T}\), and
\[
 L=\operatorname{im}_{\mathbb Q}(T^s)\cap\mathbb Z^s,\qquad
 S=L\cap\mathbb Z_{\ge0}^s,\qquad K_L=k(\mathbf t^L).                  \tag{2}
\]
The substitution is injective on \(k[[S]]\), the subring of
formal series supported in \(S\), and on its fraction field.
Let \(L_{\rm per}\subseteq L\) consist of the exponent vectors
periodic under \(T\), with one common positive period \(a\)
on that lattice. Then
\[
  \big(\operatorname{Frac}k[[S]]\big)^{\sigma^a}
      =k(\mathbf t^{L_{\rm per}}),\qquad
  \big(\operatorname{Frac}k[[S]]\big)^{\sigma}
      =k(\mathbf t^{L_{\rm per}})^{\,T}.                              \tag{3}
\]
The superscript on the right is invariance under the finite-order
monomial action of \(T\) on that field, not an assertion that its
invariant field is itself rationally parametrized. For any integral
\(C\), even singular, every formal fraction tuple over \(S\) obeying
\(U=\phi_C(\sigma U)\) already lies in \(K_L\). It need not be a
constant tuple. For nonsingular \(B\), \(L=\mathbb Z^s\); for
singular \(B\) the claim intentionally concerns only the stable
fraction field, since substitution need not extend to the full
ambient fraction field.

The theorem removes both the expansion-of-every-eigenvalue
assumption and the input nonsingularity assumption of the
earlier effective toric result. It does not remove \(B\)'s fixed
size or the formal contraction hypothesis. No specialization
of the functions at nonzero points is asserted.

## 2. The stable exponent lattice and positive weights

The group \(L\) in (2) is saturated and \(T\)-invariant;
restriction to its rational span is nonsingular by the
ordinary Fitting decomposition. The semigroup \(S\) generates
\(L\) as a group. Indeed the sum of the columns of \(T^s\)
is nonnegative and strictly positive in every coordinate
where a vector in \(L\) could be nonzero. Add a sufficiently
large multiple of that sum to a given \(v\in L\) to get a
nonnegative exponent; the sum itself lies in \(S\).
Thus the Laurent field \(K_L\) sits naturally in
\(\mathcal F_L=\operatorname{Frac} k[[S]]\). The restriction
of \(T\) to \(S\) is injective, so substitution of formal
series there is injective and extends to fractions.
On \(K_L\) its image has finite index as a field extension,
since the inclusion of the corresponding Laurent lattices
has finite index.

Let \(G\subset L_{\mathbb Q}\) be the rational **generalized**
primary subspace for all root-of-unity eigenvalues of \(T|_L\),
including their nontrivial Jordan partners. This is rational
because the property is invariant under rational conjugation.
No nonzero nonnegative real vector belongs to \(G_{\mathbb R}\).
For \(v\ge0\), nonzero, the sum of coordinates of \(T^n v\)
is
\((B^n\mathbf1)^{\mathsf T}v\ge2^n\sum_i v_i\).
On \(G_{\mathbb R}\), by contrast, the norm of \(T^n v\)
grows at most polynomially in \(n\), by Jordan form.
It follows that \(G_{\mathbb R}^\perp\) contains a strictly
positive real vector. For example project the nonnegative
unit simplex \(\{v_i\ge0,\ \sum_i v_i=1\}\) orthogonally
to \(G_{\mathbb R}^\perp\); its compact convex image does
not contain zero. A separating linear functional has
strictly positive pairing with each simplex vertex, so is
the desired positive vector. This also proves the
analogous property with any rational subspace of \(G\)
in place of \(G\).

For \(w>0\), the least \(w\)-weight of a formal series
exists, and its lowest form is a finite Laurent polynomial.
Its exponents lie among the finitely many coordinatewise
minimal support exponents, by Dickson's lemma. Initial forms
extend multiplicatively to \(\mathcal F_L\) by taking
their ratio, and any fixed fraction has only finitely many
possible initial Laurent fractions as \(w\) ranges over
the positive orthant. For the orbit \(w_n=B^n w\) these
weights stay positive. Injectivity on the stable supports
gives
\[
             \operatorname{in}_{w_n}(\sigma F)
                       =\sigma\operatorname{in}_{w_{n+1}} F            \tag{4}
\]
for fractions over \(S\); a linear change of exponents
selects exactly the minimum at the transformed weight.
All these statements allow weight ties.

Choose \(w\) in a bounded open positive box relative to
\(G_{\mathbb R}^\perp\), outside the following null sets.
For each \(v\in L\setminus G\),
\[
                     |w_n\cdot v|\longrightarrow\infty .             \tag{5}
\]
To see this, act on the rational quotient \(L_{\mathbb Q}/G\).
The induced integer endomorphism on its saturated lattice
has no root-of-unity eigenvalue. The monic cyclic minimal
polynomial of a nonzero rational quotient vector has
algebraic-integer roots, and if all had modulus at most
one they would all be roots of unity. The last assertion
is elementary: for a nonzero algebraic integer all of
whose conjugates have modulus at most one, the polynomial
with those conjugate powers as roots has bounded integer
coefficients and bounded degree, so their powers form a
finite set. Thus an active complex generalized eigenspace
has an eigenvalue of modulus greater than one. Projection
to that block and Jordan form show that the norm of
\(T^n[v]\) grows exponentially, up to fixed polynomial
factors. The Euclidean norm of the projection of \(T^n v\)
to \(G_{\mathbb R}^\perp\) gives an equivalent quotient
norm. On the chosen box the relative measure of
\(|w\cdot T^n v|\le H\) is bounded by a constant times
\(H/\|T^n[v]\|\), by slicing in a coordinate on this real
subspace in which that linear form has maximal modulus.
The bounds are summable. Take the countable intersection
for all \(v\in L\setminus G\) and integer \(H\); every such
slab is eventually avoided. We may also exclude all
tie hyperplanes for \(T^n v\) with \(v\notin G\),
although (5) is the only growth later used. For every
\(v\in G\), \(w_n\cdot v=0\) by invariance.

## 3. Exact homogeneous and fixed solutions

Suppose \(U=\phi_C(\sigma U)\) over \(\mathcal F_L\).
For the weights from §2 write \(R_n=\operatorname{in}_{w_n}U\),
coordinatewise. All \(R_n\) lie in one finite set of tuples
of Laurent fractions. Initial multiplication and (4) give
\[
                          R_n=(\phi_C\sigma)(R_{n+1}).
\]
Every \(R_n\) is periodic under the map \(\phi_C\sigma\):
take a repetition \(R_j=R_{j+h}\) with \(j\ge n\), then
propagate this periodicity backwards. Adjacent \(R_n\)'s
lie on the same finite cycle because one is the image
of the other. Consequently for its period \(h\),
\(R_{hn}=R_0\) for all \(n\ge0\), and
\(R_0=(\phi_C\sigma)^h(R_0)\). The rational tuple
\(R_0\) is a genuine tuple in \(K_L^\times\).
Divide coordinatewise by \(R_0\) to get a homogeneous
tuple \(V\) for \(\phi_{C^h}\sigma^h\), with initial
forms identically one at each \(w_{hn}\).

If \(V\ne\mathbf1\), let \(r_n\) be the minimum of the
orders of \(V_i-1\) at \(w_{hn}\), ignoring identically
zero differences. It is finite and strictly positive.
Taking powers and products of elements of initial form
one never lowers the minimal order of their differences
from one; for inverse powers use
\(V_i^{-1}-1=-(V_i-1)/V_i\).
The homogeneous equation therefore gives \(r_n\ge r_{n+1}\).
For fixed fractions \(V_i-1\), every such order is a
weight paired with an integer vector in a fixed finite
set of exponent differences (again coordinate minima of
numerators and denominators). An order that is positive
cannot come from a vector in \(G\).
By (5), along these sampled weights the positive minimum
must tend to infinity, contradiction. Thus \(V=\mathbf1\)
and \(U=R_0\) is rational. This proof works for arbitrary
integer signed \(C\); no appeal to its invertibility was made.

For (3), \(L_{\rm per}\) is the intersection of \(L\) with
the sum of the **ordinary** eigenspaces belonging to roots
of unity, defined equivalently as the fixed lattice of
one suitable power of \(T\). The equivalence holds because
\(X^h-1\) has simple complex roots for every \(h\ge1\).
It is saturated, and \(T\) has finite order there.
Take positive weights now orthogonal to \(L_{\rm per}\),
generic so the only integer exponent ties in \(L\) along
the \(B^a\)-orbit are differences in \(L_{\rm per}\).
Such generic weights exist by the same separating simplex
argument and avoidance of the tie hyperplanes, because
\(T^n v\in L_{\rm per,\mathbb Q}\) would imply
\(v\in L_{\rm per,\mathbb Q}\) for \(v\in L\).
No growth assertion with these weights is needed.
For \(F=\sigma^a F\), the leading fraction at any orbit
weight has the form \(R=\mathbf t^u q(\mathbf t^{L_{\rm per}})\):
both leading supports separately lie in single lattice
cosets, by the tie property. Along the orbit the finitely
many initial forms satisfy the same backwards recurrence
as above with map \(\sigma^a\); each is periodic for that
map. Since \(\sigma^a\) fixes \(q\), its periodicity means
\(T^{a h}u=u\) for some \(h\). Thus \(u\in L_{\rm per}\),
and the leading fraction itself lies in the field
\(k(\mathbf t^{L_{\rm per}})\).
Subtract the leading fraction at the initial weight.
The difference is still \(\sigma^a\)-fixed and, if nonzero,
has strictly positive initial weight; but every such fixed
fraction has a leading fraction in the periodic field
and hence weight zero. Therefore \(F\) equals its leading
fraction. The converse inclusion is direct. Taking the
\(\sigma\)-invariants inside this field gives the second
formula in (3).

## 4. Origin-compatible Frobenius traps and radical splitting

In the stable lattice \(L\) the torus map induced by \(T\)
is a finite isogeny, even when the original \(B\) is singular.
By a prime we mean a prime Laurent divisor in \(k[L]\).
We say it is admissible at the ambient origin if a monomial
translation of its support gives an ordinary polynomial
with nonzero constant term. Such a translation is available
within \(L\) whenever it is available in the ambient
lattice: the coordinatewise minimum is then an actual
support exponent, so the needed translation belongs to
\(L\). This polynomial can be normalized to value one.
Conversely every torus factor of a stable rational formal
unit has this property. Here is a justification independent
of how a basis of \(L\) was chosen. A prime of \(k[L]\)
remains prime in the ambient Laurent ring, since \(L\)
is saturated and has an integer complement. A rational function
regular at the ambient formal origin is regular in the
ordinary polynomial local ring: if \(P/Q\) is formal there,
\(P\in (Q)+\mathfrak m^n\) for all \(n\), hence \(P\in(Q)\)
in that local ring by Krull intersection on the quotient.
If it is a formal unit, a reduced numerator and denominator
both have nonzero constant terms in this local ring.
Their polynomial factors do also. The normalized representatives
for the stable primes then have support in \(S\). Their signed
products are formal units within \(k[[S]]\).

The finite-backwards argument of the earlier [toric radical
proof](https://github.com/mxym/math/blob/34907cd4f0fe9d94bacac7ca53d8f5449668d980/research/euclidean-tensor-geometry/theoretical-cryptography/finite-backwards-toric-radicals/PROOF.md)
works on this stable torus with one additional possibility,
as follows. If a prime has finitely many distinct reduced
inverse primes at all depths taken together, the union of
those backwards levels is finite, closed under taking
preimages, and therefore permuted with one reduced preimage
at each vertex. For some \(\ell\) its divisor pullback is
\(eP\). In characteristic zero \(e=1\); in characteristic
\(p\), \(e\) is a power of \(p\) by the separable/inseparable
Smith factorization. Moreover for each fixed iterate all
ground primes over a given prime have the same ramification
index: over an algebraic closure, the kernel on points is
transitive on components over any fixed geometric prime
(by transitivity on generic fibers), and the geometric
factors of a ground prime are coefficient conjugate.
Translations and conjugation preserve multiplicity.
The separable Smith part is étale, while the radicial part
contributes a \(p\)-power.

If the support of a Laurent equation for \(P\) is \(D_P\),
the divisor identity gives
\(T^\ell D_P=u+eD_P\) for a translation, using
Frobenius in positive characteristic when \(e>1\).
Thus \(T^\ell/e\) permutes the finite difference set.
After a further power all differences are ordinary
eigenvectors with eigenvalue a scalar \(p^a\), or one
in characteristic zero. Formally, the minimal polynomial
annihilating those vectors divides a binomial
\(X^h-p^a\) with simple complex roots, so no genuinely
generalized eigenvector contributes. Choose a common
iterate \(T^b\) so every eigenvalue with a positive power
equal to an integral power of \(p\) becomes \(p^a\)
with \(a\ge0\); in characteristic zero use one common
period on all roots of unity. This gives the exact
criterion: the difference support lies in a single
ordinary eigenspace of that iterate at such a scalar.
Conversely the corresponding Laurent pullback really is
the prescribed power up to a unit, since the coefficients
are in \(\mathbb F_p\) or the scalar is one. This proves
the classification and finite backwards property in both
directions.

The additional eigenvalue case \(a=0\) (or scalar one in
characteristic zero) is **inadmissible at the origin**.
Its difference vectors belong to \(G\), which has no
nonzero nonnegative vector by §2. An admissible nonunit
prime has a constant term and another monomial after
normalization, so it would give such a vector. Thus for
our normalized labels and normalized rational powers only
ordinary Frobenius bands with \(a>0\) can supply finite
backwards primes, exactly as in the strictly expanding
case. The finite-backwards set and its complement are
each preserved under both forwards and backwards moves:
the finite family containing a finite-backwards prime
is permuted, and any of its children stays in that family.

For completeness, algebraic monomials have rational powers
in the present setting, although their determinant norms
need not be constant multiples of those powers. In the
stable formal fraction field \(\mathcal F_L\), the map
\(\sigma\) is injective and extends to the algebraic
closure; it is an automorphism on the algebraic closure
of \(K_L\) there since \(K_L/\sigma K_L\) is finite.
Consequently algebraic characters form a saturated
invariant lattice under \(M^{\mathsf T}\). On its integer
basis, an algebraic tuple \(X\) of degree \(c\) satisfies
\(K_L(X)\subseteq K_L(\sigma X)\) by its equation; scalar
extension gives the reverse degree inequality, and the
commutative finite-dimensional domain argument makes the
multiplication base-change map an isomorphism.
Taking determinant norms \(R\) gives the same coupled
system as \(X^c\) with labels raised to the \(c\)-th
power. Their quotient is homogeneous, so is **rational**
by §3 (not necessarily constant). Hence \(X^c\) is
rational and normalized. This includes inseparable
extension degrees. All rational-normalized statements
are in the actual ambient formal field.

Split the input labels of a normalized stable system
into their normalized finite-backwards prime factors
and the remaining factors. The finite part is algebraic:
at a finite site of positive slope \(a\), after the
fixed iterate \(b\), its rational exponent vector is
\[
               (I-p^a M^b)^{-1}
                  \operatorname{ord}_P(A_{\rm fin}^{[b]}).
\]
The determinant is one modulo \(p\), so a common
positive prime-to-\(p\) integer clears these exponents.
Normalized formal roots of such orders are unique and
exist by the ordinary total-degree recursion with
invertible linear coefficient. Their rational powers
satisfy the iterated equation by divisors and normalization,
so the constructed tuple is the normalized finite solution.
Multiplying it by the residual normalized solution
recovers the original tuple by uniqueness. In
characteristic zero the finite part is empty.

For the residual labels, the normalized rational powers
of any algebraic tuple just proved satisfy the divisor
equation
\[
                 D-CF^*D=c\,\operatorname{div}A_{\rm res}
\]
on its algebraic basis, with integral \(C\), where \(F\)
denotes the stable isogeny. No admissible finite prime
can occur on the left: a site of positive slope would
satisfy \((I-p^a C^b)D_P=0\), forcing zero; a site of
slope zero cannot be admissible. On the complementary
indices the old integral saturation proof applies.
Explicitly reduce modulo a prime dividing \(c\) and
split the finite coefficient vector space into the
nilpotent and invertible parts of \(C\).
The nilpotent component is zero by repeated pullback.
If the invertible component has nonempty finite support,
following parents stays in the support and reaches a cycle.
At every depth there is one cycle preimage branch of
ramification a unit modulo the chosen prime. Uniform
ramification of every iterate then puts **all** branches
at that depth in the same finite support, contradicting
the exclusion of finite-backwards primes. Divide off the
chosen prime and repeat its powers. Thus the normalized
rational powers have divisor coefficients divisible by
\(c\). Use normalized representatives and the uniqueness
of an existing normalized \(c\)-th root (leading
homogeneous term and injective Frobenius). This proves
that the residual system has all its algebraic monomials
already rational.

The structural proof of the full relation ideal may now
use the earlier [coupled coset proof](https://github.com/mxym/math/blob/5a47faa7f40147375ea449b727840597fe04d8d5/research/euclidean-tensor-geometry/theoretical-cryptography/all-coupled-mahler-relations/PROOF.md),
§§2–6, for the residual system. Its only use of the
formal fixed field in the unipotent norm argument is
that each homogeneous fixed element lies in the rational
**base field**. The two uses are the norm ratio and a
unit coefficient ratio times a stable monomial. In both
instances (3), or §3, supplies that statement with
\(K_L\) in place of the smaller constant field.
The base coefficient injection remains finite. When a
common output Frobenius power is absorbed into the input
substitution, the new exponent matrix is
\(p^j B^\ell\), restricted to the same stable lattice.
It still has nonnegative ambient entries and row sums
at least two, and its restriction to \(L\) is
nonsingular, so §3 applies again. Nothing in output
tropical geometry or the finite isogeny argument uses a
stronger spectral condition on the **input** matrix.
Thus the residual algebraic locus is a torus coset;
its constant-character lattice is its saturated rational
lattice. Translating by the algebraic finite tuple gives
the full stable coset over \(\bar K_L\).

Over \(K_L\), the finite radical congruences and Kummer
descent are as in the same fixed toric radical proof.
Briefly let \(\Gamma\) be the stable algebraic lattice
and \(b_P\) the finite exponent vectors above. Then
\(\Lambda\) is exactly the sublattice of \(\Gamma\) on
which all \(u^{\mathsf T}b_P\) are integral, since the
residual divisor is already integral. A common
prime-to-\(p\) denominator \(D\) gives \(D\Gamma
\subseteq\Lambda\). Adjoin the \(D\)-th roots of unity
as constants. This extension brings in no new rational
monomials of the actual formal field: a basis of the
new constant field stays independent after clearing
formal denominators and comparing coefficients.
Different classes of \(\Gamma/\Lambda\) consequently
give linearly independent Kummer characters and hence
linearly independent monomials. A unimodular complement
to \(\Gamma\) is independent already over \(\bar K_L\).
This proves the full basis-binomial ideal and the
relative field degree on the stable torus, including
the empty finite part.

## 5. Computing the stable lattices without an expansion margin

Use the four-way envelope of the earlier
[effective divisor result](https://github.com/mxym/math/blob/06cac6e111c3c8d404faff058b2ffb0804ce509e/research/euclidean-tensor-geometry/theoretical-cryptography/toric-effective-divisor-envelopes/PROOF.md),
§§2–5, on the stable torus. We describe exactly why its proof
extends even to eigenvalues of modulus at most one, and how
to keep the factor-free running time in large characteristic.

All exponent coordinates for divisor arithmetic can be taken
in a fixed integer basis of \(L\); possible signs in that basis
do not affect Newton addition or finite torus maps. The shape
lemma there applies to any full-rank integer map on a lattice:
for a parent prime \(P\), reduced children are homothetic in
Newton shape to \(T\operatorname{Newt}(P)\). They have a common
ramification multiplicity, and all geometric preimage factors
have the same support up to translations. In characteristic
\(p\) the \(p\)-power sublattice inheritance for squarefree
products then gives the exact shift of projected \(p\)-adic
content. None of those lemmas uses eigenvalue expansion.

For clarity, let \(W\) be the rational invariant span generated
by the support differences of a prime under \(T\), which is
the same along an entire branch. An eigenform on \(W\) for an
active eigenvalue is nonzero on some support difference by
invariance and generation. Project each Newton polytope onto
archimedean embeddings of such forms and take positive
diameters. Distinct active archimedean moduli give the first
clock from the earlier proof: the log ratio of two such
diameters increases by a fixed positive constant per inverse
edge, because the common homothety cancels. Distinct projected
\(p\)-adic eigenvalue slopes give the second clock, by taking
the difference of their content depths; the common ramification
subtracts equally from both. For a finite support solution
of the divisor equation, division into these fixed \(W\)-types
is invariant. Every child outside the written label support
\(E\) remains in the solution support on an invertible output
subspace, and every support site outside \(E\) has its parent
in support. Thus for a monotone clock all support sites lie
between label extrema and have a bounded-depth \(E\)
descendant. For a written degree bound \(D\), the relevant
label clocks are \(O_B(\log(D+2))\): fixed-dimensional
algebraic-integer eigenforms have polynomial coefficient
bounds, and a nonzero algebraic-integer norm bounds each
nonzero projected size from below by an inverse power of
\(D\), and each \(p\)-depth from above by \(O_B(\log(D+2))\).
These facts hold also for projected moduli less than one.

When all active archimedean moduli equal \(R\) and all \(p\)-adic
slopes equal \(a\), the eigenvalue norm gives \(R\ge p^a\),
without an expansion assumption. In characteristic zero omit
the \(p\)-adic normalization and replace \(p^a\) by one.
For strict inequality the old mass of a prime is the maximal
archimedean projected diameter divided by the corresponding
\(p\)-content (or just the diameter in characteristic zero).
Over all places of the eigenvalue field the minimum depth
allows division by \(p^{\lfloor j\rfloor}\) while staying
integral, so the mass has the uniform lower bound \(1/p\);
in characteristic zero use the integer norm to get the
bound one. Its sum across reduced inverse children is
multiplied by \(R/p^a>1\), or \(R>1\) in characteristic zero.
The usual finite-support inequality then bounds total
support mass by the input label mass divided by the surplus.
A full inverse subtree avoiding \(E\) cannot have depth
greater than \(O_B(\log(D+2))\) in this case either.

If \(R=p^a\), the eigenvalue becomes a root of unity after
dividing a power by \(p^{a\ell}\): it is an algebraic unit
of all archimedean moduli one, because the eigenvalue norms
have no non-\(p\) part and the valuations over \(p\) all
equal the prescribed slope. Thus after a common fixed
iterate that \(W\) lies entirely in a stable generalized
\(p^a\) band. In characteristic zero the same conclusion
is \(W\subseteq G\) if \(R=1\). The band \(a=0\) cannot
occur among the labels' \(W\)-types, since every
origin-admissible nonunit label prime has a nonzero
nonnegative support difference and \(G\) does not.
If such a \(W\)-type appears in an alleged residual
solution and not among \(E\), all its inverse levels
would remain in the finite solution support, giving a
finite-backwards prime; the residual support is off
those primes. Therefore it does not occur there either.

The remaining equality case \(a>0\) is the earlier
unipotent shear. After a further fixed power the
normalized map \(T/p^a\) is an integral unipotent
automorphism \(C\) of the saturated band lattice.
For primes whose differences lie in that band the
reduced inverse is the unique Laurent prime given
by \(C\); the scalar \(p^a\) accounts for the
Frobenius multiplicity. A nonfixed \(W\) admits
rational covectors \(x,y\) with \(xC=x+y,\ yC=y\)
and nonzero \(y\)-width. The difference of the two
maximal \(x\)'s at the extreme \(y\)-faces, divided
by that width, is a clock increasing by one.
Its label range is polynomial in \(D\), using
fixed-dimensional integral coefficient bounds.
Forward images in this band are computed by \(C^{-j}\),
not by the full exponential-degree substitution, so
at polynomial depths their dense degrees are
polynomial by nilpotence of \(C-I\).
A fixed \(W\) in the band is finite backwards and
was already separated. This proves all support
bounds of the earlier construction in the present
setting.

If the characteristic divides the determinant of
\(T|_L\), it belongs to a finite list depending on
the fixed \(B\). Then the earlier deterministic
factorization for numerically fixed finite fields
applies to separate finite parts and list the primes
for the shear envelope. In characteristic zero, or
when \(p\) does not divide that nonzero determinant,
the origin-admissible finite parts are empty.
In the latter case every eigenvalue slope at every
place over \(p\) is zero: the eigenvalues are
algebraic integers and the determinant's \(p\)-part
is trivial. Thus in both cases only the logarithmic
archimedean clock and ordinary mass are needed.
We need not factor the label polynomials in these
cases. Start with the reduced union of their written
Laurent supports, and push the whole polynomial
blocks by fixed-degree Laurent norms through the
common \(O_B(\log(D+2))\) depth; take reduced support
after each push. Each individual hidden prime
factor has polynomial dense degrees by Newton
width and is included by exactly the same ancestry
bound. No branch of these blocks is finite backwards,
because the initial labels are admissible and the
non-finite part is stable in both directions.
Ordinary norms and squarefree gcd refinements over
the fixed number of variables stay within
polynomial dense degree and coefficient sizes.
In characteristic zero this is the same dense
bit bound as the earlier norm algorithm, with
fixed-size determinant modules. Over \(\mathbb F_p\)
these block operations need only bit complexity
polynomial in \(\log p\); no deterministic
large-field factorization is used.

The finite linear algebra is unchanged. For
an invertible output character matrix solve
the projected Sylvester equation on this support
envelope, using the projected norm-push Krylov
space when factors were not listed.
Every nonzero eigenvalue \(\eta\) of the projected push is
from a directed cycle of length \(\ell\) and satisfies
\((\eta/d_F)^\ell=\prod_i(f_i/d_F)\), where \(d_F\) is
the stable torus degree and \(f_i\) are its cycle
residue degrees. That rational number is strictly below
one, so \(\eta/d_F\) is not an algebraic integer: a cycle with every forward
residue degree the full isogeny degree would
have a unique unramified inverse branch at each
vertex and give a finite-backwards prime. The zero push
eigenvalue is separated from the nonzero coupling spectrum.
Test the **full** divisor equation and
origin-admissibility, then restrict to the
maximal invariant kernel by Cayley--Hamilton.
On an integer basis clear denominators; the
residual saturation in §4 makes the resulting
divisors integral. Their unique normalized
representatives give the required observations.
For singular output matrices use their rational
Fitting image and the compact identity
\[
Y_{\rm res}^u
  =\left(\prod_{j=0}^{m-1}\sigma^j A_{\rm res}^{\,N^j u}\right)
                       \sigma^m Y_{\rm res}^{\,N^m u},
              \qquad N=M^{\mathsf T}.
\]
The residual algebraicity criterion pulls back
by \(N^m\), since the stable \(\sigma\) is an
automorphism on \(\bar K_L\), and an algebraic
residual monomial is rational. This gives the
residual lattice and compact constants without
expanding large substitution powers. Combine it
with the explicit finite-label congruences in
§4 to get both stable lattices and their index.
All norm ranks, input lattice conversions, iterates
used to fix slopes and normalized bands, and
numbers of variables are fixed by \(B\). All
linear algebra and integer lattice operations
have polynomial-size rational/bit data. This
proves the claimed stable bit bound.

## 6. Returning from the stable torus to the original system

Take the tuple \(Z=\sigma^sY\) using substitution
on **formal power series**, not on the full ambient
fraction field. It belongs to \(k[[S]]\), since
every exponent image belongs to \(L\) and has
nonnegative coordinates. It satisfies the same
equation with stable labels \(\sigma^s A\).
These labels belong to \(K_L\) and are units at
the origin, as one can substitute in their
ordinary rational representatives with numerator
and denominator nonzero at zero. This is a fixed
degree expansion. Thus the stable theorem
applies to this tuple. When \(B\) is nonsingular
one can simply apply that theorem directly to
\(Y\); the following argument covers the rank
loss as well.

Choose a unimodular complement \(L'\) of \(L\)
in \(\mathbb Z^s\). Its coordinate Laurent
monomials are algebraically independent over
\(\mathcal F_L\): clear the formal denominators
of a putative relation and any common ambient
Laurent monomial; its terms for distinct
\(L'\)-exponents have supports in disjoint
cosets of \(L\). No cancellation is possible.
In particular extending \(K_L\) to
\(K=K_L(\mathbf t^{L'})\) introduces no new
algebraic monomials or rational monomials of
\(Z\), and its full relation ideal just extends
scalars. The same conclusion can be seen by
grouping exponents of the independent
complement coordinates after clearing
rational coefficient denominators.

The iterated equation in the ambient formal
units gives
\[
                         Y=A^{[s]}\phi_{M^s}(Z).
\]
Hence the algebraic and rational lattices of
\(Y\) are the integer preimages of the
corresponding \(Z\)-lattices under \(N^s\),
and rational basis constants are obtained
by multiplying the corresponding compact
\(Z\) constants by known label products.
These finite integer operations have the
claimed bit bounds; \(s\) is fixed. Over an
algebraic closure the locus of \(Y\) is the
translation by \(A^{[s]}\) of a monomial image
of the stable torus coset. A monomial image
of a torus is again a closed subtorus
(using the lattice or Smith form), so the
locus is a coset, with saturated constant
character lattice exactly the algebraic
lattice computed above. A common rational
power exponent prime to \(p\), when needed,
still comes from the stable finite part.
The Kummer constant-extension argument of
§4 then gives the full basis-binomial ideal
over \(K\), including the index after
taking the preimages. This establishes
the claimed result without treating the
original noninjective substitution as a
field endomorphism of the ambient fractions.

## 7. Exact checks outside the old range

- For \(B=\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}\)
  the ratio \(t_1/t_2\) is fixed, and (3) gives
  exactly \(k(t_1/t_2)\), not \(k\). The base
  has an eigenvalue one and cannot satisfy the
  earlier expansion hypothesis.
- For \(B=\begin{psmallmatrix}1&1&1\\0&1&1\\0&0&2\end{psmallmatrix}\)
  the root-of-unity generalized space contains
  \(u=t_1/t_3^2\) as a character direction, but
  \(\sigma u=u r_0\) with \(r_0=t_2/t_3\) fixed.
  The fixed field is only \(k(r_0)\):
  only its ordinary eigenspace is periodic.
  The rational tuple \((u,r_0)\) does solve the
  homogeneous system for
  \(C=\begin{psmallmatrix}1&-1\\0&1\end{psmallmatrix}\).
  This shows why the distinction between a fixed
  scalar and a rational homogeneous tuple matters.
- For \(B=\begin{psmallmatrix}2&1\\3&2\end{psmallmatrix}\)
  one eigenvalue is \(2-\sqrt3<1\) and the other
  is \(2+\sqrt3\). The fixed field is \(k\), but
  homogeneous fractions need not be constants:
  the coordinate tuple satisfies the homogeneous
  equation with \(C=B^{-1}\in\operatorname{Mat}_2(\mathbb Z)\).
- For the singular
  \(B=\begin{psmallmatrix}2&1\\2&1\end{psmallmatrix}\),
  both variables map to \(w=t_1^2t_2\), and \(w\)
  maps to \(w^3\). Thus the stable lattice is
  \(\mathbb Z(2,1)\), despite
  \(\sigma(t_1-t_2)=0\) in the ambient ring.
  Over \(\mathbb F_3\), with \(M=(1)\) and \(A=1-t_1\),
  the stable observation \(Z=\sigma Y\) has
  \(Z^{-2}=1-w\), and
  \(Y^2=(1-t_1)^2/(1-w)\). This is nonrational
  of degree two, since \(1-w\) is a Laurent
  prime (its exponent difference is primitive)
  and occurs with odd multiplicity.
