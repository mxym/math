# Orbit-splitting derivatives and permutation signs of modular flags

**Scope.** This note determines a finite-geometric invariant from a binary modulus, not a factorization algorithm. In particular the invariant is constant on *every* modulus with two distinct odd prime divisors, even when the flag and the matrix are chosen using the full input.

Let \(n\ge2\), \(R=\mathbf Z/n\mathbf Z\), and \(\lambda=(\lambda_1,\dots,\lambda_t)\) be a positive composition of \(d\). A flag of type \(\lambda\) is a split chain \(0=V_0\subset V_1\subset\cdots\subset V_t=R^d\) with each successive quotient free of the indicated rank. Equivalently, choose a basis and take its first successive blocks. This is constant rank on all CRT components, not a disjoint union over different local types. The matrix \(g\in{\rm GL}_d(R)\) induces a permutation of this finite flag set. Write \(\sigma_{n,\lambda}(g)\) for its sign, and put
$$
 B_\lambda=\binom d\lambda,\quad
 A_i=\binom{d-1}{\lambda_1,\ldots,\lambda_i-1,\ldots,\lambda_t},\quad
 E_\lambda=\sum_{i<j} A_i\lambda_j.
$$

**Theorem 1 (all moduli).** The sign is computable deterministically in time polynomial in the bit lengths of \(n,\lambda,g\), with no factorization of \(n\) supplied or required. For \(t=1\) it is \(+1\). Otherwise write \(n=2^a r\), \(r\) odd.

- If \(r=p^b>1\) for an odd prime \(p\), and \(a\in\{0,1\}\), the sign is \((\det g/p)^{E_\lambda}\).
- If \(r=1,d=2\), so that \(\lambda=(1,1)\), let \(\eta(g)\) denote the sign of its reduction acting on the three nonzero vectors of \(\mathbf F_2^2\). The result is \(\eta(g)\) at \(a=1\), \(\eta(g)(-1)^{(\det g-1)/2}\) at \(a=2\), and \(+1\) at \(a\ge3\). In the middle formula any odd integer representative of the determinant gives the same parity.
- In all other cases the sign is \(+1\).

The integer \(E_\lambda\) is odd precisely when two parts of \(\lambda\) are odd and the binary digits above the units bit of all the parts are pairwise disjoint. In particular \(E_\lambda\) odd forces \(B_\lambda\) even.

**Theorem 2 (local elementary-divisor strata).** Over \(\mathbf Z/p^b\mathbf Z\) with \(p\) odd, fix the multiset of elementary exponents \(s\in\{0,\ldots,b\}\) of a submodule of \(R^d\): the normal form has a summand \(p^sR\) in each corresponding coordinate, including the zero summands \(s=b\). Let \(\lambda_s\) be the multiplicities, in increasing exponent order. Zero-multiplicity parts can be dropped. The permutation sign of the action on this entire stratum is again \((\det g/p)^{E_\lambda}\). Thus, for odd residual characteristic, only the multiplicities matter for the sign, not the prime-power depth or the gaps between distinct elementary exponents. This local theorem does not treat globally supplied, possibly different elementary types at different primes as factor-free input data.

## 1. A derivative from full-length orbit splitting

Let \(p\) be odd, \(R_p=\mathbf Z/p^b\mathbf Z\), and \(s=v_2(p-1)\). Choose \(u\in R_p^*\) whose order, and whose order modulo \(p\), are both \(2^s\). Such a lift exists because the reduction kernel is a \(p\)-group: take a lift of an element of order \(2^s\) in \(\mathbf F_p^*\) and raise it to \(p^{b-1}\). The resulting residue remains a nonsquare. This choice is only for the proof, not a step of the evaluation algorithm.

On \(R_p e_1\oplus R_p^{d-1}\), let \(h={\rm diag}(u,1,\ldots,1)\). For every \(k\) with \(0<k<2^s\), the projection onto the first summand is \((u^k-1)^{-1}(h^k-I)\), since \(u^k-1\) is a unit. A submodule is fixed by \(h^k\) exactly when it splits across these two summands. The same test applies to every member of a flag. Thus the only \(h\)-orbits are singleton split objects and orbits of the full length \(2^s\).

Suppose the entire family and its split subfamily have sizes \(P(p)\) and \(Q(p)\) with \(P,Q\in\mathbf Z[X]\) and \(P(1)=Q(1)\). The parity of the number of full-length orbits is
$$
 \frac{P(p)-Q(p)}{2^s}
   \equiv (P-Q)'(1)\pmod2.
$$
Indeed the Taylor remainder for integer polynomials is divisible by \((p-1)^2\), and \((p-1)/2^s\) is odd. Each full-length orbit contributes \(-1\). This relates the sign to a derivative at \(1\) without enumerating points or cycles.

For either family in the theorems, the sign is a group character. Elementary transvections have odd order (a power of \(p\)), hence even permutation sign, and elementary matrices together with diagonal units generate the local general linear group by row elimination using a unit pivot. Coordinate permutations of \({\rm diag}(u,1,\ldots,1)\) are conjugate; the sign of a general diagonal matrix therefore depends only on the product of its diagonal entries. The diagonal character is trivial on the reduction kernel (which has odd order) and on squares. Since the residue multiplicative group is cyclic, the sign on \(h\) determines which of the two functions \(1,(\det g/p)\) occurs.

## 2. The flag calculation at odd primes

Set \(D=\sum_{i<j}\lambda_i\lambda_j\). Over \(\mathbf F_p\), echelon flag cells are indexed by multiset words of content \(\lambda\) and have sizes \(p^{\operatorname{inv}(w)}\) (using the opposite echelon convention reverses the words and gives the same sum). Indeed one can echelon the first subspace, record its pivots, and in the quotient echelon the next subspace on the remaining coordinates. Each pair of distinct blocks has one free entry if its order in the pivots is the chosen inversion orientation. This is the usual Gaussian multinomial \(G_\lambda(X)=\sum_w X^{\operatorname{inv}(w)}\). Reversing the words complements the inversion count to \(D\), so
$$
 G_\lambda(1)=B_\lambda,\qquad G_\lambda'(1)=\tfrac D2 B_\lambda.
$$
Its constant coefficient equals one. Passing to \(R_p\) multiplies the flag count by \(p^{(b-1)D}\). To see this, use the orbit of the coordinate flag under \({\rm GL}_d(R_p)\). The stabilizer consists of block upper triangular invertible matrices, reduces surjectively onto the field stabilizer, and its reduction kernel has \((b-1)D\) fewer independent base-\(p\) digits than the whole group kernel, precisely the entries below the diagonal blocks forced to stay zero. Thus \(P(X)=X^{(b-1)D}G_\lambda(X)\).

For a split flag the line enters at exactly one step \(i\), and the remaining steps form a flag on the complement with type \(\lambda-\mathbf e_i\). Its cross-block dimension is \(D_i=D-(d-\lambda_i)\). Consequently
$$
 Q(X)=\sum_i X^{(b-1)D_i}G_{\lambda-\mathbf e_i}(X),\qquad
 Q(1)=\sum_i A_i=B_\lambda.
$$
The derivative difference is
$$
 P'(1)-Q'(1)
   =(b-\tfrac12)\sum_i A_i(d-\lambda_i)
   =(2b-1)\sum_{i<j}A_i\lambda_j,
$$
because \(A_i\lambda_j=A_j\lambda_i\) for \(i\ne j\). Section 1 proves the odd-local sign. The local number of flags is \(B_\lambda\) modulo 2 when \(p\) is odd.

To make its parity explicit, for \(d\ge2\) use
$$
 E_\lambda=(d-1)\sum_{i<j}\binom{d-2}{\lambda-\mathbf e_i-\mathbf e_j}.
$$
A multinomial is odd exactly when the digits of its parts are pairwise disjoint: expand \((X_1+\cdots+X_t)^m\) using the binary digits of \(m\) over \(\mathbf F_2\). For \(d\) odd the prefactor kills the sign. For \(d\) even there are an even number of odd parts. If there are zero odd parts, subtracting two units creates two odd parts; if there are four or more, subtracting two units cannot remove all but at most one odd part. In both cases every term vanishes modulo 2. If there are exactly two, the only possible nonzero term subtracts one from both. This removes their units bits and leaves all higher bits unchanged. This proves the stated criterion, and the original two odd parts make \(B_\lambda\) even.

## 3. Elementary-divisor strata at odd primes

For the coordinate submodule with exponents \(s_i\), written in increasing order, an invertible \(g\) is in the stabilizer if and only if its entry \(g_{ij}\) is in \(p^{s_i-s_j}R_p\) whenever \(s_i>s_j\). This is exactly preservation by inclusion, which is equality on the finite submodule. Diagonal normal form (or Smith over \(\mathbf Z\) on the inverse image in \(\mathbf Z^d\)) puts all submodules of the specified type in this orbit. The stabilizer reduces surjectively onto the field block parabolic indexed by distinct exponents. At a cross-block entry from a lower exponent \(r\) to a higher exponent \(u\), the field parabolic imposes zero, and the extra local restriction eliminates \(u-r-1\) independent digits in the reduction kernel. Thus
$$
 P(X)=X^{W}G_\lambda(X),\qquad
 W=\sum_{r<u}\lambda_r\lambda_u(u-r-1).
$$
For a split submodule the first line contains the unique ideal \(p^rR_p\) for some \(r\) with \(\lambda_r>0\); the complement has multiplicities \(\lambda-\mathbf e_r\). The count is a sum \(Q\) of the corresponding polynomials, so \(P(1)=Q(1)\). Removing one exponent \(r\) decreases \(W\) by \(\sum_{u\ne r}\lambda_u(|u-r|-1)\), and decreases \(D\) by \(d-\lambda_r\). The derivative contribution for each unordered pair of blocks therefore gives
$$
 P'(1)-Q'(1)=\sum_{r<u} A_r\lambda_u(2(u-r)-1)\equiv E_\lambda\pmod2.
$$
The argument in §1 proves Theorem 2. In particular, globally fixed common multiplicities on all odd components are enough for the same CRT cancellation as for flags, but the arithmetic evaluation claim of Theorem 1 needs no elementary-divisor specifications at all.

## 4. The dyadic component

For \(d\ge3\), each elementary transvection is a commutator, by \([I+xE_{ij},I+E_{jk}]=I+xE_{ik}\) for distinct indices. Therefore the sign is determined by the diagonals. At \(a=1\) the only unit is one, giving the trivial sign.

For \(a\ge2\), consider the lift to \(\mathbf Z/2^a\mathbf Z\) of each flag echelon cell modulo \(2\). To describe its coordinates, let \(I\) be the pivot set of the first subspace after reduction. The projection to its pivot coordinates is an isomorphism on this subspace (its restriction is invertible modulo \(2\)); hence the subspace is the graph of a unique matrix \(T\) from the pivot coordinates to their complement. Its entries have domains either \(R\) or \(2R\), according to the field echelon zero constraints. The quotient is the complement, by \((x,y)\mapsto y-Tx\); proceed recursively with the remaining flag. The total number of parameters is \(D\). Every diagonal matrix preserves each cell and acts by individual unit scalings of these parameters: on \(T\) it acts as \(T\mapsto g_{I^c}Tg_I^{-1}\), and the induced quotient map is the restriction of the diagonal matrix to the complement, independent of \(T\). This justifies the product description without assuming a field echelon form exists verbatim over a local ring. All coordinate sets have even size. For a nontrivial flag with \(d\ge3\), \(D\ge2\), so each individual coordinate permutation is repeated an even number of times. The sign is \(+1\) on every cell and hence on their union.

For \(d=2\) and the nontrivial flag, use the two projective charts \([x:1]\), \(x\in R\), and \([1:2z]\), \(z\in\mathbf Z/2^{a-1}\mathbf Z\). A diagonal \({\rm diag}(u,1)\) acts as multiplication by \(u\) in the first and by \(u^{-1}\) in the second. The sign of odd-unit multiplication on \(\mathbf Z/2^c\mathbf Z\) is one at \(c=0,1\) and \((-1)^{(u-1)/2}\) at \(c\ge2\). For \(c=2\) this follows from the two odd residues; for \(c\ge3\), all cycles on the odd residues have equal length dividing \(2^{c-2}\) (start from \(u^2\equiv1\bmod 8\), then square). They occur an even number of times, and the even residues reduce the calculation to \(c-1\). The two chart signs thus give \((-1)^{(u-1)/2}\) only at \(a=2\), and give one otherwise.

For \(I+E_{12}\), the first chart is a single even cycle. In the second chart the \(k\)-th iterate is \(z/(1+2kz)\). The period on the nonzero valuation stratum \(v_2(z)=j\) is \(2^{\max(0,a-2-2j)}\). An even-period stratum contains \(2^j\) cycles, since it has \(2^{a-2-j}\) points. Only \(j=0\) can contribute odd sign, and it gives exactly one even cycle when \(a\ge3\). The zero point is fixed. Thus the transvection has sign \(-1\) for \(a=1,2\) and \(+1\) thereafter. The opposite transvection is conjugate, their integer powers cover the elementary matrices, and at modulus two the diagonal is trivial. These calculations give all three stated local characters.

The size of the dyadic flag set for \(t>1\) is odd if \(a=1\) and even if \(a\ge2\), by \(2^{(a-1)D}G_\lambda(2)\) and the constant coefficient of \(G_\lambda\). This size assertion is distinct from the sign.

## 5. CRT cancellation and bit complexity

The flag set over a product ring is the Cartesian product of the same flag type over each prime-power component. For permutations on \(X\times Y\), the product action has sign \(\sigma_X^{|Y|}\sigma_Y^{|X|}\). At odd primes all local signs are trivial if \(E_\lambda\) is even. If \(E_\lambda\) is odd, their sizes are all even. Thus two odd components kill every local contribution by even repetition. A dyadic local term could be nontrivial only for \(d=2\), \(\lambda=(1,1)\), whose odd component, if present, always has even size; this kills the dyadic term in every mixed case. A dyadic factor with \(a\ge2\) also kills any odd-component term by even repetition. The remaining single odd component with \(a=0,1\) survives precisely as stated in Theorem 1.

The \(2\)-part of \(n\) is read by divisions by two. Determine whether its odd part \(r>1\) is a prime power by testing exponents at most \(\lfloor\log_2 r\rfloor\) using exact integer roots (including exponent one) and testing a matching base for primality with [Agrawal–Kayal–Saxena](https://annals.math.princeton.edu/2004/160-2/p12). This recognizes only prime powers; it does not factor a general composite. The Legendre symbol and dyadic signs are then evaluated with usual bounded-bit modular operations. One can compute the determinant of an integer matrix of representatives by fraction-free elimination and reduce modulo the required modulus; the intermediate sizes are polynomial by the minors bound. The parity of \(E_\lambda\) is given directly by the bit test in §2. No step builds the finite flag set and no step after a failed prime-power test requests any of the odd prime factors. The conclusion about this invariant does not rule out other invariants or other algorithms reading the full integer.

## Prior scope and exact checks

- [Berget–Huang, *Cyclic sieving of finite Grassmannians and flag varieties*, §§2.3, 4 and Theorem 4.3](https://arxiv.org/pdf/1106.1928) already determines fixed-point counts for finite-field torus actions, in particular the rank-one diagonal case over a field used here. The field sign is a specialization of those orbit data, not a novelty claim. The local lift formula, derivative reduction for split subfamilies, elementary-divisor depth independence, dyadic exceptions and binary-modulus CRT evaluation are the scope of this note.
- Classical subgroup enumeration by [Birkhoff](https://doi.org/10.1112/plms/s2-38.1.385) precedes the count in §3; the count was derived directly from the stabilizer to display the dependency needed for the sign. The scalar quadratic-character principle is the classical Zolotarev setting, not new here.
- Exact checks generated small flag/submodule orbits as literal subsets of residue vectors and counted the cycles of generators, independently of the derivative. They match 664 checks on 70 flag sets (including odd composite and mixed moduli, and the dyadic exceptions up through \(2^6\)) and 496 checks on 36 odd-local elementary types. A separate integer run checked the exact binary criterion against the multinomial sum on all 32,767 compositions of dimensions 1 through 15. These finite controls are supplementary; the proof covers arbitrary dimensions and moduli.
