# Tame prime-power actions on affine space: local linearization and exact orbit inventories

Fix a prime \(\ell\) and a finite group \(G\) of order a power of \(\ell\). The action below is by polynomial automorphisms of an affine space, not assumed linear or faithful. It is important that the base characteristic is prime to \(\ell\) at every residue field being counted.

**Local theorem.** Let \(R\) be a complete discrete valuation ring with uniformizer \(\pi\) and finite residue field \(k=\mathbb F_q\) of characteristic \(p\ne\ell\). Suppose \(G\) acts on \(X=\mathbb A_R^n\). There is a common fixed point \(z\in X(R)\). At any such point write \(V_z=R^n\) with the tangent linear action \(g\mapsto D_zg\). There is a \(G\)-equivariant bijection
\[
X(R)\longrightarrow V_z
\]
which is an isometry for the congruence metric and, on each residue polydisc, is analytic with analytic inverse. In particular it induces one compatible system of equivariant bijections on \(R/\pi^e\) for every \(e\ge1\). Analytic means over the fraction field of \(R\), on the individual residue polydiscs; there is no assertion of a polynomial conjugacy or a conjugacy on the underlying algebraic varieties.

**Integral corollary.** Let \(B\) be a positive integer divisible by \(\ell\), and let \(G\) act on \(\mathbb A_{\mathbb Z[1/B]}^n\). For \(H\le G\), put \(d_H=\dim(\mathbb A_{\overline{\mathbb Q}}^n)^H\). Then for every positive integer \(N>1\) prime to \(B\), including moduli with repeated prime factors, the number of \(H\)-fixed vectors is exactly
\[
\big|X(\mathbb Z/N)^H\big|=N^{d_H}.
\tag{1}
\]
The collection of these numbers is the mark vector of the finite \(G\)-set for this action. In particular the number of orbits with stabilizer conjugate to \(H\) is
\[
\frac1{[N_G(H):H]}\sum_{H\le L\le G}\mu_{\mathcal L}(H,L)N^{d_L},
\tag{2}
\]
where \(\mu_{\mathcal L}\) is the Möbius function of the finite lattice of actual subgroups (not of conjugacy classes) and \(N_G(H)\) is the normalizer. Thus the full orbit inventory, for fixed action and dimension data, consists of polynomials over \(\mathbb Q\) in \(N\). It requires neither prime factor data nor fixed vectors as input. The statement concerns counts and types, not identifying the individual orbits.

## 1. Smooth fixed loci and their finite-field counts

For any subgroup \(H\) and any base in which \(|H|\) is invertible, the fixed-point functor on affine \(n\)-space is represented by the closed subscheme \(Y_H=X^H\) cut out by all \(h(x)-x\), \(h\in H\). It is smooth over the base. Indeed, for a square-zero extension of test algebras \(A\to A/J\), lift an \(H\)-fixed point arbitrarily to \(X(A)\). The set of lifts is an affine torsor under \(J^n\); the group action on it is affine because the polynomial expansions truncate in \(J^2=0\). The barycenter of an \(H\)-orbit, with the factor \(1/|H|\), is another lift and is fixed, whether one describes the barycenter from the original lift or from any other origin. This gives the infinitesimal lifting property for a finitely presented affine scheme. The same expansion over dual numbers gives
\[
T_yY_H=(T_yX)^H
\tag{3}
\]
in every fiber; at an integral fixed point the tangent module of the fixed locus is the invariant part of the integral tangent module by the identical argument.

Suppose the base field is \(k=\mathbb F_q\), with characteristic not \(\ell\). The geometric affine space is mod-\(\ell\) acyclic. The étale Smith theorem for \(\ell\)-groups (Serre 7.5 and corollary; Illusie–Zheng Theorem 6.3) gives
\(H^0(Y_{H,\bar k},\mathbb F_\ell)=\mathbb F_\ell\) and zero higher cohomology. Thus \(Y_{H,\bar k}\) is nonempty and connected. It is smooth by the preceding paragraph, so it has a single dimension \(d_H(k)\). By the \(\mathbb Z_\ell\) finiteness and universal-coefficient observation in Illusie–Zheng §6.2, its ordinary \(\mathbb Q_\ell\)-cohomology is that of a point. Poincaré duality gives compactly supported cohomology only in degree \(2d_H(k)\), where the trace class is \(\mathbb Q_\ell(-d_H(k))\) with geometric Frobenius acting by \(q^{d_H(k)}\). The Grothendieck trace formula therefore gives
\[
|Y_H(k)|=q^{d_H(k)}.
\tag{4}
\]
Here \(\ell\) is both the order prime of the group and the cohomology prime, distinct from \(p\). The full acyclicity and smoothness, not just an Euler characteristic congruence, are used in (4).

## 2. Integral tangent representations on different fixed residue classes

First work in the complete DVR setting of the local theorem. By (4) for \(H=G\) there is a fixed \(k\)-point. Successive square-zero lifts from §1, followed by completeness, produce a common \(R\)-fixed point \(z\). Fix any such \(z\) and write \(\rho(g)=D_z g\). For any subgroup \(H\), (3) and (4) show that the finite \(G\)-sets \(X(k)\) and \(V_z/\pi V_z\) have equal marks for all \(H\). Therefore there is an equivariant bijection \(b:X(k)\to V_z/\pi V_z\). The elementary mark argument is to subtract contributions of strict supergroups to find the number of points of each exact stabilizer and then divide by \([N_G(H):H]\) to find the number of transitive \(G/H\)-summands. Thus equal marks give actual \(G\)-set isomorphism, not just isomorphic permutation characters.

We need more than matching ranks of the invariant subspaces. For any \(H\), the restriction of the ambient tangent bundle of \(X_k\) to \(Y_{H,k}\) is a bundle carrying an \(H\)-representation: \(h\) acts on the base as the identity and on the fibers as \(D_yh\). For each primitive central idempotent \(e\) of the semisimple algebra \(k[H]\), \(e\) acts by an idempotent endomorphism of this bundle; its image is a vector bundle, so its rank is constant on the connected \(Y_{H,k}\). Each simple factor of \(k[H]\) is a matrix algebra over a division ring and has a unique simple module up to isomorphism. Thus the dimensions of these images determine every multiplicity in a \(k[H]\)-module. In particular any two \(k\)-points fixed by \(H\) have isomorphic tangent \(k[H]\)-modules, even without \(k\) being a splitting field. Semisimplicity uses \(p\nmid |H|\), and connectedness is supplied by Smith.

At an \(H\)-fixed \(R\)-point \(x\), apply this to the reductions of \(x,z\). Lift any \(k\)-linear intertwiner between their tangent representations to an \(R\)-matrix \(A\) and average:
\[
J_x=\frac1{|H|}\sum_{h\in H}\rho(h)A(D_xh)^{-1}.
\tag{5}
\]
This intertwines \(D_x|_H\) and \(\rho|_H\). It reduces to the given invertible intertwiner, hence is invertible over \(R\).

## 3. Congruence-preserving gluing

For each orbit of \(X(k)\), choose a representative \(\bar x\), write \(H=G_{\bar x}\), and put \(\bar v=b(\bar x)\), whose stabilizer is also \(H\). Lift \(\bar x\) to an \(H\)-fixed \(x\) using §1 and completeness, and lift \(\bar v\) to an \(H\)-fixed \(v\in V_z\) by averaging any lift under \(\rho(H)\). On the polydisc \(x+\pi R^n\) the Reynolds map
\[
L_x(y)=\frac1{|H|}\sum_{h\in H}(D_xh)^{-1}(h(y)-x)
\tag{6}
\]
takes values in \(\pi R^n\), is \(H\)-equivariant for the tangent action, and has derivative the identity at \(x\). Equivariance follows by reindexing the sum and the chain rule at the fixed point. In centered coordinates \(u=y-x\), the polynomial has the form \(L_x(x+u)=u+Q_x(u)\), where \(Q_x\) has integral coefficients and only terms of degree at least two.

On \(\pi R^n\) the difference \(Q_x(u)-Q_x(u')\) gains at least one \(\pi\) relative to \(u-u'\): subtract each monomial as a telescoping sum, with at least one further factor in \(\pi R\). Thus \(L_x\) is an isometry, and the inverse exists on the whole ball by contraction. It is analytic there: after scaling \(u=\pi w\), the centered map is \(w\mapsto w+\pi P(w)\) for an integral polynomial \(P\). Its inverse is the limit of iterating \(w_{j+1}=z'-\pi P(w_j)\), starting from \(w_0=z'\); the same contraction holds in the Gauss norm on integral restricted power series in \(z'\), which is complete. The limit is therefore a restricted analytic map on the scaled polydisc.

Now send \(y\) in the chosen residue disc to \(v+J_x L_x(y)\) using (5). This is an \(H\)-equivariant analytic isometry with analytic inverse from the whole source disc to the corresponding target disc. Extend to all discs in the residue orbit by equivariance: on \(g(x+\pi R^n)\), use \(g\) on the source and \(\rho(g)\) on the target. The extension is well-defined because two choices of \(g\) differ on the right by an element of \(H\). Both the polynomial \(g\) and its polynomial inverse have integral coefficients, so \(g\) is an isometry on the congruence metric, as is each \(\rho(g)\). Two points in different residue discs have distance \(1\) both before and after, since \(b\) is a bijection. The glued map is consequently a global isometry with the claimed equivariance and analytic properties on residue discs. In particular a single map commutes with reduction to the entire tower of finite quotient sets. It need not be unique, canonical, or analytic across discs in the sense of one restricted power series on the entire closed polydisc.

## 4. Integral moduli and the orbit formula

Over \(S=\operatorname{Spec}\mathbb Z[1/B]\), each \(Y_H\to S\) is smooth. The Smith theorem gives geometrically connected nonempty fibers at every point of \(S\), including characteristic zero. The relative dimension is locally constant on \(Y_H\). Every nonempty locus of a given relative dimension is open and its image, by smoothness, is open in \(S\), hence contains the generic point. The geometric generic fiber is connected, so only one such dimension occurs. In particular it is the same \(d_H\) at every prime \(p\nmid B\), with no further excluded primes.

For such a prime, apply the local theorem with \(R=\mathbb Z_p\). The invariant module \((V_z)^H\) is a free direct summand, by the \(|H|^{-1}\sum_{h\in H}\rho(h)\) projector over \(\mathbb Z_p\); by (3) its rank is \(d_H\). The same projector describes the invariants after reduction to \(\mathbb Z/p^e\), so the compatible equivariant bijection gives exactly \(p^{ed_H}\) points fixed by \(H\). The Chinese remainder bijection is \(G\)-equivariant for polynomials and multiplies these cardinalities, proving (1) including prime powers. To obtain (2), sum the exact-stabilizer counts over actual supergroups to recover each mark, invert over the subgroup lattice, and observe that a single orbit of type \(G/H\) has exactly \([N_G(H):H]\) points with stabilizer exactly \(H\). No knowledge of the factorization of \(N\) is needed to evaluate (2) from the fixed data.

For one consequence, if the action is generated by an automorphism \(g\) of order \(\ell^a\) with \(d_j=\dim X^{\langle g^{\ell^j}\rangle}\), the number of cycles of length \(1\) is \(N^{d_0}\), and of length \(\ell^j\) is
\((N^{d_j}-N^{d_{j-1}})/\ell^j\) for \(1\le j\le a\). This follows already from the marks in the cyclic subgroup lattice. For a finite-order automorphism of arbitrary order in odd residue characteristic away from that order, the sign of its induced permutation is the sign of its two-primary part, so the cyclic \(2\)-group case supplies that particular statistic; no statement is made for all cycle lengths in the mixed-order case.

## 5. Scope and nearby results

This is a research note. External review is not claimed.

The tame restriction is necessary for this conclusion: cyclically permuting \(\ell\) coordinates on the hyperplane \(\sum x_i=1\) acts by order \(\ell\) on an affine \((\ell-1)\)-space over \(\mathbb Z_\ell\), but has no fixed vector modulo \(\ell\) (all coordinates would be equal and sum to zero). An action without a fixed vector modulo \(\ell\) cannot be congruence-preservingly conjugated to a linear action.

The underlying geometric Smith theorem is classical. See J.-P. Serre, [*How to use finite fields for problems concerning infinite fields*](https://www.college-de-france.fr/media/jean-pierre-serre/UPL4128434684836727059_10___How_to_use_finite_fields.pdf), §1 and Theorem 7.5 with corollary, and L. Illusie and W. Zheng, [*Odds and ends on finite group actions and traces*](https://arxiv.org/abs/1001.1982), §6.2 and Theorem 6.3. Their geometric acyclicity gives the finite-field mark calculation through the trace formula. H. Esnault and J. Nicaise, [*Finite group actions, rational fixed points and weak Néron models*](https://arxiv.org/abs/1009.1281), study rational fixed points and numerical invariants and review this Smith input. Those results and ordinary local linearization at a single fixed point are not being claimed as new. The statements here concern simultaneous match of different stabilizer discs, one conjugacy on the entire integral tower, and the resulting one-variable orbit-inventory formula on composite moduli. No global algebraic linearization, tame result for arbitrary group actions, or recovery of local data from those aggregate counts is asserted.
