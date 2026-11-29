# Polynomial divisor envelopes for every fixed expanding toric base

## 1. Result and computational model

Consider the normalized formal system
\[
       Y=A\,\phi_M(\sigma_B Y),\qquad
       k=\mathbb Q\text{ or }\mathbb F_p,\qquad K=k(\mathbf t).
                                                               \tag{1}
\]
Here the fixed matrix \(B\in\mathbb Z_{\ge0}^{s\times s}\) specifies
\(t_i\mapsto\prod_j t_j^{B_{ij}}\), each row sum is at least two, and all
complex eigenvalues of \(B\) have modulus greater than one. We allow
arbitrary signed integer output coupling \(M\), including singular
matrices. Each \(A_i\) is regular at the origin with constant term one.
The data are binary \(M\), \(p\) if applicable, and dense polynomials in
the fixed number \(s\) of variables representing the rational units.
One can also use products of dense polynomial units with written binary
multiplicities; multiplicities are never expanded. A compact rational
constant may use the same product syntax and, for singular \(M\), binary
monomial substitutions.

**Theorem.** For every such fixed \(B\), there is a deterministic
polynomial-bit-time algorithm which computes the exact saturated lattice
\(\Gamma=\{u\in\mathbb Z^m:Y^u\text{ is algebraic over }K\}\), the lattice
\(\Lambda=\{u:Y^u\in K\}\), their finite index \([\Gamma:\Lambda]\), and the
compact rational constants of a basis of \(\Lambda\). The basis binomials
give the full Laurent relation ideal, as in the structural classification.
There is no quantitative least-singular-value/Smith margin and no
requirement that the input spectrum split over \(\mathbb Q\).

The previous structural result already separates a finite radical label
part in characteristic \(p\) by the finite backwards prime cycles; the
remaining output \(Y_{\rm r}\) has algebraic monomials exactly its rational
monomials. It also supplies the compact radical formulas, whose exponents
are rational numbers with a known common denominator prime to \(p\).
What was missing outside the earlier narrow expansion hypotheses was a
polynomial support envelope for the residual rational divisor
equation. Here we prove one using four cases based on projected Newton
shapes, including non-rational eigenvalues. The theorem does not expand
an ordinary ideal's saturation, give an algorithm uniform in a variable
\(B\), or solve a special-value problem.

We use \(T=B^{\mathsf T}\) on input characters. For a fixed iterate of the
base write \(F\) for its torus isogeny and \(T\) for that iterate's
character operator, renaming labels and \(M\) to the corresponding
iterated ones. Iterating a fixed number of times leaves all normalized
solutions unchanged by formal uniqueness and builds labels as compact
products of fixed-size monomial substitutions. Over \(\mathbb Q\), or
\(\mathbb F_p\) with \(p\nmid\det B\), the old margin holds after a
sufficiently large fixed iterate, because these isogenies are étale and
\(s_{\min}(B^j)\to\infty\). We use the earlier algorithm in those cases.
Otherwise \(p\mid\det B\), so \(p\) belongs to a fixed finite set; in
particular we may factor dense polynomials in deterministic polynomial
time by the fixed-cardinality specialization of von zur Gathen--Kaltofen.
This never calls deterministic factoring in time polynomial in
\(\log p\) for an unbounded field of primes dividing a variable matrix.

Fix such a \(p\). Choose one common fixed iterate so every eigenvalue
with a positive power equal to a power of \(p\) becomes \(p^a\) with
integer \(a>0\). In each resulting rational generalized eigenspace take
a further common iterate so the normalized map \(C=T/p^a\) on that
space is integral on its saturated lattice. This is possible: for a
rational unipotent \(I+J\) with \(J\) nilpotent, all terms
\(\binom LjJ^j\) become integral when \(L\) is divisible by appropriate
fixed denominators and factorials. Such a matrix has determinant one,
hence is unimodular there. A common multiple handles all these spaces.
This exponent convention is fixed once \(B,p\) are fixed.
Recall that the finite backwards primes are detected by support
differences in an **ordinary** eigenspace with eigenvalue \(p^a\),
not in the generalized eigenspace. Finite backwards for the iterate
equals finite backwards for the original base, since finitely many
intermediate inverse levels can be added. After factoring and
removing the known finite label part, all remaining labels are supported
off this set; this class of primes is preserved both by inverse branches
and by forward images.

## 2. Shapes and \(p\)-primary support congruences

A Laurent prime is taken up to multiplication by a Laurent monomial
and scalar. Write \(P\leadsto Q\) if \(Q\) is a distinct reduced prime
over \(P\) in \(F^*P\). The ramification multiplicity \(p^{e(P)}\) is
the same for every such \(Q\). We require a slightly stronger shape
observation than equal multiplicities.

Over an algebraic closure of \(\mathbb F_p\), fix an irreducible geometric
factor of \(P\). The kernel of the torus isogeny on geometric points
permutes its geometric preimage factors transitively. On every geometric
fibre the kernel acts transitively; on a general fibre all components
are disjoint and present, proving the assertion. Equivalently, use the
étale and radicial factors in Smith coordinates. Translating by a
constant torus point changes only the coefficients of a Laurent
polynomial, leaving the exponent support unchanged up to translation.
The geometric factors of \(P\) itself are coefficient conjugate
and distinct, and conjugation sends their preimage factors to each
other. Thus **all** geometric factors amongst all preimages have the
same support up to translation. Each ground-field \(Q\) is a product
of some of these distinct geometric factors; so their Newton
polytopes are homothetic to one another, with positive factors, up to
translation. Comparing the whole pullback gives
\[
      T\,\operatorname{Newt}(P)
        =p^{e(P)}\sum_{P\leadsto Q}\operatorname{Newt}(Q)          \tag{2}
\]
with Minkowski addition, up to translation. In particular each child
has Newton shape homothetic to \(T\operatorname{Newt}(P)\) with
one positive scalar that works simultaneously for all projections.

We also need the following support, not just Newton, fact.
Let \(L\) be a sublattice of \(\mathbb Z^s\) of finite index a power of
\(p\). A **squarefree** Laurent product has support in one coset of \(L\)
if and only if each of its prime factors has support in a coset of \(L\).
Reduce along a lattice chain of index \(p\). For a single step choose
coordinates in the current lattice so the sublattice is the kernel
of the first coordinate modulo \(p\); any nonzero linear direction
modulo \(p\) can be represented by a primitive integer form (first
rescale one coefficient to one modulo \(p\)). In Laurent coordinates
let \(D=z_1\partial/\partial z_1\). The support is in one such coset
exactly when \(D f=c f\) for a scalar \(c\), since the characteristic is
\(p\). For squarefree \(f=\prod f_i\), this implies \(f_i\mid D f_i\)
for each prime factor, by coprimeness. If \(D f_i\ne0\), its Newton
polytope is contained in that of \(f_i\); the quotient is a scalar
because a bounded convex body cannot contain a nontrivial translate of
itself, and their Newton polytopes add. This also covers \(D f_i=0\).
Thus each factor support obeys the step. Remove a Laurent monomial
from each factor so it belongs to the sublattice ring and iterate.
The factors remain irreducible and distinct up to associates there:
a nonunit in the sublattice Laurent ring is still a nonunit in the full
one, and if two factors become associates in the smaller ring then
they were already associates in the larger ring. The product and the
shift can be adjusted by a unit of the smaller ring. This proves both
directions by induction. Without squarefreeness the claim fails for
a \(p\)-th power.

Let
\[
 W(P)=\sum_{j=0}^{s-1}T^j\operatorname{span}_{\mathbb Q}
               \{u-u':u,u'\in\operatorname{supp}P\}.               \tag{3}
\]
Its inner span is the affine difference direction of the Newton
polytope; the rational space \(W(P)\) is invariant under \(T\)
by Cayley--Hamilton. It is the same for \(P\) and \(Q\) in (2),
since \(T\) is invertible and the child span is the image
of the parent span. In all subsequent uses one may therefore
choose the data by the fixed space \(W\) along an entire branch.

Choose any eigenvalue \(\alpha\) of \(T|_W\), over
\(K_\alpha=\mathbb Q(\alpha)\). Let \(\ell\ne0\) be a left eigenform
on \(W\) over this field, with \(\ell T=\alpha\ell\) there.
Extend it to the ambient rational space and scale it so that
\(\ell(\mathbb Z^s)\subset\mathcal O_{K_\alpha}\). It is nonzero
on some support difference at every prime of type \(W\), since if
it vanished on those generators of \(W\) it would vanish also on
all their \(T\)-iterates. For an archimedean embedding \(\tau\) and
a place \(v\mid p\) (normalized by \(v(p)=1\)), put
\[
 h_{\tau,\ell}(P)=
       \operatorname{diam}\big(\tau\ell(\operatorname{Newt}P)\big),
 \qquad
 j_{v,\ell}(P)=\min_{u,u'\in\operatorname{supp}P}v(\ell(u-u')) .
                                                               \tag{4}
\]
In the first expression extend the projection real-linearly to the
Newton polytope in \(\mathbb R^s\), with values in \(\mathbb C\),
and use Euclidean diameter. In the second take \(v(0)=+\infty\).
The first quantity is positive and the second is finite and
nonnegative at every prime of this type.

Every reduced child satisfies
\[
             j_{v,\ell}(Q)=j_{v,\ell}(P)+v(\alpha)-e(P).           \tag{5}
\]
Indeed \(T\) on exponent differences changes the relevant minimum
by \(v(\alpha)\). After stripping the common Frobenius multiplicity
in the full pullback polynomial, it decreases by \(e(P)\).
The support congruence lemma applies to the squarefree reduced
product: for every integer depth in the unnormalized valuation,
the preimage under \(\ell\) of the corresponding prime-power ideal
in \(\mathcal O_{K_\alpha}\) is a lattice of \(p\)-power index.
All geometric factors have identical support up to translation,
so the common minimum for each factor equals that for their
squarefree product. The same holds for each ground-field child.
This proves (5) including at ramified \(p\)-adic places, where
the normalized values can be fractional. At the archimedean
places, homothety in (2) gives
\[
              \sum_{P\leadsto Q} h_{\tau,\ell}(Q)
                   = |\tau(\alpha)|\,p^{-e(P)}h_{\tau,\ell}(P).
                                                               \tag{6}
\]
For a fixed child, the scalar that compares its diameter with
\(|\tau(\alpha)|h_{\tau,\ell}(P)\) is independent of \(\tau,\ell\),
by the single Newton homothety. This last point enables exact
ratio shifts between different left eigenforms, even with different
eigenvalue fields.

## 3. Four ways to bound the inverse ancestry of a finite support

Assume the output character operator \(N=M^{\mathsf T}\) is
nonsingular, or work on a rational \(N\)-invariant subspace \(U\)
where it is invertible. Use the residual labels after removing
the finite-backwards label part. Let \(E\) be the union of their
written prime supports, or any explicitly listed enlargement
still excluding finite-backwards primes. Let \(G\) be a
rational-linear map from \(U\) to finite torus divisors obeying
\[
                  G-F^*G N=D_A\quad\hbox{on }U.                \tag{7}
\]
We are interested only in \(G\) supported outside the
finite-backwards set. Write \(S_0\) for its actual support,
meaning that its coefficient functional at each prime of \(S_0\)
is nonzero. For a child of a prime in \(S_0\), the corresponding
pullback coefficient is nonzero before subtracting labels:
it is the parent's functional composed with invertible \(N|_U\),
times a positive ramification index. Every child outside \(E\)
therefore stays in \(S_0\). Conversely, a site of \(S_0\) outside
\(E\) must have its parent in \(S_0\). A type \(W\) in \(S_0\)
must occur among \(E\), or a nonempty finite set of that type
would contain every inverse level, contrary to the exclusion
of finite-backwards primes.

Let \(D\ge2\) bound the total number of written label
polynomials and the sum of their dense degree bounds, after
the fixed iterate but before any singular long substitution.
Factoring these polynomials gives polynomially many labelled
primes with support coordinates of size at most \(D\) up to
normalization. In particular the \(T\)-power generators
of each \(W\) appearing at such a prime have coordinates
\(O_B(D)\). We may choose, for each \(W\) and each eigenvalue,
the integral eigenform \(\ell\) in §2 with all archimedean
coefficient magnitudes \(D^{O_B(1)}\). To see this, take a
rational basis of at most \(s\) of those integer generators and solve
the linear equations requiring that \(\ell(T-\alpha I)\)
vanish on their span. Fixed-size minors over the fixed
number field give a basis of solutions after clearing
denominators; at least one solution restricts nontrivially
to \(W\), since a left eigenform on \(W\) can be extended.
The coefficients in the minors are algebraic integers of
polynomial absolute size at every embedding. So are the
resulting integer-scaled coefficients. Therefore on all
label primes of this type,
\[
           D^{-O_B(1)}\le h_{\tau,\ell}\le D^{O_B(1)},
      \qquad 0\le j_{v,\ell}\le O_B(\log D).                     \tag{8}
\]
For the lower archimedean bound use a nonzero support
difference image \(\beta\in\mathcal O_{K_\alpha}\): its
norm is a nonzero integer while all its other conjugates
have modulus at most \(D^{O_B(1)}\).
For the upper \(p\)-depth bound its integral norm is
at most \(D^{O_B(1)}\) and records every nonnegative
prime valuation of \(\beta\) over \(p\). The chosen
difference exists for every label of the type by §2.
All constants can be taken uniformly in \(W\): ambient
dimension, fields of eigenvalues, embeddings, and the
absolute matrix entries are fixed.

We repeatedly use a simple principle. Suppose a real
number \(\tau(P)\) increases by a fixed positive amount
\(\delta\) at each inverse edge \(P\leadsto Q\) of a type.
For any \(P\in S_0\) of that type, follow parents until
hitting \(E\), and follow any sequence of children until
hitting \(E\). Until a hit one stays in \(S_0\); finiteness
and strict monotonicity force each hit after finitely many
edges. Thus \(\tau(P)\) lies between the smallest and
largest time at \(E\) of that type, and \(P\) is a forward
image of a prime of \(E\) at depth at most the time range
divided by \(\delta\), rounded up. Primes already in \(E\)
are included at depth zero. We use three forms of this
principle and one mass bound.

### 3.1 Distinct archimedean moduli

If two archimedean eigenvalue moduli occurring for \(T|_W\)
are \(R_1>R_2\), choose their associated projected diameters
\(h_1,h_2\) from (4). They may be from the same eigenform at
two embeddings or from unrelated eigenvalues. For a child
the homothety ratio from (2) is common to both. Thus
\(\log h_1-\log h_2\) increases by \(\log(R_1/R_2)>0\)
along every inverse edge. By (8), the ancestry depth is
\(O_B(\log D)\). Differences of positive logarithms used
here are bounded away from zero once \(B\) is fixed.

### 3.2 Distinct \(p\)-adic slopes

If two normalized valuations of active eigenvalues at
places over \(p\) are \(a_1>a_2\), the difference
\(j_1-j_2\) increases by \(a_1-a_2\) along an inverse
edge: the common branch multiplicity cancels in (5).
Again (8) gives \(O_B(\log D)\) ancestry. This applies
also if the two slopes belong to one algebraic eigenvalue
in different \(p\)-adic embeddings.

### 3.3 Equal moduli and slopes but a nontrivial surplus

It remains to consider a common \(R\) for all archimedean
moduli and a common \(a\) for all \(p\)-adic slopes. For
each active algebraic integer \(\alpha\), its norm has
absolute value \(R^{[K_\alpha:\mathbb Q]}\) and its \(p\)-part
is \(p^{a[K_\alpha:\mathbb Q]}\). In fact the unnormalized
valuations are \(a e_v\), where \(e_v\) is the ramification
index, and the weighted sum by the residue degrees is as
stated. Hence \(R\ge p^a\).

Suppose \(R>p^a\). Choose one \(\ell\) and let \(h(P)\)
be the maximum of its archimedean diameters, and \(j(P)\)
the minimum of its \(p\)-adic depths over all places
of its eigenvalue field above \(p\). The same archimedean
modulus holds in every embedding, so these maxima have
the same behavior under (2) as the individual diameters.
All children have \(j(Q)=j(P)+a-e(P)\). Therefore
\[
          H(P)=h(P)p^{-j(P)},\qquad
          \sum_{P\leadsto Q} H(Q)=(R/p^a)\,H(P).                 \tag{9}
\]
There is a uniform positive lower bound \(H(P)\ge1/p\),
even for a prime of unknown dense degree. Divide the
integer \(\ell\)-image of every support difference by
\(p^{\lfloor j(P)\rfloor}\). The result is integral at all
places over \(p\) by the choice of the minimum, and at all
other places because the denominator is a power of \(p\).
A nonzero such normalized difference has some archimedean
modulus at least one by the integer norm. Thus
\(h(P)\ge p^{\lfloor j(P)\rfloor}\), as claimed. This
argument is why using only one \(p\)-adic place would not
suffice for a uniform lower bound.

Distinct parents have disjoint preimage supports. For a
finite \(S_0\) of this one type, (7) and (9) give
\[
           (R/p^a)\,H(S_0)\le H(S_0)+H(E),
\]
where \(H\) is summed over primes of the type. Thus
\(H(S_0)\le H(E)/(R/p^a-1)\), polynomial by (8).
If \(P\in S_0\) had no \(E\) descendant through depth \(n\),
all its reduced inverse levels through \(n\) would lie
in \(S_0\). The total mass at depth \(n\) is
\((R/p^a)^n H(P)\ge (R/p^a)^n/p\), too large for
\(n=O_B(\log D)\) with a sufficiently large constant.
Hence this case again has logarithmic ancestry.
The positive surplus ratios belong to a fixed finite
set determined by \(B,p\).

### 3.4 Equal moduli with no surplus: an exact shear

If \(R=p^a\), all valuations away from \(p\) of
each \(\alpha\) vanish by the same norm equality.
After clearing the slope denominator, a power
\(\alpha^k/p^{ak}\) is an algebraic unit whose
archimedean conjugates all have modulus one. It is a
root of unity: the monic polynomials whose roots are
the conjugates of its powers have bounded integer
coefficients and bounded degrees, so there are only
finitely many such roots of powers. Consequently every
eigenvalue of \(T|_W\) is among the exceptional bands
normalized in §1. With the preselected iterate it
has only the single eigenvalue \(p^a\). Its \(W\)
is contained in the full rational generalized
eigenspace of this eigenvalue, and \(C=T/p^a\)
on its saturated lattice is the fixed unimodular
unipotent map.

For primes with support differences in this full
lattice, the reduced inverse branch is **unique**:
subtract a monomial exponent from the support,
apply the lattice Laurent automorphism \(C\), and
take the resulting Laurent prime. Its \(p^a\)-th
power is the pullback up to a unit. Irreducibility
is preserved: the saturated lattice is a direct
summand, its Laurent ring has a Laurent extension
in the complementary variables, and \(C\) is an
automorphism of the smaller Laurent ring. The
resulting prime remains prime in that Laurent
extension. The original polynomial, supported
in a translate of the lattice, is irreducible
already in the smaller ring.

If \(C=I\) on \(W\), the prime would be finite
backwards, and is excluded. Otherwise there is a
rational covector \(\ell\) on \(W\) with
\(\ell(C-I)^2=0\) but \(y=\ell(C-I)\ne0\) there:
take the second level of a nontrivial Jordan chain
in the dual. As \(y C=y\), it does not vanish on all
support differences that generate \(W\) under \(T\).
Scale and extend the two covectors \(x=\ell\) and
\(y=\ell(C-I)\) to integral forms. One can do this
with coefficients \(D^{O_B(1)}\) by the same
fixed-size minor argument used in (8); the defining
linear equations also use only the fixed \(C\) on
its full rational band. The projection onto
\((x,y)\) changes under the inverse branch by
\((x,y)\mapsto(x+y,y)\), up to translation.
For the projected Newton polytope define
\[
       \tau(P)=
       \frac{\max x\ {\rm on\ the\ maximal\ }y\text{-face}
                  -\max x\ {\rm on\ the\ minimal\ }y\text{-face}}
                    {\max y-\min y}.                             \tag{10}
\]
The denominator is positive. This quotient is
invariant under translations and positive dilations
and increases by exactly one under the shear.
On labels, its absolute value is polynomial in \(D\):
the numerator is bounded by the projected width in
\(x\) and the denominator is a positive integer.
So the ancestry bound is polynomial rather than
logarithmic. However its forward action on Laurent
prime shapes is \(C^{-1}\); the norm of \(C^{-n}\)
is polynomial in \(n\) of fixed degree because
\(C-I\) is nilpotent. At these depths one must use
this automorphism, **not** expand the total degree
of the full original substitution \(B^n\).

The four cases exhaust the invariant types of
residual primes. They produce a polynomial
support envelope and polynomial dense degrees.
The analytic widths, slopes, and logarithms above
bound depths; the algorithm does not evaluate any
of them on unknown divisors.

## 4. Computing the envelope without measuring the unknown shape

Use a fixed upper bound \(C_B\log(D+2)\), rounded up,
for the three logarithmic depths. It depends only on the
fixed matrix and the fixed finite list of relevant primes:
the nonzero differences of fixed archimedean moduli and
\(p\)-adic slopes and all surplus ratios used above form
finite lists, and the bounds in (8) are uniform power
bounds. These constants can be chosen effectively:
the fixed eigenvalue fields, their embeddings, and their
prime valuations over that fixed list can be computed
once, and any rational lower bounds on the nonzero
gaps suffice. The power bounds in (8) can be taken from
the determinant size \(s\), fixed algebraic coefficients,
and \(s\) fixed powers of \(T\). No logarithm or algebraic
number is an oracle in the resulting algorithm.

Generate all forward images of all \(E\) primes up
to this depth. For one step, the divisor norm of a
Laurent prime \(Q\) is \(f_Q P\), with \(P\) its unique
parent and \(f_Q\) the residue-field degree, and it
can be computed explicitly. On Laurent rings the
finite index inclusion for \(F\) gives a free module
of fixed rank \(|\det T|\) indexed by cosets of
\(T\mathbb Z^s\) in \(\mathbb Z^s\). Compute
the norm as the determinant of multiplication by
\(Q\) in this basis, reducing each exponent into its
coset and an exponent of the target variables.
This is the full field norm, including any inseparable
degree, and so gives the divisor pushforward.
Every exponent in the determinant is bounded by a
fixed constant times the input Laurent exponent
bound plus a fixed constant: the basis and matrix
size are fixed. Factor the result, normalize its
unique prime and retain the exponent \(f_Q\).
Shifts by Laurent monomials cost the same degree
scale. Thus at logarithmic depth all dense degree
bounds remain polynomial in \(D\), and the number
of sites generated is polynomial.

In addition, for each \(E\) prime whose difference
span lies in one of the fixed generalized eigenspaces
with eigenvalue \(p^a\), generate its forward transforms
under \(C^{-1}\) up to a fixed sufficiently large
polynomial in \(D\). Membership is rational linear
algebra on the support differences, and this condition
covers the entire shear case. Applying \(C^{-n}\)
to support differences and reattaching the canonical
Laurent shift gives precisely the \(n\)-th forward
prime there. The fixed degree growth of \(C^{-n}\)
and the fixed number of variables give polynomial
written dense ranges at all these depths. One may
first delete the finite-backwards primes; every
forward image of a retained prime is retained.
The union \(S\) of the lists, with duplicates
discarded, contains \(S_0\) for **every** \(G\)
as in (7), uniformly over all invariant \(U\).
Any overcount of primes has no effect on that claim.

## 5. The finite linear-algebra step and bit ledger

For a torus prime divisor \(F_*F^*=d_F I\) with
\(d_F=|\det T|\), by the codimension-one degree formula
of the finite free map. Let \(W_S=P_S F_*\), projecting
the push operator back to \(S\). Use its actual prime
basis, with the unique positive entry in any nonzero
column equal to a residue degree \(f_Q\).
Every nonzero eigenvalue \(\eta\) of \(W_S\) arises
from a directed cycle of length \(\ell\) and satisfies
\(\eta^\ell=\prod_i f_i\), by ordering the trees hanging
off the cycles and taking the companion cycle matrices.
If all \(f_i=d_F\) on a cycle, then each cycle vertex
has exactly one preimage prime of ramification one
by \(F_*F^*=d_F I\). Its full backwards orbit would
be finite, excluded from \(S\). Thus
\((\eta/d_F)^\ell\) is a positive rational strictly
between zero and one, so \(\eta/d_F\) cannot be an
algebraic integer. This uses no Newton expansion
margin.

For nonsingular integer \(N\), the projected equation
of (7),
\[
            W_S G-d_F G N=P_SF_*D_A,                         \tag{11}
\]
has a unique rational-linear solution \(G_0\) on full
character space and on any rational \(N\)-invariant
subspace. Indeed after triangularization, its
Sylvester operator has diagonal entries
\(\eta-d_F\mu\) with \(\mu\) a nonzero algebraic
integer (an eigenvalue of \(N\) or its restriction);
none vanish, including when \(\eta=0\).
Restriction of the full solution gives the correct
candidate on every invariant subspace by uniqueness.
The support theorem shows that every true normalized
rational monomial gives such a candidate along its
rational invariant span.

Test now the **full** divisor equation (7), with
the actual pullback prime factors of all sites of \(S\),
and append a zero-coefficient test for primes in \(S\)
whose Laurent representative is not a unit at the
origin. The unit-at-origin test is whether the polynomial
obtained by shifting every coordinate minimum exponent
to zero has nonzero constant term. If it does not, that
prime can occur in no normalized rational unit.
Write \(J_0\) for the matrix of these linear errors.
Its maximal invariant zero subspace is
\[
                     U_0=\bigcap_{j=0}^{m-1}
                                      \ker(J_0 N^j).         \tag{12}
\]
This is invariant by Cayley--Hamilton; all true
observations are included, by their invariant span
and (11). Conversely take an integer basis of the
saturated lattice \(U_0\cap\mathbb Z^m\). The
induced coupling is integral and nonsingular.
The divisors \(G_0\) on this basis satisfy (7);
clearing their common denominators and applying
residual integral saturation off finite-backwards
primes shows the original coefficients are integral.
They are supported on admissible primes, so take
the unique normalized rational representatives.
They satisfy the monomial system since both sides
have the same torus divisors and constant one.
Formal uniqueness then identifies them as the
residual observations. This proves
\(\Gamma=U_0\cap\mathbb Z^m\) for nonsingular output,
by residual algebraic-monomial descent.

For singular \(N\), compute its rational Fitting
image \(\operatorname{im}N^m\), intersect with the
integer lattice, and use an integer basis for this
primitive invariant lattice. The induced coupling
there is nonsingular; its labels are compact
products of the original written factors, with no
increase in any individual polynomial's degree.
Run the nonsingular algorithm on that tuple.
The identity
\[
 Y_{\rm r}^{\,u}=
      \left(\prod_{j=0}^{m-1}\sigma^j
                      A_{\rm r}^{\,N^j u}\right)\,
                  \sigma^m Y_{\rm r}^{\,N^m u}
\]
then gives exactly the integer preimage of the
computed image-tuple lattice under \(N^m\)
(with coordinates in the chosen basis).
Indeed algebraicity is equivalent for the left and
the last monomial since \(\sigma\) induces an
automorphism on the fixed algebraic closure of \(K\);
each observed algebraic residual monomial is rational.
Represent the displayed powers and substitutions
compactly using binary exponent matrices, not by
expanding their degrees. This also supplies compact
rational basis constants. The step \(m=0\) is empty,
and if the stable Fitting image is zero all residual
observations follow directly from the finite product.

Finally the finite radical formula of the structural
theorem gives prime exponent vectors \(b_P\) with
a common prime-to-\(p\) denominator \(\Delta\), by
fixed-iterate matrix inverses. Imposing the integrality
of \(u^{\mathsf T}b_P\) on \(\Gamma\) is a system of
integer linear congruences with modulus \(\Delta\).
Compute its integer kernel and the lattice index
by integer normal forms, without enumerating residue
classes. Multiply the residual basis constants by
the corresponding integral radical parts to get
those of \(\Lambda\). Structural classification
then gives the entire Laurent relation ideal.

All of these matrices of divisor sites have polynomial
dimension by §§3–4. Norm ranks are fixed; dense prime
factorization in the relevant characteristics has
polynomial cost; residue exponents are at most \(d_F\).
Written binary exponents enter only through rational
linear algebra or integers with polynomial bit size.
In (11)–(12) the coefficients and powers of \(N\)
have polynomial bit lengths, and exact solution by
fraction-free rational elimination and integer
lattice normal forms is polynomial in input size.
The fixed number of input variables is used for
explicit dense array bounds and for the constants
in the envelope. The possibly much larger compact
powers in the last steps are not expanded. Thus
the claimed deterministic bit complexity holds.

## 6. Why the two quantitative replacements matter

In characteristic \(7\), take the direct sum of
\(\begin{psmallmatrix}3&1\\2&3\end{psmallmatrix}\)
with the \(1\times1\) block \(2\). The first block
has eigenvalues \(3\pm\sqrt2\), both larger than one,
and determinant \(7\); its reduction modulo \(7\)
has distinct eigenvalues \(0,6\). In every positive
power of the whole matrix the mod-\(7\) rank is two,
and the \(7\)-part of the determinant is \(7^q\)
at power \(q\), so the largest \(7\)-primary Smith
part is \(7^q\). But the least singular value is
at most \(2^q\) by the last eigenvector. The earlier
margin fails at every iterate, and the rational
spectrum shortcut also fails. The theorem covers
this non-rational archimedean case.

The polynomial rather than logarithmic ancestry
bound in the shear case is necessary in the compact
label model. Over \(\mathbb F_p\) take
\(\sigma(t_1)=t_1^p t_2^p,\ \sigma(t_2)=t_2^p\),
and \(M=(1)\). Set \(P_j=1-t_1t_2^j\) for \(j\ge0\).
These are distinct normalized Laurent primes with
\(\sigma P_j=P_{j+1}^p\). For labels
\(A=P_0/P_L^{\,p^L}\) the exact normalized solution
is \(Y=\prod_{j=0}^{L-1}P_j^{p^j}\).
The label has only two written prime factors,
maximum written dense degree \(L+1\) and binary
exponent length \(O(L)\). A middle solution prime
\(P_j\) with \(0<j<L\) requires \(L-j\) forward
steps from \(P_L\), and no positive forward steps
from \(P_0\) give it. In contrast each such forward
prime has polynomial dense size, since the
Frobenius-normalized forward map is a lattice shear.
This is a reason not to replace §3.4 by an assertion
that every residual prime has exponentially
growing height.
