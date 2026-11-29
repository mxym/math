# Canonical comparison of fully supplied equal-width dyadic forward designs

Two supplied dyadic Ring-LWE forward probability laws may agree after a Euclidean isometry of their coefficient tori. At a common spherical width the isometry has no reason, from the noise alone, to respect the original response rows. We give a classical, exact polynomial-time canonical form on explicit classes where the **law's given grid image** recovers those rows. This is an equality problem between fully specified models, not recognition from observations, distinguishing a sample, learning an input, or recovering a design.

## 1. Statements

Let n≥4 be a power of two, q≥3 odd, R=(Z/q)[X]/(X^n+1), and ℓ≥2. For a supplied tuple a=(a_1,…,a_ℓ)∈R^ℓ write A for the N×n coefficient matrix of \(x\mapsto(a_i x)_i\), N=ℓn, and C=im A. The given forward measure is

    U(C/q)+E   on R^N/Z^N,

where E is spherical wrapped Gaussian at any one fixed positive width, common across all N scalar coordinates. In the dyadic canonical embedding, using the trace-dual basis simply rescales the common scalar width. Compare two supplied tuples with the same n,q,ℓ and common width. Equivalence permits any affine torus isometry, including arbitrary permutations and signs of the N scalar coordinates and arbitrary translations. No physical row partition is imposed on equivalences.

Write \(b^*(X)=b(X^{-1})\) in R and \(S=\sum_i a_i a_i^*\). The certificate starts by requiring S to be a unit and forming the modular orthogonal projector and its centered integer lift

\[
             P=A(A^\mathsf T A)^{-1}A^\mathsf T\bmod q,
             \qquad L=\operatorname{center}_q(P).
             \tag{1}
\]

For each coordinate x record the integer row-color vector \(d(x)=((L^k)_{xx})_{1\le k\le N}\). These vectors are constant within each input row. Require that the ℓ row colors are pairwise distinct. Then either of the following extra certificates yields exact canonical comparison.

* **Unit-anchor certificate.** There is a unit a_i. Choose the unit with lexicographically least row color, divide the tuple by it, and use row colors to order the other rows. Among the resulting nonidentity rows, require one whose centered real negacyclic Gram element generates the maximal real cyclotomic subfield. This test and the resulting canonical form take deterministic polynomial bit time even if ℓ varies.
* **Simple-plane certificate.** Some eigenvalue of L has real multiplicity exactly two, with nonzero projection of each row's coordinate axes onto its eigenspace. No individual a_i need be a unit. This certificate and an exact canonical form take deterministic time \(n(2n)^\ell\operatorname{poly}(n,\ell,\log q)\), hence polynomial bit time for any fixed number of rows. The certificate uses exact rational arithmetic only.

These are sufficient conditions with efficient tests, not a classification of the uncertified cases. Even when the first two powers of L do not recover the rows and **none** of the original rows is a unit, the second branch can apply (§5). Under independent uniform a_i at prime q, the unit-anchor certificate includes almost every design whenever q grows and the explicit nondegeneracy bound in §4 tends to one. We calculate the exact limiting coverage of the simpler first-diagonal version also at fixed odd prime q; no assertion about the coverage of the stronger branches at fixed q is needed.

## 2. Recovering rows intrinsically from equal-width laws

Gaussian convolution is injective on torus measures: the Gaussian Fourier transform is nonzero on every frequency. Every affine isometry of this cubic flat torus acts as a signed coordinate permutation U and then translation. Indeed the linear part is integral orthogonal and each row of such a matrix has precisely one entry ±1. The spherical noise is invariant. The grid uniform laws agree after such a map exactly when \(UC=C'\) and the translation lies in \(C'/q\). To see the latter, the two finite supports must coincide; a coset of one subgroup equals another subgroup only if its translating vector belongs to the resulting subgroup, and then the subgroups agree.

Multiplication by X is a signed cyclic shift D (with \(D^n=-I\)); hence \(M(b)^\mathsf T=M(b^*)\), where \(M(b)\) denotes coefficient multiplication by b. Thus \(A^\mathsf T A=M(S)\). If S is a unit, A is injective and (1) is the projection onto C along \(C^\perp\), even at composite q: direct calculation shows \(P^2=P=P^\mathsf T\) and \(\ker P=\ker A^\mathsf T\). The complementary decomposition and projector are intrinsic. Accordingly, a signed isometry \(C\to C'\) must conjugate P to P'. At odd q, centering preserves this conjugation **over the integers**: a signed permutation conjugates by permuting and negating individual entries, and centering sends a negated residue to the negated integer. This is not the modular-to-real lifting of a matrix product.

Simultaneous D in each row preserves C, so it commutes with both P and L. It acts transitively up to signs on the scalar coordinates within each row. Since L is symmetric, its diagonal-power vectors are constant on these D-orbits. The same power vectors are invariants of full signed isometry. If the row colors are pairwise distinct, the partition into equal colors is exactly the original partition, and every equivalence must match the rows by color. It was obtained without assuming a marked-block isometry. Computing N powers and their diagonals is polynomial bit time: each entry has size at most \((Nq)^N\) up to the constant of the indexing convention.

## 3. Two exact canonical forms once the rows are known

Write \(\sigma_u\) for \(X\mapsto X^u\) with odd u modulo 2n. As a coefficient linear map it is a signed permutation. \(D^r\) is multiplication by \(X^r\).

**Unit-anchor branch.** Being a unit is intrinsic once the row is recognized: that row's projection of C has all q^n possible elements exactly when multiplication by a_i is onto, hence invertible. Choose the anchor and order as in §1; the graph is then \((x,b_2x,\ldots,b_\ell x)\). The earlier [row-isometry proof](ring-lwe-row-isometry-canon.md), §§2–4, shows that all and only the possible new tuples have \(b_i'\!=X^{r_i}\sigma_u(b_i)\) with one common u and independent r_i. Here its regularity assumption is satisfied; a zero nonanchor row just stays zero. Briefly, an isometry of the graphs gives \(Q_i M(b_i)=M(b_i')P_0\bmod q\) with signed permutations \(P_0,Q_i\). The centered lifts of the multiplication entries give the same real equality, so at a regular row \(P_0\) maps one of the primitive two-dimensional spectral planes to a primitive plane. The projected signed axes are a regular 2n-gon in each plane, forcing \(P_0=D^s\sigma_u\); every nonzero row's remaining signed multiplier is fixed by its first column to be a power of X. Conversely all those changes of tuples are realized by signed permutations. Regularity is tested exactly by an odd-degree coefficient in the real negacyclic product of the centered coefficient lift with its conjugate. For each of the n possible u take the least signed rotation of every b_i, then minimize lexicographically over u. This yields the canonical form without enumerating the Cartesian product of rotations, and requires only polynomial bit time in the full input.

**Simple-plane branch.** Let E be a real two-dimensional eigenspace of L from the certificate. Commutation with simultaneous D makes E D-invariant, and \(D^n=-I\) shows its D-action is rotation with angle πj/n for an odd j (up to orientation). The projections of the signed coordinate vectors \(D^d e_{i,0}\), \(d\bmod 2n\), into E form a regular 2n-gon centered at zero, of nonzero radius by hypothesis, for every row i. If U gives an equivalence, it carries E isometrically to the matching plane E' for L', where the rotation has odd angle index j'. Within each matched row it maps those projected vertices to their counterparts. A plane isometry has a single orientation sign on all the polygons. Comparing phase increments implies

\[
       U D^d e_{i,0}= (D')^{\,r_i+u d} e'_{i,0},
          \qquad u=\pm j/j'\pmod {2n},                          \tag{2}
\]
where the sign is common to all rows. Indeed orthogonal projection intertwines U, the polygon projection is injective on the 2n signed axes of that row, and the initial vertex determines r_i. No separate matching of different-radius polygons is needed once the intrinsic row colors determine the row matching. If one spectral plane itself gives pairwise distinct radii, however, then it already implies distinct diagonal-power colors: the polynomial spectral projector onto that eigenspace has degree less than N, and its diagonal entries on those rows differ.

After sorting the rows by color, enumerate the n choices of u and at most \((2n)^\ell\) row shifts in (2). Encode the transformed C by the Hermite normal form of its full integer preimage \(C+q\mathbb Z^N\) in coefficient coordinates, using any integer representatives of the generators of C. Take the lexicographically least encoding. All enumerated changes are valid isometries, and (2) contains every possible one; the form is therefore exact. Using C rather than the supplied generators discards the common unit ambiguity without enumerating it. In either branch the certificate is invariant under equivalence within the class of supplied designs: the scores and spectral certificate are intrinsic; the regularity property of the normalized chosen rows is preserved by real Gram conjugacy in the unit chart. Thus one can preferentially use the faster branch and retain a branch mark in the canonical form.

The simple-plane test need not find approximated eigenvectors. Compute the squarefree-by-multiplicity decomposition of the characteristic polynomial of the symmetric L over Q, and the factor \(f_2\) whose roots have multiplicity exactly two (put \(f_2=1\) if none). For one coordinate x per row, compute the monic least polynomial \(g_x\) annihilating e_x under L by exact linear dependence of the vectors \(e_x,Le_x,\ldots,L^N e_x\). It is squarefree since L is diagonalizable, and contains exactly the eigenvalues with a nonzero projection of e_x. Therefore the condition is \(\deg\gcd(f_2,\{g_x\})>0\). This is polynomial bit time by exact characteristic, linear algebra and univariate polynomial gcd methods. Unit tests and inverses over composite q in either branch can use integer congruence systems, so neither branch needs to factor q.

## 4. Why the inexpensive first-diagonal criterion often applies

Now let q be an odd prime and a_i independent uniform in R. Put f=\(\operatorname{ord}_{2n}(q)\), d=n/f, Q=q^f. The n-degree polynomial splits over \(\mathbb F_q\) into d distinct factors of degree f because every root has order 2n. This is an argument about the random design, not a factorization step for the algorithms. There are two cases for the involution * on these factors:

* **Paired:** if \(-1\notin\langle q\rangle\) mod 2n there are D=d/2 paired sites, each with two independent vectors \(u,v\in\mathbb F_Q^\ell\). Their inner product \(S_\mathrm{loc}=\sum_i u_i v_i\) is the common S value after identifying the partner field by the involution. The local nonzero probability is \(s_\mathrm{loc}=(1-Q^{-\ell})(1-Q^{-1})\).
* **Self-conjugate:** otherwise D=d, f is even, and each site is one vector in \(\mathbb F_Q^\ell\) with conjugation over \(\mathbb F_{\sqrt Q}\). In fact in the dyadic case \(q\equiv-1\bmod 2n\) and f=2: if \(q^k\equiv-1\), then mod 4 the integer k is odd and the dyadic order f divides 2k, forcing f=2. Set W=√Q. The local S value is the sum of ℓ independent norms. One norm has probability 1/W² at zero and \((W+1)/W^2\) at each nonzero value. Its average against each nontrivial additive character is \(-1/W\); Fourier inversion therefore gives
  \[
       s_\mathrm{loc}
       =1-W^{-1}\bigl(1+(W-1)(-1/W)^\ell\bigr).
  \]
  
For the paired case below set W=Q. The D sites are independent, so \(\Pr(S\text{ unit})=s_\mathrm{loc}^D\) exactly.

On S unit put \(h_i=[a_i a_i^*/S]_0\in\mathbb F_q\), where [ ]_0 means the constant power-basis coefficient. This is the first modular diagonal color of row i. The vector h is within TV \(4\ell/W\) of uniform on the affine hyperplane \(\sum_i h_i=1\), **conditional on S unit**. To prove it, pick one site and condition on any successful values in all the other sites. The constant coefficient of a ring element equals \(1/n\) times the trace of its multiplication matrix. Under the field decomposition this is the sum of field traces divided by n. At a paired site its local contribution is \(2/n\) times the field trace of each coordinate \((u_i v_i)/\sum_j u_j v_j\); at a self site it is \(2/n\) times trace from \(\mathbb F_W\) of the normalized norm. The sum of local contributions to the sum constraint is a fixed value determined solely by that site.

In the paired case, except for conditional probability at most \(2\ell/Q\), all u_i are nonzero: before conditioning the exception is at most ℓ/Q and for each nonzero u the probability that S is nonzero is \(1-1/Q\). Given such u and nonzero S, the ratios are exactly uniform on the field hyperplane of sum one. In the self case the ℓ individual norms are jointly within TV ℓ/W of independent uniform field values, by their stated marginals. Conditioning on nonzero sum costs at most twice that TV divided by the true nonzero probability, which is at least \(1-1/W-1/W^\ell\ge5/9\). In either case the coordinatewise trace takes a uniform field hyperplane onto a uniform \(\mathbb F_q\) hyperplane because trace is onto, scaling by 2/n is invertible, and the constant sum is fixed. Adding the other sites gives the claimed h law. The unconditioned equality \(\sum h_i=1\) also follows from \(\sum_i a_i a_i^*/S=1\). Distinct h_i imply distinct integer colors; this argument does not require any statistical statement about the higher powers.

For uniform points in \(\sum h_i=1\), the probability of pairwise distinct labels is exactly \((q)_\ell/q^\ell\) for \(\ell<q\) and zero for \(\ell\ge q\). For \(\ell<q\), translating every entry by the same field element permutes the set of distinct vectors and cycles through all sums, since multiplication by ℓ is invertible. At \(\ell=q\) all field elements would have to occur, with sum zero rather than one. The probability of no unit a_i is exactly \((1-(1-Q^{-1})^d)^\ell\). Conditional on any one a_i being a unit, dividing one predetermined other independent row by it is uniform in R. By the earlier real-Gram calculation its probability of failing regularity is at most \(q^{-n/4}+q^{-n/2}\). Union over possible anchors yields unconditional error at most \(\ell(q^{-n/4}+q^{-n/2})\) for regularity of the chosen unit anchor. All these bounds remain valid with the selection of anchor depending on h.

Consequently the success probability of the *first-diagonal plus unit-anchor* branch differs from \(s_\mathrm{loc}^D (q)_\ell/q^\ell\) by at most
\[
   4\ell/W +(1-(1-Q^{-1})^d)^\ell
        +\ell(q^{-n/4}+q^{-n/2}),                               \tag{3}
\]
taking the main term zero for ℓ≥q. In particular for fixed ℓ, growing q with \(d/W\to0\) gives success \(1-o(1)\); \(q/n\to\infty\) suffices. For fixed odd q and fixed ℓ, eventually the paired case applies, \(Q=q^f\ge2n+1\), and \(f\to\infty\); hence \(d/Q\to0\) and the first-diagonal inclusion probability tends to its displayed constant. No coverage estimate for the stronger branches is inferred from a diagonal collision.

## 5. A purely finite fixture with no unit or first-diagonal separation

At n=4 and q=17 take \(a_1=(10,11,14,6)\), \(a_2=(12,13,15,6)\) in coefficient order. The polynomial roots are 2,8,9,15: \(a_1\) vanishes at 2 and \(a_2\) at 8, so neither is a unit. Their S is a unit. The two first diagonal colors of L equal −8, and the diagonals of L² both equal 264. The diagonals of L³ are −4598 and −6026, so the stronger fingerprints recover the two rows. The characteristic polynomial is \(f_0^2\), where
\[
  f_0(T)=T^4+32T^3-16T^2-4352T+13294 .
\]
It is squarefree (already modulo 5), and both coordinate Krylov minimal polynomials equal \(f_0\) (their first four vectors are independent and \(f_0(L)e_x=0\)). Thus the simple-plane branch works. This is an identity about generated finite matrices, not an example of an implemented Ring-LWE system.

## 6. Source comparison

The orthogonal projector itself is classical; see [Massey](https://www.isiweb.ee.ethz.ch/papers/arch/mass-1992-3.pdf), Proposition 1. [Bardet–Otmani–Saeed-Taha](https://arxiv.org/abs/1905.00073), Theorem 5, reduce permutation comparison of general trivial-hull codes to comparison of weighted graphs of projectors. We do not claim the projector or the general reduction as new. The increment is row recovery by real powers of the **centered lift** in the unmarked equal-heat experiment, a low-dimensional exact signed-isometry criterion that avoids general graph canonization in the certified class, and the explicit coverage law for independent ring coefficients. The per-row regularity and one-plane polygon mechanism build on ring-lwe-row-isometry-canon.md (whose scope explicitly did not cover equal-width cross-row maps); the present simple-plane certificate acts on the full lifted code projector rather than on the Gram of a normalized unit row. [LPR](https://web.eecs.umich.edu/~cpeikert/pubs/ideal-lwe.pdf), §3, is the underlying continuous Gaussian forward setting. Nothing here compares unspecified observation data or reduces between search/decision assumptions; the matrices constituting both models, the widths, the modulus and the candidate comparison class are supplied.
