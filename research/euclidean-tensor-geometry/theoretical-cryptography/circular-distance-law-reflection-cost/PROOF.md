# Exact reflection costs and stability for circular distance laws

The loss of orientation in a distance matrix does not simply double
an oriented ambiguity. For probability laws on a circle, it changes
integer lattice generation into a two-subgroup covering condition.
This gives the exact resolving order on any prescribed Fourier
support, including exceptional phases and every intermediate fibre.
The universal factor-two overhead is asymptotically sharp with just
three nonzero positive frequencies. At a separating order the same
criterion gives a sharp square-root inverse, even against an arbitrary
probability law on the circle with no bandlimit. In contrast, if the
nonzero frequencies are consecutive from one onward, four samples
always suffice, including with infinitely many nonzero coefficients;
three can fail even with every coefficient nonzero.

## 1. Distance laws, phases, and orders

Write \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\), with normalized Haar
measure \(dx/(2\pi)\). Its Euclidean chord metric is
\(d(x,y)=|e^{ix}-e^{iy}|\). For a probability law \(\mu\) on \(\mathbb T\)
put \(c_n=\int e^{inx}\,d\mu(x)\), so \(c_0=1\), \(c_{-n}=\overline{c_n}\).
The observation \(D_k(\mu)\) is the law of the **labeled** \(k\)-by-\(k\)
matrix of chord distances between iid \(\mu\) samples. Isometry of
circular laws means equivalence under a rotation or reflection of the
circle.

First let the set of positive frequencies with \(c_n\ne0\) be the
finite set \(A=\{a_1,\ldots,a_m\}\subset\mathbb Z_{>0}\), with the
\(a_i\) distinct; \(m\ge1\). Write \(c_{a_j}=r_j z_j\),
\(r_j>0\), \(|z_j|=1\). Define
\[
 L=\{v\in\mathbb Z^m:\sum_j a_jv_j=0\},\qquad
 R_k=\{v\in L:0<\|v\|_1\le k\},\qquad
 M_k=\langle R_k\rangle_{\mathbb Z}.
\]
The phase character \(\chi:L\to\mathbb S^1\) is
\(\chi(v)=\prod_jz_j^{v_j}\).
Let \(K_{\rm rot}\) be the first \(k\ge2\) with \(M_k=L\). Let
\(K_{\rm ref}\) be the first \(k\ge2\) such that
\[
 \tag{1} R_k\not\subset H_1\cup H_2
             \quad\hbox{for every pair of proper subgroups }H_1,H_2<L.
\]
The two subgroups may be the same. When \(L=0\), both orders are 2.
These orders are defined on the entire phase torus; they are also the
least uniform resolving orders for actual positive densities with any
fixed \(r_j>0\) satisfying \(2\sum_jr_j<1\). With no such size condition
the sufficient parts of all separation statements still hold; a
particular density family might restrict the available phases.

**Results.** The oriented (averaged over rotations only) observation
has least uniform order \(K_{\rm rot}\). The ordinary distance law has
least uniform order \(K_{\rm ref}\). They satisfy
\[
 \tag{2} K_{\rm rot}\le K_{\rm ref}\le2K_{\rm rot}.
\]
For arbitrary \(k\ge2\) we characterize all exact fibres, including
their generic number and torus dimensions. For \(k\ge K_{\rm ref}\)
and any circular probability comparator \(\nu\),
\[
 \tag{3} \inf_{\gamma\in O(2)} W_1(\mu,\gamma_\#\nu)
 \ \le C_{A,k,\eta}\,
     \|D_k(\mu)-D_k(\nu)\|_{\rm TV}^{1/2},
 \qquad r_j\ge\eta>0.
\]
Here \(W_1\) uses the chord metric; the support and radial lower bound
are imposed only on \(\mu\). The square-root exponent cannot be
increased against arbitrary comparators, at any strictly positive
trigonometric density with the stated support. On the phase torus
the inverse is locally Lipschitz off its reflection-fixed points;
at a fixed point the local inverse modulus is exactly quadratic as
specified in (10).

### Distance matrices are the complete orthogonal quotient

The labeled distance matrix determines the Gram matrix of the unit
vectors in \(\mathbb R^2\) by \(G_{ij}=1-d_{ij}^2/2\). Two lists with
the same Gram matrix are carried into each other by an orthogonal map:
the linear map taking corresponding vectors to one another is
well defined and isometric on their spans by the Gram equality, and
extends to the ambient plane. This includes rank-one configurations
and repeated sites. The continuous map to the distance matrix thus
identifies precisely the \(O(2)\) orbits.

Let \(\mathcal A_k(\mu)=\int_{O(2)}(\gamma_\#\mu)^{\otimes k}\,d\gamma\),
the normalized Haar average under one **common** isometry.
Two distance laws are equal if and only if these averaged measures
are equal. Indeed the distance map pushes \(\mathcal A_k(\mu)\)
to \(D_k(\mu)\). Conversely, the group average of any continuous test
on \(\mathbb T^k\) is continuous and constant on distance fibres; it
descends to a continuous test on their compact image, because the
map from a compact space onto that image is a quotient map. This
argument also gives the following useful quantitative fact: any
continuous test with sup norm at most one on \(\mathbb T^k\), tested
against averaged measures, has discrepancy at most twice the total
variation of the distance laws. We use the convention
\(\|\rho-\sigma\|_{\rm TV}=\tfrac12|\rho-\sigma|(\text{whole space})\).

Averaging the Fourier test \(e^{i\sum_\ell n_\ell x_\ell}\) gives
\[
 \tag{4}
 \widehat{\mathcal A_k(\mu)}(n_1,\ldots,n_k)
   =\mathbf 1_{\sum n_\ell=0}\,
      \operatorname{Re}\Big(\prod_{\ell=1}^k c_{n_\ell}\Big).
\]
With only rotations the real part is absent. These coefficients
determine the averaged law by density of trigonometric polynomials.
For \(k\ge2\), the list \((n,-n,0,\ldots,0)\) recovers the full
power spectrum, even for an arbitrary comparator. On equal power
spectra, any nonzero balanced list of modes gives a positive
known amplitude times \(\operatorname{Re}\chi(v)\), where \(v\)
counts the positive occurrences minus the negative ones. Conversely,
every \(v\in R_k\) is obtained with exactly \(\|v\|_1\) nonzero
modes and then zero padding. Consequently for fixed support and
radii the exact information in \(D_k\) is
\[
 \tag{5} \big(\operatorname{Re}\chi(v):v\in R_k\big).
\]
Amplitude equality alone makes every out-of-support balanced test
irrelevant. The oriented observation instead retains \(\chi(v)\).

To see exactly what rotation removes, put \(g=\gcd(a_1,\ldots,a_m)\)
and choose \(e\in\mathbb Z^m\) with \(\sum_j a_je_j=g\).
Then \(\mathbb Z^m=L\oplus\mathbb Ze\). Every circle-valued character
of \(L\) extends to \(\mathbb Z^m\), and two such extensions differ
by the character \(v\mapsto e^{it\sum_j a_jv_j}\) of a rotation:
choose \(t\) by the ratio on \(e\). Thus characters of \(L\) are
exactly the rotation classes; reflection changes \(\chi\) into
\(\chi^{-1}\). Every one of these phases is realized by the positive
density \(1+2\sum_j r_j\operatorname{Re}(z_j e^{-ia_j x})\) whenever
\(2\sum_jr_j<1\).

## 2. Two-subgroup separation and all exact fibres

For arbitrary unit complex \(q,q'\), equality of their real parts
means \(q=q'\) or \(q=(q')^{-1}\). Given two characters with the same
values (5), each \(v\in R_k\) is thus in
\(\ker(\chi/\chi')\cup\ker(\chi\chi')\). If (1) holds, one of the
characters in the kernels is trivial, so the two phase characters
agree up to inversion.

Conversely let \(R_k\subset H_1\cup H_2\) for proper subgroups of L.
There are nontrivial circle characters \(\alpha,\beta\) of L that
are trivial on \(H_1,H_2\), respectively. For example, apply the
finitely generated abelian group structure theorem to the two
nonzero quotients; finite nontrivial cyclic quotients and free
summands both have nontrivial circle characters. Choose a character
\(\chi\) with \(\chi^2=\alpha\beta\), by extracting square roots
on an integer basis of L, and set \(\chi'=\chi/\alpha\).
Then \(\chi/\chi'=\alpha\), \(\chi\chi'=\beta\). Thus neither equality
nor inverse equality holds, although every observed real part
agrees. This proves the necessity, **including finite-index
subgroups**, and realizes the ambiguity with positive densities
by §1. Oriented separation is exactly integer generation of L
by the same character argument with one kernel instead of two.

The lower inequality in (2) follows at once. If \(R_r\) generates L
and \(\alpha,\beta\) are both nontrivial, choose \(v,w\in R_r\)
with \(\alpha(v)\ne1\) and \(\beta(w)\ne1\). If neither already
escapes both kernels, then \(\beta(v)=1\) and \(\alpha(w)=1\).
Their sum escapes both and has length at most \(2r\). This proves
the upper bound, and finite generation gives a finite \(r\).
All statements continue to hold if a symmetric relation list is
replaced by one representative of each sign pair.

For the exact fibre of a fixed character \(\chi_0\), partition
\(R_k\) as \(S_+\sqcup S_-\), and let \(M_\pm\) be the subgroups
they generate. Assign the desired characters \(\chi_0\) on \(M_+\)
and \(\chi_0^{-1}\) on \(M_-\). They glue on \(M_k=M_++M_-\)
if and only if
\[
 \tag{6} \chi_0^2|_{M_+\cap M_-}=1.
\]
Indeed representations of an element of the sum differ by an
element of this intersection, which is exactly the compatibility
condition. Every character on \(M_k\) extends to L by taking roots
in the integer Smith normal form. Therefore each compatible
partition yields one coset of
\(M_k^\perp=\{\chi:\chi|_{M_k}=1\}\) in the character torus.
Different prescribed characters on \(M_k\) give disjoint cosets;
repeating a sign choice at a real measured value need not change
the coset. Their union, with the single simultaneous inversion
quotient, is the entire fibre. This formula gives exact fibres
without equating integer generation with rational rank.

Here is the generic size and dimension, in a finite-exceptional
sense. If \(M_k\ne0\), let \(b\) be the number of components of the
rational vector matroid of \(R_k\) (nonzero vectors in
\(L\otimes\mathbb Q\)), and put
\[
 h=[\operatorname{sat}_L(M_k):M_k],\qquad
 d=\operatorname{rank}L-\operatorname{rank}M_k.
\]
Matroid components mean equivalence classes generated by occurrence
in a common minimal linearly dependent subset; an isolated vector
counts as a component. Exclude \(\chi_0(v)^2=1\) for all measured
\(v\), and exclude one such equation at a nonzero vector in
\(M_+\cap M_-\) for each partition with a nonzero intersection.
Only finitely many proper hypertorus conditions are excluded.
Then the generic fibre, after inversion, has exactly
\[
 \tag{7} h\,2^{b-1}
\]
components, each a \(d\)-dimensional torus. To prove it, (6) is now
equivalent to the two rational spans meeting only at zero: a
nonzero rational intersection gives a nonzero integer vector in
both subgroups after clearing denominators. Directness holds
precisely when each matroid component is assigned a common sign.
A circuit crossing signs gives a nonzero intersection by minimal
dependence. Conversely a nonzero intersection gives a dependence
across the union of chosen bases of the two spans, and a minimal
one crosses signs since each basis is independent. Thus there
are exactly \(2^b\) distinct assignments on the measured nonreal
characters. Each coset has \(h\) components, tori of dimension d
by Smith normal form. Inversion pairs distinct assignments,
so divide by two. If \(M_k=0\), the fibre is instead the entire
character torus modulo inversion. In particular full rational
rank and a connected matroid do not remove the finite index h,
and even when \(M_k=L\) and \(b=1\) an exceptional phase may fail
to separate unless (1) holds. Even the **real** complement
property need not suffice for a prescribed character table:
the three vectors \(e_1,e_2,2e_1+e_2\) in \(\mathbb Z^2\)
satisfy it, but are covered by the proper subgroups of vectors
with even first coordinate and of vectors with zero second
coordinate. Changing the value at \(e_1\) from \(i\) to \(-i\)
while keeping a nonreal value at \(e_2\) gives an explicit
collision. This last table illustrates the integer obstruction,
not a claim that these three vectors are an entire \(R_k\).

## 3. Stability at the exact separating order

For any unit numbers \(q,q'\),
\[
 \tag{8} |q-q'|\,|q-(q')^{-1}|=2|\operatorname{Re}q-\operatorname{Re}q'|.
\]
Indeed \((q-q')(q-(q')^{-1})=2q(\operatorname{Re}q-\operatorname{Re}q')\).
Let \(\delta\) be the maximum discrepancy of (5) for two characters.
For each \(v\) choose a closer sign of \(\chi'(v)\) in (8); its
discrepancy from \(\chi(v)\) is at most \(\sqrt{2\delta}\).
When (1) holds, one sign class generates L: otherwise the two
generated proper subgroups cover \(R_k\). Hence for one common
\(\epsilon\in\{1,-1\}\) and each \(u\) in a fixed basis of L,
\[
 \tag{9} |\chi(u)-\chi'(u)^\epsilon|\le C_{A,k}\sqrt{\delta}.
\]
To obtain the uniform constant, express \(u\) in an integer
combination of the generators of that class. On the unit circle
\(|q^n-w^n|\le |n|\,|q-w|\) for all integer n, and product differences
are bounded by the sum of factor differences. Maximize the required
coefficient sums over the finitely many generating subsets
and basis vectors. This uses the exact separating order, not an
a priori doubling allowing all pair sums.

For the precise local statement assume \(\operatorname{rank}L>0\).
The fixed points of inversion are the characters \(\chi_*^2=1\).
Choose angular coordinates in the fixed integer basis and use
\(\chi=\chi_* e^{i\theta}\), \(\chi'=\chi_* e^{i\theta'}\) near such a
point; write \(v\cdot\theta\) for evaluation. The maximum cosine
discrepancy in these coordinates obeys
\[
 \tag{10}
 \delta\asymp_{A,k}
   \min(\|\theta-\theta'\|,\|\theta+\theta'\|)
                      (\|\theta\|+\|\theta'\|).
\]
Indeed the product on the left of (8) is comparable to
\(|v\cdot(\theta-\theta')|\,|v\cdot(\theta+\theta')|\) for all the
finitely many v in a sufficiently small angular ball. The
maximum of \(|v\cdot x|\,|v\cdot y|\) over the measurement vectors
is comparable to \(\|x\|\|y\|\). The upper bound is elementary.
For the lower bound on pairs of unit vectors no pair can make
every product zero: splitting the vanishing factors would give
two subsets each not spanning over the reals, so each generates
a proper subgroup, in contradiction to (1). Compactness then
gives a positive minimum. This is the real complement-property
argument for infinitesimal sign retrieval [BCE, EM], here implied by
the integer condition on the full phase torus. Finally
\(\max(\|\theta-\theta'\|,\|\theta+\theta'\|)\) lies between half
of \(\|\theta\|+\|\theta'\|\) and that sum. In particular a radial
angular displacement at \(\chi_*\) is seen only to second order.

At a character \(\chi_0\) not fixed by inversion, the measurement
vectors with \(\chi_0(v)\notin\{1,-1\}\) span \(L\otimes\mathbb R\).
Otherwise choose a nonzero real angular vector h vanishing on all
those vectors, and compare \(\chi_0 e^{ith}\) and \(\chi_0 e^{-ith}\).
The nonreal measured values do not change. At every real measured
value cosine is unchanged by reversing t. For small nonzero t
these characters are different, and they are not inverses since
their product is \(\chi_0^2\ne1\). This contradicts separation.
Choose a real basis from the nonreal measurements. Each selected
cosine is locally invertible in its angle with nonzero derivative,
and the resulting linear evaluations have full rank. This gives
a Lipschitz inverse in a local angular chart, with inversion
handled by the two disjoint charts at \(\chi_0,\chi_0^{-1}\).
The zero-dimensional phase torus needs no local statement.

### An arbitrary comparator, including extra frequencies

Put \(b_n=\int e^{inx}\,d\nu(x)\) and
\(\varepsilon=\|D_k(\mu)-D_k(\nu)\|_{\rm TV}\).
The bound after (4) gives, for every integer n,
\(\big||c_n|^2-|b_n|^2\big|\le 2\varepsilon\). Thus the magnitude
error on A is \(O_\eta(\varepsilon)\), and every unrepresented
frequency has \(|b_n|\le\sqrt{2\varepsilon}\). For
\(\varepsilon<\eta^2/4\), all in-band amplitudes of \(\nu\) are
bounded below by \(\eta/2\). Normalize the Fourier tests realizing
the finitely many vectors in \(R_k\) by their respective amplitude
products. Since each degree is at most k, another application of
the bound after (4) gives \(\delta\le C_{k,\eta}\varepsilon\) for
the normalized comparison; this does not use any out-of-band
coefficient. Apply (9), conjugating the comparator if needed.

To align in-band coefficients, let \(w\) be the circle character
of \(\mathbb Z^m\) measuring the ratio between the two phase lists
after that possible reflection. Choose a rotation removing its
value on the Bézout section e of §1. The remaining phase ratio
at coordinate j is exactly \(w(e_j^{\rm std}-(a_j/g)e)\), where
\(e_j^{\rm std}\) is the j-th standard basis vector. This lattice
vector is a fixed integer combination of the basis used in (9).
Consequently, after a single isometry all in-band coefficient
errors are \(O_{A,k,\eta}(\sqrt\varepsilon)\). The already obtained
out-of-band bound is preserved by that isometry. The case
\(L=0\) has the same conclusion since there are no phase constraints.
If \(\varepsilon\ge\eta^2/4\), use the trivial diameter bound instead.

On the circle a uniform bound \(\rho\) on **all** Fourier coefficient
differences of two probability laws implies \(W_1\le C\rho\).
A chord-1-Lipschitz test is also 1-Lipschitz for arc length,
so its periodic weak derivative has \(L^2\)-norm at most one for
normalized Haar measure. By Parseval and Cauchy–Schwarz its nonzero
Fourier coefficients have sum of absolute values at most
\((\sum_{n\ne0}n^{-2})^{1/2}\). The Fourier series therefore
converges absolutely and uniformly to the test (equality follows
from uniqueness of Fourier coefficients). Integrating against the
signed measure of mass zero and using Kantorovich–Rubinstein
duality proves the assertion and hence (3).

For sharpness, take any positive trigonometric density \(f\)
with minimum strictly positive. Fix \(B>(k-1)\max A\) also outside
A, and let \(\nu_s\) have density \(f+s\cos(Bx)\) for small real s.
In the rotation average of the difference between the two product
densities the entire term linear in s vanishes. A Fourier mode
\(\pm B\) cannot balance \(k-1\) modes from the old support and
zero. All higher terms have \(L^1\)-norm \(O_{f,k}(s^2)\), by the
finite product expansion; reflection averaging does not increase
that norm. Pushing forward to distance matrices yields
\(\|D_k(\mu)-D_k(\nu_s)\|_{\rm TV}=O(s^2)\).
On the other hand every translate or reflection of \(\nu_s\)
has Fourier coefficient at B of magnitude \(|s|/2\), and \(c_B=0\).
The real and imaginary Fourier tests, or their suitable real
linear combination, are at most \(\pi B/2\)-Lipschitz for chord
distance (arc length is at most \(\pi/2\) times chord). Thus the
distance modulo isometries is at least \(|s|/(\pi B)\).
No larger inverse exponent can hold, even from a non-symmetric
reference and with arbitrary competitors that are themselves
strictly positive trigonometric densities.

There is also in-band sharpness at the reflection-fixed phases if
\(\operatorname{rank}L>0\) and \(2\sum r_j<1\). Choose a reflection
representative with real coefficients (a character fixed under
inversion is represented this way by the direct sum in §1),
and make an angular perturbation of a nonzero lattice direction.
Reflection takes parameter t to \(-t\), so the averaged product
density has zero linear term and its law changes by \(O(t^2)\).
Meanwhile a fixed nonzero relation phase changes by order \(|t|\);
on fixed positive radii its change is bounded by a fixed multiple
of the maximum in-band coefficient change after any isometry.
Fourier tests as above bound that change by a multiple of \(W_1\).
This gives the square-root obstruction even without introducing
new frequencies at these symmetric phases.

## 4. An exact family with nearly double reflection cost

Let \(s\ge2\), take pairwise coprime integers \(d_i\ge2\)
for \(1\le i\le s\), put \(P=\prod_i d_i\), and consider the
\(s+1\) positive frequencies
\[
               P,\quad P/d_1,\ \ldots,\ P/d_s .
\]
Using their indicated coordinate order, reduction of the balance
relation modulo \(d_i\) forces the i-th coefficient after the first
to be divisible by \(d_i\). It follows that L has the basis
\(v_i=(1,0,\ldots,-d_i,\ldots,0)\), with
\[
 \tag{11} \Big\|\sum_i t_i v_i\Big\|_1
           =\Big|\sum_i t_i\Big|+\sum_i d_i|t_i|.
\]
No nonzero coefficient \(t_i\) can occur before order \(d_i+1\):
if it is the only one this is immediate; otherwise the contribution
of another coordinate is at least two. At \(d_i+1\) the generator
itself occurs. The oriented order is therefore \(\max_i(d_i+1)\).

At cutoff k put \(I=\{i:d_i+1\le k\}\). Write \(\theta_i\) for the
phase on \(v_i\), and \(J=\{i\in I:\sin\theta_i\ne0\}\).
All measured cosines of the single phases for i in I are known;
the other phases are completely free. In the graph on J join i
to j exactly when \(d_i+d_j\le k\). On such an edge \(v_i-v_j\)
occurs, with that exact cost by (11). Its cosine and those of the
two single phases give \(\sin\theta_i\sin\theta_j\), forcing a
common relative sign. Conversely any measured relation has all
its nonreal coordinates in one component of this graph: every
pair of coordinates in its support has cost at least \(d_i+d_j\)
by (11). Flipping the signs of all nonreal phases in that
component conjugates that relation's phase factor, while its
other apparent factors from real phases are real signs.
It changes no measured cosine. Therefore this graph gives all
ambiguities, including non-generic phases. If \(J\ne\varnothing\)
and has \(b\) connected components, the quotient fibre consists
of \(2^{b-1}\) disjoint \((s-|I|)\)-dimensional tori. When J is
empty it is a single copy of the remaining torus modulo inversion.
These geometric assertions are for the phase torus, or for fixed
small radii admitting all phases.

The exact universal reflection order is the sum of the two
largest \(d_i\)'s. At this order all phases are measured and the
graph is complete. Below it either a phase is unmeasured or one
can take only the two largest coordinates nonreal, giving two
unconnected orientations. For generic phases all coordinates
are nonreal; the graph is then connected exactly at
\(\min_i d_i+\max_i d_i\), since every vertex is connected to
the smallest one at this cutoff and the largest vertex has no
edge before it. Thus the generic and universal orders can differ
by an unbounded amount even after phases are fully observed up to
sign, for example with \((d_1,d_2,d_3)=(2,n,n+2)\) for odd \(n\ge3\). Taking \(s=2\) with \(d_1=n,d_2=n+1\) gives respectively
\(n+2\) and \(2n+1\) for the oriented and universal reflection
orders. For positive densities this proves asymptotic sharpness
of the universal factor 2 in (2), with just three positive modes.

## 5. Consecutive nonzero frequencies: four is exact

Suppose the nonzero positive frequencies are \(1,\ldots,M\)
for finite \(M\ge3\), or **every** positive integer.
For each \(j\ge2\) in the range define the relation
\[
                 v_j=e_1+e_{j-1}-e_j .
\]
For finite M these form an integer basis of the relation lattice:
after fixing mode 1, evaluation on them recovers the other
coordinates successively; equivalently their entries in columns
\(2,\ldots,M\) form a unimodular triangular matrix.
Their norm is three. For any distinct i,j their difference has
norm at most four, because the summand \(e_1\) is common and
cancels even when one index is 2. Thus the fourth distance law
gives all single cosines and all pairwise sine products by the
identity used in §4. Those data give all phase evaluations on
the basis up to one simultaneous inversion, even if some or
all are real. For an infinite sequence the same pair argument
on all indices chooses one common sign (choose any nonreal
index if one exists); then the recursion recovers every
Fourier coefficient after a single rotation. No assumptions
on density, decay or moments of the measure are needed here.
Power-spectrum equality already gives identical support and
radii for the arbitrary exact comparator. The small finite
cases are \(M=1\), needing only order two to recover its varying
magnitude, and \(M=2\), needing order three.

For comparison, on a consecutive finite support with \(M\ge4\)
the cubic table is already generically separating, as known from
[EK]. This also follows from (7): the cubic relation
\(e_2+e_{j-2}-e_j=-v_2+v_{j-1}+v_j\) for \(j\ge4\)
ties the three corresponding basis vectors in a matroid circuit.
Starting with \(j=4\), these circuits connect every basis
vector, and every additional measured nonzero vector belongs to
a circuit with some of those basis vectors. Thus \(M_3=L\) and
\(b=1\). For \(M=3\), only \(v_2,v_3\) are measured up to sign,
hence (7) gives two generic classes, the list size in [EK,
Example 3.12].

Here is a universal cubic obstruction for all the other consecutive
supports, including the infinite one. Choose irrational
\(\alpha\in(1/3,1/2)\) and put \(p_j=\lfloor j\alpha\rfloor\),
\(q_j=\lceil j\alpha\rceil=p_j+1\) for \(j\ge1\). For positive a,b
the defects \(p_{a+b}-p_a-p_b\) and \(q_{a+b}-q_a-q_b\) are respectively
either 0 and \(-1\), or 1 and 0. For real \(\lambda,\omega\)
not divisible by \(2\pi\), choose two phase lists
\[
 \tag{12} z_j=e^{i(\lambda p_j+\omega q_j)/2},
 \qquad z'_j=e^{i(-\lambda p_j+\omega q_j)/2}.
\]
The ratio and product are the unit phases associated with
\(\lambda p\) and \(\omega q\). At a cubic relation
\(e_a+e_b-e_{a+b}\), at least one of ratio or product is 1 by
the defects. These are all possible nontrivial relations of
length at most three for distinct positive frequencies.
Hence the entire third distance laws coincide. The
relation \(e_1+e_2-e_3\) has nontrivial ratio and
\(2e_1-e_2\) has nontrivial product. These two witnesses rule
out both a rotation and a reflected rotation.
The magnitudes may be fixed positive with \(2\sum r_j<1\),
including exponentially decaying magnitudes for the infinite
example, giving strictly positive densities. This is a
discrete restriction of the classical floor/floor-plus-one
alternative-Cauchy pair [Ru, Eq. (10)], not a counterexample
to the generic band-limited bispectrum [EK]. It proves the
claimed exact worst-case order four among consecutive supports.

## 6. Scope

The Haar moment identity and the degree-two/three Fourier
calculations are standard [BBK, EK]. [EK, Theorem 3.2 and
Example 3.12] treat the continuous orthogonal action on a
consecutive finite list at degree three, with a generic conclusion
and the exceptional three-mode list size. Their signed bispectrum
constraints motivate the question here. The subgroup criterion and
fibre formula use arbitrary missing frequencies and all phases.
The oriented lattice-generation implication is an instance of the
standard diagonalizable separating monomial theory [D]; the
reflection criterion is about **two** proper subgroups, and the loss
can occur after oriented separation is complete. [R] treats general
multiplicative invariants but does not give the present short-character
criterion. [BCE, EM] provide the real-linear complement property and
product-of-signed-differences stability principle, not the
modular/integer character criterion or the arbitrary-comparator
Wasserstein bound. [FP, Ru] are predecessors of the alternative
Cauchy floor pair, not results on circular distance matrices.

This is exact separation of circular laws and deterministic stability
in terms of discrepancies of their laws. The exponent does not assert
a finite-sample statistical rate or a polynomial-time algorithm for
finding a separating relation list. The metric is the chord metric
of the fixed circle, not an arbitrary two-dimensional support, and
the constants in (3) are not uniform over a closing Fourier-amplitude
gap or over unbounded frequencies.
