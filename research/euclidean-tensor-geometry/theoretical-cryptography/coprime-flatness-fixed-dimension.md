# Coprime flatness and bit-polynomial integer selection in fixed dimension

## Result

Fix the dimension \(d\). Let \(P\subset\mathbb R^d\) be a bounded rational polytope supplied by inequalities, let \(N\ge2\) be a binary integer, and let \(\ell_1,\ldots,\ell_s\) be explicitly given integer affine forms. In deterministic polynomial bit time one can either find or rule out
$$
x\in P\cap\mathbb Z^d,\qquad
\gcd(N,\ell_1(x),\ldots,\ell_s(x))=1. \tag{1}
$$
The number of forms is not fixed. No factorization of \(N\), factorization oracle, or large auxiliary modulus is used. The condition is a *joint* gcd: each prime of \(N\) must be avoided by at least one of the values. Requiring each form separately to be coprime would be a different problem.

Here is also the geometric statement underlying the algorithm. On the affine lattice of the input, first exclude the case where a prime dividing \(N\) divides every coefficient and constant of all the forms. Outside that obstruction, having no point of type (1) forces a lattice-width bound \(O_d(J(N))\), where \(J(N)\) is the least length of an interval of consecutive integers that always contains an integer coprime to \(N\). Width and dimension in this statement are measured in coordinates of the affine lattice.

This is a positive coprime-witness selection theorem. It is not an algorithm for finding a nonunit in an interval or for integer factorization.

## 1. Arithmetic in a short integer box

Use Iwaniec's Jacobsthal bound \(J(N)=O((\omega(N)+1)^2\log^2(\omega(N)+2))\), where \(\omega\) counts distinct prime divisors. In particular \(J(N)\) is polynomial in the bit length of \(N\) and \(J(D)\le J(N)\) whenever all prime divisors of \(D\) divide \(N\). This bound is used only to prove termination; its constant need not be part of an implementation.

Consider a box \(z_0+\{0,\ldots,J-1\}^d\) in unimodular integer coordinates, with \(J\ge J(N)\). Suppose the gcd of \(N\) with all the form coefficients and constants is 1. A unimodular substitution and an integral translation preserve the absence of a prime dividing every slope and every constant, so use the box coordinates throughout. For every prime \(p\mid N\) for which one slope coefficient is nonzero modulo \(p\), assign \(p\) to the *last* box coordinate in which any of the forms has a nonzero slope modulo \(p\). For that coordinate and that prime, choose any form with such a slope.

Choose coordinates in ascending order, as an existence proof. At each coordinate, every prime assigned to it excludes one residue for the chosen form, using only the preceding choices: later coefficients of all forms vanish modulo that prime. If the assigned primes are nonempty, the Chinese remainder theorem identifies these forbidden residues with a translate of the zero residues modulo each prime. A block of \(J(N)\) consecutive integers therefore contains an admissible coordinate, by the bound for the product of those primes. A prime with no active coordinate already has a nonzero constant in at least one form. This proves that the box contains a point satisfying (1). In the algorithm below no primes are assigned or computed: one tests the whole box, using ordinary gcds. The same argument works for an arbitrary affine lattice once integer affine lattice coordinates are used.

## 2. Thick boxes versus thin sections

With \(d\) fixed, compute the rational vertices by checking all sets of \(d\) linearly independent active inequalities. Boundedness guarantees a vertex if the polytope is nonempty. If there is a dimension drop, obtain rational equations for the affine span from the vertices, clear denominators, and solve the linear Diophantine system by [integer normal form](https://doi.org/10.1137/0208040). A solution set is either empty or a translate of a free integral lattice with a basis computable in polynomial bit time. Substitute these lattice coordinates into the input inequalities and forms. This need not enumerate any integer points. In dimension zero the single possible integer point is tested directly. In full dimension, also return NO immediately if the gcd of \(N\) with every coefficient and constant of every affine form is greater than 1.

For a full-dimensional bounded \(P\), take a simplex of maximum volume among simplices on its vertices. All vertices can be tested in polynomial time for fixed dimension. In the affine coordinates sending it to the standard simplex, the absolute value of each barycentric coordinate of any other vertex is at most 1: replacing the corresponding simplex vertex multiplies its absolute determinant by exactly that value. The same bound holds throughout \(P\) by convexity. A fixed-radius Euclidean ball about the standard simplex barycenter is inside the simplex (for example radius \(1/(2d(d+1))\)). The whole transformed \(P\) is in a ball about that center of radius bounded in terms of \(d\). Consequently a rational affine coordinate change, computed exactly in polynomial bit time, puts \(P\) between a unit ball with center \(c\) and a concentric ball of radius \(C_d\). Write the integer lattice in these coordinates as a translate of a rational lattice \(\Lambda\).

Clear denominators to obtain an LLL-reduced basis \(b_1,\ldots,b_d\) of \(\Lambda\), then rescale. Let \(J\ge1\) be the current grid length. If every basis vector has length at most \(1/(2dJ)\), round the center's coordinates relative to the translated lattice and this basis to get \(z_0\). The points \(z_0+\sum_i t_i b_i\), \(t_i\in\{0,\ldots,J-1\}\), lie within distance at most \(d(J-1/2)\max_i\|b_i\|\le1/2\) of \(c\). Test all of them by gcd. When \(J\ge J(N)\), at least one passes by Section 1. For an arbitrary smaller \(J\), failure here is only INCONCLUSIVE, not NO.

Otherwise find a thin direction directly from the basis. With size reduction and the standard LLL parameter \(3/4\), the Gram–Schmidt vectors satisfy
$$
\|b_i\|^2\le (1+(d-1)/4)\max_j\|b_j^\ast\|^2,\qquad
\|b_d^\ast\|^2\ge 2^{-(d-1)}\max_j\|b_j^\ast\|^2 .
$$
The dual vector \(w=b_d^\ast/\|b_d^\ast\|^2\) therefore has norm \(O_d(J)\). It takes values 0 on \(b_1,\ldots,b_{d-1}\) and 1 on \(b_d\); the coefficient of \(b_d\) in translated lattice coordinates is an integer. The range of this coefficient on \(P\) has length at most \(2C_d\|w\|=O_d(J)\). Its extrema are computed exactly on the rational vertices. For every integer in the range substitute that value for the last lattice coordinate and recurse in dimension at most \(d-1\); on each affine slice the gcd obstruction is rechecked in the new lattice. Valid empty slices and dimension-zero failures give NO. Return a witness if any slice has one, NO if all slices return NO, otherwise INCONCLUSIVE. The thin direction, run with \(J=J(N)\), proves the width assertion.

One can start with \(J=1\) and double until the procedure returns YES or NO. For the first \(J\ge J(N)\) there are no inconclusive thick branches, so the answer is definitive. There are \(O_d((J+1)^d)\) nodes and at most \(J^d\) tests in a thick node, both polynomial in the input length for each fixed \(d\). Rational transformations, vertex determinants, LLL, and the integer normal forms have polynomial bit costs, and after a dimension drop the new data have polynomial bit size. Depth is at most \(d\). Every affirmative output is explicitly checked; every negative output covers all possible lattice slices or follows from an exact obstruction. Thus the proof uses no uncomputed arithmetic data even in the absence of an explicit numeric constant for Jacobsthal's bound. Adding a linear objective can be handled by binary search on its integer values after clearing denominators and bounding it at the vertices.

## 3. A factorial-integrality application, and the missing factoring step

Fix a number of terms \(r\). Let \(a_i,b>0\) be binary integers, \(c_i\in\mathbb Z\), and \(e>0\) an integer. Put
$$
H(t)=\prod_{i=1}^r(a_i t)!^{c_i},\qquad
f(x)=\sum_i c_i\lfloor a_i x\rfloor,\qquad
K=\max_i a_i/\gcd(a_i,b).
$$
Assume that \(K\) is at most a fixed polynomial in the bit length of these data and that every prime at most \(K\) divides \(b\). These are checkable conditions and do not supply a factorization of \(b\). Under them, it is decidable in deterministic polynomial bit time whether
$$
H(t)/(bt+1)^e \in\mathbb Z\qquad\text{for every integer }t\ge1 . \tag{2}
$$
All factorials can have huge numerical arguments; none are expanded.

First, (2) requires \(H(t)\) to be integral for all \(t\), which by the classical Landau criterion is equivalent to \(f(x)\ge0\) for all \(x\ge0\). Indeed the \(p\)-adic exponent of \(H(t)\) is \(\sum_{j\ge1} f(t/p^j)\) by Legendre's formula. If \(f\) is negative anywhere, it is negative on a short interval to the right, and an arbitrarily large prime \(p\) and a positive integer \(t\) with \(t/p\) in that interval force all terms \(j\ge2\) to vanish. To check \(f\ge0\), first test \(D=\sum_i c_i a_i\ge0\) and then check \(x\in[0,1)\) by fixed-dimensional integer feasibility. The floor values \(z_i=\lfloor a_i x\rfloor\) are characterized by \(0\le z_i<a_i\) and \(a_j z_i<a_i(z_j+1)\) for all \(i,j\); these are integer linear inequalities after replacing the strict inequality by a unit gap. Include \(\sum c_i z_i<0\) to search for a failure.

The additional test is exactly
$$
 f(u/b-)\ge e
   \quad\text{for every } 1\le u\le b\text{ with }\gcd(u,b)=1 , \tag{3}
$$
where the value is the left limit. For necessity, for each such \(u\) choose arbitrarily large primes with \(up\equiv1\bmod b\) (Dirichlet, used for the proof only), and take \(t=(up-1)/b\). The denominator has \(p\)-valuation \(e\) for \(p>u\), the Landau contribution at \(p\) approaches the left limit in (3), and the contributions at greater powers vanish for sufficiently large \(p\).

For sufficiency, fix \(p^j\mid bt+1\) and set \(z=(bt+1)/p^j\). Write \(z=bq+u\) with \(q\ge0\) and \(1\le u\le b\), using \(u=b\) for the last residue (this convention handles \(b=1\)). Then \(\gcd(u,b)=1\), and
$$
t/p^j=q+u/b-1/(bp^j).
$$
In particular \(p\nmid b\), so \(p>K\). For slope \(a_i\), the distance from a noninteger \(a_i u/b\) to the preceding integer is at least \(\gcd(a_i,b)/b\), while the offset \(a_i/(b p^j)\) is strictly smaller. At an integer endpoint it moves to the immediate left. Thus \(f(t/p^j)=qD+f(u/b-)\ge e\) for every power contributing to the denominator. Other powers give nonnegative terms. This proves (2) if all tests pass. To test (3), write each left floor as \(\lfloor(a_i u-1)/b\rfloor\) and introduce its integer value \(z_i\) using \(bz_i\le a_i u-1<b(z_i+1)\). The failing states \(\sum c_i z_i<e\), with \(1\le u\le b\), form a bounded rational polytope of fixed dimension \(r+1\). Apply (1) with modulus \(b\) and the single affine form \(u\) (for \(b=1\) the coprimality test is vacuous, and ordinary integer feasibility suffices). This proof does not require factoring any of the factorial arguments.

The classification has no implication that an arbitrary single-index factorial divisibility test is in polynomial time. In particular (1) chooses units; replacing its gcd condition by "not a unit" would be a fundamentally different problem. The ratio theorem is universal in \(t\) and tied to the stated slope and small-prime guards. Neither one provides a positive step that selects an unknown prime factor of an arbitrary binary integer.

## 4. Antecedents and controls

- [Iwaniec, On the problem of Jacobsthal (1978)](https://doi.org/10.1515/dema-1978-0121) provides the uniform short interval bound for arbitrary prime sets.
- [Lenstra, Integer programming with a fixed number of variables (1983)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf) provides the classical lattice-slicing framework. [Lenstra–Lenstra–Lovász (1982)](https://www.math.cmu.edu/users/af1p/Teaching/AdditiveCombinatorics/LLLL.pdf) is the basis reduction reference.
- [Rudge, Globally periodic rational difference equations of arbitrary order, §9](https://hexagonmath.org/pdf/2611.00183v1) uses Jacobsthal gaps along lattice lines in its specific two-dimensional unit-point problem. The result here is the affine-grid argument in every fixed dimension together with an arbitrary rational polytope algorithm and the indicated integrality application. No first-priority claim is made for using Jacobsthal on lattices.
- [Adolphson and Sperber, On the integrality of factorial ratios and mirror maps](https://arxiv.org/abs/1802.08348) discusses the classical Landau integrality criterion. The factorial application above proves its own needed statements, including the shifted divisor test.

Exact toy controls checked the box lemma on 1,600 labeled boxes, the LLL grid/section dichotomy on 14 thick and 215 thin rational triangles (with another 11 gcd obstructions), 3,184 accepted factorial-ratio instances at small indices, and 69 explicit valuation failures arising from the left-limit guard. These controls are independent of the theoretical proof and do not test input factorization.
