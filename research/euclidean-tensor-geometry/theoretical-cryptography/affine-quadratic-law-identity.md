# Comparing affine quadratic value laws with only unit-residuosity queries

An affine quadratic polynomial with known coefficients, evaluated at independent uniform coordinates modulo a binary integer, specifies a forward law whose support may be enormous. One can compare two such laws using polynomial bit arithmetic and a nonadaptive batch of at most the dimension many unit square-class decisions over odd moduli. At powers of two no oracle is needed. The odd square decision is a genuine remaining obstruction even in dimension one; this is a reduction and not an algorithm for the square-residuosity predicate.

## 1. Statement and normalization

Given \(N\ge2\) in binary and two integral affine quadratic polynomials, compare the laws of their values in \(\mathbb Z/N\) when all input coordinates are mutually independent and uniform mod \(N\). Coefficients of the polynomials are supplied explicitly. The input dimensions may differ: pad the smaller by unused coordinates to reach \(n\).

**Theorem.** There is a deterministic polynomial-bit algorithm for this comparison with at most \(n\) nonadaptive queries of the following kind: given an odd \(M\) and a specified unit \(u\bmod M\), is \(u\) a square in \((\mathbb Z/M)^\times\)? All query moduli divide the odd part of \(N\). The rest of the algorithm does not use integer factorization. In particular the comparison is unconditionally polynomial at powers of two, and at moduli with a supplied prime-power factorization. Conversely, the unit square decision reduces to one law comparison of one-variable homogeneous quadratics over the same odd modulus. The comparison does not require evaluating or storing the complete output law, and does not presume the size of \(N\) as a numerical quantity is small.

It suffices to consider \(q(x)=x^{\mathsf T}Ax+b^{\mathsf T}x+c\) with \(A\) symmetric, possibly singular. For a polynomial with arbitrary integral cross coefficients, compare \(2q\) modulo \(2N\): its cross coefficients are even, its matrix representation is integral, and the law is the original law pushed by the injection \(t\mapsto2t\bmod2N\). Uniform input modulo \(2N\) reduces to uniform input modulo \(N\); the odd part of the modulus is unchanged. The elementary CRT split between the two-part and odd part makes the value law a product of the two local value laws. Thus compare the odd and two-parts separately (with modulus one trivial).

## 2. An odd-modulus normal form without prime factorization

For \(M>1\) define the full supported divisor
\[
 \operatorname{Sat}_M(a)=\gcd(M,a^{\lceil\log_2 M\rceil}).
\]
It consists of all full prime-power factors of \(M\) whose primes divide \(a\). This is computed with modular exponentiation and gcd, without knowing the factors; \(a=0\) gives \(M\). Supplements inside \(M\) are coprime. On an odd \(M\), one can find a change of coordinates in \(\operatorname{GL}_n(\mathbb Z/M)\) putting \(A\) into diagonal form with entries \(a_1,\ldots,a_n\) and
\[
 g_i=\gcd(M,a_i),\qquad g_1\mid g_2\mid\cdots\mid g_n .
 \tag{1}
\]
Track the resulting linear term by the same change.

Here are the details. In the current form, put \(g=\gcd(M,\text{all current entries})\). Separate the full supported divisor \(\operatorname{Sat}_M(M/g)\) from its complementary block, where the form is already zero. On an active block every prime divides \(M/g\); hence the entries divided by \(g\) are not all zero modulo any of these primes. For a coordinate vector \(e_i\), or \(e_i+e_j\) for distinct indices, consider \(v^{\mathsf T}A v/g\). For each prime at least one of these values is nonzero modulo that prime, using oddness if an off-diagonal entry is the only unit in the scaled matrix. Find a candidate for which \(M/\operatorname{Sat}_M(v^{\mathsf T}A v/g)>1\). If this is a proper block, split it from its coprime complement and process both. If it is all of \(M\), the candidate is a pivot with \(\gcd(M,v^{\mathsf T}A v)=g\). Each candidate extends to an integral unimodular basis, by a permutation and at most one coordinate addition.

Writing \(a\) for the resulting first diagonal entry, for each cross entry \(z\) solve \(a t=z\bmod M\) by dividing by \(g\) and inverting \(a/g\) modulo \(M/g\). Subtract \(t\) times the pivot vector from that column basis vector (and apply the matching row operation). This clears the cross entries. The remaining entries are still multiples of \(g\), so the truncated valuation of every next pivot at each prime is nondecreasing. Recurse on the remaining submatrix; combine the diagonals and change-of-basis matrices for coprime branches by CRT. Alignment by pivot index gives (1), including zeros at the end of each local list. All nontrivial splits separate prime supports; they form a binary branching tree with at most \(\log_2 M\) leaves before counting the at most \(n\) nonsplitting pivots on each path. All arithmetic is modulo divisors of \(M\). This proves the binary polynomial bound without extracting primes or square roots. It is not the procedure for a prescribed canonical unit representative at each prime.

## 3. Odd affine terms: exact period and scalar translation

After (1), the odd law is a convolution of scalar-affine quadratic laws and the constant shift \(c\). At a character of order \(d\mid M\) the \(i\)-th factor is zero precisely if \(\gcd(d,a_i)\nmid b_i\), where \(b_i\) is the transformed linear entry. In fact shifting the summation variable by \(d/\gcd(d,a_i)\) preserves the quadratic phase modulo \(d\); if the linear phase changes, the sum is zero. Otherwise complete the square since \(2a_i t_i=b_i\bmod d\) is solvable. The homogeneous odd scalar Gauss sums are nonzero, as reviewed below and extended to composite odd \(d\) by CRT.

Consequently the live orders are exactly the divisors of one divisor \(P\mid M\), computable without factoring. Start from \(P=M\), stopping if \(P=1\). For one factor set \(g=\gcd(P,a_i)\), \(h=\gcd(g,b_i)\), and \(S=\operatorname{Sat}_P(g/h)\). Replace
\[
        P\ \longleftarrow\ (P/S)\gcd(S,h).
 \tag{2}
\]
For every prime that violates \(\gcd(P,a_i)\mid b_i\), (2) reduces its current exponent to the valuation of \(b_i\); it leaves all other primes unchanged. Thus it takes the greatest divisor compatible with this factor. The other factor tests are downward-closed, so one pass suffices. The result is the greatest live order and the least positive translation period: Fourier translation invariance is exactly translation by a multiple of \(P\). The original law is uniquely obtained from its reduction mod \(P\) by choosing a uniform lift of each residue.

Compare the two periods first. If they agree, reduce everything modulo the common \(P\) (if \(P=1\), both laws are uniform). Its spectrum is full. Solve \(2a_i t_i=b_i\bmod P\) for each factor, and complete squares. The reduced law is then a homogeneous diagonal law translated by
\[
       c_{\rm eff}=c-\sum_i a_i t_i^2\bmod P .
 \tag{3}
\]
This is independent of choices of \(t_i\), since \(a_i\) times their difference is zero modulo \(P\). The diagonal gcd lists remain sorted upon reduction. Section 4 proves that once the two magnitude profiles match, the ratios of their homogeneous factors at each odd prime-power conductor are signs. A sign cannot cancel a nontrivial root of unity of odd order. Thus equality requires equality of the shifts (3) at each primary component, equivalently modulo \(P\), and equality of the homogeneous laws. Both are sufficient.

## 4. Odd homogeneous magnitudes and unit classes

Fix one local prime power \(p^e\mid P\) as in the CRT analysis, with \(p\) odd. Write a nonzero diagonal entry as \(p^{v_i}u_i\), \(u_i\) a unit and \(v_i<e\); use \(v_i=e\) for a zero entry. The one-dimensional normalized quadratic sum
\[
 G_s(u)=p^{-s}\sum_{x\bmod p^s}e^{2\pi i u x^2/p^s},\qquad p\nmid u
\]
satisfies \(G_s(u)=p^{-1}G_{s-2}(u)\) for \(s\ge2\), where \(G_0=1\). Summing the last base-\(p\) digit forces the lower residue to be divisible by \(p\), giving the recurrence. At \(s=1\), \(G_1(u)=(u/p)G_1(1)\) by counting the two square roots of each nonzero square, and \(|G_1(1)|=p^{-1/2}\) by squaring and finite orthogonality. Thus \(G_s(u)\) never vanishes; after dividing its common factor its only unit dependence is a Legendre sign when \(s\) is odd.

At conductor \(p^j\), the field value is a product with \(s=j-v_i>0\) over the active coordinates; inactive ones contribute one. Its squared modulus is
\[
 p^{-\sum_i (j-v_i)_+}.
 \tag{4}
\]
First differences of the integer exponent for \(j=1,\ldots,e\) give the counts of \(v_i<j\), determining the sorted truncated valuations including the zero layer after padding. Since the diagonalizations were sorted at every prime, the magnitude profiles match on all local conductors if and only if the two integer \(\gcd(P,a_i)\) lists agree term by term. Conversely these local modulus identities imply joint magnitude equality by CRT. Neither a prime nor a numerical logarithm is needed to test the integer lists.

When they agree, write the common list as \(g_i\). At each \(p\), the relative phase at the primitive character of order \(p^j\) is exactly the product of the unit-determinant signs over layers \(v<j\) with odd \(j-v\), because the common factors and layer ranks match. Comparing these signs at \(j\) and \(j-2\) (with the empty product equal to one) isolates the layer \(v=j-1\). Thus the local laws match precisely when the relative product of units on every active equal-valuation layer is a square modulo \(p\). The sign characterization for the translated case in Section 3 follows from the same computation. Fourier values at a single primitive character per conductor suffice since all laws have rational coefficients; the other primitive values are its Galois conjugates.

For context, in the homogeneous odd case the same layer ranks and unit determinant classes also determine congruence of the two matrices after padding. Over the residue field this is the usual nonsingular symmetric-form classification. Lifting a matching on a unit block from \(p^t\) to \(p^{t+1}\) can be done by a correction \(I+p^tC\), using that the linear map \(C\mapsto C^{\mathsf T}U+UC\) surjects onto symmetric matrices for an invertible symmetric \(U\) over an odd field. Apply this within each scaled layer and then take CRT. This congruence implication does not replace the coefficient-supported query algorithm.

### Compressing all the tests into at most \(n\) queries

For each interval \(1\le l\le r\le n\), construct the full supported divisor \(M_{l,r}\mid P\) containing precisely the prime powers whose primes see \([l,r]\) as one maximal active constant-valuation run in \((g_i)\). In detail, intersect the supports of \(P/g_r\), of \(g_l/g_{l-1}\) if \(l>1\), and of \(g_{r+1}/g_r\) if \(r<n\), and remove the support of \(g_r/g_l\). Supports here are computed by \(\operatorname{Sat}_P\) and intersected by gcd; removing a support means intersection with the coprime complement. The first and last actions require activity and equality within the run, while the two boundary actions require strict increases. Formula (1) ensures this description is exact.

On nontrivial \(M_{l,r}\), form the specified unit
\[
       U_{l,r}=\prod_{i=l}^r(a_i/g_i)(a_i'/g_i)^{-1}\pmod {M_{l,r}},
 \tag{5}
\]
where primes of this interval see \(v_p(g_i)=v_p(a_i)=v_p(a'_i)<v_p(P)\). The common factors \(g_i\) cancel correctly in the local ratio of the two units, whether or not \(g_i\) also has other prime factors. Thus testing (5) for being a square modulo every such prime is exactly the required grouped layer test. Since the modulus is odd, this is equivalent to being a square modulo \(M_{l,r}\): a unit square root mod \(p\) always lifts through \(p\)-powers by the invertible derivative, and CRT joins the local existence conditions.

For a fixed starting index \(l\), the moduli \(M_{l,r}\) for different \(r\)'s are pairwise coprime. CRT-combine the units (5) into a single unit with modulus \(\prod_{r\ge l}M_{l,r}\mid P\). One square decision checks all these runs. Repeat for the at most \(n\) starting indices with nonempty supports. The queries are nonadaptive, independent of other answers; all their input lengths and all gcd/CRT operations are polynomial. Negative decisions are not replaced by just a Jacobi sign; the square test must hold at every prime of the modulus.

## 5. All affine terms on the two-part: explicit short exact comparisons

For the modulus \(2^e\), block-diagonalize \(A\) into zero coordinates and blocks \(2^v U\) of size \(d=1\) or \(2\) with \(U\) symmetric and invertible mod two. This standard construction also applies to degenerate forms: take minimum entry valuation in the current submatrix, choose a scalar diagonal pivot if one attains it, or choose an off-diagonal pair. In the latter case the scaled pair has even diagonals and odd off-diagonal, hence is invertible mod two. Solve for cross clearing by inverting \(U\) modulo \(2^{e-v}\), using shears on the outside coordinates; these are invertible changes of basis. The remaining entries still share the scale divisor. Track \(b\) under those changes. This is the elementary block step from the usual two-adic decomposition, not square-root search.

For \(j=1,\ldots,e\) compute the normalized expectation of \(e^{2\pi i q(x)/2^j}\), the representative at conductor \(2^j\). Rationality of the value law again makes equality at these representatives equivalent to equality at all characters. Zero coordinates give a linear factor equal to one or zero by orthogonality. For a block \(2^v U\) with linear vector \(b_0\), handle \(j\le v\) the same way. For \(j>v\), if \(b_0\) is not divisible by \(2^v\), divide out its minimal lesser valuation \(w<v\); then the reduced quadratic is even and has at least one odd linear coordinate. Translating that coordinate by half the reduced modulus changes the phase sign and forces a zero.

Otherwise divide both parts by \(2^v\) and put \(s=j-v\), \(b_1=b_0/2^v\). For \(s=1\) evaluate the sum directly (at most four terms). For \(s\ge2\), if any coordinate of \(b_1\) is odd, the same half-modulus shift makes the sum zero: the quadratic difference is divisible by \(2^s\) since \(2s-2\ge s\). If \(b_1\) is even, solve \(U t=b_1/2\bmod2^s\) and complete the square, yielding a single phase \(e^{-2\pi i t^{\mathsf T}Ut/2^s}\) and the homogeneous normalized sum.

For a nonsingular \(U\bmod2\), its homogeneous normalized sum
\[
  H_s(U)=2^{-sd}\sum_{x\bmod 2^s}e^{2\pi i x^{\mathsf T}Ux/2^s}
\]
obeys \(H_s(U)=2^{-d}H_{s-2}(U)\) for \(s\ge4\). Indeed write \(x=y+2^{s-2}z\), \(z\bmod4\). The term quadratic in \(z\) vanishes mod \(2^s\), and the cross phase sums to zero unless \(Uy\) is even, i.e. \(y=2w\). The surviving phase is the one at modulus \(2^{s-2}\). The resulting sum over \(w\bmod 2^{s-3}\) is \(2^{-d}\) times that over the full modulus \(2^{s-2}\), by periodicity under addition of \(2^{s-3}\) at \(s\ge4\). The factor \(4^d\) from \(z\) then gives the stated normalized recurrence. Values for \(s=1,2,3\) can be enumerated with at most \(8^2\) terms.

At each conductor, all homogeneous and direct small factors multiply inside the fixed field \(\mathbb Q(\zeta_8)\), with dyadic rational coefficients of polynomial bit length. All remaining phases, including the constant, combine into a single power of \(\zeta_{2^j}\). For \(j\ge3\), represent \(\zeta_8=\zeta_{2^j}^{2^{j-3}}\). The entire value is a sparse sum with at most four rational monomials in \(\zeta_{2^j}\). Reduce exponents below \(2^{j-1}\) using \(\zeta_{2^j}^{2^{j-1}}=-1\), and compare the sparse lists after cancellations. This is exact because \(X^{2^{j-1}}+1\) is the minimal polynomial. For \(j=1,2\) use the fixed field instead. This proves unconditional polynomial bit complexity even when the numerical modulus \(2^e\) is huge, allows zero Fourier values, and needs no assumption of recoverability of the two-adic form from its histogram. For example over \(\mathbb Z/4\), the forms with diagonals \((2,1,0)\) and \((2,1,1)\) both have uniform value law but different polar radical sizes.

## 6. Reverse reduction and precedent

For a given odd \(M\) and unit \(u\), the laws of \(x^2\) and \(u x^2\) for uniform \(x\bmod M\) match if \(u\) is a square unit, by a bijective rescaling. Conversely if they match, \(1\) is in the latter support, implying \(u\) is a square unit. This is a one-variable many-one reduction between the abstract decision problems, not a resolution or an algorithm for unit square-residuosity. All forward data are fully supplied; no hidden polynomial, unknown input, or system is being analyzed.

Local quadratic diagonalizations and Gauss sums are classical. Compare [Dubey–Holenstein, Theorem 5 and the subsequent canonical-form algorithms](https://arxiv.org/pdf/1409.6199) at a supplied prime, [Conway–Sloane on local forms](https://www.maths.ed.ac.uk/~v1ranick/papers/conwaysens.pdf), and [Zhu, Sections 8–8.1](https://arxiv.org/abs/2512.15334) for explicit quadratic-congruence counts. The contribution here is the whole-law comparison that never expands the histogram, uses gcd-only odd-modulus preprocessing and a batch of at most \(n\) specified unit square tests, includes all affine terms and periods, and separates the unconditional two-part. No general bit-polynomial method to perform the odd square decisions, no distinguishing statement about a concrete scheme, and no unconditional hardness class for that predicate are claimed.
