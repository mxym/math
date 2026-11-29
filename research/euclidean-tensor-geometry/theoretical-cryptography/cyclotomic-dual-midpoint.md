# The cyclotomic small-parameter maximum and a forced nonunique midpoint

This is a duality corollary of the [fixed cyclotomic maximum proof](https://github.com/mxym/math/commit/0c4bed951d45c1d6681328bfca4bb11a1dab9a4d), together with an arithmetic symmetry obstruction at one intermediate parameter. It does not reprove or change the already established standard-scale maximum.

Let \(K=\mathbb Q(\zeta_M)\) have degree \(d\), absolute discriminant \(\Delta\), and different \(\mathfrak D\). Use degree-zero Arakelov data \(D=(I,w)\) with positive embedding weights indexed by all embeddings, equal on each conjugate pair and with \(\prod_\sigma w_\sigma=N(I)^{-2}\). The theta convention is
$$
\Theta(t;D)= \sum_{x\in I}
               \exp\left(-\frac{t}{d}\sum_\sigma w_\sigma|\sigma(x)|^2\right).
$$
Write \(0\) for the trivial class and
$$
C=(\mathfrak D^{-1},\Delta^{2/d})
$$
for the degree-zero class of the normalized codifferent (the displayed weight is constant across all embeddings).

**Theorem.**
1. For every cyclotomic field, at \(t=\pi d/\Delta^{2/d}\) the unique maximum over the degree-zero class group is at \(C\). In the range \(d\ge8\), and for \(\mathbb Q(\zeta_5)\), the same holds throughout \(0<t\le\pi^2 d/(3\Delta^{2/d})\).
2. The order of \(C\) in the degree-zero Arakelov class group is \(\mathrm{lcm}_{p\mid M,\ p\ {\rm odd}}(p-1)/2\), with the empty least common multiple equal to one. Thus \(C=0\) exactly when \(M\) has no prime factors greater than three. In \(\mathbb Q(\zeta_5)\), \(C\ne0\) and \(\Theta(1;C)>\Theta(1;0)\).
3. For an odd prime power \(M=p^a\) with \(p\equiv1\pmod 4\), at the self-dual parameter \(t_*=\pi d/\Delta^{1/d}\) there are **at least two distinct global maximizing classes**. Neither the locations nor the exact number of maximizers is asserted. When \(p\equiv3\pmod4\), there is a unique class compatible with both the Galois and duality symmetries, but this alone does not establish that it maximizes.

## 1. Poisson reflection in the degree-zero coordinates

Use the standard real canonical lattice, with \(\sqrt2\) on the two real coordinates of every complex embedding and with coordinate multipliers \(\sqrt{w_\sigma}\). Its norm squared is \(d\) times the normalized energy in the theta above. Its covolume is \(\sqrt\Delta\, N(I)(\prod_\sigma w_\sigma)^{1/2}=\sqrt\Delta\). The trace-dual ideal is \(\mathfrak D^{-1}I^{-1}\); the Euclidean pairing in the CM case uses conjugation on one argument, which is an orthogonal coordinate reflection and can be absorbed without changing theta. Multiplying the Euclidean dual by \(\Delta^{1/d}\) restores covolume \(\sqrt\Delta\). Its degree-zero data are \((\mathfrak D^{-1}I^{-1},\Delta^{2/d}/w)\), i.e. class \(C-D\). The degree condition also checks directly: its ideal norm is \(\Delta^{-1}N(I)^{-1}\) and its product of weights is \(\Delta^2N(I)^2\).

Applying Gaussian Poisson summation with parameter \(t/(\pi d)\) gives
$$
\Theta(t;D)=\frac{(\pi d/t)^{d/2}}{\sqrt\Delta}\,
        \Theta\left(\frac{\pi^2d^2}{t\Delta^{2/d}};\ C-D\right).
\tag{1}
$$
This is the standard duality used in [van der Geer–Schoof, Proposition 1](https://reneschoof.github.io/arakelov.pdf#page=7), written with a variable Gaussian factor and renormalized within degree zero. The prefactor is independent of the class. The map on classes and the map on parameters are both involutions.

The pinned cyclotomic proof gives the unique maximum at \(0\) at its standard point \(\pi d\) for every cyclotomic field, and at every \(t\ge3d\) under the extra conditions in assertion 1. Apply (1) to exactly these ranges. When \(K=\mathbb Q(\zeta_5)\), \(d=4\) and \(\Delta=125\), and \(4\pi^2/(3\sqrt{125})>1\) already follows from \(\pi>3\). The order calculation below distinguishes \(C\) from \(0\), making the comparison strict.

## 2. The order of the normalized codifferent class

At \(p^a\parallel M\), put \(e_p=p^{a-1}(p-1)\). The local factor from the prime-to-\(p\) cyclotomic part is unramified, and the \(p^a\) factor is totally ramified of index \(e_p\). The different exponent at each prime above \(p\) is
$$
                         \delta_p=a e_p-p^{a-1}.
\tag{2}
$$
For example, differentiate \(\Phi_{p^a}(X)=(X^{p^a}-1)/(X^{p^{a-1}}-1)\) at a primitive root. The numerator derivative has valuation \(a e_p\), and \(X^{p^{a-1}}-1\) has valuation \(e_p/(p-1)=p^{a-1}\). This computes the local different in the totally ramified cyclotomic monogenic factor; unramified base change leaves this exponent unchanged. Primes outside the conductor have different exponent zero. If the same field is written with \(M=2M'\) for odd \(M'\), its \(a=1,p=2\) factor has \(e_2=1,\delta_2=0\), so the formula is unaffected.

The class \(kC\) is trivial exactly when \(\mathfrak D^k\) has a generator \(\alpha\) with the same modulus under every embedding. This follows by multiplying the data of \(kC\) by a principal change, using \(\alpha\) or its inverse according to the orientation of the change. The common modulus is then \(\Delta^{k/d}\) by the norm. In the cyclotomic CM field, \(\alpha\bar\alpha\) has identical values under all embeddings and hence is rational. At a prime above \(p\), its valuation is \(2k\delta_p\) since conjugation permutes the primes above \(p\) and the valuation of \(\alpha\) is the same at each. Consequently \(e_p\mid 2k\delta_p\), equivalent by (2) to \(p-1\mid 2k\).

Conversely, if all these divisibilities hold, for each \(p\) the ratio \(k\delta_p/e_p\) is an integer or a half-integer. In the integer case the corresponding power of \(p\) gives the desired valuations. In a half-integer case \(n+\tfrac12\), necessarily \(p\) is odd, and use \(p^n\sqrt{(-1)^{(p-1)/2}p}\) in \(\mathbb Q(\zeta_p)\subseteq K\). For completeness the quadratic Gauss sum \(\tau_p=\sum_{u\bmod p}(\frac up)\zeta_p^u\) has \(|\tau_p|^2=p\) by additive orthogonality after setting \(u/v\) for \(v\ne0\), and \(\overline{\tau_p}=(\frac{-1}{p})\tau_p\), so its square is the indicated signed prime. Its conjugates all have the same modulus. Its principal ideal valuations are \(e_p/2\) at \(p\) and zero elsewhere, by its square. At \(p=2\) the ratio is always integral. Multiplying these generators gives exactly \(\mathfrak D^k\), with constant modulus. Hence the least \(k>0\) is the stated least common multiple. The rational field case is trivial.

This argument concerns the order of one specified **normalized Arakelov class**, not just principality of the codifferent. The distinction matters even for prime conductors. For example \(M=5,7,15\) give orders \(2,3,2\), respectively.

## 3. A self-dual midpoint with no common fixed class

At \(t_*\), the prefactor of (1) is one, and the parameter is fixed. Thus theta is invariant under \(D\mapsto C-D\), as well as under \(G=\operatorname{Gal}(K/\mathbb Q)\), which permutes the embeddings. A unique maximizing class would have to be \(G\)-fixed and satisfy \(2D=C\).

Now suppose \(M=p^a\) is an odd prime power. Put \(m=d/2\); \(G\) is cyclic and its effective action on the complex-pair places is a cyclic permutation of length \(m\). There is one finite ramified prime \(p\), totally ramified of index \(d\). The ordinary ambiguous-class formula over \(\mathbb Q\) gives
$$
 |\mathrm{Cl}(K)^G|
   =\frac{d\cdot2}{d\,[\{1,-1\}:\{1,-1\}\cap N_{K/\mathbb Q}K^\times]}
   =1 .
$$
Here the factor two in the numerator is the real place made complex; the denominator's unit index is two because field norms from a totally imaginary field are positive. One can also apply [Yu, *A remark on Chevalley’s ambiguous class number formulas*, Theorem 1.1](https://arxiv.org/pdf/1412.1458) with its base cycle the real place of \(\mathbb Q\): the positive base units have index one there, its narrow class number is one, and the finite factor is \(d\). Neither calculation assumes the class number of \(K\) itself is one. Any \(G\)-fixed Arakelov class is therefore in the principal torus \(T\), the kernel of the map to \(\mathrm{Cl}(K)\).

The torus \(T\) is the real log hyperplane on the \(m\) complex places modulo the full-rank log-unit lattice. On the hyperplane, a generator \(g\) of the effective cyclic action has eigenvalues the nontrivial \(m\)-th roots of unity, so \(|\det(g-1)|=m\). The dimension-zero case gives the same value \(m=1\). The invariant unit lattice shows that \(T^G\) has exactly \(m\) elements: its fixed group is \((g-1)^{-1}\Lambda_{\rm unit}/\Lambda_{\rm unit}\), whose index is this determinant.

Let \(P\) be the unique prime above \(p\), and let \(C_P=(P^{-1},p^{2/d})\). It is \(G\)-fixed, hence belongs to \(T^G\). Its order is \(m\): if \(P^j\) has a constant-modulus generator then its squared modulus is rational, requiring \(d\mid2j\); equality is realized by the quadratic Gauss sum whose ideal is \(P^m\). Thus \(C_P\) generates \(T^G\). By (2), \(C=\delta_p C_P\), and \(\delta_p=a d-p^{a-1}\) is odd. If \(p\equiv1\bmod4\), \(m=p^{a-1}(p-1)/2\) is even and this is not twice any element of \(T^G\). No class is fixed simultaneously by \(G\) and by \(C-D\); compactness of the degree-zero class group gives existence of a maximum, and its symmetry orbit has at least two elements. If \(p\equiv3\bmod4\), \(m\) is odd and doubling on \(T^G\) is a bijection, giving exactly one possible common fixed class, with no maximum assertion.

## References and scope

* The explicit low-parameter interval is a logical consequence of the fixed high-parameter theorem and the classical Poisson formula. The standard-scale result is not counted again.
* [Bayer-Fluckiger–Suarez, *Modular lattices over cyclotomic fields*](https://doi.org/10.1016/j.jnt.2004.10.005) treats existence of modular ideal lattices with choices of ideal and metric. It neither asserts an optimizer at this temperature nor identifies the optimizer by the symmetry argument used here. The arithmetic ingredients used above (cyclotomic ramification, the quadratic Gauss sum, and the ambiguous-class formula) are classical.
* The midpoint obstruction is distinct from the equality \(\Theta(t_*;0)=\Theta(t_*;C)\) following at once from Poisson; the two equal values need not be maximal. No location or multiplicity beyond at least two is inferred from symmetry.

Run `python3 verify_cyclotomic_dual_midpoint.py` for exact finite arithmetic tests of the local exponent/order formulas and the cyclic-hyperplane fixed-group count. No numerical theta optimization enters the proof.
