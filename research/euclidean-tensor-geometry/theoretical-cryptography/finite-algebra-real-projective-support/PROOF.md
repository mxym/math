# Exact projective support without listing the underlying vector sums

## 1. Setting and theorem

Each variable has a finite-dimensional commutative unital \(\mathbb Q\)-algebra, given by an explicit rational basis, unit and multiplication table. An assignment chooses one complex character of each variable algebra. The input includes a tree of bags covering the variables, with connected occurrences of each variable. Every local constraint is an element of a tensor algebra on variables in some one assigned bag and requires that its character value be zero. The k additive observables \(F_i\) are sums of local elements on assigned bags. Their feasible joint values are denoted \(F(\omega)=(F_1(\omega),\ldots,F_k(\omega))\), with \(k\ge1\). Assume these values are real at every feasible assignment. The variable algebras need not split over \(\mathbb Q\). A stronger condition, sufficient and checkable by exact characteristic polynomials and Sturm counts, is that every local observable summand has entirely real spectrum.

We need the exact support
\[
 \mathcal P=\{[F(\omega)]:\omega\text{ feasible},\ F(\omega)\ne0\}
 \subseteq\mathbb P^{k-1}(\mathbb R).
\]
No local representation or efficient test for the excluded condition \(F=0\) is assumed. There is a deterministic algorithm whose bit cost is polynomial in the explicit input length, the largest bag-algebra dimension, k, and \(1+|\mathcal P|\). It does not require an advance bound on \(|\mathcal P|\), or a bound on the smaller or larger intermediate affine supports.

The algorithm returns a rational linear form \(B\) nonzero on every direction, a second rational linear form \(A\), a monic squarefree \(C\in\mathbb Q[T]\), and \(R_1,\ldots,R_k\in\mathbb Q[T]\) of degree below \(\deg C\). At each root \(\lambda\) of C the vector \((R_1(\lambda),\ldots,R_k(\lambda))\) is the unique representative of one attained direction normalized by \(B=1\), and \(A/B=\lambda\) on that direction. The roots and directions correspond one to one. We permit \(C=1\) and all \(R_i=0\) for empty support. In split rational data the output roots can be listed as rational numbers by rational polynomial factorization if desired. No unweighted count of configurations in a direction is claimed. In particular, if the zero locus is not specified locally, that count can remain \(\#P\)-hard even when the support consists of one known ray.

## 2. The exact low-arity moment primitive

For any fixed number \(a\le3\) of chosen additive observables from rational linear combinations of the given k totals, we can compute all their mixed moments of total degree at most \(m\), with cost polynomial in m and the local input and bag sizes. This includes moments with additional bag constraints but does not require a constraint for omitting zero vectors. For completeness here is the underlying rational computation.

Pass each local algebra to its reduced quotient. The nilradical is the radical of \((x,y)\mapsto\operatorname{Tr}(M_{xy})\), where \(M_z\) denotes multiplication by z: after complexification the pairing is the direct sum of length-weighted products of character values, with lengths positive. Thus the kernel and quotient are computed by rational linear algebra. A zero algebra means no feasible assignments. Reduced bag tensor algebras are finite étale. A constraint \(q=0\) is imposed by multiplying by the identity of the ideal \(\ker M_q\); one computes it by requiring \(e\in\ker M_q\) and \(ex=x\) on a basis of that kernel. On character coordinates it is exactly the zero-locus indicator.

At a separator use the trace adjoint: for an inclusion \(\iota:E\to F\), push u forward to the unique v such that
\[
 \operatorname{Tr}_E(vz)=\operatorname{Tr}_F(u\,\iota(z))\qquad(z\in E).
\]
The trace Gram form of an étale algebra is nondegenerate. Testing on complex coordinate idempotents shows that this adjoint sums over the extensions of a character, without any normalization. For a local contribution vector \((u_1,\ldots,u_a)\) use the coefficient array \((u_1^{j_1}\cdots u_a^{j_a})_{\sum j_i\le m}\), with coefficients in divided-power coordinates. Its product is componentwise-index binomial convolution, so multiplying arrays adds contributing observables, while the trace adjoint sums over assignments. Use the usual polynomial convention that a zeroth power is 1. On a rooted tree, after fixing the current bag, the child assignments are a Cartesian product on variables outside the bag; hence multiplication of child arrays counts precisely their independent choices. Push each entry along the separator. At the root the trace to \(\mathbb Q\) yields the exact moments. The number of stored entries is \(O((m+1)^3)\) per algebra. No multivariate grid of order \(k^m\) is used.

Here is the bit-size control. Within a moment computation choose one common positive integer \(s\) making all local multiplication matrices for its selected observables integral after scaling. It suffices to take the product of the rational entry denominators, so the bit length of s is polynomial. All scaled local character values are algebraic integers with polynomial logarithmic modulus (bounded by a matrix row-sum norm). Hence each stored coefficient, pointwise on a separator or bag, is a sum of at most the product of the variable dimensions of products of at most m powers of bounded partial sums. It is an algebraic integer with polynomial logarithmic modulus. To translate this to rational coordinates, scale the basis of the fixed bag or separator by a common denominator making each of its multiplication matrices integral. Traces pairing the coefficient with each such scaled basis vector are rational algebraic integers, thus integers of polynomial bit length. The fixed nondegenerate trace Gram inverse bounds the coordinates by determinant minors, without a recurrence in the depth. Every arithmetic operation between successive stored arrays therefore has polynomial bit complexity; linear algebra can use fraction-free elimination. At the root the scaled moments are rational integers. Dividing a moment of total degree j by \(s^j\) gives the original unscaled exact rational moment with polynomial bit length. We can accordingly reason with unscaled moments throughout.

## 3. A certified one-dimensional chart diagnostic

Let B be any rational linear form applied to F, and let U be a second rational linear observable (which may be a coordinate). For a trial threshold \(D\ge1\), set \(m=2D+2\), and compute
\[
 P_j(U,B)=\sum_\omega U(\omega)^j B(\omega)^{m-j},\qquad 0\le j\le2D .
\]
Every \(B=0\) term vanishes, since \(m-j\ge2\). The other terms are the j-th moments of the ratios \(U/B\) with positive weights \(B^m\), counted over all contributing assignments. Write \(r\) for the number of distinct such scalar ratios. The \((D+1)\)-square Hankel matrix \((P_{u+v})_{0\le u,v\le D}\) is a real Gram matrix \(V\operatorname{diag}(w)V^{\mathsf T}\) of powers of the distinct real ratios with their positive weights. The Vandermonde matrix V has rank \(\min(D+1,r)\); positivity gives the same rank for the Gram matrix. Thus the probe certifies \(r>D\) if its matrix has full rank, and otherwise computes the exact r. For r>0, the leading \(r\)-square Hankel block is invertible. Solving \(H_r(c_0,\ldots,c_{r-1})^{\mathsf T}=-(P_r,\ldots,P_{2r-1})^{\mathsf T}\) gives exactly the monic polynomial \(C_{U,B}\) of the r ratios. This is the ordinary moment recurrence; it uses no numerical root approximation. For \(r=0\) put \(C_{U,B}=1\). The rank criterion is valid even if the bound D was chosen too small. Reality, and not just rational moments, is important for this certificate.

Every \(U/B\) only depends on the direction on \(B\ne0\), so if any such probe finds \(r>D\), it already proves \(|\mathcal P|>D\), even if the chart missed some directions.

## 4. Finding a chart that covers every nonzero vector

Try the finitely many linear forms
\[
 B_t=F_1+tF_2+\cdots+t^{k-1}F_k,
 \qquad t=0,1,\ldots,(k-1)D .
\]
Each nonzero direction rules out at most \(k-1\) choices of t, since its pairing with the coefficient vector is a nonzero polynomial in t. If \(|\mathcal P|\le D\), at least one candidate therefore misses none of the directions. The empty support case also makes every candidate valid. It remains to test this property without seeing the directions.

For each candidate B and each coordinate \(F_i\), run the diagnostic in §3 for \(U=F_i\). If any finds more than D ratios, reject the threshold. Otherwise let \(C_i=C_{F_i,B}\) of degree \(r_i\le D\) and let \(\widetilde C_i(u,v)=v^{r_i}C_i(u/v)\) be its homogenization, interpreted as a polynomial at \(v=0\). In particular, for \(C_i=1\) its homogenization is 1. Compute
\[
 I_i=\sum_\omega F_i(\omega)^2\,\widetilde C_i(F_i(\omega),B(\omega))^2 .
\]
This is a mixed moment combination of only \(F_i,B\), of order \(2r_i+2\le m\). At \(B\ne0\) it vanishes because \(F_i/B\) is a root of \(C_i\), and at \(B=0\) it is \(F_i^{2r_i+2}\) by monicity (also when \(r_i=0\)). Therefore \(I_i=0\) iff no feasible assignment has \(B=0,F_i\ne0\). B covers every nonzero direction iff *all* k tests pass. This step must use each coordinate's own polynomial: checking infinity in just one fixed numerator can overlook vectors at which both selected linear forms vanish.

Use the first B passing these tests. If none pass and the threshold has not already been rejected, the finite candidate counting argument itself proves \(|\mathcal P|>D\).

## 5. Finding and certifying a separating scalar

Now each nonzero feasible vector has normalized coordinates \(z_i=F_i/B\). Try
\[
 A_t=F_1+tF_2+\cdots+t^{k-1}F_k,
 \qquad t=0,1,\ldots,(k-1)\binom D2 .
\]
If the normalized support has at most D points, each distinct pair excludes at most \(k-1\) of these t values from separating it. Hence at least one linear form separates all points. The conclusion also holds for \(D=1\), where only \(t=0\) is tried. To test separation use §3 for \(U=A_t\). If this finds more than D ratios, reject the threshold. Let \(r=\deg C_{A_t,B}\) otherwise. If r is zero, there are no feasible assignments with \(B\ne0\); since B was certified, \(\mathcal P\) is empty and we return the empty representation.

For \(r>0\) compute, for each coordinate i,
\[
 E_{i,j}=\sum_\omega F_i(\omega) A_t(\omega)^j B(\omega)^{m-j-1},
 \qquad 0\le j<r .
\]
These moments use only three chosen additive observables. Their terms are \(B^m z_i (A_t/B)^j\) on the chart and 0 on \(B=0\). Solve the system \(H_r\,\mathbf b_i=(E_{i,j})_{0\le j<r}\), with \(\mathbf b_i\) the coefficient vector of \(R_i\) of degree \(<r\). Inverting the Vandermonde part of \(H_r\) shows that \(R_i(\lambda)\) is exactly the positive-weight mean of \(z_i\) over the scalar fibre \(A_t/B=\lambda\), with weight \(B^m\). This statement remains true even if the candidate did not separate.

Check the exact nonnegative residual
\[
 V_i=\sum_{\omega:B(\omega)\ne0}
       B(\omega)^m (F_i(\omega)/B(\omega)-R_i(A_t(\omega)/B(\omega)))^2 .
\tag{*}
\]
It is computed by expanding the polynomial of the three observables \(F_i,A_t,B\): the terms are \(F_i^2 B^{m-2}\), \(-2 b_{i,j} F_iA_t^j B^{m-j-1}\), and \(b_{i,j}b_{i,\ell}A_t^{j+\ell}B^{m-j-\ell}\). Every B exponent is positive (because \(j,\ell\le r-1\le D-1\) and \(m=2D+2\)), so zero-B assignments automatically contribute zero to this polynomial form of (*). Each real weight \(B^m\) is strictly positive on the chart. Thus \(V_i=0\) iff coordinate i is constant on each scalar fibre. The candidate separates the normalized support iff all k residuals vanish. This is a certificate about *all* attainable directions, not a consistency test only on particular samples or directions already found.

Return the first passing candidate, its C and all \(R_i\). If no candidate passes, the separating-form count proves \(|\mathcal P|>D\). A successful candidate gives exactly one normalized vector at each root; existence of each root in the scalar support and the residual test prove both inclusion directions. The coefficients are rational because every linear system above has rational entries. Galois invariance also follows directly, since configurations and normalized projective values are preserved by conjugation of every algebraic character over \(\mathbb Q\).

## 6. Output-sensitive halting and scope

Start with \(D=1\) and double whenever either stage certifies that \(|\mathcal P|>D\). If \(d=|\mathcal P|\le D\), no probe can reject and both search lists have a passing choice. If the procedure finishes, its coverage and separation tests prove that the returned C has exactly d roots; they rule out false completion for \(D<d\). If all feasible vectors are zero (or there are no feasible assignments), each chart polynomial is 1, each zero check in §4 returns 0, and the scalar support in §5 is empty. Thus this case terminates at D=1 as well. The largest D used is at most \(2\max(1,d)\).

The search lists contain \(O(kD)\) and \(O(kD^2)\) integer trial parameters. Their linear forms have coefficient bit lengths \(O(k\log(2+kD^2))\). There are polynomially many exact matrix and moment probes, each involving at most three additive coordinates and moment order at most \(2D+2\). Minor bounds give polynomial bit sizes for the Hankel solves, expansions and coordinate polynomials. This proves the output-sensitive bit cost. It does not require constructing the full global tensor algebra, the full affine support, or high-dimensional mixed arrays.

As an exact illustrative case, take a variable \(h\) with \(h^2=2\), a selector \(z\) with three values, and independent Boolean bits forming \(\tau=\sum_j2^j x_j\). Use a star of bags containing each bit, h and z. For the three selector cases let the vector be respectively \(\tau(1,h,0), \tau(0,0,1), \tau(0,1,0)\). The expansion into additions is local on the indicated bags. The case \(\tau=0\) is excluded automatically. There are four directions and exponentially many actual vectors in each. The first proposed denominator \(B=F_1\) misses the two coordinate-axis directions, caught by the tests in §4. The next \(B=F_1+F_2+F_3\) meets all four. Under this denominator \(A=F_1\) makes the two axes collide; \(A=B\) makes all four collide. The next \(A=F_1+2F_2+4F_3\) separates them, with scalar polynomial \((T-2)(T-4)((T-3)^2-2)\). All tests and coordinates are exact over the nonsplit local algebra.

The univariate-coordinate format, generic separating linear forms and ordinary Hankel reconstruction are classical. The asserted scope is their use for a nonlocal projectivization specified only by local rational algebra tables: exact coverage and collision checks for a sparse real projective support, requiring only constant-arity jets and allowing a hidden zero locus. No claim is made about high-dimensional unweighted fibre counts with unencoded zero exclusions, computational factorization of arbitrary integers, or any real-world scheme.
