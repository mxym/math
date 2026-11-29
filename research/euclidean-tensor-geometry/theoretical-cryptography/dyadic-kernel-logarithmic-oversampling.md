# Cubic kernel smoothing at logarithmic oversampling over real row rank

A known Gaussian linear image can be compared to its matched discrete Gaussian once the actual kernel lattice smooths. Generating the entire image module does not by itself give that property. We give the complete cubic theta profile in a given random dyadic model with a substantially smaller oversampling requirement than [the earlier wide-kernel calculation](wide-dyadic-kernel-smoothing.md). The distinct conclusion is the asymptotic theta profile and its additive-constant smoothing window, not the order of the column count or the Gaussian-hybrid application; see the direct comparison with Düzlü–Gargava–Tairi in §4. The proof counts projected dual points, not short preimages or shortest vectors. The matrix, input law, and desired comparison are all specified forward objects.

## 1. Model and result

For a power of two \(d\ge1\), take \(R_d=\mathbb Z[Y]/(Y^d+1)\), with \(d=1\) included. Let \(X\in R_d^{r\times m}\); all \(rdm\) scalar power-basis coefficients are independent with mass proportional to \(\exp(-k^2/(2s^2))\) on \(\mathbb Z\). Let \(A\in\mathbb Z^{D\times N}\) be the coefficient matrix of \(X\), with \(D=rd,\ N=md\). Measure lengths in the ordinary coefficient Euclidean norm, including in the kernel \(\Lambda=\ker_{\mathbb R}A\cap\mathbb Z^N\) and its dual within its span. Write
\[
 \Theta_A(t)=\sum_{w\in\Lambda^*}e^{-t\|w\|^2},\qquad
 M=D+\ell.
\]
Here \(r,m,d,s,\ell\) may all vary, \(r\ge1\), \(1\le s\le N^{C_0}\) for a fixed constant \(C_0\), \(\ell\ge\log N\), and \(N\to\infty\). Assume only
\[
                         \frac{m}{M\log N}\longrightarrow\infty.     \tag{1}
\]
For any fixed real \(b\) and deterministic upper limits \(T_N\ge\log N-b\) with \(T_N M/N\to0\), one has
\[
 \sup_{\log N-b\le t\le T_N}
 \left|\frac{\Theta_A(t)-1}{\exp(2N e^{-t})-1}-1\right|=o(1)          \tag{2}
\]
on events of probability at least \(1-\exp(-c_0\ell)\), with \(c_0>0\) absolute for sufficiently large indices. The error in (2) is deterministic on those events. On the same events \(A\mathbb Z^N=\mathbb Z^D\) (equivalently \(XR_d^m=R_d^r\)).

For fixed \(\epsilon_{\max}>0\), let \(0<\epsilon_N\le\epsilon_{\max}\) satisfy \((\log N+\log^+(1/\epsilon_N))M/N\to0\). In coefficient units this gives
\[
  \pi\eta_{\epsilon_N}(\Lambda)^2
     =\log\!\left(\frac{2N}{\log(1+\epsilon_N)}\right)+o(1)           \tag{3}
\]
with the same probability bound. In canonical Euclidean norm counting both members of every conjugate pair, multiply the squared smoothing width by \(d\). The input canonical width in the convention \(e^{-\pi\|x\|^2/w^2}\) is \(w=\sqrt{2\pi d}\,s\). These deterministic factors also hold for \(d=1\) and follow from orthogonality of the monomial columns on the roots of \(Y^d+1\).

For instance, taking \(\ell\) a fixed multiple of \(\log N\), the sufficient oversampling is \(m\gg(rd+\log N)\log N\). Taking \(\ell=(\log N)^2\) preserves the earlier superpolynomial probability of a good matrix, but replaces the earlier requirement \(m\gg rd(rd+(\log m)^2)(\log N)^4\) by (1). These are sufficient conditions; no assertion is made about the sharp minimum \(m\), a near-square kernel, widths \(s\to0\), nonspherical input matrices, or all number fields.

## 2. Three simultaneous estimates

For \(x_i\in\mathbb Z^D\) the coefficient vector of the \(i\)-th ring column, all \(m\) vectors \(x_i\) are independent. Let \(U_j\) be simultaneous multiplication by \(Y^j\) in the \(r\) components, for \(0\le j<d\). It is a signed permutation in coefficient coordinates. The columns of \(A\) are \(U_jx_i\). The \(d\) columns belonging to a single \(i\) are not independent.

We first show three estimates after failing with probability at most \(e^{-c\ell}\); all constants below are numerical. For every \(a\in\mathbb R^D\),
\[
 c m s^2\|a\|^2\le \sum_i\langle a,x_i\rangle^2
                      \le C m s^2\|a\|^2,                         \tag{4}
\]
and simultaneously for every nonempty \(I\subset\{1,\ldots,m\}\),
\[
 \sum_{i\in I}\langle a,x_i\rangle^2
       \le C s^2\left[M+|I|\log\!\left(\frac{e m}{|I|}\right)\right]\|a\|^2 .
                                                                       \tag{5}
\]
For all \(a\in[-1/2,1/2]^D\),
\[
 \sum_i\operatorname{dist}(\langle a,x_i\rangle,\mathbb Z)^2
                     \ge c m\,\min(s^2\|a\|^2,1).                \tag{6}
\]

A single scalar coefficient \(W\) is centered and \(s\)-sub-Gaussian: completing the square in its exponential moment introduces a shifted Gaussian sum, no greater than the unshifted one by Poisson summation. Its variance is at least \(c s^2\), since the integers with \(s\le |k|\le2s\) carry an absolute positive mass (use \(s\ge1\), the number of such integers is \(\gtrsim s\), and the normalizing sum is \(\lesssim s\)). Thus \(Z_i(a)=\langle a,x_i\rangle/s\) has sub-Gaussian parameter 1 and variance bounded below for every unit \(a\). Independence here is within a single original column and across its independently sampled copies.

For (4) apply the exponential Markov inequality to the centered squares. Their tails and moment generating functions are bounded uniformly, giving fixed-direction failure \(e^{-cm}\) at a sufficiently small fixed lower deviation from the mean and a fixed upper bound. A constant-radius Euclidean net of size \(e^{O(D)}\) transfers both bounds simultaneously: for a positive quadratic form the supremum on the sphere is at most a fixed multiple of the supremum on a \(1/8\)-net, and the quadratic-form variation is at most twice its operator norm times the distance. For the lower bound make the net radius smaller by a fixed factor determined by the variance bounds. For (5), at a fixed direction and subset size \(k\), the positive square moment generating function at a small absolute positive argument is bounded by a constant, so a threshold \(C(M+k\log(e m/k))\) fails with probability at most \(\exp[-C'(M+k\log(e m/k))]\) for any chosen fixed \(C'\) by increasing \(C\). Union over the same net, the at most \((e m/k)^k\) subsets of size \(k\), and the \(m\) sizes, and transfer each positive form by the net bound. Since \(\ell\ge\log N\), this costs \(e^{-c\ell}\). No uniform fourth-moment estimate over the sphere is needed.

For the small-radius part of (6), at any unit direction the second and fourth moment bounds and Paley–Zygmund give constants \(a_1,a_2,p_0>0\) with
\(\Pr[a_1\le|Z_i(a)|\le a_2]\ge p_0\). In detail, apply Paley–Zygmund to \(Z_i(a)^2\) for the lower cutoff, then choose \(a_2\) large enough to remove at most half of the resulting probability by the sub-Gaussian tail. Choose a bounded Lipschitz function \(\psi\) equal to 1 on that closed range in absolute value, valued in \([0,1]\), and zero outside \(a_1/2\le |z|\le2a_2\). Hoeffding and a constant-radius net show the empirical mean of \(\psi(Z_i(a))\) is at least \(p_0/2\) simultaneously on the net. On (4), the empirical means vary by at most \(C\|a-a'\|\) by Cauchy–Schwarz. Refine the net by a constant factor to make the lower bound \(p_0/4\) on the sphere. This is a positive fraction of terms in which \(|Z_i(a)|\) has both a lower and an upper absolute bound. If \(s\|a\|\le 1/(4a_2)\), their unscaled phases have magnitude at most \(1/2\); their distances to \(\mathbb Z\) therefore equal those magnitudes, proving the desired small-radius lower bound.

For the remaining \(a\), the scalar characteristic function satisfies
\[
 0<\mathbb E e^{2\pi i v W}
   =\frac{\sum_{k\in\mathbb Z}e^{-2\pi^2s^2(k+v)^2}}
           {\sum_{k\in\mathbb Z}e^{-2\pi^2s^2 k^2}}
       \le e^{-c s^2 v^2},\qquad |v|\le1/2 .                    \tag{7}
\]
For completeness let \(h=2\pi^2s^2\ge 2\pi^2\). For \(|v|\le1/4\), factor out \(e^{-h v^2}\). The remaining ratio is at most \(1+4h^2v^2\sum_{k\ge1} k^2 e^{-h(k^2-k/2)}\), by \(\cosh z-1\le z^2 e^{|z|}/2\). The sum is at most \(2e^{-h/2}\): \(k^2-k/2-1/2\ge k-1\) for \(k\ge1\), and \(\sum_{k\ge1} k^2 e^{-h(k-1)}\le2\) in the stated range. Thus the extra log is at most \((h/2)v^2\). For \(1/4\le |v|\le1/2\), the sum after extracting \(e^{-h v^2}\) is at most 3: the nearest terms \(k=0\) and \(k=-\operatorname{sign}(v)\) contribute at most two, and the rest are bounded by \(\sum_{k\ge1}e^{-h k^2}+\sum_{k\ge2}e^{-h k(k-1)}<1\). Since \(3e^{-h v^2}\le e^{-h v^2/20}\) throughout that range, (7) follows.

The expectation of the squared phase distance is therefore bounded below by a fixed positive constant if \(a\) is in the cube and \(s\|a\|\ge1/(4a_2)\). Indeed independence in \(x_i\) and (7) bound the mean cosine of the phase by \(e^{-c s^2\|a\|^2}\), and \(1-\cos(2\pi v)\le2\pi^2\operatorname{dist}(v,\mathbb Z)^2\). Hoeffding extends the bound to the empirical mean at each point of a net of radius \(c'/s\), chosen inside this remaining region of the cube. Such a net has size at most \((C s\sqrt D)^D\). The empirical mean is \(C s\)-Lipschitz by (4) and the Lipschitz property of squared distance, so take \(c'\) small. Condition (1), together with \(s\le N^{C_0}\), makes the bad probability \(e^{-cm}\), which is at most \(e^{-c\ell}\) with a suitable adjustment of constants. This proves (6).

Summing (4) and (6) over \(U_j^{\mathsf T}a\) yields
\[
 c N s^2 I\preceq AA^{\mathsf T}\preceq C N s^2 I,\qquad
 \operatorname{dist}(A^{\mathsf T}a,\mathbb Z^N)^2
                      \ge cN\min(s^2\|a\|^2,1)                   \tag{8}
\]
for \(a\) in the cube in the second inequality. The signed permutations preserve the cube. For any subset \(E\) of \(k\ge1\) scalar column positions of \(A\), let \(E_j\) be the positions with rotation index \(j\) and let \(k_j=|E_j|\). Applying (5) separately to the nonempty \(E_j\) and summing gives
\[
               \|A_E^{\mathsf T}a\|^2
          \le C s^2[d M+k\log(eN/k)]\,\|a\|^2,                  \tag{9}
\]
where \(\sum_j k_j\log(e m/k_j)\le k\log(eN/k)\) by concavity, with zero entries interpreted as zero. This is a bound on restricted column sets even though the full \(N\) columns are dependent. Also (5) with one original column gives \(\max_j\|A_j\|^2\le C s^2 M\) since \(M\ge\log N\).

In particular \(A\) has full real row rank. To see that its image is all of \(\mathbb Z^D\), the dual of the image consists of those \(a\) with \(A^{\mathsf T}a\in\mathbb Z^N\). Reduce \(a\) modulo \(\mathbb Z^D\) into the cube. Equation (8) forces the reduced point to be zero, giving the full-image assertion. This inference concerns the specific uniform phase event, not merely an unconditioned claim of high generation probability.

## 3. Counting projected dual points by integer energy

Let \(P\) be orthogonal projection onto \(\ker_{\mathbb R}A\) and \(Q=I-P\). The matrix \(P\) is rational, so \(P\mathbb Z^N\) is a lattice in the kernel; its Euclidean dual consists of those kernel vectors pairing integrally with all of \(\mathbb Z^N\), exactly \(\Lambda\). Hence \(\Lambda^*=P\mathbb Z^N\). For each \(w=Pz\) choose one integral representative \(z\) and let \(a=(AA^{\mathsf T})^{-1}Az\). Subtracting \(A^{\mathsf T}u\) for a suitable \(u\in\mathbb Z^D\) leaves \(w\) unchanged and puts \(a\) in \([-1/2,1/2]^D\). The representatives of different points are distinct. Set \(z=0\) for the zero point.

From (8)–(9), for every \(z\) of support size \(k\ge1\),
\[
 \|Qz\|^2\le C\left[\frac{M}{m}+\frac{k}{N}\log(eN/k)\right]\|z\|^2 .
                                                                       \tag{10}
\]
This uses \(Q=A^{\mathsf T}(AA^{\mathsf T})^{-1}A\) and the bound on the restricted matrix norm. Separately all diagonal entries of \(Q\) (the leverage scores) are at most \(CM/N\) by the individual column bound and (8). Since \(Q\) is an orthogonal projector, Cauchy–Schwarz on the columns of \(Q\) gives
\[
                       \|Qz\|^2\le C k M\|z\|^2/N.             \tag{11}
\]
The different estimates serve different parts of the energy sum.

**High energy.** Choose a sufficiently small fixed \(\alpha>0\), to be specified by the low-energy summation below. For any representative with \(\|z\|^2>\alpha N\), one has \(\|Pz\|^2\ge B=c_\alpha N\), where \(c_\alpha>0\). In fact if \(s\|a\|\) is at least a sufficiently small constant depending on \(\alpha\), then (8) alone gives that lower bound, since \(Pz=z-A^{\mathsf T}a\). Otherwise (8) gives \(\|A^{\mathsf T}a\|\le\sqrt{\alpha N}/2\), and the triangle inequality suffices. This covers all high-energy representatives even when many coordinates of \(A^{\mathsf T}a\) are close to integers.

Put \(t_0=\log N-b\) and cover the coefficient cube by a net of radius \(\sqrt B/(4\|A\|_{\rm op})\), which costs \(\exp[O_\alpha(D\log(C s\sqrt D))]\) points. If \(a'\) is closest to \(a\), orthogonality gives
\[
 \|z-A^{\mathsf T}a'\|^2
 =\|Pz\|^2+\|A^{\mathsf T}(a-a')\|^2\le \|Pz\|^2+B/16 .
\]
Because \(\|Pz\|^2\ge B\), its mass at exponent \(t_0\) is at most \(e^{-t_0B/8}\exp[-(3t_0/4)\|z-A^{\mathsf T}a'\|^2]\). At each net point, extend the latter sum to all integer \(z\), then use the Poisson maximum of the shifted Gaussian mass. The resulting ordinary cubic mass has logarithm \(O(N^{1/4})\). Thus the total high-energy mass is bounded by
\[
                \exp[-c_\alpha t_0 N/8+O(D\log N)+O(N^{1/4})]
                  =e^{-\Omega_\alpha(N\log N)}.                \tag{12}
\]
Here \(D/N\to0\) follows from (1). Every such projected energy exceeds 1 for large \(N\), so its mass divided by \(Ne^{-t}\) is nonincreasing for \(t\ge t_0\). Equation (12) also bounds that relative contribution up to the fixed factor \(1/(Ne^{-t_0})=e^{-b}\), uniformly at arbitrarily larger \(t\).

**Low energy and a summable tail.** For an integer energy \(e=\|z\|^2\ge1\) the support size is at most \(e\); the number of such vectors is at most \(2^e\binom{N+e}{e}\le(C N/e)^e\) for \(e\le N\). This follows because \(\sum_i|z_i|\le e\) and a sequence of nonnegative magnitudes with this bound has at most \(e\) independently signed nonzero entries. Use (10), the increase of \(k\log(e_{\rm Euler}N/k)\) for \(k\le N\), and \((\log N)M/m=o(1)\) from (1). For \(1\le e\le\alpha N\) the resulting loss in the exponent per unit integer energy at \(t_0\) is at most
\[
                  o(1)+\tfrac12\log(e+1).
\]
Indeed, if \(e\le\sqrt N\), the second term from (10) after multiplication by \(t_0\) is \(O(N^{-1/2}(\log N)^2)=o(1)\). If \(e>\sqrt N\), then \(\log(e+1)\ge(\log N)/2\), while \((e/N)\log(e_{\rm Euler}N/e)\le\alpha\log(e_{\rm Euler}/\alpha)\). Choose \(\alpha\) small enough to absorb the absolute coefficients and attain the displayed half-log bound. Decrease it further if needed so that (10) gives \(\|Pz\|^2\ge3e/4\) throughout this range, for all sufficiently large \(N\). The total shell mass at \(t_0\) is at most \((C_b/\sqrt e)^e\), with \(C_b\) finite for the fixed \(b\). For \(e\ge2\) the projected energy is greater than 1. As in (12), after dividing by \(Ne^{-t}\) the contribution is no larger than at \(t_0\), for any \(t\ge t_0\). Letting a fixed shell cutoff \(K\ge2\) tend to infinity makes the relative contribution of \(K<e\le\alpha N\) arbitrarily small.

**The bounded shells.** For \(1\le e\le K\) fixed, (11) implies that \(\|Pz\|^2=e-O_K(M/N)\). Hence each term is \(e^{-te}(1+o_K(1))\) uniformly up to \(T_N\). Of the integer vectors of energy \(e\), exactly \(2^e\binom Ne\) are signed vectors with all nonzero coordinates of magnitude 1. For \(e\ge4\) the rest have support at most \(e-3\) and number \(O_e(N^{e-3})\); for \(e<4\) there are none. Their total is \(o_K(Ne^{-t})\) uniformly, because \(Ne^{-t}\le e^b\). For the lower bound all bounded-support signed vectors used here have distinct projections: a difference has support at most \(2K\), so by (11) its projected norm is positive unless the difference is zero. Projecting only decreases the squared norm. These counts give both sides of the relative approximation by
\(\sum_{e=1}^K (2Ne^{-t})^e/e!\). Dividing the omitted exponential tail by \(Ne^{-t}\) makes it uniformly small as \(K\to\infty\) when \(Ne^{-t}\le e^b\), even if \(Ne^{-t}\to0\). Together with (12) and the low-energy summation this proves (2).

The crucial difference from a uniform bound on the projected norm of all integer representatives is using (10) **only at bounded support fraction** and treating all larger integer energies through the phase event (8). The leverage estimate (11) is used to get the precise constants of bounded shells. Using only maximum leverage for all low-energy vectors would lose the logarithmic oversampling range.

## 4. Consequence and source comparison

The nonzero theta mass decreases continuously with \(t\). If \(t_*=\log(2N/\log(1+\epsilon_N))\), then on the comparison curve \(t_*\) gives exactly \(\epsilon_N\). At \(t=t_*\pm c\) for each fixed \(c>0\), its nonzero mass is separated by fixed multiplicative factors from \(\epsilon_N\), even when \(\epsilon_N\to0\): use convexity of \(e^x-1\) and its value 0 at \(x=0\). The assumptions in §1 allow these \(t\) in (2) by choosing \(b\) and \(T_N\) for the stated range. This proves (3).

For a given matrix on the good event, let \(Z\) be an independent, specified spherical discrete Gaussian of coefficient width \(\lambda\) on \(\mathbb Z^N\). For each prescribed value \(y\in\mathbb Z^D\), the fiber weight for \(AZ=y\) is
\[
    e^{-\pi y^{\mathsf T}(AA^{\mathsf T})^{-1}y/\lambda^2}
                       \sum_{x\in\Lambda+c_y}e^{-\pi\|x\|^2/\lambda^2}
\]
with a suitable shift \(c_y\) in the kernel. This follows by orthogonally splitting the real minimum-norm preimage from the translate of \(\Lambda\); surjectivity guarantees an integral fiber for every \(y\). If \(\Theta_A(\pi\lambda^2)-1\le\epsilon_N<1\), Poisson summation bounds every shifted factor, after division by \(\lambda^{N-D}/\det\Lambda\), between \(1-\epsilon_N\) and \(1+\epsilon_N\). Thus the image is within TV \(\epsilon_N/(1-\epsilon_N)\) of the matched discrete Gaussian on \(\mathbb Z^D\) with width-square \(\lambda^2 AA^{\mathsf T}\). Across the full joint law with the original matrix retained the TV error is at most that plus \(e^{-c_0\ell}\). An error smaller than this bad-matrix bound is not asserted for the joint law. This is a conditional ellipse, not a common spherical output independent of \(A\).

[Albrecht–Felderhoff–Lai–Lapiha–Woo, §4 and the generating/smoothing distinction in §5](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) give the motivating kernel condition for their Gaussian image comparison in a wider number-field setting. The near prior work for the order of the column count is [Düzlü–Gargava–Tairi, 2026-11-12 version](https://opencryptology.org/2026/2180/versions/20261112T135305Z.pdf). Their Theorems 5.8–5.9 give unconditional surjectivity and a constant-factor smoothing bound at small Gaussian coefficient width, including width one in their \(e^{-\pi x^2/w^2}\) convention. In particular, for an accuracy exponent of order \(D=dr\) and \(\log(sd m)=O(D)\), they already cover logarithmic-order column oversampling with their explicit thresholds; the constant-factor width bounds and probability regimes should be read from those theorems, not from (1). Their Proposition 5.1 already gives an exact index-times-theta identity, Proposition 5.14 gives a projected-dual-vector lower bound, and Corollaries 6.1–6.3 and Theorem 6.8 already connect the corresponding negligible-error estimates to conditional and spherical output laws and the AFLLW reduction interface. We claim none of these implications or orders as new. Equations (2)–(3) address a different quantitative question on their stated window: the contribution of all the nearly cubic shells, its relative asymptotic even when \(\epsilon_N\) tends to zero subject to the displayed restriction, and the resulting \(o(1)\) error in squared width after expressing it in coefficient units. The cited constant-factor bounds, by themselves, do not determine that profile or the \(\log(2N/\log(1+\epsilon_N))\) centering. Outside our window we do not replace their finite-parameter bounds or the other assumptions of their reduction. [Kirshanova–Nguyen–Stehlé–Wallet, Thms. 1, 4 and Lemma 3](https://eprint.iacr.org/2020/057.pdf) give earlier bounds and the projection-dual identity in the integer ensemble. Their Theorem 4, for example, uses integer row dimension \(D\ge60\), scalar Gaussian width at least \(20\sqrt D\) in its width convention, and \(m\ge1355D\log s_{\rm KNSW}\); it gives \(O(\sqrt{(D+\log m)\log(2m/\epsilon)})\) and separately a bound at errors \(\epsilon\le e^{-(m-D)}\). Our scalar width lower bound is constant and our conclusion is a full theta profile, but our oversampling/accuracy range does not cover all of their parameter regimes. The elementary net estimates and the projection identity are not claimed as new. The repository's [wide-kernel proof](wide-dyadic-kernel-smoothing.md) already has the exact same cubic curve under much stronger sample conditions; here the new ingredient is removal of the full-direction fourth-moment/coordinate cutoff by restricted energies, giving (1), and the leverage-controlled tolerance window \(T_N M/N\to0\), which can extend past \((\log N)^2\) where the sample counts are large enough. No scheme, unknown target, practical parameter choice, kernel-vector algorithm, or Ring-LWE decision or search result is inferred.

The attached standard-library checker uses only small specified integer matrices and finite exact identities. It does not replace the statistical proof.
