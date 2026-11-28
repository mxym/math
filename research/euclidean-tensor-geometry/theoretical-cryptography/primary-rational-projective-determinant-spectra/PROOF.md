# Primary dimension spectra for finite rational projective determinant images

## 1. Statements

Let \(G\le\operatorname{PGL}_d(\mathbb Q)\) be finite; no
commutativity assumption is made. For a rational representative
\(A_g\) of \(g\), put \(\alpha_g=|\det A_g|^{1/d}>0\).
The class of \(\alpha_g\) modulo \(\mathbb Q_{>0}\) is independent
of representative and gives a homomorphism. Let \(D\) be its
image, and \(D_p\) the \(p\)-primary part of \(D\).
The order of \(D\) is the degree of the least real field of a
finite lift in these rational coordinates, as recalled below.

Fix a prime \(p\) and prescribe the *abstract* type of \(D_p\):
\[
                D_p\simeq\prod_{i=1}^r C_{p^{e_i}},
       \quad e_1\ge\cdots\ge e_r\ge1,\quad L=\sum_i e_i .
\]
Set
\[
 B=\begin{cases}
  0,&r<2,\\
  1+\displaystyle\sum_{i=2}^{\lfloor r/2\rfloor}e_{2i},&r\ge2 .
 \end{cases}                                                     \tag{1}
\]

**Theorem 1 (type spectrum).** For odd \(p\), the possible
positive dimensions are exactly
\[
             d\in p^L\mathbb Z_{\ge0}
                        +(p-1)p^{L-B}\mathbb Z_{\ge0}.           \tag{2}
\]
For \(p=2\) the same assertion holds within the class of
realizations in which \(D_2\) does not contain the magnitude
class of \(\sqrt2\). Equivalently in this case,
\(2^{L-B}\mid d\). In either case the realizations may be
chosen so that \(D=D_p\), and in the \(2\)-case may use only
odd prime supports. The theorem does not presume the same
conclusion for arbitrary prescribed positive magnitude classes;
for \(p=2\) with the class of \(\sqrt2\) present no full-type
classification is asserted here.

**Theorem 2 (universal dyadic order).** Without any restriction
on \(D_2\) or exponent, every \(G\) as above satisfies
\[
                              |D_2|\mid 2^{2v_2(d)}.            \tag{3}
\]
For each fixed dyadic order \(2^L\), all and only multiples of
\(2^{\lceil L/2\rceil}\) occur. Thus the bound (3) is sharp at
every dimension, including realizations containing \([\sqrt2]\)
when \(d\) is even. The proof of necessity does not assume that
a rational projective \(2\)-subgroup is abelian.

For comparison, if only the odd-primary order \(p^L\) is given,
the union of (2) over all types has generators
\(p^L\) and \((p-1)p^{\lceil L/2\rceil}\).
Indeed \(\,B\le\lfloor L/2\rfloor\), since all the even
exponents in its sum have preceding exponents at least as
large, and the largest omitted pair costs at least 2;
the elementary type attains equality. That union for \(L=0,1\)
is interpreted as the positive multiples of \(1,p\), respectively.
Combining (2) with (3), for every finite rational projective
group the absolute least real lift-field degree satisfies
\[
                              [K:\mathbb Q]=|D|\mid d^2 .
\]
Indeed the least \(p\)-valuation of a nonzero summand in
(2) is at least \(L-\lfloor L/2\rfloor\), and (3) supplies
the dyadic part. This is an absolute assertion, not just a
bound after adjoining a cyclotomic field. Equality is
attained at every power of 2, but the statement here does
not determine all mixed-prime dimensions admitting equality.
No claim of independent simultaneous realizability for several
distinct primes in a common dimension is made.

## 2. The field and twisting action after Sylow reduction

The positive radical classes form
\[
  \mathcal R=\{\alpha>0:\alpha^n\in\mathbb Q
                   \text{ for some }n\ge1\}/\mathbb Q_{>0}.
\]
Distinct representatives of a finite set of classes are
pairwise linearly independent over \(\mathbb Q\), and all
are roots of positive rationals for one common exponent.
By the real-radical independence theorem of Besicovitch
(or Carr--O'Sullivan, Theorem 1.1), they are simultaneously
linearly independent. For a finite subgroup of classes, their
rational span is closed under multiplication and is a finite
dimensional domain, hence equals the field they generate.
It follows that \(K=\mathbb Q(\alpha_g:g\in G)\) has degree
\(|D|\). It is the least real finite-lift field: the two
normalized matrices above any class are
\(\pm A_g/\alpha_g\), and all of them give a finite group.
Any matrix in a real finite lift must have determinant
magnitude 1, and so must be one of those two representatives.
An entry then recovers \(\alpha_g\).

Fix \(p\) and replace \(G\) by a Sylow \(p\)-subgroup \(P\).
Its scale image is exactly \(D_p\), since a Sylow subgroup
surjects onto the corresponding primary component of a finite
abelian quotient. The normalized matrices above \(P\) have
order \(2|P|\). If \(p\) is odd, their unique Sylow
\(p\)-subgroup projects isomorphically onto \(P\)
(the number of such Sylow subgroups divides 2 and is 1
modulo \(p\)). Use this \(p\)-group as \(\Gamma\).
If \(p=2\), use the entire normalized group as \(\Gamma\).
In either case the representation \(\rho\) on the real
space of dimension \(d\) has entries in the field \(K\)
of *this* \(p\)-primary part.

Take \(F=\mathbb Q(\mu_{p^m})\) with \(m\) large enough to
contain all eigenvalues (hence all character values) of
irreducible representations of \(\Gamma\), and all roots
of unity needed for the actual scale powers. At \(p=2\)
take \(m\ge3\). Put \(L_0=KF\), a Galois extension of
\(\mathbb Q\), since it is a splitting field after adjoining
roots of unity of all the scale binomials. Let \(D_0\) be
the classes in \(D_p\) with positive representative in \(F\).
The Kummer pairing
\[
 \operatorname{Gal}(L_0/F)\times D_p\longrightarrow\mu_{p^m},
 \qquad(\sigma,[\alpha])\longmapsto\sigma(\alpha)/\alpha
\]
is well-defined and bilinear, and perfect after dividing
\(D_p\) by \(D_0\): the two annihilators are respectively
trivial and \(D_0\), and a finite abelian group and its
character group have equal order. Thus
\([L_0:F]=|D_p/D_0|\).
If \(\alpha\in F\) is such a positive representative,
\(\mathbb Q(\alpha)\) is real and Galois over \(\mathbb Q\)
because \(F\) is abelian. All its conjugates satisfy the
same rational binomial, with at most two real roots.
Hence \(\alpha^2\in\mathbb Q\) and \(D_0=1\) for odd \(p\).
For \(p=2\) the only real quadratic subfield of the given
cyclotomic \(F\) is \(\mathbb Q(\sqrt2)\): the three quadratic
subfields are \(\mathbb Q(i),\mathbb Q(\sqrt2)\) and
\(\mathbb Q(\sqrt{-2})\), from
\((\mathbb Z/2^m)^\times\simeq C_2\times C_{2^{m-2}}\).
Thus \(D_0=1\) or \(\langle[\sqrt2]\rangle\).
When \(D_0=1\), degree and the elementary compositum bound
give \(K\cap F=\mathbb Q\).

For \(\sigma\in\operatorname{Gal}(L_0/\mathbb Q)\),
entrywise application to \(\rho\) shows
\[
                  \rho^\sigma=\rho\otimes\chi_\sigma,          \tag{4}
\]
where \(\chi_\sigma(g)=\alpha_g/\sigma(\alpha_g)\) for the
underlying projective element of \(g\in\Gamma\). This is
a linear character, since (4) holds for actual invertible
matrices. It factors through \(D_p\). Over \(F\) the
Kummer pairing shows that the characters which arise
are exactly the group
\[
           \Xi=(D_p/D_0)^\vee
\]
pulled back to \(\Gamma\). These are self-twists of \(\rho\):
each \(\sigma\) fixing \(F\) fixes the character of \(\rho\).
Here and below a character twist is tensor with a linear
character of \(\Gamma\). When \(D_0=1\), the character of
\(\rho\) is already rational because its traces lie in
\(K\cap F\). Therefore the usual action of
\(\operatorname{Gal}(F/\mathbb Q)\) preserves constituents
and multiplicities, as well as the system of \(\Xi\)-orbits.

## 3. Intertwiner commutators and the cyclotomic cost

For an irreducible complex representation \(U\) of \(\Gamma\)
with dimension \(n\), let \(S\subseteq\Xi\) be its twist
stabilizer. For \(\lambda\in S\), choose a nonzero intertwiner
\(T_\lambda\) with
\[
 T_\lambda U(g)=\lambda(g)U(g)T_\lambda .
\]
Each is invertible, each such space has dimension one by
Schur's lemma, and \(T_\lambda T_\mu\) is scalar times
\(T_{\lambda\mu}\). In particular each intertwiner is
diagonalizable because a positive power is a nonzero
scalar. The scalar commutators give an alternating
bicharacter
\(\beta_U:S\times S\to\mathbb C^\times\). It is independent
of scaling and unchanged by replacing \(U\) by a twist.
Let \(R\) be its radical and \(b^2=|S/R|\).
Nondegeneracy on \(S/R\) follows from the definition.

A nondegenerate alternating pairing on a finite abelian
\(p\)-group has paired elementary divisors. Here is a proof.
Choose an element of largest order \(p^\ell\); nondegeneracy
makes its pairing character have that same order, so another
element pairs with it to a primitive \(p^\ell\)-th root.
They span a free pair \(C_{p^\ell}^2\) (pair a proposed
relation with the two elements) on which the pairing is
nondegenerate. Every other element can be adjusted by a
unique linear combination of the pair to become orthogonal
to it, giving the orthogonal direct complement. Apply
induction. The product of one cyclic member from each pair
is maximal isotropic in the quotient; its preimage \(I\) in
\(S\) is isotropic of size \(|S|/b\).

The \(T_\lambda\) for \(\lambda\in I\) are commuting
diagonalizable matrices. Ratios between two joint eigenvalue
labels are ordinary characters of \(I\) by their scalar
multiplication rule. Meanwhile the actual action of
\(\Gamma\) translates any occurring label by evaluation
characters \( \lambda\mapsto\lambda(g)\). These evaluations
fill \(I^\vee\): the annihilator of their image in \(I\)
consists of characters trivial on all \(\Gamma\), hence
is trivial. Thus all \(|I|\) possible translated labels
occur with equal dimensional spaces. In particular
\[
     |S|/b\mid n,\qquad
     \text{the dimension of a }\Xi\text{-orbit is divisible
                     by }|\Xi|/b.                             \tag{5}
\]
An orbit contribution in \(\rho\) includes its common positive
integer multiplicity, which does not weaken the divisibility.

Suppose now \(D_0=1\). Write the exponent of \(S/R\) as
\(p^\ell\), allowing \(\ell=0\) for the trivial quotient.
Let
\[
                    M_\ell=\sum_{i=1}^{\lfloor r/2\rfloor}
                                      \min(e_{2i},\ell).
\]
For \(\ell\ge1\), \(b\mid p^{M_\ell}\).
Indeed the elementary divisors of a subgroup or quotient
of an abelian \(p\)-group are bounded componentwise by
those of the original group in decreasing order. For
subgroups compare the ranks of the \(p^{j-1}\) images
by inclusion of their order-\(p\) subgroups; for
quotients compare the ranks of those images by their
surjection modulo \(p\). Apply this twice to \(S/R\)
and \(S\subseteq\Xi\simeq D_p\). The paired exponents
of \(S/R\) are at most \(e_{2i}\) and at most \(\ell\).
Taking their half-order gives the assertion. When \(\ell=0\),
\(b=1\).

There is a further exact Galois factor. Let
\(\sigma\in\operatorname{Gal}(F/\mathbb Q)\) act as raising
roots of unity to \(u\). If \(\sigma\) preserves the
\(\Xi\)-orbit of \(U\), then \(U^\sigma\) is a twist
of \(U\), and application of \(\sigma\) to the intertwiners
shows
\[
        \beta_U(\lambda^u,\mu^u)
                         =\sigma(\beta_U(\lambda,\mu)).
\]
To justify application to matrices, choose irreducible models
and intertwiner solutions over the algebraic closure of
\(\mathbb Q\), and extend \(\sigma\) there. The bicharacter
values are roots of unity already in \(F\), so the resulting
equation is independent of extension. The two sides are
respectively \(\beta_U(\lambda,\mu)^{u^2}\) and
\(\beta_U(\lambda,\mu)^u\). There is a value of order \(p^\ell\)
when \(\ell>0\), by the nondegenerate paired quotient.
It follows that \(u\equiv1\pmod {p^\ell}\).
Thus the stabilizer of the twist orbit acts trivially on
\(\mu_{p^\ell}\) and its Galois orbit size is divisible by
\(\varphi(p^\ell)\). The packet of constituents, formed
by this collection of twist orbits, consequently has
dimension divisible by
\[
       \begin{cases}
           p^L,& \ell=0,\\
           \varphi(p^\ell)p^{L-M_\ell},&\ell\ge1 .
       \end{cases}                                             \tag{6}
\]
The representation \(\rho\) is partitioned by these packets
with constant multiplicities as shown in Section 2.
So \(d\) is a nonnegative integral sum of the divisors (6).

If \(r<2\), the alternating quotient is always trivial
and the only relevant generator is \(p^L\). Otherwise,
\(M_\ell-\ell+1\le1+\sum_{i\ge2}e_{2i}=B\), since
\(\min(e_2,\ell)\le\ell\), and equality occurs at \(\ell=e_2\).
As \(\varphi(p^\ell)=(p-1)p^{\ell-1}\), all the second
generators of (6) are multiples of \((p-1)p^{L-B}\).
This gives exactly the necessary form of (2), both for odd
\(p\) and with the stated \(2\)-entanglement excluded.

## 4. Sharpness: two rational modules with the same magnitudes

The first generator \(p^L\) is immediate: for distinct
rational primes \(q_i\ne p\), the field generated by
\(\alpha_i=q_i^{1/p^{e_i}}>0\) has degree \(p^L\) by
real-radical independence and the distinct prime supports.
Its regular rational multiplication matrices by \(\alpha_i\)
have scalar \(p^{e_i}\)-th powers \(q_i I\). These commute
and give a finite abelian projective subgroup with the
desired image. We now choose the primes so that there is a
second module on the same magnitude data.

Suppose \(r\ge2\), let \(\ell=e_2\), and pair indices
\((1,2),(3,4),\ldots\); for each such pair put
\(f_i=e_{2i}\) and assign this exponent to both members
of the pair. For any unpaired last index assign exponent
0. Denote the exponent assigned to individual index
\(j\) by \(c_j\). The symbol degree on pair \(i\) is
\(n_i=p^{f_i}\).
Choose \(\epsilon_j=1\) except for the following allowed
exception: if \(p=2,\ell=1\) and some \(e_j-c_j>0\),
choose one such index with \(\epsilon_j=-1\). Define
\[
 \gamma_j^{\,p^{e_j-c_j}}=\epsilon_j q_j,\qquad
 E=\mathbb Q(\mu_{p^\ell},\gamma_1,\ldots,\gamma_r).
\]
Here \(|\gamma_j|=\alpha_j^{p^{c_j}}\). If the negative
case occurs, \(E\) is totally imaginary, since it contains
an even-power root of a negative rational.

Choose \(M>2\max_j e_j\) and take the \(q_j\) successively
with the following properties:
\[
 \begin{split}
 &q_j\equiv1\pmod{p^M},\qquad
   q_j\equiv1\pmod{q_i}\quad (i<j),\\
 &X^{p^{e_i}}-\epsilon_i q_i\text{ splits completely
                         over }\mathbb Q_{q_j}\quad(i<j).
 \end{split}                                                    \tag{7}
\]
Such fresh primes exist: take completely split primes in the
Galois compositum of the preceding binomial splitting fields
and the cyclotomic field of conductor \(p^M\prod_{i<j}q_i\).
The complete-splitting case of Chebotarev suffices.
Alternatively, a degree-one unramified prime in any Galois
number field splits completely; infinitely many such primes
are provided by Schur's elementary prime-divisor observation
applied to an integral primitive element's minimal polynomial.
Indeed if the nonzero values of a nonconstant integer
polynomial \(g\), with \(g(0)\ne0\), had only prime
divisors in a finite set \(S\), then
\(g(g(0)(\prod_{q\in S}q)m)/g(0)\) would be an integer
polynomial congruent to 1 modulo every prime in \(S\),
contradicting a value of magnitude above 1.
Only finitely many primes dividing the index or discriminant
need be excluded to lift a root to the degree-one assertion.

Each \(q_j\) is unramified in the field generated by
the cyclotomic roots and all preceding \(\gamma_i\).
At any place above \(q_j\) it is a uniformizer, and the
binomial for \(\gamma_j\) is Eisenstein if its degree
exceeds 1. Therefore
\[
       [E:\mathbb Q]=\varphi(p^\ell)
                      p^{L-2\sum_i e_{2i}}.                    \tag{8}
\]

### 4.1 Each required prime-power symbol splits

For pair \(i\), the required symbol over \(E\) uses parameters
\(\gamma_{2i-1},\gamma_{2i}\), degree \(n_i=p^{f_i}\),
and a primitive \(n_i\)-th root of unity in \(E\).
As usual it is generated by two \(n_i\)-th roots of the
parameters with their commutator that root of unity.
Its local class is trivial exactly when the local Hilbert
symbol of its parameters is trivial. We verify every place.

At a place over the later of the two supporting primes,
the preceding *full* binomial in (7) splits, so the
earlier parameter is an \(n_i\)-th power locally:
any value of \(\gamma_j\) is the \(p^{c_j}=n_i\)-th
power of one of those roots. At a place over the earlier
supporting prime \(q_j\), the later supporting prime
\(q_{j'}\) is 1 modulo \(q_j\). Hensel at 1 gives a
\(p^{e_{j'}}\)-th root of \(q_{j'}\) in \(\mathbb Q_{q_j}\).
This local field contains the full roots of unity needed
for its sign and all phase choices by \(q_j\equiv1\bmod p^M\)
(and \(-1\) is itself an odd exponent power if \(p\) is odd).
Thus the later *full* signed binomial splits locally,
and its parameter is an \(n_i\)-th power there.
At all other finite places not above \(p\) both parameters
are units. The tame Hilbert symbol of two units is
trivial: adjoining an \(n_i\)-th root of a unit is an
unramified extension and units are norms.

At a place \(v\) of \(E\) above \(p\), Hensel at 1 and
(7) give \(w_j^{p^{e_j}}=q_j\) in \(\mathbb Q_p\).
The local parameter \(\gamma_j=w_j^{p^{c_j}}\eta_j\)
is accordingly a power times a root of unity
\(\eta_j\in E_v\) of \(p\)-power order. The phase roots
of unity generate a cyclic group. For odd \(p\) the
\(n_i\)-Hilbert symbol is alternating, since its self
symbol is the symbol with \(-1\), an \(n_i\)-th power.
Hence the symbol of any two phases in that cyclic group
is trivial.

For \(p=2\) and \(\ell\ge2\), the local field contains \(i\).
For \(p=2,\ell=1\) and a negative \(\epsilon_j\), the
corresponding local \(\eta_j\) satisfies
\(\eta_j^{2^{e_j-c_j}}=-1\) with \(e_j-c_j>0\), so
the local field again contains \(i\). In any finite
extension \(T/\mathbb Q_2\) containing \(i\), the
\(2^f\)-Hilbert symbol is trivial on pairs of its
\(2\)-power roots of unity whenever \(\mu_{2^f}\subset T\).
For completeness let its full dyadic root group be
\(\mu_{2^t}\), \(t\ge2\), and take the cyclotomic field
\(J'=\mathbb Q_2(\mu_{2^{t+f}})\) over
\(J=\mathbb Q_2(\mu_{2^t})\). It is cyclic of degree
\(2^f\); every nontrivial subextension contains the next
cyclotomic layer, so \(J'\cap T=J\) by maximality of \(t\).
After base change to \(T\), a primitive root
\(\zeta_{2^{t+f}}\) has norm
\[
                \zeta_{2^t}^{\,1+2^{t-1}(2^f-1)} .
\]
Indeed the conjugation exponents before base change
are \(1+j2^t\), \(0\le j<2^f\), and their sum gives
exactly this formula. The displayed exponent is odd,
so this norm generates \(\mu_{2^t}\) and in particular
\(-1\) is a norm. Adjoining a \(2^f\)-th root of any
phase gives a subextension of \(TJ'/T\), so by
transitivity \(-1\) is a norm from all these extensions.
The self Hilbert symbol equals the symbol with \(-1\)
up to inversion, hence is trivial, and bilinearity on
the cyclic phase group proves the assertion.
Finally in the \(p=2,\ell=1\) case without any positive
central exponent, \(E=\mathbb Q\), and the two positive
parameters are \(q_j\), already squares in \(\mathbb Q_2\).

At the Archimedean places \(E\) is totally imaginary
whenever it contains a nonreal cyclotomic root, or when
the negative central sign was used. In the only
remaining case \(E=\mathbb Q\) and the degree-two
parameters are both positive. Thus the local symbol
splits at infinity as well. The global Brauer
local--global theorem now proves all required symbols
split over \(E\).

### 4.2 The small module, and joint direct sums

On the tensor of the natural split symbol modules over
\(E\), let \(A_j\) be a symbol generator in its own pair
and the identity on all other factors. If there is an
unpaired index, let its \(A_j\) act by central multiplication
by \(\gamma_j\). Restrict scalars to \(\mathbb Q\).
The rational dimension is
\[
      \varphi(p^\ell)p^{L-2\sum_i e_{2i}}p^{\sum_i e_{2i}}
                   =(p-1)p^{L-B}.                             \tag{9}
\]
Every \(A_j\) has \(p^{e_j}\)-th power \(\epsilon_j q_j I\).
Its magnitude is \(\alpha_j\). Distinct-prime valuations
show these classes are independent with exactly their
assigned orders. Commutators of distinct pairs are
identity, and the commutator in a pair is a central
root-of-unity multiplication of \(p\)-power order.
These relations make the projectively generated group
finite: order the \(A_j\)'s, move past each other at the
cost of central finite commutators, and reduce all
exponents modulo their finite projective orders.
The resulting group is a \(p\)-group since the finite
normal form has a central \(p\)-subgroup generated by
the commutators and an abelian \(p\)-group quotient.

For odd \(p\) all the power signs are positive.
Take any numbers of copies of this module and the
regular multiplication module, using the *same*
\(q_j\) on both. All generators still have joint
\(p^{e_j}\)-th powers \(q_j I\). Each pair commutator
is block scalar (a root of unity on twisted blocks
and 1 on the others), central and of \(p\)-power
order. This proves finiteness, and the magnitudes
remain precisely the specified independent classes.
Thus every combination in (2) occurs. If \(p=2\), the
second dimension divides the first; direct sums of
copies of the smaller module give all dimensions of
(2), with no need to mix the possible negative sign
with a positive regular block. The primes are odd,
so the class of \(\sqrt2\) is absent. For \(r<2\)
the regular module alone covers all necessary
dimensions. This proves Theorem 1.

## 5. Universal dyadic order despite a cyclotomic intersection

Now \(p=2\) and \(D_0=\langle[\sqrt2]\rangle\) is
allowed. Put \(a=v_2(d)\). Write \(\Xi\)-orbits of
irreducibles as before, so for each orbit of size
\(t\) and member dimension \(n\), we have
\[
                        |\Xi|\mid (t n)^2.                    \tag{10}
\]
Indeed the isotropic-label argument in Section 3 gave
\(|S|/b\mid n\), hence \(|S|\mid n^2\); then
\(|\Xi|=t|S|\) divides \((t n)^2\).
Summing the integer orbit contributions shows
\(|\Xi|\mid 2^{2a}\), since all contributions
are divisible by \(2^{\lceil v_2(|\Xi|)/2\rceil}\).
For \(D_0=1\) this already gives (3).
With nontrivial \(D_0\), the only violation left would be
\(|D_2|=2^{2a+1}\), with \(|\Xi|=2^{2a}\).
We exclude it.

Assume that equality in the latter relative bound.
The complex irreducible degrees of a finite \(2\)-group
are powers of 2 (for example by the classical divisibility
of a complex irreducible degree by the group order).
If an orbit has \(t=2^u\), formula
\(|S|\mid n^2\) with \(|S|=2^{2a-u}\) implies
\[
                           v_2(t n)\ge a+\lceil u/2\rceil.
\]
Since \(d/2^a\) is odd, an odd total multiplicity must
come from the singleton orbits with \(n=2^a\);
every other orbit contributes an even multiple of
\(2^a\). The representation \(\rho\) is real, so
non-self-dual irreducibles occur in dual pairs with
equal multiplicities. The property of being such
a singleton is invariant under duality. Therefore
the sum of multiplicities of the self-dual irreducibles
of dimension \(2^a\) stabilized by all of \(\Xi\)
is odd.

Let \(N\) be the common kernel of the \(\Xi\)-characters.
For such a self-dual irreducible \(U\),
the \(|\Xi|=n^2\) intertwiners indexed by \(\Xi\)
are linearly independent, because they are eigenvectors
of conjugation by \(\Gamma\) with distinct linear
characters. Thus they span \(\operatorname{End}(U)\).
Every \(g\in N\) commutes with all of them, so \(U(g)\)
is scalar. Self-duality forces the scalar to be
\(1\) or \(-1\).

The splitting field \(L_0/\mathbb Q\) of Section 2
has Galois degree a power of 2, since its cyclotomic
base degree does and its Kummer degree does.
Choose \(\sigma\in\operatorname{Gal}(L_0/\mathbb Q)\)
flipping \(\sqrt2\). On irreducible constituents consider
\[
                      U\longmapsto U^\sigma\otimes
                                              \chi_\sigma^{-1}. \tag{11}
\]
This is a permutation preserving multiplicities by (4).
It is part of a group action because
\(\chi_{\sigma\tau}=\chi_\sigma\,\sigma(\chi_\tau)\)
from (4). It preserves our set of singleton
irreducibles, since Galois sends \(\Xi\) to itself.
It also preserves self-duality on this set:
\(\chi_\sigma^2\in\Xi\), since \(\chi_\sigma|_N\)
is a sign character (the magnitude of an element
of \(N\) lies in \(D_0\)); twisting a
\(\Xi\)-stable self-dual irreducible by this
\(\chi_\sigma^{-1}\) is therefore self-dual again.

There is no fixed point of (11) on this set.
Take \(g\in N\) of magnitude class \([\sqrt2]\),
which exists since \(N\) is the preimage of \(D_0\).
Then \(U(g)\) has scalar sign, fixed by \(\sigma\),
whereas \(\chi_\sigma(g)=-1\). The character value
at \(g\) changes sign under (11) and is nonzero.
Hence all cycles have even length, because (11)
has order a power of 2. Its multiplicity-preserving
cycles imply an even total multiplicity, the required
contradiction. This proves (3).

For sharpness with dyadic order \(2^L\), take an
elementary type on \(L\) independent square classes.
Theorem 1 with odd prime supports gives the minimum
dimension \(2^{\lceil L/2\rceil}\) and all its multiples.
To see the sharp bound at \(d\) even can also include
\([\sqrt2]\), take \(a=v_2(d)\) pairs of split rational
quaternion matrices. The first can have parameters
\(2,7\), using
\(7=3^2-2\). For later pairs pick two fresh odd primes
\(u,v\) not yet in any support, and choose positive
\(A,x\) so that
\(v_u(A)=v_u(x^2-A)=1\),
\(v_v(A)=0,\ v_v(x^2-A)=1\).
For example take \(x\) divisible by \(u\) and not by
\(v\), and impose
\(A\equiv u\pmod{u^2}\), \(A\equiv x^2-v\pmod{v^2}\),
then make \(x\) large enough while preserving these
residues to have \(0<A<x^2\).
These two fresh valuation rows make the two new square
classes independent from the preceding ones. The two
matrices \(\left(\begin{smallmatrix}0&A\\1&0\end{smallmatrix}\right)\)
and \(\left(\begin{smallmatrix}x&-A\\1&-x\end{smallmatrix}\right)\)
anticommute and square to \(A I,(x^2-A)I\).
Tensor the \(a\) pairs and repeat in dimension \(d\)
to realize order \(2^{2a}\), with the class
\([\sqrt2]\) among them. This completes Theorem 2.

## 6. Finite illustrations and scope

For \(p=3,D_3\simeq C_3^2\), the two dimension generators
are 9 and 6. A rational dimension-6 realization can
use \(E=\mathbb Q(\zeta_3)\) and the \(E\)-basis of
\(E(\theta)\), with \(\theta^3=2\). Let \(X\) be
multiplication by \(\theta\), and \(Y\) multiplication
by \(2-\theta\) followed by the automorphism
\(\sigma(\theta)=\zeta_3\theta\).
Then \(YX=\zeta_3 XY\), \(X^3=2I\),
\(Y^3=(8-2)I=6I\). The positive magnitudes \(2^{1/3}\)
and \(6^{1/3}\) have independent classes.
The dimension-9 regular model uses the same scalars.
Their direct sum gives dimension 15; the class of
the commutator is not rational scalar on either the
twisted module or the sum. This example, as for
other dimensions, is not a claim that \(D_3\) is the
whole projective group.

For rank four with every \(e_i=2\), \(L=8,B=3\).
At \(p=3\) the two dimension generators are 6561
and 486. The smaller block can use prime pairs
\((487,29348569)\) and \((1459,56016847)\).
They meet the needed conditions of (7) *within* each
pair, with modulus \(p^5\). Cross-pair splitting is
unnecessary here: \(e_j-c_j=0\) for all \(j\), so
\(E=\mathbb Q(\mu_9)\) and local tests at a prime
support depend only on its paired parameter.
At \(p=2\) in the nonentangled case the rank-four type
\(C_4^4\) has minimum dimension 32, using the full
degree-four symbols rather than anticommuting pairs.
For example primes \((97,43457)\) and \((193,37057)\)
work within their pairs with modulus 32. The
ideal-symbol checks for these explicit primes are
finite arithmetic; the full realization uses the
local-to-global proof above.

The new conclusions are a sharp primary dimension
spectrum for odd primes, and at 2 the exact type
spectrum away from the square-root-of-two intersection
together with a universal sharp order bound resolving
that intersection for order alone. Ordinary projective
representation invariants, Kummer theory, symbol algebra
splitting, and the self-twist method have classical
precedents explained in UPSTREAM.md. These are abstract
arithmetic results; there is no conclusion on a
particular cryptographic system or a bounded computation
for real-world targets.
