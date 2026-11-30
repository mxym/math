# Batch-exact independent padding for wrapped Gaussian covariance priors

A subfield trace may preserve a fixed spherical Gaussian and still change the shared random error law used in an average decision promise. We characterize a possible **forward correction** at the level of the entire noise experiment. On a fixed lattice torus, as the number of rows grows, even allowing arbitrary non-Gaussian independent additive noise with dependence across all rows gives exactly the same limiting best total-variation error as adding an independent positive semidefinite covariance to the source prior. For the shifted-Gamma shape change caused by relative averaging, an exact correction at finite length is possible only with baseline widening of order \(\log m\), and this order is sufficient.

The mathematical inputs are two stipulated **centered noise laws**. No observation with an unknown label or center is taken as an input. No statement here constructs a Ring-LWE transformation, a solver, or a test on cryptographic observations.

## 1. Model and the limiting theorem

Let \(V=\mathbb R^d\) with a Euclidean inner product, \(\Lambda\) a full lattice, and \(\mathbb T=V/\Lambda\) with dual lattice \(\Lambda^*\). For a finite real positive semidefinite matrix \(C\), write \(\gamma_C\) for the centered wrapped Gaussian with normalization
\[
 \widehat{\gamma_C}(v)=\exp(-v^{\mathsf T}Cv),\qquad v\in\Lambda^*.
\]
This includes singular covariances, with \(\gamma_0\) the atom at the identity. A prior on \(C\) is drawn once, then rows are iid conditionally on \(C\). Write \(\mathcal P_m=\mathbb E\gamma_C^{\otimes m}\) for the source, \(\mathcal Q_m=\mathbb E\gamma_D^{\otimes m}\) for the target with another given prior, and
\[
 e_m=\inf_{\nu\in\mathcal P(\mathbb T^m)}
          \mathrm{TV}(\mathcal P_m*\nu,\mathcal Q_m).
\]
Here convolution is by a law **independent of the entire source experiment**, including its latent matrix. The entries of \(\nu\) may have arbitrary dependence. No consistency between correction laws at different lengths is assumed.

**Theorem.** The numbers \(e_m\) are nondecreasing, and
\[
 \lim_{m\to\infty}e_m
 =\min_{\beta\in\mathcal P(\mathbb S_+^d)}
            \mathrm{TV}(\mathcal L(C+B),\mathcal L(D)),
 \qquad B\sim\beta,\quad B\text{ independent of }C .
\tag{1}
\]
The minimum on the right is attained. In particular, exact padding for unbounded batch lengths exists if and only if \(\mathcal L(D)=\mathcal L(C+B)\) for such a random positive semidefinite \(B\). In the latter case a single prior for the padding covariance works for every batch length. Even the infimum over arbitrary correction laws bounded uniformly in TV cannot asymptotically improve on the independent-covariance model.

### 1.1. The Gaussian family cannot be entered by adding non-Gaussian noise

The Gaussian map \(C\mapsto\gamma_C\) is injective with Borel image \(\mathcal G\subseteq\mathcal P(\mathbb T)\) and Borel inverse there. For example, the negative logarithms of the Fourier values at dual basis vectors \(v_i\) and their pairwise sums \(v_i+v_j\) determine uniquely the matrix in this basis. This gives a Borel inverse on the set where those Fourier values are positive reals; one can test positive semidefiniteness and equality of all remaining Fourier values by countably many Borel conditions. A law on a torus is determined by its Fourier values.

If \(\gamma_C*M=\gamma_D\) for a given probability law \(M\) and finite positive semidefinite \(C,D\), division of the strictly positive Fourier values gives \(\widehat M(v)=e^{-v^{\mathsf T}(D-C)v}\). Since probability Fourier values have modulus at most one, the quadratic form of \(D-C\) is nonnegative on \(\Lambda^*\), hence also on its rational span by homogeneity and on \(V\) by continuity. Therefore \(M\) already belongs to \(\mathcal G\), with covariance \(D-C\). Conversely \(M\in\mathcal G\) always keeps the convolution in \(\mathcal G\).

### 1.2. Completion of the optimization argument

Monotonicity follows by taking marginals. Any \(B\) on the right of (1) gives the padding law \(\mathbb E\gamma_B^{\otimes m}\). The resulting prior is \(\mathcal L(C+B)\), and generating rows from priors contracts TV. This proves the upper bound for (1).

For the lower bound, take nearly optimal padding laws along \(m\to\infty\), and average them over row permutations. Averaging cannot increase error because source and target are permutation invariant and TV is convex. For a draw \(Z=(Z_1,\dots,Z_m)\) from a padding law, let \(M_m=m^{-1}\sum_i\delta_{Z_i}\) be its empirical probability measure. The laws of \(M_m\) are probability measures on the compact metrizable space \(\mathcal P(\mathbb T)\); pass to a weakly convergent subsequence with limit \(\Pi\). For fixed \(t\), sampling \(t\) positions *with* replacement from \(Z\) gives the law \(\mathbb E M_m^{\otimes t}\). Sampling *without* replacement has the same law as the first \(t\) rows of the symmetric padding. The TV difference is at most \(\binom t2/m\), by coupling the indices until a collision. Thus the finite padded outputs converge weakly to
\[
 \mathbb E(\gamma_C*M)^{\otimes t},\qquad M\sim\Pi,\quad C,M\text{ independent}.
\tag{2}
\]
Indeed convolution and taking a fixed tensor power are weakly continuous on the torus; for random \(C\), integrate bounded continuous test functions and use dominated convergence to retain continuity in \(M\). Weak lower semicontinuity of TV bounds the distance of (2) from \(\mathcal Q_t\) by \(\lim_m e_m\) for every \(t\). The lower semicontinuity follows, for probability measures on a compact metric space, by testing against continuous functions of sup norm at most one.

For any two distributions of directing measures \(N\) on \(\mathcal P(\mathbb T)\), the supremum over \(t\) of the TV distances between the corresponding mixtures of \(N^{\otimes t}\) equals the TV distance between those distributions of directing measures. The upper bound is contraction. For the lower bound, under each mixture the empirical probability measure of \(t\) rows converges weakly to the directing measure almost surely; apply the strong law to a countable dense set of continuous functions, and then use weak lower semicontinuity of TV. This is the usual compact-space exchangeability argument, made here via sampling with or without replacement (compare [Hewitt–Savage](https://doi.org/10.1090/S0002-9947-1955-0076206-8)).

It follows that the law of the directing measure \(\gamma_C*M\) in (2) has TV distance at most \(\lim_m e_m\) from \(\mathcal L(\gamma_D)\). Replace \(M\) by \(\gamma_0\) whenever \(M\notin\mathcal G\). The target directing measure is supported on \(\mathcal G\), and by §1.1 the part of \(\gamma_C*M\) being replaced was outside \(\mathcal G\). Replacing this part with a probability submeasure of the same mass supported in \(\mathcal G\) cannot decrease the overlap with the target: the original on-\(\mathcal G\) submeasure is unchanged. Now \(M=\gamma_B\) with a random finite positive semidefinite matrix \(B\) that remains independent of \(C\). By the Borel Gaussian chart the directing-measure TV equals the right hand expression in (1) for this \(B\). This proves the lower bound and also produces a minimizing law. No inference from exact equality of a few finite marginals is used.

## 2. Exact finite-batch widening for a Gamma shape mismatch

Fix a torus and a known orthogonal decomposition \(V=\bigoplus_{j=1}^s V_j\) with each \(V_j\ne0\). Fix \(A_j\ge0,\ b_j,c_j>0\), and two Gamma shapes \(a>k>0\). In the source, \(C\) acts on \(V_j\) by the scalar
\[
 A_j+b_jG_j,\qquad G_j\sim\operatorname{Gamma}(a,1)
\]
independently across \(j\). In the target with a free baseline parameter \(\delta\ge0\), \(D_\delta\) acts on \(V_j\) by
\[
 A_j+\delta+c_jH_j,\qquad H_j\sim\operatorname{Gamma}(k,1),
\]
independently across \(j\). Each of these two width vectors is drawn once per batch. Let \(\delta_m\) be the infimum \(\delta\) for which the two length-\(m\) laws have an exact independent additive correction as in §1. With all lattice, block and prior choices fixed,
\[
 \delta_m=\Theta(\log(m+1))\qquad(m\to\infty).
\tag{3}
\]
The constants are allowed to depend on every fixed choice, and no general leading constant is claimed.

At every **fixed finite** \(\delta\), (1) already implies a strictly positive limiting best TV. If \(C+B\) had law \(D_\delta\), the trace per dimension of its restriction to any fixed block would be \(A_j+b_jG_j+V\), with \(V\ge0\) independent. Essential lower endpoints add under independence, hence \(V\) must have essential infimum \(\delta\). The Laplace transform after subtracting the endpoint would be \(O(t^{-a})\) because the residual independent padding variance has Laplace transform at most one. The target transform is \(\Theta(t^{-k})\). This contradicts \(a>k\), and attainment in (1) makes the limiting best TV strictly positive. This argument also applies with different prescribed nonnegative deterministic offsets at each place: the offsets do not change the Gamma powers after subtracting the endpoints. For comparison, with identical scales and a larger target shape, adding the independent Gamma difference in shapes would give exact correction at every length; the orientation of this obstruction matters.

### 2.1. Lower bound with no Gaussian assumption on the padding

Take any nonzero \(v\in\Lambda^*\), write \(E=\|v\|^2>0\) and \(u_j=\|\operatorname{proj}_{V_j}v\|^2\). Define the fixed scalar function
\[
 F(x)=\prod_{j:u_j>0}
          \frac{(1+b_j u_j x)^a}{(1+c_j u_j x)^k},
 \qquad x\ge0 .
\]
For large \(x\), the second derivative of \(\log F(x)\) is
\(-|\{j:u_j>0\}|(a-k)x^{-2}+O(x^{-3})\). Choose a fixed integer \(\ell\ge2\) large enough that
\[
 F(2\ell)^2>F(2\ell-2)F(2\ell+2).
\tag{4}
\]

Suppose an exact padding law exists at length \(m\ge 2\ell+2\); it can be symmetrized. For its random rows \(Z_i\), set \(Y_i=e^{2\pi i\langle v,Z_i\rangle}\) and \(\bar Y=m^{-1}\sum_iY_i\). These variables are used only for a consistency check on the hypothesized padding law. A tuple with \(j\) frequencies \(v\) and \(j\) frequencies \(-v\) in distinct positions has padding Fourier value
\[
 e^{-2j\delta E} F(2j)
\]
because convolution multiplies Fourier values and the source Fourier value is positive. Averaging \(j\) copies of \(Y\) and \(j\) conjugates over all choices of indices with replacement, rather than over distinct indices, changes the expectation by at most \(2\binom{2j}{2}/m\). Thus for \(W=e^{2\delta E}|\bar Y|^2\ge0\),
\[
 \left|\mathbb E W^j-F(2j)\right|
       \le 2\binom{2j}{2}\frac{e^{2j\delta E}}{m}.
\tag{5}
\]
This is an exact bound on a hypothetical independent correction; it does not assume the correction is an iid mixture, or that any empirical values can be read from the source.

Moments of \(W\) satisfy \((\mathbb E W^\ell)^2\le(\mathbb E W^{\ell-1})(\mathbb E W^{\ell+1})\) by Cauchy–Schwarz. By the positive gap in (4), (5) cannot hold for all three orders when \(e^{2(\ell+1)\delta E}/m\) is below a sufficiently small fixed positive constant. This proves
\[
 \delta_m\ge \frac{\log m-O(1)}{2(\ell+1)E}.
\tag{6}
\]

### 2.2. Upper bound by positivity at sufficiently wide baseline

For \(\mathbf v=(v_1,\ldots,v_m)\) in the product dual lattice, write \(x_j=\sum_i\|\operatorname{proj}_{V_j}v_i\|^2\). The Fourier ratio required of any exact correction is
\[
 R_\delta(\mathbf v)=\exp\left(-\delta\sum_i\|v_i\|^2\right)
                         \prod_j \frac{(1+b_j x_j)^a}{(1+c_j x_j)^k}.
\]
It is real, symmetric, and equals one at zero. Since \(\log(1+b_j x_j)\le b_j x_j\), its absolute value is at most \(\prod_i\exp[-(\delta-a\max_jb_j)\|v_i\|^2]\). The sum of these bounds over nonzero \(\mathbf v\) is at most
\[
 \left(1+\sum_{v\in\Lambda^*,\,v\ne0}
                       e^{-(\delta-a\max_jb_j)\|v\|^2}\right)^m-1.
\]
Let \(L_*=\lambda_1(\Lambda^*)^2>0\). For \(u\ge1\), the single-lattice sum at rate \(u\) is at most \(C_\Lambda e^{-(u-1)L_*}\), where \(C_\Lambda=\sum_{v\ne0}e^{-\|v\|^2}<\infty\). Thus \(\delta\ge L_*^{-1}\log m+O(1)\), with a sufficiently large additive constant, makes the last displayed product bound less than one. The Fourier series with coefficients \(R_\delta\) then defines a strictly positive continuous density on \(\mathbb T^m\): the nonconstant terms have absolute sum less than one, and its integral is the constant coefficient one. Convolution with the stipulated source has all Fourier values of the target exactly. This proves the upper bound on existence in (3); no efficient sampling for this density is asserted.

## 3. Relevance and exact limits for existing subfield proofs

In [Peikert–Pepin, Theorem 6.1 and Corollary 6.2](https://eprint.iacr.org/2019/878.pdf), the reduction preserves **total module rank** and explicitly puts the trace image of the source error law into its target problem. It never presupposes that this trace image equals an independently chosen lower-field prior. A normalized trace across \(r>1\) complex places of a full CM dyadic extension leaves a fixed common spherical width unchanged. But for the shared random error laws of [LPR Definition 3.5](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf) and [PRSD Definition 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), the complex-place width-square prior is respectively a shifted, scaled Gamma of shape \(2\) or \(1\). Source choices at distinct complex places are independent, with each conjugate pair counted once. If \(r\) such choices are summed or averaged above one complex place, the resulting shape is \(2r\) or \(r\); the choice of common deterministic normalization affects scale, not shape. For a codifferent-torus interface use the actual relative trace and that target torus; the real normalization in the spherical statement is not assumed to be a torus endomorphism. The original lower-field priors still have shape \(2\) or \(1\).

The resulting mismatch was previously checked for unwrapped errors and Gaussian-variance padding in the [three representation tests](https://github.com/mxym/math/blob/c1b1f0e71b705846dea9b67ad6570fb2ba683643/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-dyadic-three-representation-tests.md). Here it persists on the **wrapped** forward law for arbitrary independent padding of unbounded batches at fixed offsets, and (3) distinguishes a fixed finite batch from an unbounded one. This is not the same problem as [identifying a covariance prior from equal wrapped noise laws](https://github.com/mxym/math/blob/c1b1f0e71b705846dea9b67ad6570fb2ba683643/research/euclidean-tensor-geometry/theoretical-cryptography/wrapped-covariance-prior-arity.md) with no corrective convolution. It also differs from the [earlier finite-batch approximate spherical comparison](https://github.com/mxym/math/blob/c1b1f0e71b705846dea9b67ad6570fb2ba683643/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-prsd-gamma-prior-sphericalization.md), which goes to a fixed spherical target and only requires specified approximate error. Exactness, growing batch length with fixed geometry, and unrestricted padding laws are all important here.

The obstruction applies to the stipulated **noise part** and an independent additive correction. It is not a bound on a batch of standard responses with unknown affine shifts, does not rule out non-additive or source-dependent distribution reductions, and provides no claim about a finite polynomial sample budget while field geometry and widths also change. It leaves the classical search/decision oracle conditions and the outer quantum step untouched. The companion finite verifier checks the Gamma Fourier ratios and the signed-moment obstruction with small abstract inputs; it is not a test on any scheme or data.
