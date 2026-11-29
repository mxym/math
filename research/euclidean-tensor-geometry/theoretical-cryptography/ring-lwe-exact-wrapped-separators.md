# Exact separators for supplied wrapped Gaussian ring-row laws

A block of wrapped responses can be a conditional separator for a known forward law, but an unwrapped Schur complement, a split noiseless image, or an algebraic change of coordinates does not by itself certify this. We give an exact criterion. It separates a finite fiber test, an ordinary Gaussian test, and an orthogonal splitting test on a grid-lift lattice. For the usual same-width spherical dyadic forward law, testing separation by **one complete ring row** takes deterministic polynomial bit time for every supplied modulus, without factoring it; such a separator is possible only if one side was already independent of the other rows.

All probability laws, matrices, and coordinate partitions in this note are supplied in advance. The output concerns identities between these laws. It is not sample classification, recovery, or an algorithm for search or decision Ring-LWE.

## 1. The criterion

For blocks \(A,B,S\), let \(T_D=\mathbb R^{d_D}/\mathbb Z^{d_D}\). Take a finite subgroup \(C\leq T_A\times T_B\times T_S\), a uniform \(U\in C\), and an independent real \(G\sim N(0,\Sigma)\), \(\Sigma\succ0\). The given law is
\[
                             Y=U+G\bmod\mathbb Z^{d_A+d_B+d_S}.
\]
Retain only the displayed marginal if other coordinates were present. Write
\[
 C_0=\{(u_A,u_B):(u_A,u_B,0)\in C\},\quad
 D_A=\pi_A C_0,\quad D_B=\pi_B C_0,\quad
 \Lambda=\{\ell\in\mathbb R^{d_S}:\ell\bmod\mathbb Z^{d_S}\in \pi_S C\}.
\]
With \(Q=\Sigma_{SS}^{-1}\), let \(B_A=\Sigma_{AS}Q,\ B_B=\Sigma_{BS}Q\) and \(R_{AB}=\Sigma_{AB}-\Sigma_{AS}Q\Sigma_{SB}\). For each \(\ell\in\Lambda\), choose any \((u_A,u_B,\ell\bmod\mathbb Z^{d_S})\in C\). The maps
\[
        h_A(\ell)=u_A-B_A\ell\bmod D_A,\qquad
        h_B(\ell)=u_B-B_B\ell\bmod D_B
        \tag{1}
\]
are homomorphisms from \(\Lambda\) to \(T_A/D_A,T_B/D_B\). The choice of lifts has no effect on them. View \(\Lambda\) with inner product \(x^{\mathsf T}Qy\), and let \(\Lambda=\perp_i\Lambda_i\) be its intrinsic orthogonal decomposition into nonzero indecomposable factors.

**Theorem.** The conditional independence \(Y_A\perp Y_B\mid Y_S\) holds exactly when:
1. \(C_0=D_A\times D_B\);
2. \(R_{AB}=0\);
3. each \(\Lambda_i\) is killed by at least one of \(h_A,h_B\).

Equivalently, in (3) there is one orthogonal lattice splitting \(\Lambda=\Lambda^{(A)}\perp\Lambda^{(B)}\) such that \(h_B(\Lambda^{(A)})=h_A(\Lambda^{(B)})=0\). Dimensions zero can be interpreted by empty matrices and the rank-zero lattice.

When the three tests pass, separation holds for **every** conditioning point for the continuous conditional distribution. When a test fails, independence already fails at \(Y_S=0\), and it fails for Haar-almost every other conditioning point. In particular there is no need to test a numerical width by evaluating transcendental equalities, and the answer is unchanged when the entire covariance is multiplied by any positive constant.

If the test succeeds, the positive joint density is exactly
\[
                      p(y_{A},y_{B},y_S)
        =\frac{p_{AS}(y_A,y_S)\,p_{BS}(y_B,y_S)}{p_S(y_S)}.       \tag{2}
\]
All three marginal laws are again specified by projected finite groups and principal covariance matrices. This allows a forward contraction to use the smaller marginals. It does not assert that either marginal is easy to evaluate in every instance. After a supplied full-row-rank integer torus map \(M\), apply the test to \(MC\) and \(M\Sigma M^{\mathsf T}\). In particular an invertible modular chart does not by itself certify a product noise law in its integer lift.

## 2. Proof: the lift, the fiber, and the surviving characters

Fix a real representative \(s\) of \(Y_S\). Conditional on it, the lift variable \(\ell\in\Lambda\) has mass proportional to
\[
                              e^{-(s-\ell)^{\mathsf T}Q(s-\ell)/2}.
                              \tag{3}
\]
Indeed, for each point of \(\pi_S C\) the number of \(C\)-lifts is the same; enumerating integer windings of \(G_S\) produces precisely \(G_S=s-\ell\). Conditional on \(\ell\), the remaining finite shift is uniform on the translate of \(C_0\) with representative \((u_A,u_B)\). The ordinary conditional Gaussian has the deterministic means \(B_A(s-\ell),B_B(s-\ell)\) plus a common centered Gaussian residual with covariance
\[
 R=\Sigma_{A\cup B,A\cup B}
             -\Sigma_{A\cup B,S}Q\Sigma_{S,A\cup B}.
\]
The finite fiber randomness and residual may be drawn independently of (3). This description gives the continuous version of the conditional law, by locally normally convergent positive Gaussian sums.

Use integer row characters \(a,b\) on \(T_A,T_B\), respectively (written as column vectors in quadratic expressions). For \((a,b)\) not trivial on \(C_0\), the mixed character expectation is zero. Otherwise the conditional mixed character is
\[
 e^{2\pi i(a^{\mathsf T}B_A+b^{\mathsf T}B_B)s}
     e^{-2\pi^2(a,b)^{\mathsf T}R(a,b)}
     \mathbb E_{s}\!\left[
       e^{2\pi i(a^{\mathsf T}(u_A-B_A\ell)+b^{\mathsf T}(u_B-B_B\ell))}
                     \right].                                  \tag{4}
\]
The expression inside the expectation, as a function of \(\ell\), is a character of the lattice (no choice of representative on its argument is needed). At \(s=0\) the expectation of **every** lattice character in (3) is strictly positive: after selecting a real linear functional representing the character, Poisson summation expresses its numerator as a Gaussian sum on a shift of the dual lattice, and every term is positive.

If \(C_0\) is a proper subgroup of \(D_A\times D_B\), its annihilator properly contains the annihilator of the product. This is finite duality on rational grid groups; the annihilating characters lift to integer torus characters. Some \((a,b)\) then has nonzero mixed expectation at 0 while at least one marginal expectation is zero, proving necessity of test 1.

Now assume test 1. It suffices to consider \(a,b\) trivial on \(D_A,D_B\), respectively, since all excluded mixed and marginal products vanish. Write \(\chi_a(\ell)=\exp(2\pi i a^{\mathsf T}h_A(\ell))\), and similarly \(\chi_b\). If there is independence at 0, (4) and the two marginal formulas imply
\[
           e^{-4\pi^2 a^{\mathsf T}R_{AB}b}\,
                    \mathbb E_0[\chi_a\chi_b]
                    =\mathbb E_0[\chi_a]\,\mathbb E_0[\chi_b].
                    \tag{5}
\]
There are integers \(m_j\to\infty\) such that \(\chi_a^{m_j}\) and \(\chi_b^{m_j}\) converge to the trivial character on a lattice basis, hence pointwise. For example, use simultaneous recurrence of the two phase vectors on that finite-dimensional torus; a finite orbit returns exactly, and in an infinite orbit compactness gives returns arbitrarily close to zero at unbounded times. Bounded convergence applied to (5) at \(m_j a,m_j b\) makes all three expectations tend to 1. The exponential factor must then tend to 1, forcing \(a^{\mathsf T}R_{AB}b=0\). The finite-group annihilators are full-rank character lattices, so this forces \(R_{AB}=0\), proving test 2. In particular a nonzero residual cross term cannot be canceled by finite shifts, winding correlations, or lift phases.

With the first two tests, (5) reduces exactly to independence of \((h_A(\ell),h_B(\ell))\) on the two quotient tori for (3) at zero, by uniqueness of Fourier coefficients of probability measures on a torus. This independence implies independence of the two indicator events \(h_A(\ell)=0\) and \(h_B(\ell)=0\), even if the image of a homomorphism is dense; singletons are measurable. The [fixed centered Gaussian sublattice equality criterion](https://github.com/mxym/math/blob/c83810af2681bb9bb8f12c6bafd7b5c73698e30e/research/euclidean-tensor-geometry/theoretical-cryptography/lattice-sublattice-independence.md) applies to their kernels. It says two subgroup membership events are independent only if each intrinsic orthogonal factor of the ambient lattice is contained in at least one kernel. This gives test 3; the equality criterion includes subgroups of less than full rank. The two kernel indicators suffice here only because of that strict-equality theorem, not because arbitrary pairs of random variables are determined by one pair of events.

Conversely, (3) on the orthogonal splitting in test 3 is a product even at an arbitrary shifted center \(s\). The two maps then depend on disjoint components. Test 1 factors the finite uniform fiber and test 2 factors the Gaussian residual. Equivalently (4) factors exactly at every frequency, proving the claim for each \(s\). The same proof shows that if the conditions do not hold then some fixed conditional Fourier defect is nonzero at zero. That defect is real analytic in \(s\) (lift sums converge normally on compact complex neighborhoods; the denominator is nonzero on the real locus). Its nonzero real or imaginary part has a zero set of measure zero. This proves the almost-everywhere assertion and establishes equivalence to the usual measure-theoretic conditional independence.

## 3. A polynomial test for one ring row, with arbitrary modulus

Let \(R=\mathbb Z[x]/(x^n+1)\), \(n\) a power of two. In the common power-basis chart for \(R\) or its codifferent, each row has torus \(\mathbb R^n/\mathbb Z^n\), and multiplication by \(x\) acts as the signed cyclic shift \(J\). The canonical metric is a scalar multiple of the coefficient metric in this chart: \(\operatorname{Tr}(\zeta^i\overline{\zeta^j})=n\,\mathbf 1_{i=j}\), and the codifferent is \(R/n\). A supplied public array with a stipulated uniform input in \((R/qR)^k\) therefore gives the finite subgroup \(C\) as its image divided by \(q\); independent same-width spherical Gaussian errors give \(\Sigma=\sigma^2 I\) up to the common chart scale. In particular \(B_A=B_B=R_{AB}=0\), not an assertion about an arbitrary subsequent change of coordinates.

Take \(S\) to be one complete ring row and \(A,B\) any two collections of other complete rows. More generally than the spherical case, suppose a supplied covariance commutes with the simultaneous signed shift on these rows. Its block regression maps are equivariant and \(Q\) is invariant on the \(S\) row. Both kernels in (1) are then \(R\)-submodules of the full rank-one fractional ideal \(\Lambda\subseteq\mathbb Q(\zeta_{2n})\). The finite action of \(J\) permutes the intrinsic orthogonal lattice factors. Every orbit sum spans over \(\mathbb Q\) a nonzero \(J\)-invariant subspace; the characteristic polynomial \(x^n+1\) is irreducible over \(\mathbb Q\). Thus there is only one orbit. An \(R\)-submodule containing one factor contains the whole orbit, so test 3 reduces to \(h_A=0\) or \(h_B=0\) on all of \(\Lambda\).

For rational covariance (or a known common positive multiple of it), these three tests are deterministic bit-polynomial for binary-encoded \(q\). Compute \(C_0,D_A,D_B\) and the order comparison \(|C_0|=|D_A||D_B|\) using integer normal forms of the supplied generator arrays and \(q\mathbb Z^d\). Compute a basis of \(\Lambda\) by Hermite normal form of its scaled generators, carrying the integer combinations giving \(C\)-lifts: the generators are the initial generators of \(\pi_S C\), together with the integer coordinate vectors in \(\mathbb Z^n\) whose lift in \(C\) can be zero. Evaluate (1) on that basis using rational Schur data, checking \(u_D-B_D\ell\in \mathbb Z^{d_D}+\widetilde D_D\) for \(D=A,B\), with \(\widetilde D_D\) any lift of the subgroup. Membership in these supplied rational lattices is another exact integer normal-form calculation. Common covariance scale cancels out of \(B_D\), and can be left unspecified for zero-testing \(R_{AB}\). None of these operations enumerates a size-\(q\) alphabet or needs the primes in \(q\).

The same one-row argument works in any full cyclotomic chart in which the declared Gaussian metric is invariant under multiplication by the field-generating root of unity and the regression maps commute with that multiplication on their respective source and target rows. What was used is rational irreducibility on the conditioned ring row, not a decomposition into degree-one residue fields.

In the dyadic spherical case test 1 plus \(h_A=0\) implies
\[
                            C=D_A\times\pi_{BS}C,
\]
since every \(A\) projection lies in \(D_A\) and \(D_A\times\{0\}\times\{0\}\le C\); subtracting its value gives the other factor. The analogous statement holds for \(B\). Thus the test is equivalent to the asserted unconditional separation of one side. The converse is immediate from the independent spherical errors. This is an obstruction to **new exact one-ring-row separators** in a supplied forward law, not an unrestricted algorithm lower bound. When the supplied law has a certified split, (2) incurs no independence approximation.

## 4. A second computational regime: fixed modulus and bounded metric distortion

The structural test works for any number of conditioning coordinates. Here is one polynomial regime for computing the necessary orthogonal splitting, not requiring an orthogonal lattice basis to be supplied. Suppose the rational conditioning metric \(Q\) obeys \(Q\succeq (b/K)I\), where \(b=\max_i Q_{ii}\) and \(K\ge1\) is a fixed constant, and the denominator \(q\) of \(C\) is fixed. These assumptions permit exponentially large or small common metric scales. We have \(\mathbb Z^d\subseteq\Lambda\subseteq q^{-1}\mathbb Z^d\) for \(d=d_S\).

Enumerate every nonzero \(v\in\Lambda\) with \(v^{\mathsf T}Qv\le b\). Their numerator vectors \(qv\) have squared Euclidean norm at most \(q^2 K\), hence constant-sized support and constant-bounded entries. There are only \(d^{O(q^2K)}\) candidates, and norm and membership tests are exact. Keep those not expressible as \(v=u+w\) with both \(u,w\) strictly shorter in the \(Q\) metric and nonzero; the test uses the enumerated list. Norm descent shows these retained vectors span the entire short-vector lattice \(\Lambda_0\). In particular \(\mathbb Z^d\le\Lambda_0\), because every coordinate vector was short. Join two retained vectors by an edge if their \(Q\) inner product is nonzero. The component spans \(W_i\) are orthogonal and together span the full real space. Every orthogonal splitting of \(\Lambda\) must put each retained vector wholly on one side (an orthogonal split would yield two strictly shorter vectors); the edges put each \(W_i\) on one side.

In general this graph alone is not enough: \(\Lambda/\Lambda_0\) can glue the components. For example, \(\mathbb Z^5+\mathbb Z(1/2,\ldots,1/2)\) in the Euclidean metric has just the five coordinate axes as its short components but has no nontrivial orthogonal splitting. To account for the entire lattice, write \(\Lambda_0=\perp_i L_i\), where \(L_i\) is the integer span of the retained vectors in the \(i\)-th component. Since \(q\Lambda\subseteq\mathbb Z^d\subseteq\Lambda_0\), represent the finite subgroup
\[
                F=\Lambda/\Lambda_0
                      \ \le\ \prod_i(q^{-1}L_i/L_i).
\]
A partition \(X,X^c\) of the component indices is a valid orthogonal splitting if and only if \(F=\pi_X F\times\pi_{X^c}F\); this says exactly that the two orthogonal projections preserve \(\Lambda\). Hence the nonnegative integer function
\[
              f(X)=\sum_{p\mid q}
               v_p\!\left(|\pi_X F|\,|\pi_{X^c}F|/|F|\right)
\]
vanishes precisely on the valid cuts. Its values are given by rational projection plus lattice indices, for instance \(|\pi_X F|=[\,\Lambda_0+\pi_{W_X}\Lambda:\Lambda_0\,]\). It is submodular: for \(K_X=\ker(\pi_X|_F)\) one has \(K_{X\cup Z}=K_X\cap K_Z\) and \(K_X+K_Z\subseteq K_{X\cap Z}\), so \(v_p(|K_X|)\) is supermodular by the subgroup order identity. This makes \(v_p(|\pi_X F|)\) submodular, and taking its complementary-set function preserves submodularity. Factoring the fixed \(q\) is constant work.

For each pair of indices, minimize \(f\) with one forced into \(X\) and one forced out, using [Schrijver's submodular minimization](https://doi.org/10.1006/jctb.2000.1989). The restriction remains submodular. All cuts with value zero are closed under complement and intersection, by symmetry, nonnegativity, and submodularity. Consequently the classes of indices never separated by a zero cut are exactly the finest valid blocks. Projecting \(\Lambda\) onto each resulting block computes a basis by rational linear algebra and HNF. This is polynomial in binary input length for fixed \(q,K\), and now one checks (1) on the bases for the theorem. The enumeration exponent depends on \(q,K\); it is **not** polynomial uniformly in the binary length of an arbitrary growing modulus in this multi-row regime.

## 5. Examples and source boundary

* Without finite shifts, put \(G_A=G_S+V_A\), \(G_B=\tfrac12G_S+V_B\) with mutually independent nondegenerate centered real Gaussians \(G_S,V_A,V_B\), all scalar. The unwrapped and the wrapped \(A,B\) both separate given their respective \(S\). For the wrapped law this is because \(\Lambda=\mathbb Z\), \(h_A=0\) even though \(B_A=1\), and \(R_{AB}=0\). In contrast, if both multipliers are \(1/2\), the unwrapped Schur complement still vanishes but both maps see the one integer winding and separation fails. With two conditioning coordinates, multipliers \((1,1/2)\) and \((1/2,1)\) at \(Q=I\) see different winding components; the wrapped conditional law separates despite both real regressions using both coordinates.
* With independent spherical errors and \(C=\{(z,z,z):z\in(q^{-1}\mathbb Z/\mathbb Z)^n\}\), the middle complete row is not a separator: \(C_0=0\), but both remaining maps act nontrivially on the shared lift lattice. Conversely a supplied subgroup having a genuine independent \(A\)-factor passes the tests at all common widths.
* [Gottard and Panzera, §2 and §2.1](https://doi.org/10.1080/02331888.2024.2400179) give the usual unwrapped-normal conditioning formula with the winding mixture and explain why the ordinary zero-precision-entry implication fails on the torus. The distinction here is an exact criterion including the surviving integer-regression cases and the added finite uniform subgroup. The Gaussian equality ingredient is the earlier fixed note in §2, extending the positive-correlation statement of [Regev and Stephens-Davidowitz, Theorem 5.1](https://arxiv.org/pdf/1502.04796); we use that equality criterion, not just nonnegative correlation. For the geometric computation, [Hemkemeier and Vallentin, §2](https://eccc.weizmann.ac.il/report/1998/052/download/) give Kneser's method starting from short vectors that generate the whole lattice; our short vectors need not generate it and the quotient checks the missing glue. [Chandrasekaran, Gandikota, and Grigorescu](https://doi.org/10.4230/LIPIcs.FSTTCS.2015.151) characterize and efficiently test full orthogonality for binary and ternary Construction-A lattices. The guarantee here finds all orthogonal factors at fixed modulus and the stated metric bound, with no claim of their polynomial exponents or their characterization.
* [Peikert, Regev, and Stephens-Davidowitz, Definitions 2.14–2.15](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) give the torus sample model and uniform-input average-case alternative. The spherical ring example here is its forward law after a **supplied** public array is fixed and the stipulated uniform input is integrated. No shared random covariance prior is integrated in the theorem. It neither supplies a decision oracle nor affects the quantum outer step or any search statement.

The companion standard-library verifier uses rational finite conditional-mass enclosures on small synthetic subgroups and independent exact enumeration of small orthogonal projections to verify the glue logic. The proofs establish the unrestricted structural quantifiers; the checks do not replace them.
