# Exact bit reconstruction at the rational separation threshold

## Statement

Let \(s_i\) be positive integers encoded in binary. Suppose unknown \(F\) is an invertible rational linear recurrence of order at most \(d\), and one is given the \(2d\) explicit rational readings
\[
                        F(s_i n),\qquad 0\le n<2d,
\]
for every \(i\). Suppose \(d<\eta_{\mathbb Q}\), with the exact threshold of Theorem B in PROOF.md. There is a deterministic bit-polynomial algorithm returning the monic minimal annihilator and corresponding initial values of \(F\). Time is polynomial in \(d\), the total bit length of the written observations, and the total bit length of the periods. The algorithm does not need the prime divisors of the periods or the value of \(\eta_{\mathbb Q}\). It does not form rational powers having exponentially many output bits. The strict bound may alternatively be verified from the input in polynomial time at this numerical order cap, by §4 below. The case \(d=0\) gives the zero sequence. All readings must start at the same origin for this bit bound (if the readings start at a known common index \(R\), return the shifted sequence \(F(R+n)\)); no claim concerns translating individually delayed streams to that origin at small bit cost.

This is an exact algorithm for the specific promised rational recurrence model. In particular it does not treat arbitrary coefficients, unknown sample errors, or data given only with numerical precision.

## 1. Recover the known decimations

First recover the minimal annihilator \(B_i\) of the decimated sequence \(F(s_i n)\). Its order is at most \(d\), since a shift representation for \(F\) restricts by powering its shift matrix. Try orders \(r=0,1,\ldots,d\) and solve the linear equations in the coefficients of a monic recurrence at all available \(2d-r\) positions. Require a nonzero constant coefficient for \(r>0\): if possible it can be chosen in the affine solution set by finding whether that coordinate is identically zero. The all-zero vector passes order zero. A feasible fit defines an invertible recurrence with the given prefix. It agrees with the actual decimation forever: their difference has order at most \(r+d\le2d\), and its first \(2d\) consecutive values are zero. Hence the least feasible order is correct. All this uses polynomially many exact rational linear operations with polynomial bit sizes, e.g. by denominator clearing and determinant bounds.

Factor \(B_i\) over \(\mathbb Q\), using deterministic rational polynomial factorization [LLL]. For any monic irreducible factor \(S\) with root \(\beta\), the coefficient of \(\beta^n\binom n\ell\) is \(h_{i,S,\ell}(\beta)\) with \(h_{i,S,\ell}\in\mathbb Q[X]\) of degree \(<\deg S\). Indeed the coefficient expansion is Galois equivariant, its coefficient at \(\beta\) is fixed by the stabilizer of \(\beta\) in a splitting field, and thus belongs to \(\mathbb Q(\beta)\). An explicit trace-basis representation for the decimation is
\[
 \sum_{S,\ell}\binom n\ell\
        \operatorname{Tr}_{\mathbb Q(\beta)/\mathbb Q}
          \big(h_{i,S,\ell}(\beta)\beta^n\big).
\]
Find these polynomials from the first \(\deg B_i\) values using linear equations and traces of multiplication on the power bases; only powers of polynomial numerical exponent are needed here. The evaluation map is invertible by the uniqueness of the Jordan binomial expression (PROOF.md (2)) and the free initial segment of an invertible recurrence. Set the target coefficients at indices beyond the known multiplicity to zero. An empty factor list for \(B_i=1\) has no coefficients.

## 2. A polynomial-size root envelope, even with cancellations

Take a primitive integer multiple \(\widetilde B_i\) of \(B_i\), and choose an integer upper bound \(H_i\ge1\) for \(\log\|\widetilde B_i\|_2\), for example \(1+\deg \widetilde B_i\) plus the sum of the binary lengths of its coefficients. Every root \(\beta\) of \(B_i\) satisfies \(h(\beta)\le H_i\), where \(h\) is the absolute logarithmic height. This follows because the Mahler measure of the primitive minimal polynomial is at most that of \(\widetilde B_i\): the other integer factors have measure at least one. Jensen's unit-circle formula for Mahler measure, with the quadratic mean of the polynomial on that circle, bounds the latter measure by \(\|\widetilde B_i\|_2\).

Use the explicit rational cutoff
\[
                         T_i=10^7(d+1)^4 H_i .
\]
In degrees \(k\ge3\) Voutier's lower bound [V] on a nonzero nontorsion algebraic number gives
\[
        h(\lambda)>\frac1{4k}
                   \left(\frac{\log\log k}{\log k}\right)^3
                   >\frac1{10^7(d+1)^4}\quad (k\le d).
\]
For the last inequality, \(\log\log k>1/100\) and \(\log k\le k\) suffice. In degree one the height of a nonzero rational other than \(\pm1\) is at least \(\log 2\). In degree two a nonmonic primitive polynomial, or a monic one with constant term of absolute value at least two, gives Mahler measure at least two. For a monic quadratic of norm \(\pm1\) an irreducible nonreal pair has norm \(1\), modulus one, and integral trace between \(-2\) and \(2\), hence roots of unity. In the remaining real nontorsion case the larger absolute root is at least the golden ratio: a nonzero integral difference of reciprocal absolute roots is at least one, or an integral sum of distinct reciprocal absolute roots is at least three. This supplies the same crude bound in the remaining degrees. Here we use \(h(\lambda^s)=s h(\lambda)\).

Say an original characteristic root \(\lambda\) is *visible* in sensor \(i\) if \(\lambda^{s_i}\) is a root of \(B_i\). Some bins can cancel so that a characteristic root is not itself visible in any sensor. A polynomial containing all visible roots is obtained as follows.

* If \(s_i\le T_i\), form \(B_i(X^{s_i})\) and keep its irreducible factors of degree at most \(d\). Although \(s_i\) was given in binary, its numerical size in this branch is polynomial in the input measures.
* If \(s_i>T_i\), every original root of degree at most \(d\) visible in that sensor must be a root of unity: otherwise its power has height \(>H_i\). Any root of unity of degree at most \(d\) has order at most \(2d^2\). In fact if its order is \(m\), then its degree is \(\varphi(m)\) and
  \(\varphi(m)^2/m=\prod_{q^e\parallel m}q^{e-2}(q-1)^2\ge1/2\);
  only \(q=2,e=1\) contributes a factor less than one. It is enough to include, once globally if needed, all irreducible factors of degree at most \(d\) of the polynomials \(X^m-1\) for \(m\le2d^2\). This includes every visible root of those large-step sensors, without testing their high powers.

Take the square-free monic product \(V\) of the resulting distinct factors. We next enlarge it, by a factor of only polynomial size, to contain every original root, including any that never appears directly.

In the actual finite root set, join \(\lambda\) to \(\lambda'\) if they have the same \(s_i\)-th power for any sensor. No alias bin contains roots of two different connected components. If a component contained no visible root, its part of the expansion of \(F\) would have all decimations zero. The Galois group permutes the components and preserves invisibility; taking the sum of all distinct conjugate components would give a nonzero rational invisible sequence of order at most \(d\). Such a sequence contradicts Theorem B since \(d<\eta_{\mathbb Q}\le\delta_{\mathbb Q}\). Therefore each component has a visible \(\lambda_0\). Along its paths the successive root ratios are roots of unity, so \(\lambda/\lambda_0\) is a root of unity for every root \(\lambda\) in that component. Its degree over \(\mathbb Q\) is at most \(d^2\), by considering the compositum of the fields generated by the two **endpoints**. Applying the displayed totient bound gives order at most
\[
                               M=2d^4 .
\]
No product of degrees along a path is required.

For every \(1\le m\le M\), form the resultant of \(V(Y)\) and \(X^m-Y^m\) in \(Y\), whose roots are all \(m\)-th root-of-unity multiples of the roots of \(V\). Extract every distinct monic irreducible factor of degree at most \(d\); call the resulting list \(\mathcal R\). It now contains every original minimal root polynomial. Each resultant has degree at most \(m\deg V\) and coefficients of polynomial bit size, by the determinant bound for the Sylvester matrix after clearing denominators. They can be formed by polynomial-size work, e.g. by degree-bounded interpolation of determinant evaluations, then factored by [LLL]. If \(V\) is empty, the visibility argument already forces \(F=0\).

## 3. Solving the full affine fibre on the envelope without huge powers

Allow an unknown \(g_{P,j}\in\mathbb Q[X]/(P)\) for every \(P\in\mathcal R\) and \(0\le j<d\), without initially limiting the total number of nonzero factors. Their proposed sequence is
\[
  F_g(n)=\sum_{P,j}\binom nj\
           \operatorname{Tr}_{\mathbb Q(\lambda)/\mathbb Q}
               \big(g_{P,j}(\lambda)\lambda^n\big),
   \qquad P(\lambda)=0.                                         \tag{A}
\]
There are polynomially many rational unknowns. The goal is to impose equality with each **whole recovered decimation**. Merely fitting the original \(2d\) positions in this larger space would not suffice. The true sequence belongs to (A). Moreover PROOF.md §4 shows that any nonzero rational invisible sequence has at least one individual characteristic root of degree at least \(\eta_{\mathbb Q}\), independently of its total order. Every root of (A) has degree at most \(d<\eta_{\mathbb Q}\), so equality of the whole decimations will give a unique solution even in this enlarged linear space.

Fix a sensor \(i\) with \(s=s_i\), and a monic irreducible reference factor \(R\in\mathcal R\). Work in \(E=\mathbb Q[\alpha]=\mathbb Q[Y]/(R)\), \(\alpha=Y\bmod R\). For every source factor \(P\in\mathcal R\) use the finite separable \(E\)-algebra
\[
                A=E[X]/(P),\qquad
                C_s(X)=\prod_{\substack{1\le m\le M\\m\mid s}}
                                 (X^m-\alpha^m)\quad\text{in }A.
\]
In an algebraic closure of \(E\) the algebra has one component per \(P\)-root \(\lambda\), and the kernel \(K_{P,R,s}\) of multiplication by \(C_s\) consists exactly of the components with \(\lambda^s=\alpha^s\). To see the converse in this equality, if the \(s\)-powers agree, the ratio is a root of unity of degree at most \(d^2\) and hence of order \(m\le M\) dividing \(s\). All factors were taken, with the same argument valid for any extra candidates, not just actual roots. No field containing all roots needs to be constructed. Multiplication by \(g_{P,j}(X)\) preserves this kernel and its trace over \(E\) on the kernel is
\[
             \sum_{\substack{P(\lambda)=0\\\lambda^s=\alpha^s}}
                         g_{P,j}(\lambda).
\]
This follows by taking the trace after the separable extension, where the map is diagonal. Thus the exact bin sums over \(P\in\mathcal R\) are explicit \(E\)-valued \(\mathbb Q\)-linear forms in the unknown coordinates.

To get the prescribed bin value for each \(\ell\), combine the original-index sums by the integer triangular coefficients
\[
 b_{j,\ell}(s)=[z^j]\big((1+z)^s-1\big)^\ell,\qquad
 \binom{s n}{j}=\sum_{\ell\le j} b_{j,\ell}(s)\binom n\ell .
\]
They require only truncated polynomial powers of degree at most \(d-1\), with coefficients of bit size polynomial in \(d\) and \(\log(s+1)\).

For the demanded right-hand side at a particular \(\beta=\alpha^s\), if \(s\le T_i\) compute this power exactly in \(E\), test the finitely many factors \(S\) of \(B_i\) at \(\beta\), and evaluate \(h_{i,S,\ell}(\beta)\) if present, zero otherwise. If \(s>T_i\), first test whether \(\alpha\) has order \(m\le2d^2\) by bounded powers. If so compute the power with exponent reduced modulo \(m\) and proceed as before. Otherwise no \(B_i\)-root equals it, by the same height bound, so the demanded value is zero and \(\alpha^s\) itself is never computed. This is why vanishing bins of non-torsion candidates cause no oversized intermediate integer, even if their roots cancel and none of those \(s\)-th powers is seen.

Do this for one root of **every** candidate reference factor \(R\). Since all coefficients and constraints are Galois equivariant, it also imposes the equations at all conjugate roots of every reference factor and hence all candidate bins. Every nonzero bin of an observed decimation has at least one actual preimage in \(\mathcal R\), by the visibility construction. No equation for an observed nonzero bin is lost. Equating the \(E\)-valued expressions in power-basis coordinates yields a rational linear system. By existence and uniqueness just proved, its solution is exactly the true sequence.

For each factor \(P\), if some \(g_{P,j}\ne0\) take the largest such \(j\) and include \(P^{j+1}\) in the output annihilator. A nonzero polynomial modulo an irreducible factor is nonzero at all its conjugate roots, so this rule is exactly the minimal annihilator of the sequence. Its initial values to that degree are computed by (A), which now needs only moderate powers.


## 4. Certifying the strict bound without factoring the periods

Given a positive integer bound \(d\), the two tests \(d<\eta_{\mathbb Q}\) and \(d<\delta_{\mathbb Q}\) are themselves deterministic polynomial time in **the numerical value** of \(d\) and the written periods. In the proposed reconstruction input there are already \(2d\) explicit rational readings per sensor, so this is polynomial bit time in that input model. The test does not require either complete prime factorization of the periods or the numerical value of an arbitrarily large threshold.

For an odd prime to be used in a hitting set of either total weight at most \(d\), its weight \(q-1\) must be at most \(d\). Sieve all odd primes \(q\le d+1\), recording the periods they divide by ordinary binary remainder tests. For pairwise separation include the prime \(2\) freely whenever it helps, since its weight is one. For zero detection try separately the cases without or with \(2\); in the latter case it consumes a factor two of the budget. Then enumerate increasing subsets of the eligible odd primes, stopping each branch when its weight product exceeds the remaining budget. Accept an at-most-\(d\) witness to failure of the strict bound exactly when some subset covers every period index. If a period is one its incidence row is empty and this test finds no witness; an empty list of periods is handled by the empty hitting set.

The enumeration is polynomial in \(d\), despite the general hitting-set obstruction for the algebraically closed cardinality model. The odd weights are distinct integers at least two. Every subset with product \(W\le d\) contributes at least \(d^{-2}\) to the sum of \(W^{-2}\) over all subsets, which is at most
\[
                   \prod_{j=2}^{\infty}(1+j^{-2})< e .
\]
Indeed use \(\log(1+x)\le x\) and \(\sum_{j\ge2}j^{-2}<1\). There are thus fewer than \(e d^2\) admissible nodes, and each can be extended or rejected using at most \(d\) divisibility/weight label choices. The algorithm gives a small hitting witness if the bound fails. The explicit trace witnesses of PROOF.md §4 then show failure of universal zero testing or universal injection on the bounded-order class; this does **not** mean that every individual observed table is ambiguous. This certification costs polynomial time in \(d\), not in \(\log d\) alone in a separate input model with no readings.

## 5. Bit complexity and limitations

All number fields \(E\) or \(\mathbb Q(\lambda)\) used explicitly have degree at most \(d\). The algebras \(A\) have dimension at most \(d^2\) over \(\mathbb Q\). Their multiplication tables in tensor power bases have rational entries of polynomial bit size. The multiplication kernels and traces above use exact linear algebra, not a number-field unit group, exact \(s\)-power root extraction, or a global splitting field. They may be calculated over \(E\) or by expanding its operations over \(\mathbb Q\); in the latter description one can select an \(E\)-basis from a spanning list using rational rank tests on the coordinate copies. Bounds for the bit size of bases and matrix entries follow by clearing denominators and determinant estimates. The product defining \(C_s\) has polynomially many factors and only polynomial-size numerical exponents. To make intermediate bit bounds explicit, one may clear a common denominator for the fixed multiplication table and for each factor vector separately. Sequential multiplication of the cleared vectors then uses at most an additional factor linear in dimension in the norm bound at each step; denominator logarithms and numerator bit sizes grow at most additively across the factors. Binary arithmetic on the written \(s_i\) is only used for modest-index binomial coefficients, division tests \(m\mid s_i\), and reduction of torsion exponents. Thus the claim is a bit bound in the written data and not arithmetic complexity that overlooks rational powers of enormous bit length.

We do not claim that evaluating the optimal threshold itself is polynomial in arbitrary binary periods, nor that a merely unique discrete sparse fit in a general model is efficiently recoverable. Here the stronger individual-root degree obstruction is what makes the enlarged affine problem injective. The algorithm uses rational **polynomial** factorization, not integer factorization. See UPSTREAM.md for the classical height and polynomial algorithms and for the distinction from decimated Prony methods that add shifted samples.
