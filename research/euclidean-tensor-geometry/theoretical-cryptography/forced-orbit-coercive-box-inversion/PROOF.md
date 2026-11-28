# Forced orbit roots and height-controlled integer polynomial fibres

We distinguish a collision threshold, a bound on real polynomial
division, and an inversion procedure. The first bound is arithmetic,
whereas the second is a uniform analytic bound on the convolution
operator. Neither one alone is a general integer inversion algorithm.

For a real or complex polynomial \(U=\sum u_i X^i\), put
\(\|U\|_\infty=\max_i|u_i|\), the coefficient norm, with zero
coefficients understood outside its support. For nonzero
\(Q\in\mathbb Z[X]\), define
\[
 \mu(Q)=\min_{0\ne A\in\mathbb Z[X]}\|QA\|_\infty.
\]
The minimum exists by well-ordering. In particular it allows
multipliers of *any* degree.

## 1. Orbit observations and the collision threshold

Fix a degree bound \(D\ge0\), and consider integer polynomials of
degree at most \(D\), using \(D+1\) coefficient positions, including
possible leading zeros. One general symmetry model is to prescribe a
finite set of invertible rational two-by-two matrices \(g\) and
nonzero rational eigenvalues \(\chi_g\), and to require
\[
 \widehat W(g(X,Y)^{\mathsf T})=\chi_g\,\widehat W(X,Y),
 \qquad \widehat W(X,Y)=Y^D W(X/Y).
\]
Here the left side means substitution of the two coordinates of the
matrix product into the binary form. The matrices may for instance
lift a finite projective group; only the displayed identities are
needed, and \(D\) is fixed for those identities.

Suppose the one observation is \(W(b)=y\) at rational \(b\), and
none of the specified matrices sends \((b,1)\) to an infinite point.
Writing \(g(b,1)^{\mathsf T}=(u,v)^{\mathsf T}\) gives the exact
secondary observation
\[
 W(u/v)=v^{-D}\chi_g y .
\]
Include \(b\) itself. For duplicate observation points, check that the
values agree. Let \(\alpha_1,\ldots,\alpha_d\) be the distinct points,
write \(\alpha_j=v_j/u_j\) in lowest terms with \(u_j>0\), and put
\(Q=\prod_{j=1}^d(u_jX-v_j)\). It is primitive by Gauss's lemma.
Any two polynomials with the same observations differ by a multiple
of \(Q\) over \(\mathbb Q[X]\) by the factor theorem. If both have
integer coefficients, Gauss's lemma makes the quotient integral.
The same divisibility argument applies to any source of the secondary
observations, not only matrix symmetries.

If coefficient \(i\) must lie in a closed interval \(I_i=[L_i,U_i]\)
with integer endpoints, let \(w=\max_i(U_i-L_i)\). If
\(w<\mu(Q)\), there is at most one integer polynomial in the whole
box with the observation vector. Hence there is at most one with
the original symmetry and the single observation. For the full
observation problem, the threshold is sharp once the degree bound
is allowed to be large enough: split an attaining difference
\(QA\) into its positive and negative coefficient parts. Both
are in the common box \([0,\mu(Q)]\) and have the same remainder.
For a fixed extra symmetry, the threshold is only sufficient. A \(\mu(Q)\)-minimizer need not itself belong
to the symmetry subspace, or obey the specified degree bound and
box, so in general this does not assert that a collision begins
immediately at width \(\mu(Q)\) in the original representation class.

## 2. Two explicit formulas for \(\mu\)

**Oriented maximum bound.** Write \(Q=\sum_{j=0}^d q_j X^j\), fix
a nonzero coefficient \(q_r\), and set
\[
 S_-=\sum_{j<r}|q_j|,\qquad S_+=\sum_{j>r}|q_j|,\qquad
 \Delta=|q_r|-S_--S_+ .
\]
For a nonzero integer multiplier of height \(H\), take the first
coefficient \(a_i\) with \(|a_i|=H\). At output position \(i+r\)
the terms for \(j>r\) involve strictly earlier coefficients of size
at most \(H-1\), and the remaining off-peak terms have size at most
\(H\). The triangle inequality gives \(\|QA\|_\infty\ge \Delta H+S_+\).
Taking the last maximum gives \(\Delta H+S_-\) in the same way.
In particular, when \(\Delta\ge0\) we have
\[
 \mu(Q)\ \ge\ |q_r|-\min(S_-,S_+).
\]

**Exact for one opposite-sign peak.** Suppose, after a global sign
change if needed, \(q_r=-c<0\) and \(q_j\ge0\) for all \(j\ne r\),
with \(c\ge S_-+S_+\). Then
\[
 \mu(Q)=c-\min(S_-,S_+).
\]
For the upper bound multiply by \(1+X+\cdots+X^d\).
At positions \(t\in[r,r+d]\) the negative peak is present. If
\(t\le d\), every term on its left is present; if \(t\ge d\),
every term on its right is present. The sum from the other
terms is therefore between \(\min(S_-,S_+)\) and \(S_-+S_+\le c\).
Outside this interval the coefficient is either a nonnegative
partial sum from the left, at most \(S_-\), or one from the right,
at most \(S_+\). Both are bounded by \(c-\min(S_-,S_+)\).
This proves sharpness including \(\Delta=0\), and works if one
side has no terms or there are zero coefficients.

**Exact for skew sides.** Suppose \(q_r=c>0\), the coefficients
off center obey \(q_{r+j}=-q_{r-j}\) under zero extension, and
\(c\ge\max_{j\ne r}|q_j|\). Then \(\mu(Q)=c\).
Indeed the symmetric pairing of shifted autocorrelations gives
\[
 \sum_i a_i(QA)_{i+r}=c\sum_i a_i^2.
\]
The off-center terms cancel because
\(\sum_i a_i a_{i+j}=\sum_i a_i a_{i-j}\).
For integer \(a_i\), \(\sum_i a_i^2\ge\sum_i|a_i|\), so the identity
forces \(\|QA\|_\infty\ge c\) for any nonzero integer multiplier.
The constant multiplier 1 attains it. This argument is distinct
from strict dominance of the absolute coefficients.

For orientation, at an integer \(b\ge2\) the usual reciprocal
involution gives \(Q=(X-b)(bX-1)\) and the first formula gives
\(b^2-b+1\). The involution \(X\mapsto-1/X\) gives
\(Q=(X-b)(bX+1)\), and the skew formula applied to \(-Q\) gives
\(\mu=b^2-1\).
This second threshold is attained within the twisted representation
class at a fixed even degree bound \(D>2\deg Q\): write
\(J_D W=X^D W(-1/X)\) so that \(J_D^2=1\); \(Q+J_D Q\) has disjoint
low and high blocks, lies in the \(+1\) space, and vanishes at
\(b\). It has height \(\mu\). For a signed box \([-B,B]^{D+1}\),
if \(2B\ge\mu\), split its coefficients on each mirrored pair
as differences of two integers in \([-B,B]\) and extend to the
partner with the prescribed sign. The middle difference is zero.
One obtains two distinct fixed-form polynomials in the same box
and with the same observation. The degree here is a degree bound,
as in Section 1, not an assertion that both leading coefficients
are nonzero.

## 3. Coercivity and uniform computation of the threshold

For complex \(u,v\) with \(|u|\ne |v|\), one has
\[
 \|(uX-v)A\|_\infty\ \ge\
     \big||u|-|v|\big|\,\|A\|_\infty .
\]
Take a maximal coefficient \(a_i\). For \(|u|>|v|\) use the
output coefficient at \(i+1\), and for \(|u|<|v|\) use the one at
\(i\). Iterating this reverse triangle inequality gives a real
and complex coefficient bound
\[
 \|QA\|_\infty\ \ge\ \kappa\|A\|_\infty,\qquad
 \kappa=\prod_{j=1}^d\big||u_j|-|v_j|\big|
 \tag{1}
\]
for a split \(Q=\pm\prod_j(u_jX-v_j)\) with these strict gaps.
For a general polynomial with leading coefficient \(c\), the
corresponding bound from its complex roots \(\zeta_j\) is
\(|c|\prod_j\big|1-|\zeta_j|\big|\); any certified positive
rational lower bound may be used in the algorithm below.
If a root \(\zeta\) lies on the unit circle there is no positive
constant uniform in the degree of \(A\). Indeed take coefficients
\(a_i=\zeta^{-i}t_i\), with \(t_i=\max(0,\min(i,n-i))/n\).
The output has absolute coefficient at most
\(n^{-1}\sum_j j|q_j|\), by subtracting \(t_i\sum_j q_j\zeta^j=0\).
The heights of these multipliers stay bounded below. For real
\(Q\), take the real or imaginary part of each such multiplier
having the larger height. This is the classical bounded-division
boundary, not a claim that the arithmetic minimum \(\mu\) disappears.

For a positive rational coercivity bound \(\kappa\), put
\(K=\lfloor\|Q\|_\infty/\kappa\rfloor\). An integer minimizer for
\(\mu\) exists with all coefficients in \([-K,K]\): its output
height is at most that of the constant multiplier 1, so (1), or
the given coercivity bound, applies. Thus the unbounded-degree
minimum is a finite minimax path problem. Keep the last \(d\)
input coefficients as state, append a coefficient \(a_t\in[-K,K]\),
and give the transition the weight \(|\sum_j q_j a_{t-j}|\).
Start and end with all-zero states, use a flag to require at
least one nonzero appended coefficient, and allow \(d\) trailing
zeros. Finite-support multipliers give such paths and conversely
each path supplies a multiplier with the exact maximum weight as
its product height. The \(d\) initial zeros check the beginning
and the ending zeros check the whole product tail. Reachability
at threshold \(T\) is finite graph search. Binary search on
\(1\le T\le\|Q\|_\infty\) uses only \(O(\log(1+\|Q\|_\infty))\)
tests, not a loop of numerical length \(\|Q\|_\infty\). Alternatively
sort the finite transition weights. For \(d=0\) the answer is
\(|q_0|\) directly.

There are at most \(2(2K+1)^d\) flagged states and at most \(2(2K+1)^{d+1}\)
transitions. A shortest successful path can be chosen with no
repeated flagged state, so there is a witness of bounded degree in
terms of \(d,K\) alone. Thus \(\mu(Q)\) is computed in polynomial
bit time when \(d\) is fixed and \(K\) is bounded by a polynomial
in the bit input length. If both \(d\) and \(K\) are bounded, the
answer is a finite minimum of maxima of absolute linear forms
in the \(q_j\), with the number of forms bounded uniformly.
The finite graph is a standard automata construction; the useful
feature here is the explicit scale-normalized state bound.

There is also a height fact not requiring (1). If \(C\) is a product
of cyclotomic polynomials, with arbitrary multiplicities, then
\(\mu(QC)=\mu(Q)\). One inequality is divisibility. For the other,
take a minimizer \(F=QA\), choose \(M>\deg F\) divisible by all
cyclotomic orders in \(C\), and take \(k\) at least its largest
multiplicity. Then \(C\) divides \(\prod_{j=0}^{k-1}(1-X^{M2^j})\).
Its expansion consists of shifts with coefficients \(\pm1\) at
distinct multiples of \(M\). Multiplication by it places signed
copies of \(F\) in disjoint blocks and does not change the
height. Likewise multiplying \(Q\) by a power of \(X\) leaves
\(\mu\) unchanged. These statements are about the unrestricted
multiplier degree, not preservation of height at a specified
maximum degree. The product may have degree exponential in \(k\),
so the equality does not by itself give a polynomial-size minimizer
or a bounded-division estimate for the enlarged polynomial.
Thus extra pure cyclotomic divisibility cannot improve the
worst-case box injectivity threshold when the degree is unrestricted.
It may still separate solutions at a fixed degree or under additional
symmetry constraints.

## 4. Inhomogeneous box inversion by recentering

**Theorem.** Given a primitive \(Q\in\mathbb Z[X]\) of degree \(d\), a
rational remainder \(R\) of degree less than \(d\), an explicit
integer coefficient box in degree bound \(D\), and a positive rational
\(\kappa\) with \(\|QA\|_\infty\ge\kappa\|A\|_\infty\) on real polynomials,
one can decide whether the box contains an integer polynomial
\(W\equiv R\pmod{Q}\), return one if so, and count them exactly.
For bit input length \(L\), the cost is bounded by
\[
 \operatorname{poly}(L)\left[1+(D+1)\big(\lfloor 2w/\kappa\rfloor+1\big)^{d+1}\right].
 \tag{2}
\]
The lists of all interval endpoints are part of the input. In
particular for fixed \(d\) and a polynomial bound on the numerical
ratio \(w/\kappa\), it is a polynomial-bit-time procedure even if
\(w\) and the coefficients of \(Q\) are exponentially large in
their binary lengths.

To prove this, the conditions for remainder \(R\) are a rational
linear system in the \(D+1\) coefficients of \(W\). It can be formed
by repeated multiplication by \(X\) and reduction modulo \(Q\)
to obtain the remainder of \(X^i\). This process uses polynomially
many bits: a common denominator for all these powers divides
\(q_d^D\) up to sign, and each step uses at most one multiplication
by an integer matrix of size \(d\) and bounded coefficient lengths
after accounting for the new denominator. Equivalently, when
the data are rational evaluation points and values, use the
Vandermonde equations clearing the denominator of each point
to power \(D\). Clear the denominators of the right side too.

First use polynomial-time integer matrix normal forms, with the
transformations, to obtain any integer solution \(W_*\) of the
equalities or prove there is none. Do not require that \(W_*\)
is in the box. Obtain a rational solution \(W_0\) satisfying
the equalities **and** the box by exact rational linear programming;
if the relaxation is infeasible so is the integer problem.
This applies even to a lower-dimensional box or affine slice.
All these costs and produced bit sizes are polynomial. If \(D<d\)
there is only the possible candidate \(R\) itself and it can
be checked directly; if \(d=0\), primitivity implies \(Q=\pm1\)
and the box is unconstrained by the remainder.

For \(D\ge d\ge1\), write \(W_0-W_*=QA_0\) by rational division.
Each valid integer \(W\) is \(W_*+QA\) with **integer** \(A\),
by primitivity and Gauss's lemma; both multipliers have degree at
most \(D-d\). The two boxed vectors \(W,W_0\) give
\[
 \|A-A_0\|_\infty\ \le\ w/\kappa .
 \tag{3}
\]
Thus at each multiplier position there are at most
\(B=\lfloor 2w/\kappa\rfloor+1\) explicitly specified consecutive
integer choices. The centre can be large; the size and complexity
depend on this width, not on the magnitude of the centre.

Process \(t=0,\ldots,D\) from left to right. The last \(d\)
multiplier coefficients are the state, with the initial \(d\)
zeros fixed. At \(t\le D-d\) append an integer from the short
list, and at \(t>D-d\) append a prescribed zero. Keep the
transition exactly when
\[
 w_{*,t}+\sum_{j=0}^d q_j a_{t-j}\in I_t .
\]
The \(d\) appended zeros check the entire output tail. These are
precisely the accepted integer multipliers, by (3) and the local
coefficient identities. Count paths by summing the path counts
at each state, or retain one witness by backtracking. The number
of state transitions is at most \((D+1) B^{d+1}\); arithmetic
uses polynomial bit lengths including the path counts, whose
binary lengths are at most \(1+(D+1)\log_2\max(1,B)\). This proves
(2). It does not require listing exponentially many paths.

In the orbit model, compute the rational remainder \(R\) from
the secondary evaluations by interpolation. Under \(w<\mu(Q)\)
there is at most one boxed solution. If one is found, check
the original symmetry identities exactly; no locality hypothesis
on that final check is needed when the identities are given by
a fixed matrix list. If \(w\ge\mu(Q)\), the algorithm only finds
and counts solutions of the *observation* problem. Checking the
symmetry of an arbitrary single witness in that range is not
a correct decision procedure for the more constrained problem.

## 5. Uniform Möbius regime and a non-reversal example

Take a fixed finite list of rational projective transformations,
with fixed invertible rational matrices as lifts, and use integer
observation points \(b\) growing to infinity. Suppose the image
of infinity by each transformation is neither \(1\) nor \(-1\);
the image itself is allowed to be infinity. For all sufficiently large \(b\) (thus away from the finite poles,
unit-root instances and points where distinct transformations coincide),
write the orbit factor from an integer-scaled lift as
\((c b+e)X-(a b+f)\), divided by its coefficient gcd.
That gcd divides the fixed nonzero determinant \(ae-cf\), by
combining the two linear forms. The assumption exactly excludes
\(|a|=|c|\), so each absolute gap is of order \(b\), and both
coefficients are \(O(b)\). With \(d\) the number of distinct
points, \(\kappa=\Theta(b^d)\), \(\|Q\|_\infty=O(b^d)\).
The constants depend only on the fixed list. The exact \(\mu\)
search then has a uniformly bounded state graph, and box inversion
is polynomial in the binary input length for \(w=O(b^d)\).
In the unique regime this gives effective one-evaluation decoding
with symmetry that mixes many coefficients, not merely a
permutation of coefficient positions.

For example, use the projective map
\(\gamma(X)=(3X-13)/(X-4)\) of order three. Its first and second
iterates act with the orbit images \(3\) and \(4\) of infinity;
a lift \(M=\left(\begin{smallmatrix}3&-13\\1&-4\end{smallmatrix}\right)\)
has \(M^3=I\). For integer \(b\ge7\) the three observation
points are \(b,(3b-13)/(b-4),(4b-13)/(b-3)\), and the primitive
polynomial is
\[
 Q_b=(X-b)((b-4)X-(3b-13))((b-3)X-(4b-13)).
\]
All roots are positive, the two finite transforms are at least
\(8/3,15/4\), and the sum of absolute coefficients divided by
the constant coefficient in absolute value is at most
\((8/7)(11/8)(19/15)<2\). Thus the constant coefficient is
the largest; every nonzero product has its first nonzero
coefficient of at least this size and
\(\mu(Q_b)=b(3b-13)(4b-13)\).
The primitive leading factors follow also from determinant one.
The gap certificate in (1) is \((b-1)(2b-9)(3b-10)\).
For a nonzero fixed form, \(W=X^2-7X+13\) is invariant at
degree bound 2 under the displayed lift, by direct substitution,
and its square is invariant at degree bound 4. The accompanying
certificate checks the latter bounded polynomial at an 81-bit
observation point, with no permutation-of-digits hypothesis.

The framework concerns exact polynomial representations and their
integer coefficient fibres. It is not a general recovery theorem
without the coercivity, width, degree and symmetry conditions.
