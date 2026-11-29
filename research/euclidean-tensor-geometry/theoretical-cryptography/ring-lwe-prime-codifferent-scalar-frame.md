# Same-width scalar presentations of a prime-cyclotomic codifferent torus

The usual multiplication identifying a cyclotomic codifferent with the integer ring need not preserve spherical widths. There is a different, positive option when the task is **forward generation of a given law**, not an isomorphism of two Ring-LWE experiments: use a slightly larger product of ordinary circles. We give the smallest product size at the smallest possible isotropic gain, determine exactly what fails at the ramified modulus, and provide an unconditional compact repair.

## 1. Main result and model

Let p be an odd prime, K=Q(ζ_p), R=Z[ζ_p], and let \(\mathcal T=K_{\mathbb R}/R^\vee\) use the canonical Euclidean metric counting both complex-conjugate embeddings. We look at continuous group homomorphisms \(T:\mathbb R^m/\mathbb Z^m\to\mathcal T\) given by real linear maps on the covers. They must send an isotropic Gaussian of arbitrary positive width s to an isotropic Gaussian of some positive width g s on the target, modulo the lattices. Thus the same numerical width is the case g=1. We separately ask, for a supplied integer q≥2, when all prescribed q-torsion **mean labels** in \(\mathcal T\) have a q-torsion lift in the input. The source Gaussian centers, or their full generating law, are supplied; no input is inferred from noisy observations. A frame need not be ring-linear and is not a bijection of experiments.

* The least possible g is 1. At g=1 the least m is p, and it works for every q coprime to p. In fact every same-width presentation with m=p has precisely the same lattice cokernel: \(\mathbb F_p^{(p-3)/2}\). For p≥5 this excludes full q-torsion labeling whenever p divides q. This is an arithmetic limitation, not a lack of Gaussian or Haar surjectivity.
* At g=1 and p dividing q, full q-torsion labeling requires m≥2p−3. A supplied Hadamard matrix of order p−1 gives equality. Independently of any Hadamard assumption, a deterministic construction with O(p log p) circles works at g=1 for **every** q. The matrices, and additive lifts of a given finite label, use polynomial bit time in the field degree and log q. No factorization of q is used.
* In all the constructions the statement applies to every width and every supplied translated or mixed law, with the same map, and to Haar exactly. It neither compares an unknown-label sample to Haar nor supplies a Ring-LWE decision or search method. In particular, when a mean is prescribed by the caller, all this computes is its forward law.

## 2. The integral Gram equation

Use \(H=\mathbf1^\perp\subset\mathbb R^p\), \(A=H\cap\mathbb Z^p\), and \(P_H=I-\mathbf1\mathbf1^\mathsf T/p\). The map

\[
             \Phi(a)=p^{-1}\sum_{i=0}^{p-1} a_i\zeta_p^i
\tag{1}
\]

takes A onto \(R^\vee\). Indeed \((1-\zeta_p)R\) consists of the residue polynomials with integral coefficients whose sum is zero modulo p: evaluating at 1 gives its residue field \(\mathbb F_p\). Subtract an integer multiple of the all-ones coefficient vector to reduce the coefficient sum to zero, which is unique since the only rational relation among \((\zeta_p^i)_{i=0}^{p-1}\) is their sum. The trace formula gives \(R^\vee=(1-\zeta_p)R/p\). Also \(\|\Phi(a)\|^2=\|a\|^2/p\) on H: if \(a\) is in H, its constant Fourier mode vanishes, and Parseval sums all the other p−1 primitive modes. Equivalently the \(i\)-th inverse coordinate of \(\beta\in R^\vee\) is \(\operatorname{Tr}_{K/\mathbb Q}(\zeta_p^{-i}\beta)\).

Write the lift of T as \(\Phi B\), where \(B\) is a p×m integer matrix with columns in A. Linear maps induce these torus homomorphisms exactly when each column lies in the target lattice, so there are no other choices within the model. A Gaussian's Fourier transform at each dual lattice frequency is the exponential of its quadratic form there. Equality of wrapped spherical laws at positive width implies equality of the real quadratic forms: recover all diagonal values and cross terms on a dual Z-basis and its pairwise sums. Therefore the gain condition is equivalent to

\[
              BB^\mathsf T = c P_H,\qquad g^2=c/p,\qquad c>0.
\tag{2}
\]

Since an off-diagonal entry on the right is \(-c/p\), integrality forces c to be a positive integer multiple of p. Thus g²≥1, and at equality the exact Gram equation is

\[
                           BB^\mathsf T=pI-J,\qquad J=\mathbf1\mathbf1^\mathsf T.
\tag{3}
\]

If \(L=B\mathbb Z^m\subset A\), then \(pA\subset L\): for \(z\in A\), \(B(B^\mathsf T z)=p z\). It follows that \(A/L\) is an elementary abelian p-group. On \(q\)-torsion, the induced map is \(B:(\mathbb Z/q)^m\to A/qA\). It is automatically onto for \(\gcd(p,q)=1\), with explicit lift \(p^{-1}B^\mathsf T z\bmod q\), using the inverse of p modulo q and the trace coordinates z of the supplied mean label. If p divides q, surjectivity is equivalent to L=A because \(qA\subset L\). The distinction between continuous surjectivity and labeled q-torsion surjectivity is essential here.

## 3. Exact minimum in the nonramified case and rigidity at that minimum

Equation (3) has rank p−1, so m≥p−1. Equality would imply \(B^\mathsf T B=pI_{p-1}\): the matrix is square as a map onto H and is a scalar isometry there. But every integer vector in A has even squared norm, since \(\sum a_i^2\equiv\sum a_i=0\bmod2\). This contradicts p odd. Hence m≥p.

For attainment take the classical Jacobsthal matrix \(B_{ij}=\chi(i-j)\) indexed by \(\mathbb F_p\), with \(\chi\) the quadratic character including \(\chi(0)=0\). Its column sums vanish. Each row has squared norm p−1. The inner product of different rows is −1: translating and scaling, the character sum is \(\sum_x\chi(x(x-1))\). The equation \(y^2=x(x-1)\) is equivalent to \((2x-1-2y)(2x-1+2y)=1\), which has p−1 ordered solutions, so the sum is −1. This matrix uses p columns and satisfies (3).

We can compute the lattice defect of **every** m=p presentation without appealing to the choice of Jacobsthal matrix. Let \(u\) be a primitive integer vector spanning its one-dimensional kernel, and \(h=u^\mathsf T u\). The nonzero singular values being \(\sqrt p\), we have

\[
                    B^\mathsf T B=pI-\frac{p}{h}uu^\mathsf T .
\tag{4}
\]

All entries are integral. The gcd of all products \(u_i u_j\) is one (the products of two Bézout expressions for 1 give an integer combination of these products). Hence \(h\mid p\). If h=1 then one column is zero, reducing to the impossible p−1 case. If h=p, every diagonal value \(p-u_i^2\) is even, as it is a column's squared norm in A. Thus all p integers \(u_i\) are odd and \(\sum_i u_i^2=p\) forces \(u_i=\pm1\) in each position. In particular, up to column signs the source relation is the all-ones relation, regardless of the choice of presentation. The image index is also forced. For example \(B\) has left kernel generated by \(\mathbf1\) and right kernel by u, so all p² maximal minors have the same absolute value \(a\) by the adjugate identities. The sum of their squares is the product of the squared nonzero singular values by Cauchy–Binet, namely \(p^{p-1}\). Thus \(p^2a^2=p^{p-1}\). Using the coordinates of A obtained by deleting one row, the gcd of its maximal minors is \([A:L]\), so \([A:L]=p^{(p-3)/2}\). By §2 the quotient is killed by p. This proves the claimed rigidity and shows that for every p≥5 and p dividing q, an m=p presentation misses the same number of q-grid labels even though T is onto the whole continuous torus.

## 4. Full labels at minimal gain: lower bound and constructive upper bounds

Suppose p divides q and the presentation has full labels. Then the reduction of B modulo p has rank r=p−1. In \(\mathbb F_p^m\) its row span W has dimension r. The restricted standard symmetric dot product on W has rank one: its pullback by the spanning rows is \(BB^\mathsf T\bmod p=-J\). Consequently \(W\cap W^\perp\) has dimension r−1 and lies in \(W^\perp\) of dimension m−r. Thus \(m\ge2r-1=2p-3\).

For the sharp construction when a Hadamard matrix of order \(k=p-1\) is supplied, normalize one column to \(\mathbf1_k\) by multiplying rows by signs. Delete that column. The remaining \(k-1\) columns have sum zero and Gram \(kI_k-J_k\). Extend them by zeros at the last coordinate, and append the \(k\) star columns \((e_i-e_p)_{i=1}^k\). The star columns form a Z-basis of A. The Gram is (3) because the stars account for the edges incident to the last vertex of the complete graph, and the other columns give the complete-graph Laplacian on the first k vertices. Thus this is exactly \(2p-3\) columns. At p=3 this also agrees with the unconditional p-column result.

An unconditional compact construction uses only a binary recurrence for the complete-graph Laplacian \(L_N=NI_N-J_N\). Denote a zero-column-sum integer factor by \(F_N\), with \(F_NF_N^\mathsf T=L_N\). For N=1 take no columns. For \(N=2k\), use the identity

\[
 L_{2k}=\operatorname{diag}(2L_k,2L_k)+ww^\mathsf T,\qquad
                   w=(\mathbf1_k,-\mathbf1_k).
\tag{5}
\]

Produce a factor of \(2L_k\) by replacing each pair of columns \((b,c)\) of \(F_k\) by \((b+c,b-c)\), padding one zero if necessary. This doubles the Gram, **not** the column count. Put the resulting factors on the two diagonal blocks and append w. For odd N, extend \(F_{N-1}\) with a zero last row and append the N−1 star columns; the factor is then primitive. At an even step the number of columns is at most \(2m(k)+3\) and at the following odd step at most \(2m(k)+3+(N-1)\) with \(k=\lfloor N/2\rfloor\), so \(m(N)=O(N\log N)\). At odd p the top star columns ensure L=A without relying on any primitivity of the even steps. All numbers in these factors have polynomial bit length; for instance the exact Gram forces the squared row length N−1 at each completed node. This construction is explicit for all odd p and gives an immediate label lift: express \(z\in A\) in the star basis and put those coefficients at the corresponding input coordinates. The output dimension remains p−1.

## 5. Forward consequence and comparison to the literature

For any declared label \(\beta\bmod qR^\vee\) and any supplied width s, compute a finite label \(x\bmod q\) using §2 or the star section of §4. Generate the scalar inputs \(x_i/q+E_i\bmod\mathbb Z\), with independent one-dimensional wrapped \(D_s\) noise. Applying \(T=\Phi B\) yields precisely \(\beta/q+E\bmod R^\vee\) with spherical canonical \(E\sim D_s\), because (3) makes \(\Phi B\) a real coisometry. This also holds if \(\beta\) has any prescribed law, by conditioning. The width is exact at the level of continuous distributions; any TV error in separately supplied approximate scalar samples adds by the product bound and then contracts under T. The input Haar product pushes to target Haar since the real map is onto, so this property does not require that q-grid labels be onto. Conversely no claim is made about transporting target observations back to a product law, preserving multiplication of unknown labels, or recoding a search/decision oracle. The standard worst-case reductions still make their original discrete-Gaussian, noise and oracle assumptions.

The exact codifferent and its geometric distinction from the primal lattice appear in [Lyubashevsky–Peikert–Regev](https://web.eecs.umich.edu/~cpeikert/pubs/ideal-lwe.pdf), §§2–3, and [the Toolkit](https://sites.cc.gatech.edu/fac/cpeikert/pubs/toolkit.pdf), §2.5. The cyclotomic tight-frame interpretation of roots of unity is developed in [Chien–Flynn–Waldron](https://doi.org/10.1016/j.laa.2015.02.021), §6. The Jacobsthal Gram identity is [Paley's classical construction](https://doi.org/10.1002/sapm1933121311), not a new frame. Integral Gram roots spanning the output lattice are already used by [Ducas–Galbraith–Prest–Yu](https://tprest.github.io/pdf/pub/integral-matrix-gram-root.pdf), especially their Theorem 3 and §4, for discrete Gaussian perturbation with separate smoothness and covariance hypotheses. Here (3) is an exact specific Gram target at **minimal** isotropic gain; the contributions are its minimum column scope, the forced cokernel of every minimum-width/minimum-column factor, and the exact ramified-label bounds and constructive repair. We do not claim a new general Gaussian generator, an integral Gram algorithm for arbitrary covariance, or universal attainment of 2p−3. The older repository note cyclotomic-codifferent-distortion.md concerns equal-rank lattice isomorphisms, not these rectangular torus homomorphisms.

The exact toy verifier checks Gram identities, modular ranks and the index calculation, and replays the star/Hadamard and binary constructions. It has no input from any concrete cryptographic system.
