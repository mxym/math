# Sharp field-index growth for finite autocorrelation order

A finite Abelian group can have arbitrarily large exponent even at
rank one. Rational coefficients are known to bound the order of
autocorrelations needed for exact translation recovery. We replace
rationality by a quantitative coefficient-field condition. The
order is controlled by the **additive word radius** of an actual
cyclotomic Galois subgroup in the ring of scalars. The resulting
bound is uniform over all moduli, and is near-linear in the
cyclotomic field index. A new signed-unit CRT lifting argument
confines the field-index overhead to primes \(p\) with \(p-1\mid J\),
where \(J\) is the index defined below. The sharp worst-case order
under an index cap \(D\) is \(\Theta(rD\log\log D)\) with unrestricted
exponent, and \(\Theta(rD)\) with at most two distinct prime divisors
of the exponent. Both orders already hold for odd-order groups,
and the comparator need not satisfy the field condition.

## 1. Statements and the finite Fourier model

Let \(G\) be a finite Abelian group of rank \(r\ge1\) (minimum
number of generators) and exponent \(m\ge2\). Its character
group \(\widehat G\) is written additively. A law \(f:G\to
\mathbb R_{\ge0}\) has mass one. Its oriented \(k\)-deck is
\[
 D_k(f)(a_1,\ldots,a_{k-1})
   =\sum_{x\in G} f(x)f(x+a_1)\cdots f(x+a_{k-1}) .
\]
Lower orders, including the total mass at order 1, are marginals
of a higher order. These are observations with replacement,
with the full ordered differences retained.

Let \(K\subseteq\mathbb R\) be a coefficient field containing
\(\mathbb Q\); it need not be a number field. Set
\[
  L_m=\mathbb Q(\zeta_m),\qquad
  H=\operatorname{Gal}\big(L_m/(K\cap L_m)\big)
       \ \le (\mathbb Z/m\mathbb Z)^\times,\qquad
  J=[K\cap L_m:\mathbb Q].
\]
Here the embedding into the unit group sends the automorphism
of \(\zeta_m\) to its exponent. Since \(K\) is real, \(-1\in H\).
Write \(w(H)\) for the smallest \(w\) for which every residue
modulo \(m\) is a sum of at most \(w\) elements of \(H\), allowing
the empty sum for zero. Thus this is the radius of the symmetric
additive Cayley graph, not the multiplicative diameter. It
exists because \(1\in H\). Define
\[
 B(J)=\{p\text{ prime}:p-1\mid J\},\qquad
 P_{\mathrm{bad}}(J)=\prod_{p\in B(J)}(1-1/p)^{-1}.
\]

**Upper theorem.** If \(f\) has coefficients in \(K\), equality
\(D_k(f)=D_k(g)\) for any real probability comparator \(g\)
forces translation as soon as
\[
 \tag{1} k\ \ge\ \max\big\{2w(H)+1,\ (r+1)w(H)\big\}.
\]
If its live Fourier characters generate a group of rank at most
\(r\) and a generating set of at most \(r\) of them can actually
be selected from the support, the second entry can be replaced
by \(r w(H)+1\). This additional premise always holds for a
\(p\)-group, with \(r\) its rank bound. In particular all
groups of fixed rank and bounded \([K:\mathbb Q]\) have a
uniform sufficient deck order, regardless of the exponent:
\[
 \tag{2} w(H)\ \le\
   \min\left\{\left\lceil 3J\,\frac{m}{\varphi(m)}\right\rceil,\
       \big\lceil 3J P_{\mathrm{bad}}(J)\big\rceil+12J+2\right\}.
\]
In particular \(w(H)=O(J\log\log J)\) as \(J\to\infty\),
with an absolute implied constant independent of \(m\).
The first totient factor is bounded if the number of
distinct prime divisors of \(m\) is bounded. When \(J=1\),
sharper exact rational bounds are already known in several ranges ([GM, CO, Do]);
(1) is a uniform field-dependent statement, not a replacement
for those bounds. Equality is exact, not conditioning under
small changes in the values of the deck.

**Lower theorem.** Let \(\ell=2\) or \(3\) and \(M\ge3\) be
any odd integer coprime to \(\ell\). On
\[
 G=(\mathbb Z/(\ell M^2)\mathbb Z)^r,\qquad
 K=\mathbb Q(\zeta_{\ell M})^+,\qquad
 J=(\ell-1)\varphi(M)/2,
\]
there are strictly positive \(K\)-valued laws indistinguishable
through order \(rM\), but distinguished at \(rM+1\). This holds
for every \(r\ge1\), independently of \(M\). By taking \(M\)
prime, for exponents with at most two distinct prime factors the
worst sufficient order has joint growth \(\Theta(Dr)\) for the
supremum over \(J\le D\), as \(D\) grows, by Bertrand's postulate.
The lower bound persists under odd exponent when \(\ell=3\).

For unbounded numbers of prime divisors, a primorial choice of
\(M\) yields necessary order \(\Omega(rJ\log\log J)\) along an
unbounded sequence of \(J\), including under odd exponent.
Together with (1)–(2), and filling gaps in the index sequence
as in Section 4, this gives sharp worst-case order
\(\Theta(rD\log\log D)\) under \(J\le D\) as \(D\to\infty\),
uniformly in rank. Here worst-case order means the least order
guaranteeing recovery at that rank for every target under the
index cap and every real comparator, with no restriction on
the exponent. The same estimate holds with only odd exponents.
The cyclic threshold \(2w+1\) itself is attained in another
prime-order family.

We prove (1) in the stronger form that all zero-sum relations
on any \(H\)-stable set containing zero are generated integrally
by the short ones at the stated order. The standard
non-algebraically closed separating-invariant criterion [Do,
Theorem 5.4 and Corollary 5.6] therefore also gives the
corresponding upper bound on the separating Noether number over
\(K\). The lower examples give the same worst-case asymptotic
orders for that invariant. Here the *new* ingredient on the
upper side is the quantitative bound on the length of relations
on all such supports, not the criterion identifying them with
separating monomials.

## 2. Short relations: local additivity and CRT alignment

For a real probability \(f\) put
\(\widehat f(a)=\sum_{x\in G}f(x)\overline{a(x)}\).
The Fourier transform of the \(k\)-deck supplies the products
\(\prod_{i=1}^k\widehat f(a_i)\) over every tuple with
\(\sum_i a_i=0\), using either consistent Fourier convention
on the difference coordinates. This follows by inserting
\(y_i=x+a_i\) in the deck's Fourier transform, or by taking
the joint characteristic function of the differences. At
degree 2 this gives \(|\widehat f(a)|^2\); a real comparator
with the same data has exactly the same Fourier support.
The support of the target is stable under \(H\): every
\(\sigma_h\) fixing \(K\) and sending \(\zeta_m\mapsto\zeta_m^h\)
sends \(\widehat f(a)\) to \(\widehat f(ha)\). The restriction
of \(\operatorname{Gal}(K L_m/K)\) is precisely
\(\operatorname{Gal}(L_m/(K\cap L_m))\): the common fixed field
inside \(L_m\) is \(K\cap L_m\). These Fourier and Galois
facts are established, for example in [ABW, equation (2) and
Theorem 1.5]. Only support stability, not coefficient
equivariance of the comparator, will be used.

Let \(S\subseteq\widehat G\) be \(H\)-stable. If zero is not
present, none of the following uses it as an occupied
coordinate. Let \(T=\langle S\rangle\). On an arbitrary
Abelian target group \(V\), write \(\psi:S\to V\) for any
assignment annihilating every tuple of at most \(k\) elements
of \(S\) with sum zero. In particular
\(\psi(-a)=-\psi(a)\) whenever \(a\in S\), and \(\psi(0)=0\)
if \(0\in S\). We show that \(\psi\) extends to a homomorphism
on \(T\).

Fix a live \(a\in S\). If \(t\in\langle a\rangle\), then \(t\)
has a representation as a sum of at most \(w\) elements of
\(Ha\), by reducing the scalar width representation modulo
the order of \(a\). Define \(L_a(t)\) to be the sum of their
\(\psi\)-values. This is independent of the representation:
two short words followed in opposite directions make a
zero-sum tuple of length at most \(2w\). Also for each
\(b\in Ha\), comparing short representatives for \(t\)
and \(t+b\) using \(b\) as an extra step gives
\[
                L_a(t+b)-L_a(t)=\psi(b),
\]
using at most \(2w+1\) entries. Walking by the short
generators proves \(L_a\) additive on \(\langle a\rangle\)
and \(L_a(a)=\psi(a)\). This is the local short-word
idea in the Adler–Konheim mechanism [AK]; retaining a
single live step in the comparison avoids a \(3w\)
order for rank one.

For the global step, choose the usual integers \(e_p\)
modulo \(m\) that are one modulo the full \(p\)-power part
and zero modulo all other primary factors; multiplication
by \(e_p\) projects \(T\) onto \(T_p\). For each \(p\mid m\)
select elements \(a_{p,1},\ldots,a_{p,s_p}\) from \(S\)
whose projections generate \(T_p\), with \(s_p\le r\).
Indeed the projections of \(S\) span \(T_p/pT_p\); choose
a basis from them and lift. A subgroup spanned by the lifts
plus \(pT_p\) is all \(T_p\), and iteration up to the
exponent proves that the lifts generate. The dimension is
at most \(r\), since the \(p\)-torsion of any subgroup of
\(\widehat G\) injects into the \(p\)-torsion of \(\widehat G\)
and a finite Abelian \(p\)-group has its generator number
equal to its \(p\)-torsion dimension.

Define on \(T_p\)
\[
  \Theta_p\left(\sum_i c_i e_p a_{p,i}\right)
       =\sum_i L_{a_{p,i}}(c_i e_p a_{p,i}).
\]
This is well defined: any relation among the projected
generators can be verified by representing each summand
in its original cyclic group by a short live word. This
produces a zero-sum tuple of length at most \(s_p w\);
its \(\psi\)-sum is zero. The map is additive since the
\(L_{a_{p,i}}\) are. For \(a\in S\), compare \(e_p a\)
with any such generating expression on \(T_p\). Both
sides expand in at most \((s_p+1)w\) live terms in total,
so \(\Theta_p(e_pa)=L_a(e_pa)\). Since
\(\sum_p e_p=1\pmod m\), additivity in the single ray
\(\langle a\rangle\) gives
\[
              \sum_p\Theta_p(e_p a)=L_a(a)=\psi(a).
\]
This is the required global homomorphism. It is important
here not to assume one common selection of \(r\)
generators globally from \(S\); such a selection
can fail even when the generated group is cyclic.

If there is a global selection of at most \(r\) live
generators, define \(\Theta\) directly on their full
cyclic spans as above, checking at most \(rw\) terms
for a relation. Compare with any other live \(a\)
by using \(a\) itself on one side of the comparison,
so at most \(rw+1\) terms suffice. This proves the
refined bound.

To see the exact relation-lattice formulation, let
\(\Lambda_k\subseteq\mathbb Z^S\) be generated by the
nonnegative relation vectors corresponding to the
zero-sum tuples of length at most \(k\). Let
\(\Lambda=\ker(\mathbb Z^S\to T)\), sending the basis
element at \(a\) to \(a\). For \(V=\mathbb Z^S/\Lambda_k\),
the tautological assignment satisfies the hypotheses.
The resulting map \(T\to V\) sends \(a\) to the class of
its basis element and is inverse to the natural surjection
\(V\to T\) on their generators. Hence
\(\Lambda_k=\Lambda\). By [Do, 5.6] this proves the
separating-degree assertion for the coefficient field \(K\),
without any need to choose generators within one p-primary
support orbit.

Finally, for the claimed one-sided probability inverse take
\(\psi(a)=\widehat g(a)/\widehat f(a)\) in the Abelian
group of complex units of magnitude one, with
multiplicative notation. The deck equalities annihilate the
required relations. Its extension is a character on \(T\).
Every character of a subgroup of a finite Abelian group
extends to the full group: adjoining generators successively,
take the needed root in the unit circle on each cyclic
quotient. A character of \(\widehat G\) comes from an element
of \(G\) by finite duality, so the ratio is exactly a translate
on the support and both Fourier transforms vanish off it.
Inverting proves (1). When \(S=\{0\}\) both laws are the
uniform probability, trivially. No assertion is made about
complex comparators, for which a zero second product need
not identify both of its factors as zero.

## 3. Uniform bounds for the additive radius

We use one elementary graph observation twice. If
\(C\) is a symmetric set containing zero in a finite
Abelian group \(A\), and \(C\) generates \(A\), its
additive word diameter \(u\) satisfies
\[
  u<3\,|A|/|C|.
\]
Indeed along a geodesic from zero to a point at maximum
distance, choose the vertices at steps \(0,3,6,\ldots\).
Their radius-one translates of \(C\) are disjoint, since
overlap would put two selected points at graph distance
at most two. This gives
\((\lfloor u/3\rfloor+1)|C|\le|A|\).
Applied to \(C=H\cup\{0\}\),
\(|H|=\varphi(m)/J\), this gives the first bound of (2).

### 3.1. Quotient matching and CRT differences

For the modulus-independent bound let \(C_p=(U_{p^a})^J\)
where \(p^a\) exactly divides \(m\), and \(U_{p^a}\) denotes
the units of the local residue ring. Their CRT product
is exactly \(U_m^J\subseteq H\), since \(U_m/H\) has order
\(J\). Set \(h_p=1+v_p(J)\) for odd \(p\), and
\(h_2=2+v_2(J)\). Then
\[
  1+p^{h_p}\mathbb Z/p^a\ \subseteq\ C_p .
\]
For odd \(p\), raising to \(J\) in the principal unit group
\(1+p\mathbb Z/p^a\) gives the displayed subgroup. For \(2\)
use \(1+4\mathbb Z/2^a\) in place of the full principal
unit group. These groups are respectively cyclic generated
by \(1+p\) and \(5\) if nontrivial: the binomial expansion
increases the valuation of the generator minus one by
exactly one under each raising to \(p\). This also proves
the asserted image by comparing sizes. If \(h_p\ge a\)
the displayed subgroup is just \(\{1\}\).

Put \(q_p=p^{\min(a,h_p)}\). Call \(p\) bad if \(p\in B(J)\).
All good primes are odd. For a good prime, the image \(C'_p\)
of \(C_p\) in \(U_{q_p}\) is \(U_{q_p}^J\), because unit
reduction is onto. Its reduction modulo \(p\) has at least
two distinct elements: the multiplicative group of the
prime field is cyclic of order \(p-1\), and \(p-1\nmid J\).
Consequently \(C'_p-C'_p\) contains a unit, and generates
the additive group of \(\mathbb Z/q_p\mathbb Z\). Also
\[
 |C'_p-C'_p|\ge |C'_p|\ge \varphi(q_p)/J.
\]
For the last inequality use cyclicity of the unit group of
an odd prime power. Alternatively the kernel of reduction
modulo \(p\) is cyclic of \(p\)-power order, so the kernel
of \(J\)-th powering has size at most
\(\gcd(p-1,J)p^{v_p(J)}\le J\). The geodesic argument
therefore represents any residue modulo \(q_p\) by at most
\(6J\) additive differences of two members of \(C'_p\).
Lift the endpoints of these differences to \(C_p\).
The remaining error \(\delta\) modulo \(p^a\) lies in
\(p^{h_p}\mathbb Z/p^a\) (or is zero if \(q_p=p^a\)),
and is corrected by the single difference \((1+\delta)-1\).
Thus at every good prime there is a local list of at most
\(6J+1\) differences of elements of \(C_p\) for any residual.

The bad factors must be matched **together**, using the
actual subgroup \(H\) rather than independent local power
subgroups. Put \(b=\prod_{p\mid m,\,p\in B(J)}q_p\).
When \(b>1\), the image \(H_b\) under unit reduction
\(U_m\to U_b\) has index at most \(J\), since the
unit reduction is onto. It contains \(1\) and \(-1\).
Given a target residue \(t\) modulo \(m\), the geodesic
bound represents \(t\bmod b\) using at most
\(\lceil3J b/\varphi(b)\rceil\) elements of \(H_b\).
Choose a lift in \(H\) for **each** such term, and
subtract their actual sum from \(t\). This step puts the
residual in \(p^{h_p}\mathbb Z/p^a\) on every bad factor
(or makes it zero there if \(q_p=p^a\)).
If \(b=1\) the initial sum is empty. Each bad local
residual now costs at most one principal-unit difference;
each good one costs at most \(6J+1\), as just proved.
Pad the local lists with \(1-1\) to a common length,
and apply CRT across first endpoints and separately
across second endpoints. Both lifted endpoints belong
to \(U_m^J\subseteq H\), so each resulting difference
is a sum of two allowed elements of \(H\), by symmetry.
This gives a word of length at most the second bound
in (2), because \(b/\varphi(b)\le P_{\mathrm{bad}}(J)\).
In particular this proof does not assume that \(H\)
splits as a direct product of its local images.

### 3.2. Uniform size of the bad-prime product

Here and below all logarithms are natural. If \(J\) is
odd, \(B(J)=\{2\}\), so the bad-prime product is just \(2\).
For even \(J\) sufficiently large put \(L=\log J\).
First,
\[
 \prod_{q\mid J,\ q\ \mathrm{prime}}(1-1/q)^{-1}
       \ll \log L.
\]
The primes \(q\le L\) contribute at most the full Mertens
product, \(O(\log L)\) by [RS, Theorem 8]. There are at
most \(L/\log L\) prime divisors \(q>L\) of \(J\), and
each contributes at most \(2/q\) to the logarithm of
the product. Thus their entire factor is bounded.

Let \(S_J\) be the set of prime divisors of \(J\), which
contains \(2\). Let \(U(x;S_J)\) count primes \(p\le x\)
such that every prime divisor of \(p-1\) is in \(S_J\).
The upper-bound sieve of Ford [Fo, Theorem 1] gives
\[
 U(x;S_J)\le \frac{x}{I(x)},\qquad
 I(x)=\int_1^{\sqrt x}\frac{\log t}{t}
       \prod_{\substack{q\le t\\q\in S_J}}(1-1/q)\,dt .
\]
The prime product here is at least
\(\prod_{q\mid J}(1-1/q)\gg(\log L)^{-1}\) uniformly
in \(t\), so \(I(x)\gg(\log x)^2/\log L\). Every prime
in \(B(J)\) qualifies for the count, even though the
reverse inclusion need not hold. Partial summation
therefore gives
\[
 \sum_{\substack{p>L\\p\in B(J)}}\frac1p
 \le \int_L^\infty\frac{U(t;S_J)}{t^2}\,dt
 \ll \log L\int_L^\infty\frac{dt}{t(\log t)^2}=O(1).
\]
The endpoint at infinity vanishes in partial summation
because \(U(x;S_J)/x\to0\) for this fixed \(J\); the
lower endpoint term is nonpositive. Using
\(-\log(1-1/p)\le2/p\), the primes above \(L\) contribute
a bounded product. Those at most \(L\) contribute at
most \(O(\log L)\) by the same Mertens bound. Thus
\(P_{\mathrm{bad}}(J)=O(\log\log J)\) as claimed.
The absolute implied constant does not depend on \(m\)
or \(J\). For a two-prime exponent the elementary
\(m/\varphi(m)\le3\) already gives \(w(H)\le9J\).

## 4. Sharp simultaneous field and rank growth

Fix \(\ell,M,r\) as in the statement and use the usual
pairing to identify \(\widehat G\) with
\((\mathbb Z/(\ell M^2)\mathbb Z)^r\).
The group \(H\) is precisely the scalars congruent
to \(\pm1\pmod{\ell M}\), since the chosen coefficient
field is the maximal real subfield at that modulus.
Define \(v=M(e_1+\cdots+e_r)\) for the standard basis,
and define the disjoint nonzero live orbits
\[
             H e_1,\ \ldots,\ H e_r,\quad \{v,-v\}.
\]
The \(e_i\) orbits have elements of order \(\ell M^2\)
and the last orbit consists of order-\(\ell M\)
elements. Let \(\widehat f(0)=\widehat g(0)=1\)
and let \(\widehat f\) be the same small positive
rational \(\lambda\) on all those live points and zero
elsewhere. Take \(\widehat g=\widehat f\) except at
\(\pm v\), where the ratios are \(\zeta_\ell^{\pm1}\).
Both inverse transforms are positive probability laws
if \(\lambda<1/(|S|+1)\), by the triangle inequality;
the inverse transforms are real by conjugate symmetry.
They have values in \(K\): the Fourier data are
equivariant under \(h\in H\), including the two marked
ratios because \(h\equiv\pm1\bmod\ell M\) controls both
the permutation of \(\pm v\) and conjugation of
\(\zeta_\ell\). Therefore each inverse sum lies in
the corresponding fixed field. This arithmetic check
is necessary; real phase perturbations alone would
not supply the claimed field-index examples.

For a zero-sum tuple of live frequencies let \(j\)
be the signed net count of \(v\) among its last-orbit
entries. The products differ only if
\(j\not\equiv0\pmod\ell\); zeros added to the tuple
have no effect. In each coordinate \(i\), the scalar
sum of the entries in \(H e_i\) must be congruent
to \(-Mj\) modulo \(\ell M^2\). Each such scalar is
represented by a sign \(\pm1\) modulo \(\ell M\).
Thus the signed sum of these representatives is
congruent to \(-Mj\) modulo \(\ell M\): it is a
multiple of \(M\) and nonzero. Its absolute value
is at least \(M\), so at least \(M\) entries are
needed in this coordinate. This holds independently
for all \(r\) coordinates, plus at least one last-orbit
entry. Conversely the tuple with one \(v\) and
\(M\) repeats of \(-e_i\) for each \(i\) is zero-sum
and has ratio \(\zeta_\ell\).
The first distinguishing order is exactly \(rM+1\).
This is the same general short-zero-sum obstruction
used for rational lower examples in [CO, §4], but
the chosen field makes the local cost \(M\) instead
of a bounded rational-unit cost, for all ranks and
also for odd exponent.

The same pair belongs to the regular representation over \(K\).
Over \(L_m\) its Fourier coordinates diagonalize translation,
so invariant polynomials are spanned by the zero-sum monomials
in those coordinates. Every such monomial of degree at most
\(rM\) agrees on the two laws, by the preceding computation
and their common Fourier support. In particular all \(K\)-defined
invariants of these degrees agree. Thus the separating Noether
number over \(K\) is at least \(rM+1\) on this family.

For \(\ell=2\) the actual \(w(H)\) is \(M\).
Reduction modulo \(2M\) forces the summands to be
\(\pm1\), so the residue \(M\) needs at least \(M\).
Any least signed representative modulo \(2M\) of
length \(1,\ldots,M\) can be lifted by changing one
summand by a suitable multiple of \(2M\), because
all such lifts are in \(H\). A target congruent to
zero modulo \(2M\) can instead be realized with two
summands, one congruent to \(1\) and one to \(-1\).
In these examples \(S\) includes the basis, so for
\(r\ge2\) the refined bound in (1) actually equals
\(rM+1\). No larger lower bound is implied for other
supports at the same exponent.

To see the many-prime overhead, take \(M_x\) to be the product
of the odd primes at most \(x\), omitting \(\ell\). By the
classical estimates \(\sum_{p\le x}\log p\asymp x\) and
\(\prod_{p\le x}(1-1/p)^{-1}\asymp\log x\)
([RS, Theorems 4 and 8]),
\[
 \log M_x\asymp x,\qquad
 \frac{M_x}{\varphi(M_x)}\asymp\log x,\qquad
 \log\log J_x\asymp\log x ,
 \qquad J_x=(\ell-1)\varphi(M_x)/2 .
\]
Hence the first distinguishing order is
\(\Omega(rJ_x\log\log J_x)\) along this sequence. In fact
the same lower order holds for the supremum over \(J\le D\)
for every sufficiently large \(D\): choose \(x=c\log D\)
with a sufficiently small fixed \(c>0\), so
\(\log M_x\le(\log D)/2\) and \(J_x\le D^{1/2}\).
Put \(u=\lfloor D/(2J_x)\rfloor\) and apply Bertrand's
postulate to obtain a prime \(u<q<2u\). For large \(D\),
\(u\gg D^{1/2}\), so \(q>x\), \(q-1<D/J_x\), and
\(q-1\asymp D/J_x\). Thus
\(M=M_xq\) is allowed and
\[
 J=(q-1)J_x\asymp D,\qquad
 M/\varphi(M)\ge M_x/\varphi(M_x)\gg\log\log D .
\]
This proves the asserted supremum lower bound, still with
either choice of \(\ell\).

For exact sharpness of the local term \(2w+1\), use
\(G=\mathbb Z/p\mathbb Z\) for an odd prime and
\(K=\mathbb Q(\zeta_p)^+\). Now \(H=\{\pm1\}\) and
\(w=(p-1)/2\). With live set \(0,1,-1\), choose the
same positive magnitude on \(1,-1\) for two laws but
multiply the respective coefficients of the second
by \(\xi,\overline\xi\), where
\(\xi=(b-\zeta_p)/(b-\zeta_p^{-1})\) with rational
\(b\) chosen so \(\xi^p\ne1\). Such a \(b\) exists
because this fractional linear map on rational inputs
is injective and there are only \(p\) excluded
values of its image. The element has magnitude one
and the same conjugation equivariance, so the
probability laws can be chosen strictly positive
with \(K\)-valued coefficients as before. Orders
less than \(p\) allow only balanced numbers of
\(1,-1\), and at order \(p\) repetitions of \(1\)
distinguish the laws. The norm-one phase construction
here is standard [ABW, §§2–3; HL, Lemma 10.1];
it is the demonstrated sharpness of the local
word-radius term and not a claim of a new norm-one
parameterization.
