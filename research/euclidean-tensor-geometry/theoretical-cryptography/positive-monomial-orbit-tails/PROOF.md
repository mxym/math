# Exact algebraic tails versus isolated hits of positive monomial orbits

We compare three observation problems in the same elementary
model. For \(B\in\operatorname{Mat}_s(\mathbb Z)\) let
\[
 \Phi_B(x)_i=\prod_{j=1}^s x_j^{B_{ij}},
   \qquad x(n)=\Phi_B^n(x),\quad x_i\in\mathbb Q_{>0}.
\]
This defines a map of the algebraic torus
\((\mathbb C^\times)^s\), even if some exponents are negative
or \(B\) is singular. The difficult reachability result below
already holds when every \(B_{ij}\ge1\) and every \(x_i\) is
either \(1/2\) or \(1/4\). When \(B\) is nonnegative with row
sums at least two and \(x_i\in(0,1)\), it is an ordinary
contracting positive monomial map in the open cube.

**Theorem A (two exact observation problems).**
1. Given a positive rational target vector, exact
   point-to-point hitting \(x(n)=y\) is decidable in
   deterministic polynomial bit time.
2. Given one Laurent character \(u\in\mathbb Z^s\) and
   positive rational \(c\), the existence of any
   \(n\ge0\) with \(x(n)^u=c\) is polynomial-time many-one
   equivalent to the integer Skolem problem. Hardness
   still holds with strictly positive \(B\), the two
   fixed allowed initial values above, and the target
   just equality of two specified coordinates.

The Skolem equivalence is a boundary result, not a
decision procedure or a claim of undecidability.
The standard exact linear Orbit algorithm and the
standard linear description of Skolem are ingredients;
the below reductions use no integer factoring.

**Theorem B (tail geometry).** Let \(T=B^{\mathsf T}\).
One can compute a positive period \(P\) in polynomial
binary length and explicit saturated character lattices
\(L_a\), \(0\le a<P\), so each progression
\(x(s+a+Pt)\) lies in its character coset \(C_a\).
Every **infinite** subsequence of that progression
is Zariski dense in \(C_a\). The distinct cosets are
the equal-dimensional components of the tail closure
and form one cycle under \(\Phi_B\).
Add the finitely many initial points \(x(0),\ldots,x(s-1)\)
to get the full orbit closure inside the torus.
In particular, infinitely many hits of an effectively
specified Laurent polynomial hypersurface are decidable:
test whether it contains any \(C_a\).
The statement about exact single-fibre hits in Theorem A
is not made easier by deciding this tail problem.

For fixed \(s\), the entire list of tail cosets, with
basis-binomial ideals and rational constants in compact
power form, and the compact initial points can be
computed in deterministic polynomial bit time. Uniformly
in \(s\), a specified binary-indexed \(C_a\), its gauge
exponent vectors, and the exact length of the cycle of
distinct components can be computed in deterministic
polynomial bit time. This does not expand huge powers
or list all components in polynomial time.
Giving all components explicitly can require
superpolynomial output even for entries \(B_{ij}\in\{1,2\}\)
and strictly contracting positive initial points.
Theorem C in Section 5 gives the sharp NP-complete
boundary for infinitely many hits of one specified
character equality when its residue is not supplied.

## 1. Gcd-free valuations and the linear reductions

A finite list of positive rational numbers can be
represented as products of powers of pairwise
coprime integers \(q_j>1\) in deterministic
polynomial bit time, without prime factoring.
Start with all its positive numerators and
denominators, omitting 1 and merging equals.
While two distinct listed bases \(a,b\) have
\(g=\gcd(a,b)>1\), replace them by
\(g,a/g,b/g\), again omitting 1 and merging equals.
Update the exponent representations of all
original integers using \(a=g(a/g)\) and
\(b=g(b/g)\). The product of the distinct current
bases decreases by at least a factor \(g\ge2\)
at each split, including when one base divides
another. Thus there are at most the initial
sum of bit lengths many splits.
Each intermediate nonnegative exponent in an
integer representation is bounded by the binary
logarithm of that original integer, since bases
are at least 2. All gcd and representation
updates therefore have polynomial bit size.
Subtract numerator and denominator exponent
vectors at the end. Distinct pairwise-coprime
bases are multiplicatively independent, whether
or not the bases are prime.

Let \(W\) be the matrix with one row per
basis \(q_j\), and column \(i\) the exponent
vector of \(x_i\). Then
\[
                       x(n)^u=\prod_j q_j^{(WT^n u)_j}.            \tag{1}
\]
For point-to-point hitting, include the target
coordinates when finding the gcd-free representation.
Let \(V_j\) and \(Y_j\) be the column vectors
of exponents across all coordinates for a given
basis \(q_j\) in the start and target respectively.
Equality of the points is precisely
\(B^n V_j=Y_j\) for every \(j\).
Stack the vectors and take the corresponding
block diagonal direct sum of the \(B\)'s.
This is the classical rational linear Orbit
Problem, solvable in polynomial time by
Kannan–Lipton. Empty gcd-free data just mean
that all coordinates involved are 1.

For one character equation, include \(c\) in
the representation and let \(c_j\) be its
exponents. The target is all the equations
\(u^{\mathsf T}B^n V_j-c_j=0\).
Put \(\widetilde B=\operatorname{diag}(B,1)\),
\(\widetilde u=(u,1)\), and
\(\widetilde V_j=(V_j,-c_j)\).
Their squared sum is one integer linear
recurrence:
\[
 h_n=(\widetilde u\otimes\widetilde u)^{\mathsf T}
       (\widetilde B\otimes\widetilde B)^n
                       \sum_j\widetilde V_j\otimes\widetilde V_j .
\]
It is zero exactly when all target equations hold,
because each term is an integer square.
The empty sum is zero. Cayley–Hamilton and
polynomial-time integer matrix arithmetic give
the corresponding recurrence and enough initial
terms in polynomial bit time, with state dimension
\((s+1)^2\). Thus one character hit reduces
many-one to the integer Skolem problem.

In the other direction write an arbitrary integer
linear recurrence in matrix form
\(h_n=\ell^{\mathsf T} A^n v\) with integer \(A,\ell,v\)
by a companion representation. With \(d\) the size
of \(A\) put
\[
 C=\begin{pmatrix}A&v&0\\0&0&0\\\ell^{\mathsf T}&1&0\end{pmatrix},
       \qquad \Delta=e_{d+1}+e_{d+2}.
\]
The last coordinate of \(C^n\Delta\) is 1 at
\(n=0,1\) and is \(h_{n-2}\) thereafter:
\(C\Delta=(v,0,1)\), and each next application
performs the recurrence update and reads out
the preceding state. Write \(C=C^+-C^-\)
entrywise with nonnegative parts and let \(J\)
be the all-ones matrix of its size. Define
\[
 B=\begin{pmatrix}C^++J&C^-+J\\C^-+J&C^++J\end{pmatrix}.
\]
It is strictly positive. Under this matrix a
paired state difference evolves by \(C\), since
both common \(J\) terms cancel. Start the monomial
map at coordinates with exponents
\((\mathbf1+\Delta,\mathbf1)\) in the common base
\(1/2\). All coordinates are written literally
as \(1/2\) or \(1/4\), not as enormous disguised
rational numbers. Equality of the last coordinate
in each half holds at exactly the shifted zero
times of \(h_n\). The constructed dimensions and
entries are polynomial in the binary recurrence
input. This is the stronger positive reduction
in Theorem A. It uses no nonsingularity promise.
As an illustration independent of decidability,
\(h_n=n-2^L\) already gives a first isolated hit
at time \(2^L+2\) in inputs of bit length \(O(L)\).

## 2. The exact consecutive-tail lattices

Discard the first \(s\) times. This kills any
nilpotent Jordan blocks of \(T\); its image at
the \(s\)-th power is the stable rational image.
Let \(P\) kill all root-of-unity quotients of
nonzero eigenvalues of \(T\), counting the
constant root 1 as an additional eigenvalue
for this purpose. The concrete universal choice
\[
                         P=\operatorname{lcm}(1,\ldots,2s^4)       \tag{2}
\]
works. Indeed each eigenvalue has degree at
most \(s\), a quotient of two has degree at
most \(s^2\), and a primitive \(m\)-th root
has degree \(\varphi(m)\ge\sqrt{m/2}\).
For the last elementary bound, the ratio
\(\varphi(p^j)^2/p^j=p^{j-2}(p-1)^2\) is at
least one for all prime powers except 2, when
it is \(1/2\). Multiplicativity proves it.
Choosing (2) needs neither factoring
characteristic polynomials nor testing
relations among their algebraic roots.
Its binary length and computation time are
polynomial in \(s\), although the number
of its residue classes may be very large.

There is also a deterministic polynomial-bit
way to choose the exact least common multiple
of the orders actually present. Let \(p(Y)\)
be the monic squarefree polynomial whose roots
are 1 and the distinct nonzero eigenvalues of
\(T\). Obtain it by removing the power of \(Y\)
from the characteristic polynomial, adjoining
\(Y-1\), and using a gcd with the derivative.
Then
\[
                  \operatorname{Res}_Y(p(Y),p(ZY))
\]
is nonzero and its roots in \(Z\) are exactly
the quotients of two listed eigenvalues.
For each \(m\le2s^4\), test divisibility by the
\(m\)-th cyclotomic polynomial over \(\mathbb Q\).
Exactly the observed torsion orders pass, by
irreducibility. All the indices and polynomial
degrees in this computation are polynomial in
\(s\), and the coefficient heights are
polynomial by the determinant bounds on the
characteristic polynomial and resultant.
Cyclotomic polynomials up to the fixed degree
bound can be formed by the ordinary divisibility
recursion on \(Z^m-1\).
One may use this usually smaller period in all
that follows; (2) is always a safe bound.

For \(0\le a<P\) set
\[
 L_a=\{u\in\mathbb Z^s:\ WT^{s+a+Pt}u
                    \text{ is constant for all }t\ge0\}.
\]
By Cayley–Hamilton for \(T^P\), it is exactly
the integer kernel of the stacked matrix
\[
         M_a=\begin{bmatrix}
              WT^{s+a+jP}(T^P-I)
                         \end{bmatrix}_{j=0}^{s-1}.               \tag{3}
\]
To see this, the consecutive differences have
the displayed form, for all \(j=t\).
Once the first \(s\) of these differences vanish,
the scalar coordinate recurrences for \(T^P\)
force every subsequent difference to vanish.
The lattice is saturated, since it is an
integer kernel in a rational vector space.
For \(u\in L_a\) define the normalized
constant
\[
                     c_a(u)=\prod_j q_j^{(WT^{s+a}u)_j}.
\]
It is rational and is written compactly as
powers of the \(q_j\)'s if necessary. The equations \(X^u=c_a(u)\) for a
basis of \(L_a\) cut out the translate \(C_a\)
of a connected torus through \(x(s+a)\);
saturation makes a basis of \(L_a\) extend
unimodularly. Hence these basis binomials are
the entire Laurent ideal of \(C_a\).
By construction it contains the respective
orbit progression.

We show it contains nothing algebraically
extraneous, even when a subsequence of just
infinitely many times is observed.
For a Laurent polynomial vanishing on such
a subsequence, group its terms by exponent
classes modulo \(L_a\). Within each group
all monomial ratios are the fixed nonzero
\(c_a(u)\)'s. Delete groups whose net coefficient
is zero. If terms remain, there cannot be only
one, since its monomial and coefficient are
nonzero. At each observed zero there is a
minimal vanishing subsum of at least two terms.
There are finitely many supports for such a
subsum; fix one that occurs infinitely often.
Dividing by one of its terms gives a
nondegenerate linear equation in ratios of
values from the fixed finitely generated
multiplicative group \(\langle q_j\rangle\).
The \(S\)-unit theorem of Evertse, Schlickewei
and Schmidt gives only finitely many such
solution tuples. It applies over \(\mathbb C\),
an algebraically closed field of characteristic
zero, to this finite-rank group and fixed
nonzero complex coefficients. The vanishing
subsum is minimal, so no proper nonempty
subsum of the left side after division is zero.
A single remaining left term can also be
handled directly. Therefore some ratio of
two different exponent classes is fixed for
infinitely many progression times.

By multiplicative independence of the \(q_j\)'s,
each entry of \(WT^{s+a+Pt}(u-v)\) then takes
one fixed integer value infinitely often.
On this progression each scalar sequence
minus that constant is a linear recurrence
whose distinct nonzero characteristic roots
have no root-of-unity quotients. Indeed the
sampling raises them to \(P\), collapsing all
such collisions, and the additional constant
root 1 was included in the choice of \(P\).
There is no zero-root transient after the
discarded \(s\) times. By Skolem–Mahler–Lech,
an infinite zero set contains an infinite
arithmetic progression. Restriction to any
such progression preserves distinct root
powers, so independence of exponential
polynomials makes the recurrence identically
zero. Consequently the whole vector is
constant, contrary to \(u-v\notin L_a\).
Thus all original terms cancel within their
groups, which is exactly membership in the
basis-binomial ideal of \(C_a\). This proves the
density claim for every infinite subset.

For clarity the independence of exponential
polynomials just used follows, for distinct
nonzero roots \(\lambda\), by the uniqueness
of the primary decomposition for the time
shift: the polynomial-in-\(t\) sequences
times \(\lambda^t\) lie in the generalized
\(\lambda\)-eigenspaces, with disjoint primary
factors. Taking a progression replaces each
root by its step power and composes its
polynomial with a nonconstant affine map, so
zero on the progression forces every original
coefficient polynomial to be zero.

The infinite tail lives in the image torus
\(\Phi_B^s((\mathbb C^\times)^s)\).
The restriction of \(\Phi_B\) to that subtorus
is a surjective isogeny, because its rational
rank has stabilized. It sends \(C_a\)
onto the next coset \(C_{a+1\bmod P}\):
the image of a torus coset under a monomial
map is closed and is a coset, and the image
of the underlying tail sequence is dense in
the corresponding next coset just proved.
At the wraparound one may lose the first
point of that progression, with no effect on
density. The isogeny preserves dimensions,
so the distinct cosets of this single
cycle are its actual irreducible components.
The first \(s\) points may add isolated
components; if desired, test against the
finite basis-binomial lists to discard
redundant points.

It follows that a Laurent polynomial vanishes
at infinitely many time indices exactly when
some \(C_a\) is contained in its zero set.
For effective rational or algebraic polynomial
coefficients this is tested by grouping the
finitely many exponents modulo the lattice
and adding their exact specialized gauge
coefficients on each class. One can use exact
field arithmetic, without a uniform polynomial
bound for expanding all these rational powers.
For fixed \(s\), the bound (2) is a constant, so all matrices
(3) have directly polynomial bit length.
Computing their integer kernels by Smith or
Hermite form, and storing the rational constants
as products of powers in binary, gives the
deterministic fixed-dimension output claimed.
The same reasoning gives a finite deterministic
algorithm for variable \(s\), without any
polynomial bound for listing all classes.

## 3. Small rational row reductions and a modular shortcut

Here we show that an individual \(C_a\) in the
previous theorem can be obtained efficiently
even when the numeric period in (2) is huge.
Write \(L\ge2\) for a binary entry-length bound
on \(T,W\). The matrix in (3) is integral,
but expanding its powers can take exponentially
more bits than the input. Nevertheless its
**canonical rational reduced row echelon form**
has polynomial bit size, independent of the
numeric values of \(P\) and \(a\).

For the proof of this size claim only, work
over a splitting field of \(T\).
For a nonzero eigenvalue \(\lambda\), let
\(\Pi_\lambda\) project onto its generalized
eigenspace, and let \(N_\lambda=T/\lambda-I\)
on that space, nilpotent there.
Group nonzero eigenvalues into clusters of
root-of-unity quotients. For each cluster
choose a representative \(\lambda_0\) and
write \(\zeta_\lambda=\lambda/\lambda_0\).
On progression times \(s+a+Pt\), its contribution
to the vector in the definition of \(L_a\) is
\[
 (\lambda_0^P)^t\lambda_0^{s+a}
    \sum_{h=0}^{s-1}\binom{s+a+Pt}{h}
        \sum_{\lambda\ {\rm in\ cluster}}
               \zeta_\lambda^{s+a} W N_\lambda^h\Pi_\lambda u.    \tag{4}
\]
This is the ordinary power formula for each
generalized eigenblock; all root-of-unity
factors to \(Pt\) are one. The zero block
is gone. Distinct clusters in (4) have
distinct \(\lambda_0^P\), so their exponential
polynomials are independent. The binomials
in \(t\) have degrees \(h\) with nonzero
leading coefficient, and form a polynomial
basis of the indicated degrees. Thus for
a cluster with \(\lambda_0^P\ne1\) require
every inner vector in (4) to vanish;
for the single cluster with \(\lambda_0^P=1\)
omit only the requirement at \(h=0\).
This gives an algebraic matrix with precisely
the same kernel over \(\overline{\mathbb Q}\)
as the rational matrix (3). In particular
their row spaces agree over that field.
Large common eigenvalue powers are absent
from the new equations, and the remaining
\(\zeta_\lambda^{s+a}\) have height zero.

We give some height details to make the
polynomial size assertion uniform in dimension.
An eigenvalue is an algebraic integer, every
conjugate is bounded by \(s\|T\|_{\max}\) in
absolute value and \(h(\lambda)\le\log(1+s\|T\|_{\max})\).
Nonzero reciprocals have the same height;
inverses of nonzero differences likewise
have height at most the sum of two root
heights plus \(\log 2\).
A projective formula avoiding large field
degrees is the following. Include zero in
the list of distinct roots if it is an
eigenvalue. For any nonzero \(\lambda\) set
\[
 d_\lambda(X)=\prod_{\beta\ne\lambda}
        \left(\frac{X-\beta}{\lambda-\beta}\right)^s,\qquad
 q_\lambda(X)=
 \left[\prod_{\beta\ne\lambda}
        \left(1+\frac{X-\lambda}{\lambda-\beta}\right)^{-s}
                    \right]_{\mathrm{degree}<s\ \mathrm{in}\ X-\lambda}.
\]
Then \(d_\lambda q_\lambda\) is 1 modulo
\((X-\lambda)^s\) and 0 modulo every other
\((X-\beta)^s\). Consequently
\(\Pi_\lambda=d_\lambda(T)q_\lambda(T)\).
These formulas use only the truncated
binomial coefficients and operations on
roots, their small-height inverses and
the integer entries of \(T\). There is no
algorithmic need to build their splitting field.

Explicitly regarding each entry of (4)'s
inner coefficient matrix as an integer
polynomial in these atoms, one may bound
its degree by \(20(s+1)^3\) and its base-two
logarithmic coefficient \(\ell^1\) norm by
\(20(s+1)^4\).
These crude bounds can be read from
the at most \(s(s-1)\) linear matrix
factors for \(d_\lambda(T)\), the total
truncation order \(s-1\) for \(q_\lambda(T)\)
whose binomial coefficients are at most
\(2^{2s}\), and at most \(s\) further
matrix factors for \(N_\lambda^h\).
A matrix multiplication of \(s\times s\)
factors contributes at most a factor \(s\)
per multiplication to the coefficient norm
using the maximum-entry norm; each
formal linear factor has at most two terms.
There are \(O(s^2)\) nonconstant
atoms in a given entry: the \(T\) entries,
one row of \(W\), roots and their
reciprocals or difference inverses, and
at most \(s\) roots of unity of height zero. The total
atom count is bounded by \(4(s+1)^2\),
and the base-two logarithmic height
\(h_2\) of each atom is at most
\(3(L+s+1)\).
For any such polynomial \(Q\), the
place-by-place triangle bound and the
product formula give
\[
     h_2(Q(a_1,\ldots,a_m))
       \le \log_2\|Q\|_1+\deg(Q)\sum_i h_2(a_i).
\]
So every entry has \(h_2\) at most
\(260(s+1)^5(L+s+1)\), without any
dependence on \(P\) or \(a\).
The same kind of local determinant bound
has base-two logarithm \(\log_2(s!)\) plus the sum of
the at most \(s^2\) entry heights.
Take independent rows of the algebraic
matrix and a pivot minor. Reduced row
echelon entries are ratios of such minors.
They are known rational, since the same
row space comes from (3). Therefore
each numerator and positive denominator
in lowest terms is bounded by \(2^H\)
with, for example, \(H=1000(s+1)^7(L+s+1)\).
This is deliberately a loose bound.

Now let \(B_0\) be an upper bound on
\(\log_2|\Delta|\) for every nonzero
square minor \(\Delta\) of size at most
\(s\) in (3). This upper bound is computed
in binary without constructing the matrix.
For instance with the above binary entry
length \(L\), matrix multiplication and
the determinant expansion give
\[
 B_0=10(s+2)^3(P+1)(L+s+2)
\]
as a crude such bound. Its numeric size
may be exponential, but its bit length
is polynomial. Indeed the exponents
used in (3) are at most \(s+(s+1)P\),
and the maximum norm of \(T^e\) is at
most \((s\,2^L)^e\).
For a matrix of positive rank, fix in
the argument a nonzero maximal-rank
minor on its rational pivot columns.
All but at most \(B_0\) primes avoid
its divisors. Over any such prime, those
columns remain independent. Every
nonpivot column is the same rational
linear combination of the eligible
preceding pivot columns, with coefficients
whose denominators divide the chosen
minor, by Cramer's rule on its rows.
Thus the lexicographic pivot pattern
and the whole reduced row echelon form
are preserved under reduction. If the
matrix is zero there is no exceptional
prime.

Sample a prime uniformly from a dyadic
interval of sufficiently large numbers
all exceeding \(2^{2H+2}\). For any desired
failure bound \(2^{-k}\), choose its binary
length polynomial in \(H,\log(B_0+1),k\)
so the interval contains more than
\(B_0\,2^k\) primes. The ordinary lower bound
of order \(X/\log X\) for the number of primes
in \([X,2X]\) for large \(X\) suffices;
absolute constants can be fixed in advance.
Sampling uniform integers in the interval
and testing primality exactly has expected
polynomial bit time and gives the uniform
prime distribution. With probability at
least \(1-2^{-k}\) the chosen prime is good.

Compute the entries of (3) modulo that prime
by binary matrix powering, which takes time
polynomial in \(\log P,s,L,k\), and perform
finite-field row reduction. Recover each
true rational row-reduced entry by rational
reconstruction with bounds \(2^H\).
The prime bound gives uniqueness, since
the difference of two candidate cross
products has absolute value less than the
prime. Extended Euclidean rational
reconstruction computes the answer in
polynomial bit time. On a good prime the
reconstruction yields the exact rational
row space, hence the exact saturated
integer kernel by polynomial-bit normal
forms. On an exceptional prime the
algorithm may fail or return an incorrect
kernel; this is a Monte Carlo statement,
not a certificate that a deterministic
calculation is now available.
Gauges use the compact expression
\(x^{T^{s+a}u}\) for a basis element,
rather than evaluating a rational number
of exponential written size. The expression
is a power-of-matrix circuit with a binary
exponent and the displayed fixed base \(x\).
This is an optional randomized shortcut for the
lattice only. Section 4 gives a deterministic algorithm
also producing exact gauge exponent vectors.

## 4. Deterministic rational kernels from pairwise conjugates

We give a reusable way to remove the randomness in Section 3.
The exact linear-algebra problem is a rational identity,
not a sign test for a sum of real algebraic numbers. This
permits simultaneous conjugation followed by averaging a
positive quadratic quantity. The identity problem below
already follows from Combot's polynomial-time algorithm for
rational linear relations between the roots of a polynomial:
form the squarefree product of all displayed minimal polynomials,
express the entries using formal coefficients on these distinct
roots, and impose that each row's coefficient vector be in
Combot's relation space. We include a different self-contained
algorithmic reduction using pairwise Hermitian averages, rather
than his exact conditional trace maps. The rational-relations
complexity statement itself is not a novelty claim.

**Pairwise Gram lemma.** Let \(R\) be a rectangular complex matrix.
Each entry is given as an explicit sum of algebraic numbers,
each separately encoded by its primitive minimal polynomial
over \(\mathbb Z\) and an isolating disk (or equivalent certified
complex-root encoding). Then the rational vector space
\[
                     \{u\in\mathbb Q^s:Ru=0\}
\]
has an exact deterministic polynomial-bit-time algorithm in
the total length of these presentations and the matrix dimensions.
The output may equivalently be the rational reduced row echelon
matrix whose kernel this is. In particular, the lemma gives
zero testing of an explicitly listed sum of algebraic numbers
without constructing its minimal polynomial. It makes no
assertion about the sign of a nonzero sum, the complex kernel
when it is not defined over \(\mathbb Q\), or sums presented
by a general arithmetic circuit.

**One conceptual Gram matrix.** Take any common finite Galois
extension \(E/\mathbb Q\) containing all the atoms, for example
the compositum of the splitting fields of their listed minimal
polynomials. Put \(D=[E:\mathbb Q]\) and form the real symmetric
positive semidefinite matrix
\[
 G_{ij}=\frac1D\sum_{\sigma\in\operatorname{Gal}(E/\mathbb Q)}
             \sum_\ell
                     \overline{\sigma(R_{\ell i})}\,
                                \sigma(R_{\ell j}).               \tag{5}
\]
It is real because composing all \(\sigma\) with complex
conjugation permutes the sum. We do not assume its entries
are rational. Write \(S\) for the conceptual vertical stack
of the matrices \(\sigma R\) with **all** conjugates.
Then \(G=S^*S/D\).
For \(u\in\mathbb Q^s\), \(Ru=0\) is equivalent to \(Su=0\),
since \(u\) is fixed under each substitution.
The complex row space of \(S\) is Galois invariant. Its
canonical reduced row echelon matrix has entries in \(E\)
and is fixed by the whole Galois group by uniqueness, hence
is rational. It suffices to calculate this canonical matrix.

**Compute approximations, not a splitting field.** Expand the
product in (5) into pairs \(\bar a\,b\) of individual atoms.
For each pair, restrictions of the Galois group to
\(\mathbb Q(a,b)\) enumerate every complex embedding of that
small field with the same multiplicity. Its degree is at most
\(\deg(a)\deg(b)\), even when all atoms together generate an
extension of much larger degree. Thus the contribution of
this pair is the average of
\(\overline{\iota(a)}\iota(b)\) over the embeddings \(\iota\)
of that pair field. The two conjugates must come from the
**same** embedding: choosing their conjugates independently
would in general give a wrong result.

Here are finite complexity details for this step. Given
\(k\) individual algebraic inputs, for fixed \(k\), form the
tensor product of their rational quotient algebras (basis
of monomials of degree below the individual degrees), of
degree \(d\) equal to the product of the degrees. On this
algebra, the multiplication operator for
\(\theta=a_1+c a_2+\cdots+c^{k-1}a_k\) has as eigenvalues
these linear combinations on all tuples of individual
conjugates, whether or not those tuples are jointly
possible field embeddings. Choose an integer \(c\) from
\(1,\ldots,1+(k-1)\binom d2\) for which its characteristic
polynomial is squarefree. Indeed each unordered pair of
distinct tuples forbids at most \(k-1\) values, and
squarefreeness is an exact rational gcd test.
The powers \(1,\theta,\ldots,\theta^{d-1}\) give a basis
by the Vandermonde determinant on these distinct eigenvalues.
Rational linear algebra expresses every coordinate \(a_j\)
as a degree-\(<d\) polynomial in this generator in the
tensor algebra. Factor its squarefree characteristic
polynomial over \(\mathbb Q\) and select the factor for
the specified original tuple by isolating the particular
value of that linear combination. The roots of that
factor are exactly the \(\mathbb Q\)-embeddings of the
desired joint field; evaluate the coordinate polynomials
at these roots. All representations have polynomial
bit length: characteristic and basis-change coefficients
are determinants of polynomial-size rational matrices,
after polynomially many quotient multiplications on
bounded degree data. Rational polynomial factorization
uses Lenstra–Lenstra–Lovász; certified complex root
approximation uses ordinary polynomial-bit-time
root isolation/refinement (for instance Pan).
Sufficient precision for identifying the factor is
polynomial by the usual separation bound for distinct
roots of a squarefree rational polynomial of polynomial
degree and coefficient bit size. This follows also by
clearing denominators, using the nonzero integer
discriminant, and bounding all other root differences
by twice Cauchy's root bound. These are constant-arity
computations, not operations in \(E\).
There are polynomially many pairs and each has
polynomially many embeddings. Cauchy's upper root bound,
triangle inequalities and certified root approximations
therefore give the entries of \(G\) with absolute
error \(2^{-p}\) in time polynomial in the original
bit length and \(p\), for any integer \(p\ge1\).

**A polynomial precision gap.** All entries of \(S\) are
sums of polynomially many atoms of individual polynomial
coefficient height, hence have absolute logarithmic
Weil height bounded by an explicitly computable polynomial.
Indeed, with bit height base 2, each atom of input
coefficient length \(b\) has height \(\le2b+2\) by
Cauchy's bound and its primitive minimal polynomial,
and summing \(l\) terms costs at most their total
height plus \(\log_2 l\). For any \(r\le s\),
the determinant \(\delta\) of an \(r\)-row minor
of \(S\) has height at most the sum of the \(r^2\)
entry heights plus \(\log_2(r!)\), by the product
formula and the determinant expansion. Let \(H_0\)
be a computable common integer upper bound for these
minor heights. The logarithm of \(D\) is bounded by
the sum over atoms of \(\log_2((\deg a)!)\), also a
polynomial. These bounds do not require constructing \(E\).

For a set of \(r\) columns \(J\), if they are independent
in \(S\), choose a nonzero \(r\)-row minor \(\delta\)
on these columns. At least one Galois conjugate of
\(\delta\) has absolute value \(\ge2^{-H_0}\).
To see this, the average of the negative parts of its
archimedean logarithms is at most \(h_2(\delta^{-1})
=h_2(\delta)\); here we average over embeddings of the
Galois field, giving complex places their usual counts.
Every conjugate of the minor occurs as a minor of \(S\),
as the same Galois action permutes its row blocks.
Cauchy–Binet applied to \(G_{JJ}\) therefore gives
\[
        \det G_{JJ}=D^{-r}
                      \sum_I|\det S_{I,J}|^2
                    \ \ge\ D^{-r}\,2^{-2H_0}.                    \tag{6}
\]
If the columns are dependent, the determinant is exactly
zero. There is no cancellation in (6).
The exponents in this separation bound are polynomial.
Also \(\log_2(1+\max_{ij}|G_{ij}|)\) has a polynomial
upper bound from the same absolute root bounds on
each atom, the number of rows, and the number of terms,
with no factor \(D\) because of averaging.
For clarity, approximating an \(r\times r\) matrix
whose entries are bounded by \(2^U\) to entry error
\(2^{-p}\le1\) incurs determinant error at most
\(r!\,r\,(2^U+1)^{r-1}2^{-p}\) by a telescoping
product expansion. This gives a sufficient uniform
polynomial precision for deciding if any requested
principal minor is nonzero. Only \(s\) such tests
are needed: scan columns in order, adding a column
exactly when it keeps the accumulated columns
independent.

Let \(P_*\) be the resulting index set of pivot columns.
For a nonpivot column \(i\), its coordinate vector
in the independent columns of \(S\) is exactly the
solution \(c\) of \(G_{P_*,P_*}c=G_{P_*,i}\).
This follows by multiplication by \(S_{:,P_*}^*/D\)
from the exact relation in \(S\).
The solution is rational because the echelon form
is rational. Cramer's rule using independent rows of \(S\)
shows that every numerator and denominator in lowest
terms has size at most \(2^{2H_0}\); both determinants
there have height at most \(H_0\).
Consequently a sufficiently accurate approximation of
this solution recovers it by continued fractions:
two rationals of denominator at most \(2^{2H_0}\)
are at distance at least \(2^{-4H_0}\).
The needed precision is polynomial, because Cramer's
rule with the numerically obtained \(G\) has a
denominator bounded away from zero by (6); the same
telescoping bound and absolute bounds control
the ratio error. If there are no pivots the answer
is the zero row space, with no division to perform.
All other computations are polynomial rational
linear algebra or continued fractions at the stated
precision. This proves the lemma.

For (4), every term in its inner coefficient matrix
can be represented in a field of degree at most \(s^2\),
rather than the full field used in the height argument
of Section 3. Indeed \(N_\lambda\) is over
\(\mathbb Q(\lambda)\), and so is \(\Pi_\lambda\).
To compute the latter without listing the other roots
in its coefficients, let \(\chi(X)\) be the
characteristic polynomial of \(T\),
\(e_\lambda\) the multiplicity of \(\lambda\), and
\(p_\lambda(X)=\chi(X)/(X-\lambda)^{e_\lambda}\).
Then
\[
 \Pi_\lambda=p_\lambda(T)q_\lambda(T),\qquad
 q_\lambda(\lambda+U)
       =p_\lambda(\lambda+U)^{-1}\pmod{U^{e_\lambda}} .
\]
The inverse exists since \(p_\lambda(\lambda)\ne0\).
Both projection identities modulo the primary
factors of \(\chi\) follow directly. Synthetic division
and the local inverse truncated at \(e_\lambda\)
take polynomial bit time in the small field:
write the inverse as the truncated geometric series
with constant denominator \(p_\lambda(\lambda)\);
the degrees in the input coefficients and the
logarithms of coefficient magnitudes in these
expressions are polynomial, as in (4).
Building \(N_\lambda^h\) and its products involves
polynomially many powers of degree at most \(s\),
with rational denominator lengths polynomial by
the same common-denominator product bounds.
For \(\lambda,\lambda_0\) compute their pair field
by the constant-arity construction above.
Determine whether \(\lambda/\lambda_0\) is a root
of unity and its order by testing the powers up to
\(2s^4\) exactly there. This is polynomial, and
also detects whether \(\lambda_0^P=1\) by comparing
\(\lambda_0\) with 1. Reduce \(s+a\) modulo that
individual order before evaluating the root-of-unity
power. Every summand is now written in
\(\mathbb Q(\lambda,\lambda_0)\) with polynomial bit
length, and has an explicit minimal polynomial
and isolating disk, obtained via the characteristic
polynomial of multiplication by that element and
its designated approximation (squarefree part and
selection as above).
The number of summands and rows is polynomial.
We can thus apply the lemma to (4) and obtain the
exact rational row space of (3) in deterministic
polynomial bit time, followed by a saturated
integer kernel. We next extract its constants more directly.


**Exact compact constants and the least cycle length.** For any
\(u\in L_a\), (4) shows more than a short circuit for its constant.
Every nonconstant-root cluster contributes zero, and the
cluster whose \(P\)-th power is 1 contributes only its
\(h=0\) coefficient. Hence the exact integer exponent vector is
\[
          W T^{s+a}u
            =\sum_{\lambda^P=1}
                         \lambda^{s+a} W\Pi_\lambda u.          \tag{7}
\]
In particular the right side has no powers of a non-root of
unity. Compute its normalized field trace over \(\mathbb Q\).
The left side is already rational, so the trace leaves it
unchanged. By linearity and uniform restrictions of embeddings,
the trace is the sum of the normalized traces of the individual
terms over their much smaller fields \(\mathbb Q(\lambda)\).
Each such trace is just the trace of a multiplication matrix divided
by the field degree. The power \(\lambda^{s+a}\) is reduced
modulo the order of \(\lambda\) first. The finite algebraic
computations above and rational arithmetic therefore produce
the exact binary exponent vector in polynomial bit time.
Only the explicit expansion of \(\prod_j q_j^{(W T^{s+a}u)_j}\)
may still be large. This proves the individual-component part
of Theorem B with a basis of characters and binary exponents
of the original gcd-free bases, not a matrix-power circuit.

Using a common rational lattice kernel or its integer basis,
two such cosets for this orbit are equal exactly when their
lattices agree and their integer exponent vectors in (7) agree
for each vector of that common basis. Thus comparing any two
binary-indexed cosets takes deterministic polynomial bit time.
Their distinct cycle length \(\ell\) divides \(P\), and
\(C_j=C_0\) holds exactly when \(\ell\mid j\). In computing
\(\ell\), use the universal \(P\) from (2) with its prime
factorization obtained by sieving up to \(2s^4\); this involves
no factoring of a succinct arbitrary integer. Start at \(d=P\).
For each prime dividing \(d\), as long as \(C_{d/p}=C_0\),
replace \(d\) by \(d/p\). At most \(\log_2 P\) successful
comparisons are possible (and at most one failed comparison per
prime). The output is exactly \(\ell\), by the divisibility
test just proved. This gives a short representation of the
whole tail as the orbit of \(C_0\) with marked length \(\ell\),
even when the list of components is large.

## 5. Quantifying over residues costs NP in general

**Theorem C.** Given one Laurent character and one positive
rational target, deciding whether a positive rational monomial
orbit hits that character equality at **infinitely many time
indices** is NP-complete. Hardness holds already with
\(B_{ij}\in\{1,2\}\), all starting coordinates \(1/2\) or \(1/4\),
and the target equality of two specified coordinates.
This is not the assertion about existence of any single hit
for arbitrary inputs in Theorem A.

For membership, include the target \(c\) in the gcd-free basis.
With \(\widetilde B,\widetilde T=\widetilde B^{\mathsf T}\) and
\(\widetilde u=(u,1)\) as in Section 1, make the columns of
\(\widetilde W\) give the exponents of \(x_1,\ldots,x_s,c^{-1}\).
The equality is \(\widetilde W\widetilde T^n\widetilde u=0\).
Use (2) in dimension \(s+1\) and guess one binary-indexed residue
\(a\in[0,P)\). The finite initial segment is irrelevant.
By the density proof or by applying Skolem–Mahler–Lech to
the sum of squares of the coordinate sequences, infinitely
many hits occur on a residue only if the equations hold at
every progression time there. More directly, if each coordinate
vanishes infinitely often on the same residue, the sampled
nondegenerate argument in Section 2 makes each identically zero.
For this homogeneous zero test, construct (4) in the augmented
dimension and retain **all** the inner coefficient equations,
including \(h=0\) for a cluster with \(\lambda_0^P=1\).
The algorithm of Section 4 checks whether \(\widetilde u\)
is in their rational kernel in polynomial bit time.
Thus a successful residue is a polynomial-size certificate,
and it is decisive.

For hardness, start from a 3-CNF instance with \(m\) variables,
and use distinct primes \(p_1,\dots,p_m\) of polynomial magnitude
(for instance take the first \(m\) primes, via the usual bound
on \(p_m\) and deterministic sieving).
At time \(n\), interpret variable \(i\) as false when
\(n=0\bmod p_i\), and as true otherwise.
Every Boolean assignment occurs, and recurs infinitely often
with period \(\prod_i p_i\), by the Chinese remainder theorem.
For each clause \(C\), let \(q_C\) be the product of the primes
of its distinct variables; it has polynomial numeric size
because a clause has at most three variables.
Form a cyclic permutation block of size \(q_C\) and a
binary initial vector whose entries tabulate the event
that this clause is false at each possible residue modulo \(q_C\).
Choose the orientation of the block so its first coordinate
at time \(n\) is the entry of residue \(n\bmod q_C\).
Let \(A\) be the direct sum of these permutation blocks,
let \(v\) contain these initial vectors, and let \(\ell\)
select the first coordinate of each block with coefficient 1.
Then
\[
       \ell^{\mathsf T}A^n v=\#\{\text{clauses false at time }n\}.
\]
This sequence is zero on no times if the formula is
unsatisfiable, and on infinitely many times if satisfiable.
All entries of \(A,v,\ell\) are 0 or 1 and the written
description is polynomial in the Boolean formula size.
Apply the two-coordinate lift of Section 1. Here \(C\)
in that lift has only entries 0 or 1, so \(B\) has
only entries 1 or 2. Its first two time indices do not
add zero hits, and shifts by two preserve the equivalence.
This finishes the NP-hardness and proves Theorem C.

## 6. Why the list can genuinely be large

To see the difference between a compact
cycle description and listing components,
let \(P_\rho\) be a permutation matrix on
\(s\) entries and take \(B=P_\rho+J\),
with \(J\) all ones. All entries are 1 or 2
and row sums are \(s+1\). With starting
coordinates \(x_i=2^{-i}\), write the
column of these exponents as
\(v=m\mathbf1+w\), where \(m=(s+1)/2\)
and \(w\) has coordinate sum zero.
Then
\[
                  B^n v=m(s+1)^n\mathbf1+P_\rho^n w.
\]
Along a fixed residue of the order of
\(\rho\), the orbit lies in one translate
of the diagonal one-dimensional torus,
and is dense there because its varying
scalar takes infinitely many distinct
values. The translates for different
residues are distinct: equality would
mean two permutations of \(w\) differ
by a common shift, whose value is zero
by the coordinate-sum condition. Since
the coordinates of \(w\) are distinct,
such equality means the same permutation.
Thus the number of tail components is
exactly the order of \(\rho\).

Take disjoint cycles of the first \(k\)
distinct prime lengths. By Bertrand's
postulate the dimension, the sum of
the lengths, is at most exponential in
\(k\), while their product is at least
\((k+1)!\). The product therefore
grows faster than every fixed power
of the dimension on this family.
The written input, including the small
integer matrix entries and the explicit
rational values \(2^{-i}\), has only
\(O(s^2)\) bits. This proves the
superpolynomial output assertion.
It concerns listing the actual components,
not the binary description of their
permutation or the complexity of
individual component queries.
