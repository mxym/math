# Which finite ring charts preserve a canonical spherical forward law?

A ring automorphism modulo \(q\) does not in general preserve the canonical Gaussian geometry. This note gives an exact, deterministic polynomial-bit criterion for whether two **specified linear changes of coordinates** on the finite coefficient and label spaces can be used with one response chart in the standard dual, same-width cyclotomic Ring-LWE model. It covers arbitrary cyclotomic conductors and every integer modulus, including \(q=2\). At a broad enough spherical width the same criterion is necessary even if the response chart is an arbitrary Markov kernel, as long as it is the same kernel for all public coefficients. The argument concerns the compatibility of declared charts, not learning an unknown label.

## 1. Statement

Let \(K=\mathbb Q(\zeta)\), with \(\zeta\) generating the **full** group of roots of unity of \(K\). Write \(N=|\mu(K)|\), \(n=[K:\mathbb Q]=\varphi(N)\), \(d=N/2\), and \(r=N/\operatorname{rad}(N)\). Thus \(N\) is even; if an odd cyclotomic index was originally used, pass to twice that index. Include \(K=\mathbb Q\) with \(N=2\). Let \(R=\mathcal O_K\), \(\Lambda=R^\vee\), and \(\mathbb T=K_{\mathbb R}/\Lambda\). The Euclidean pairing is \(\langle x,y\rangle=\operatorname{Tr}_{K/\mathbb Q}(x\bar y)\), counting both complex conjugates. The dual lattice to \(\Lambda\) is \(R\).

For \(q\ge2\) use \(R_q=R/qR\) and \(\Lambda_q=\Lambda/q\Lambda\), which are paired by the trace mod \(q\). For a declared \(z\in\Lambda_q\), denote by \(\mu_z\) the spherical law on \(\mathbb T\) centered at \(z/q\), with centered Fourier coefficients
\[
                    \widehat p_t(k)=e^{-t\|k\|^2}\qquad(k\in R),
\]
where \(t>0\) is the specified heat time. The vector \(a s\) with \(a\in R_q\), \(s\in\Lambda_q\), is the declared mean label of a standard dual Ring-LWE response. The same \(t\) is used before and after any chart.

Let \(L:R_q\to R_q\) and \(M:\Lambda_q\to\Lambda_q\) be supplied additive bijections. An admissible response operation \(P\), common to **every** \(a,s\), satisfies
\[
                  \mu_{as}P=\mu_{L(a)M(s)}
                         \qquad(a\in R_q,\ s\in\Lambda_q).        \tag{1}
\]
When paired with \(L\), it preserves the full conditional forward law and exact uniformity of the public coefficients.

**Finite criterion.** There must exist \(u\in R_q^\times\), \(\epsilon\in\mu(K)\) and \(\gamma\in\operatorname{Gal}(K/\mathbb Q)\) such that
\[
                     L(a)=u\,\gamma(a),\qquad
                     M(s)=u^{-1}\epsilon\,\gamma(s).              \tag{2}
\]
These are equations in the finite modules. They are necessary and sufficient in the following two settings:
1. For **every** \(t>0\), if \(P\) is required to be a continuous additive automorphism of \(\mathbb T\).
2. For **one** specified \(t\ge10n\), if \(P\) may instead be any Borel Markov kernel on \(\mathbb T\) independent of \(a,s\). In particular (2) is exactly the criterion for such a chart to work at every width, even if the kernel may vary with the width.

For any \(t>0\), a witness to (2) gives the exact additive response chart \(x\mapsto\epsilon\,\gamma(x)\). Testing (2) and finding a witness take deterministic bit time polynomial in \(n,\log q\) and the input matrix lengths. No factorization of \(q\) or of a polynomial over \(\mathbb Z/q\mathbb Z\) is needed.

**All additive lifts.** Fix a finite response map \(D=uM\) from (2) and any one lift \(T_0=\epsilon\gamma\) as above. If \(q\ge3\), \(T_0\) is its unique spherical additive lift. If \(q=2\), all lifts are \(T_0 E\), where \(E\) independently changes signs on the \(r\) mutually orthogonal rational subspaces spanned by the roots with exponent in a prescribed class modulo \(r\). Each \(E\) is an automorphism of both \(R\) and \(\Lambda\), and is the identity modulo 2 on both. The \(2^r\) lifts are distinct. In total the number of possible additive response maps on the torus compatible with some such finite charts is
\[
               Nn\quad(q\ge3),\qquad N\,\varphi(d)\,2^{r-1}
                         \quad(q=2).
\]
The sign choices have a polynomial-size description even when the lift group has exponential cardinality.

## 2. Finite algebra and the shortest characters

The centered law has positive Fourier coefficients at all characters, so its distinct translations by \(q^{-1}\Lambda/\Lambda\) are genuinely distinct measures. More explicitly the phase at frequency \(k\in R\) and shift \(z/q\) is \(e^{2\pi i\langle k,z\rangle/q}\); the pairing \(R_q\times\Lambda_q\) is perfect by ordinary lattice duality. Thus equality of the translated laws implies equality of the labels.

From (1), \(a_0=L^{-1}(1)\) must act injectively on \(\Lambda_q\): otherwise two inputs for \(a_0\) coincide and two outputs \(M(s)\) differ. The codifferent is a principal fractional ideal for the cyclotomic power basis, so \(\Lambda_q\) is a faithful free rank-one \(R_q\)-module. Hence \(a_0\) is a unit. Comparing (1) on input mean \(a_0s\) by taking coefficient \(a_0\), or coefficient 1 and declared label \(a_0s\), gives \(L(1)M(a_0s)=M(s)\). Surjectivity shows \(u=L(1)\) is a unit as well. Put \(D=uM\) and \(\pi=u^{-1}L\). The operation carries \(\mu_z\) to \(\mu_{D(z)}\) for each \(z\), and (1) becomes
\[
                         D(as)=\pi(a)D(s).                       \tag{3}
\]
Additivity and composition in (3), using faithfulness, show that \(\pi\) is a unital ring automorphism of \(R_q\). This derivation works for arbitrary response kernels; no finite-field or split-modulus hypothesis is needed.

Let \(B\) be the adjoint of \(D\) for the perfect finite pairing, so \(B\) acts on \(R_q\). By (3) it is semilinear for \(\pi_B=\mathrm{conj}\circ\pi^{-1}\circ\mathrm{conj}\), where \(\mathrm{conj}\) is complex conjugation on \(R_q\). Indeed moving \(a\) across the trace pairing conjugates it, and moving a factor \(\pi(a)\) on the right backward through (3) replaces it by \(a\).

The shortest nonzero vectors of \(R\) are exactly \(\mu(K)\), all of squared norm \(n\). For nonzero \(x\in R\), arithmetic–geometric mean gives
\(\|x\|^2\ge n|N_{K/\mathbb Q}(x)|^{2/n}\ge n\); equality forces all absolute conjugates to be 1, which gives a root of unity by Kronecker's theorem. Distinct roots cannot be congruent modulo \(qR\) for \(q\ge3\): their distance is at most \(2\sqrt n\), whereas every nonzero vector of \(qR\) has length at least \(q\sqrt n\). For \(q=2\), congruence of distinct roots forces equality in the upper distance bound, and therefore the roots are antipodal. Conversely antipodal roots are congruent modulo 2.

Suppose the finite \(B\) permutes the image of the shortest vectors, as we show below in both settings. Then \(B(1)\) is the class of some root \(\xi\), and \(B(\zeta)\) is also the class of a root. Therefore \(\pi_B(\zeta)=\xi^{-1}B(\zeta)\) is the reduction of a root \(\eta\) whose reduced multiplicative order equals that of \(\zeta\). For \(q\ge3\) this is \(N\), so \(\eta\) itself is primitive. At \(q=2\) the reduced root group is cyclic of order \(d=N/2\). If \(\eta=\zeta^j\) reduces to a generator, then \(\gcd(j,d)=1\). One of \(j,j+d\) is prime to \(N\) (both are if \(d\) is even). Thus \(\eta\) or \(-\eta\) is primitive, with the same reduction. The assignment \(\zeta\mapsto\eta\) using a primitive representative defines a field automorphism \(\sigma\), and \(R=\mathbb Z[\zeta]\) implies its finite reduction is \(\pi_B\). Hence \(B=\xi\sigma\) modulo \(q\), by semilinearity. Its adjoint reduces to \(\epsilon\gamma\) where \(\gamma=\sigma^{-1}\) and \(\epsilon=\gamma(\bar\xi)\); field automorphisms commute with conjugation and are isometries for the canonical norm. In particular \(\pi=\gamma\) on \(R_q\). This proves (2) provided that the shortest characters are preserved.

## 3. Why the shortest characters are preserved

For an additive torus automorphism, its real lift \(T\) maps \(\Lambda\) bijectively to itself. It must carry \(\mu_0\) to itself. Fourier equality and \(t>0\) imply \(\|T^*k\|^2=\|k\|^2\) for every \(k\in R\), hence \(T\) is a Euclidean isometry by polarization. The action on shifts is \(D=T\bmod q\Lambda\), so \(B=T^*\bmod qR\). The adjoint permutes \(R\) and preserves its shortest vectors. This proves the claim for any \(t>0\) in the first setting.

For the second setting, use the affinity
\[
   \mathcal A_t(z)=\int_{\mathbb T}\sqrt{p_t(y)}\sqrt{p_t(y-z/q)}\,dy .
\]
The Hellinger affinity of any pair \(\mu_z,\mu_w\) is \(\mathcal A_t(z-w)\). Hellinger affinity is nondecreasing under a common Markov kernel, by Cauchy–Schwarz on the conditional densities. Here \(\mu_zP=\mu_{D(z)}\) and \(D\) is a permutation of a finite group: iterating the inequality around its finite cycle gives exact equality of affinities. As \(D\) is additive,
\[
                           \mathcal A_t(Dz)=\mathcal A_t(z).
\]
Let \(f_t=\sqrt{p_t}\). Parseval gives the absolutely convergent Fourier expansion of the autocorrelation on the grid, with coefficients
\[
           W_t(c)=\sum_{k\in c+qR}|\widehat f_t(k)|^2,\qquad c\in R_q.
                                                                  \tag{4}
\]
The affinity identity implies \(W_t(Bc)=W_t(c)\) by uniqueness of the finite Fourier expansion. These are nonnegative alias masses, not signed Fourier sums.

We now isolate the shortest shell uniformly in \(q\) for \(t\ge10n\). Every squared norm in \(R\) is an integer. Packing disjoint balls of radius \(\sqrt n/2\) around lattice points in the ball of radius \(\sqrt{n+j}\) gives at most
\[
     (1+2\sqrt{1+j/n})^n\le (3+j/n)^n\le 3^n e^{j/3}
\]
points for \(j\ge0\). Thus
\[
 \sum_{\|k\|^2>n}e^{-t\|k\|^2}
        \le e^{-tn}\,3^n\frac{e^{-(t-1/3)}}{1-e^{-(t-1/3)}}
        < 10^{-3}e^{-tn},
 \qquad
 \|p_t-1\|_\infty\le 4^n e^{-tn}.
\]
The bound on the number of shortest vectors uses the same \(j=0\) packing inequality. On \(|x|\le1/2\) the remainder in \(\sqrt{1+x}=1+x/2+O(x^2)\) has absolute value at most \(x^2\). Combining the uniform tail and this Taylor bound yields
\[
 \left\| f_t-1-\tfrac12 e^{-tn}\sum_{\xi\in\mu(K)}e_\xi\right\|_2
             < e^{-tn}/16,                                           \tag{5}
\]
where \(e_\xi(y)=e^{2\pi i\langle\xi,y\rangle}\); for the quadratic error use \(16^n e^{-tn}\le(16e^{-10})^n\) after factoring out \(e^{-tn}\). All norms are with normalized Haar measure. Put \(b=e^{-tn}/2\). For a nonzero class containing a root, (5) and the reverse triangle inequality give \(W_t(c)^{1/2}\ge7b/8\). For a nonzero class not containing a root they give \(W_t(c)^{1/2}\le b/8\). No root is zero modulo \(q\). Thus the image of \(\mu(K)\) is exactly the set of nonzero classes with \(W_t(c)>b^2/4\), and it is preserved by \(B\). This proves the second necessity statement. The argument neither assumes regularity of the response kernel nor approximates an exact identity by a truncation; the bound separates the exact Fourier coefficients in (4).

Conversely (2) implies \(T_0(as)=L(a)M(s)\) on the finite modules for \(T_0=\epsilon\gamma\). This \(T_0\) is a lattice automorphism of \(\Lambda\) and an isometry. It gives (1) at every heat time.

## 4. Integral lift kernel, counting, and computation

For an additive solution \(T\), \(E=T_0^{-1}T\) is a spherical lattice isometry acting trivially on \(\Lambda/q\Lambda\), so it acts trivially on \(R/qR\) too, by the perfect pairing and \(E^{-1}=E^*\). It preserves both lattices (an isometry preserving one preserves its dual). When \(q\ge3\), congruence and the shortest-vector result force \(E\) to fix each root; they span \(K\), so \(E=I\).

When \(q=2\), the same argument gives \(E(\zeta^i)=s_i\zeta^i\) for signs \(s_i\). The Gram entry of two roots is the Ramanujan sum \(c_N(i-j)=\operatorname{Tr}(\zeta^{i-j})\), which is nonzero if and only if \(r\mid i-j\). To see this criterion, for each prime power \(p^a\|N\) the corresponding prime-power sum is the sum over all \(p^a\)-th roots at this exponent minus the sum over all \(p^{a-1}\)-th roots; it is nonzero exactly if \(p^{a-1}\mid i-j\). The CRT factorization of the Ramanujan sum gives the claimed criterion. Inner product preservation requires the signs to agree within each exponent class modulo \(r\). Conversely the \(r\) rational spans of these classes are mutually orthogonal and span the whole space, so any independent sign changes give an isometry. This isometry preserves \(R\), since its root generators and their negatives are in \(R\), and preserves the dual. It is identity modulo 2 on \(R\) since it changes the signs of generators only, and hence on the dual modulo 2. The choices are distinct, as each span is nonzero. For example \(K=\mathbb Q(\zeta_{16})\) has \(r=8\); negating only the \(\zeta^2\)-coordinate fixes \(1,\zeta\) but not \(\zeta^2\), so even as spherically exact lifts not all such \(T\) are root multipliers times field automorphisms. This illustrates a genuine distinction between finite maps and their integral lifts.

For \(q\ge3\), the finite reductions of the \(N\) root multipliers and \(n\) automorphisms yield \(Nn\) distinct maps \(D\): evaluating at 1 and then \(\zeta\) on the paired primal module separates them. Here by reduction of \(T_0\) on the paired module one may use its adjoint, which has the same form root times automorphism. For \(q=2\), the root multipliers have \(d\) distinct reductions and the automorphisms have \(\varphi(d)\) distinct reductions, by the same evaluation and the surjective projection of the exponent units from modulo \(N\) to modulo \(d\). The number of finite maps is \(d\varphi(d)\), each with \(2^r\) additive lifts by the kernel just proved. This gives the counts in §1.

For a deterministic bit test, compute \(u=L(1)\) and first check that multiplication by \(u\) is invertible on \(R_q\), or equivalently that its determinant is a unit modulo \(q\). Form \(\pi,D\), or test the displayed equations directly. Enumerate \(\zeta\mapsto\zeta^j\), \(\gcd(j,N)=1\), and the \(N\) root multipliers. In the power basis these substitutions are exact polynomial arithmetic; use a dual basis, or the inverse rational Gram matrix, for action on \(\Lambda\). Testing equality on the two supplied finite additive matrices verifies (2) by equality on generators. The enumeration is polynomial in \(n\), since \(\varphi(N)^2/N\ge1/2\) (multiply the local factors \(p^{a-2}(p-1)^2\)). A polynomial-sized description of all additive lifts after any one witness uses generators for the \(r\) signs; they can be obtained by projecting onto the mutually orthogonal rational spans via exact linear algebra on the root powers. No modular eigenvector or finite-field splitting assumption is needed.

## 5. Relation to the standard model and prior scope

[PRSD, Definition 2.14](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) supplies the canonical dual experiment used here. The Galois action that gives admissible charts is classical in [Lyubashevsky–Peikert–Regev, §5.1 Lemmas 5.5–5.6](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf); this note does not claim that action or the availability of a decision oracle as new. The proof adds a necessity and construction for **arbitrary supplied cyclotomic conductor and all \(q\)**, and separates the continuous lift group at \(q=2\) from its finite image. The width-independent additive part is an algebraic test; the broad-width result uses affinity preservation to show that, in this common-response-operation model, randomizing the responses cannot add any finite maps beyond those induced by exact torus isometries. It is not a finite-precision statement for approximately compatible laws.

The previous repository's [single-row dyadic symmetry theorem](ring-lwe-joint-sample-symmetries.md) treats unrestricted *joint* coefficient/response kernels at odd \(q\), and for dyadic rings has a much broader kernel scope and no broad-width assumption. It is not replaced by this result. Here the hypotheses are deliberately different: \(L,M\) are supplied additive bijections, the deterministic coefficient chart is prescribed, and the one response operation is not allowed to depend on that coefficient. The arbitrary-kernel statement is not asserted at all finite widths, only at the given \(t\ge10n\) or if the chart is required for the whole heat family. In particular this cannot be used to turn any new modular automorphism into a standard same-width chart by treating CRT coordinates as independent. This is a compatibility theorem for given forward laws; it neither finds unknown labels nor changes the decision-versus-search or classical-versus-quantum status of Ring-LWE hardness reductions.

The companion finite checks enumerate small lattice isometries and compare against the formula, including odd, even and ramified examples. It does not implement inference or a probability experiment on real samples.
