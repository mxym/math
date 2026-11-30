# Classical readout of a given periodic Gaussian Fourier experiment

**Scope.** We study only the ordinary measured output law of a completely specified Fourier experiment. The lattice, grid, widths and center are given. There is no coherently queried oracle, unknown label, or live-data input. The main positive result is a classical bit-polynomial sampler for that measured law on explicit bounded-dimensional orthogonal blocks, at **all** widths and binary-encoded grid sizes. It neither prepares the state nor replaces a BDD/GDP or Ring-LWE oracle.

## 1. Which finite experiment is meant

Let M be a full rank-n Euclidean lattice, L=M*, q>=2 an integer grid size, and c a stipulated center. For sigma>0 put r=1/sigma and rho_s(x)=exp(-pi||x||²/s²). The ideal input state on (M/q)/M has amplitudes proportional to

    H(x) = sum_{m in M} rho_sigma(x+m-c) .                          (1)

Here M/q denotes the **scaled lattice** (1/q)M, whereas qM denotes its integer dilation. The finite character index group is L/(qL); use character exp(-2 pi i <v,x>). This is linear amplitude periodization, not the square root of periodized squared amplitudes. Poisson summation and finite character orthogonality give Fourier amplitudes proportional to

    A_k = sum_{v in k+qL} rho_r(v) exp(-2 pi i <v,c>),              (2)

for k in L/qL. In particular the measured law P_c has weights |A_k|²; the expression (2) is not itself a frequency probability.

[Regev, Lemma 3.14, Eq. (16) and the calculation following it](https://cims.nyu.edu/~regev/papers/qcrypto.pdf) explicitly reaches (1) at zero center (up to scaling and approximation), applies the finite Fourier transform, and obtains the alias sum (2). [LPR, Theorem 4.1 and Lemma 4.2](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf), and [PRSD, Lemma 6.7](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), use that quantum step or a rescaled version. Those sources already contain the Fourier transform of the Gaussian and the alias expression. The increment below starts **after** the ideal amplitudes have been specified: exact arithmetic sampling identities, a uniform finite-grid error criterion, and sampling the true coherent-alias probabilities classically on explicit block lattices. The distinct periodization in [ePrint 2025/1825, Appendix L, Definition L.1](https://eprint.iacr.org/2025/1825.pdf) takes the square root *after* summing squared Gaussian weights. Its measured law and (1) must not be identified.

## 2. Exact midpoint formula and a theta grid criterion

Put u=r/sqrt(2), v_0=sqrt(2)r/q, and let Q be the reduction of D_(L,u) modulo qL. In the square of (2), write the ordered alias pair as x=m+qz/2 and y=m-qz/2, uniquely with z in L and m in L+qz/2. Their common residue is k=m+qz/2 mod qL. The weight is

    rho_{v_0}(z) rho_u(m) exp(-2 pi i q <z,c>).                     (3)

Indeed ||x||²+||y||²=2||m||²+q²||z||²/2, and the phase depends only on x-y. This is an exact identity of absolutely convergent series. The z=0 part is precisely the unnormalized law of Q.

Let Z_0=rho_u(L) and b_alias=rho_{v_0}(L without zero). Using the centered-maximal property of shifted Gaussian mass (from Poisson summation),

    sum_k | |A_k|² - sum_{x in k+qL} rho_u(x) | <= Z_0 b_alias.    (4)

In detail, sum the magnitudes of all z!=0 terms over k, then bound every rho_u(L+qz/2) by Z_0. To normalize, denote W=sum |A_k|²>0. Scaling the positive weights of P_c by 1/Z_0 instead of 1/W costs exactly |W-Z_0|/Z_0 in L1, which is also at most b_alias. Hence

    TV(P_c,Q) <= min(1,b_alias)

uniformly for every c. In particular q/(sqrt(2)r)>=eta_epsilon(M) suffices for error epsilon. A supplied Gram–Schmidt maximum g for M gives the familiar sufficient bound eta_epsilon(M)<=g sqrt(log(2n(1+1/epsilon))/pi). This is a precision-dependent **readout** grid certificate. It does not certify the earlier preparation and tail trimming in Regev's proof, or lift a residue unambiguously back to an unwrapped vector. Their choice of a large grid is not replaced in those other steps. If a specified state preparation has trace distance delta from the ideal state, delta must still be paid by data processing at measurement.

Without the condition, coherent aliasing can be essential. For M=L=Z, q=2, c=1/4, the two amplitudes in (1) are exactly equal, so P_c is the point mass at zero for every width. In contrast the folded D_(Z,r/sqrt(2)) tends to uniform as r tends to infinity. This is a mathematical toy example, not a comparison of deployed distributions.

## 3. Lattice-wide sampling with specified classical Gaussian stock

If c belongs to (1/q)M then the phase in (3) is one. Thus the pair (z,m) with mass proportional to rho_{v_0}(z)rho_u(m) on the specified affine support is a **positive** representation of the measured law.

* For even q, L+qz/2=L. Two independent draws z~D_(L,v_0), m~D_(L,u) give exactly P_c as m+qz/2 mod qL. No smoothing is needed for this identity. Replacing the two ideal draws by given independent approximations adds their TV errors.
* For odd q, first draw z~D_(L,v_0). Accept with probability R(z)=rho_u(L+z/2)/rho_u(L), then draw independently from the prescribed shifted law D_(L+qz/2,u) for m. This gives (3) exactly in the ideal operations. The ratio is at most one. If u>=eta_(1/8)(L), there is a bounded polynomial-precision implementation of the acceptance coin using only centered stock on the other lattice M. In fact Poisson summation gives
  R(z)=E[(-1)^<b,z>] with b~D_(M,1/u), and R(z)>=(1-1/8)/(1+1/8)=7/9 uniformly in z. Take an empirical mean of H independent signs and use its positive part as the coin threshold. It is already at most one. Hoeffding and the uniform margin show that its **unconditional acceptance probability** differs from R(z) by at most exp(-c_0 H) for an absolute c_0>0, since it differs from the unbiased mean only on a negative-tail event. This is not pointwise high-precision estimation of a mass. At O(P+1) capped outer trials and H=O(P+log(P+2)), with inverse-exponentially accurate fresh Gaussian calls and guard bits, total TV error at most 2^{-P} follows by coupling the augmented accept/reject outcomes. The success probability of the ideal outer trial is at least 7/9.

The two stock widths, lattice and affine supports are supplied requirements. The odd-grid coin does not remove its smoothing or the stipulated shifted-draw capability. In particular neither rule generates narrower stock from a wider sample-only input.

## 4. All-width sampler on explicit blocks, including shifts off the grid

Assume L is supplied as an orthogonal direct sum of blocks, with lattice bases in each block. Fix constants D,K>=1. Each block has dimension d<=D and given rational Gram matrix G with a supplied positive rational b² such that b² I<=G<=K²b² I. The upper/lower scale comparison can be checked exactly with fixed rational K. Give sigma² (or r²) and the coordinates of c in the dual basis of L, all rational. Distinct widths per orthogonal block are allowed for a block-diagonal Gaussian in (1). The bit input includes the list of these charts. Then for every q and every width and center, P_c has a classical sampler to TV 2^{-P} in bounded polynomial bit time in the given input and P, including log q and the binary lengths of the widths. No lattice Gaussian oracle or supplied amplitude table is needed. In particular there is no numerical factor q, width, or reciprocal width. The algorithm is a product of the following one-block procedures, with accuracy increased by O(log(n+1)) bits.

### A relative summation fact

For fixed D,K and alpha_0>0, let G_0 have eigenvalues in [1,K²]. Give any rational t and alpha>=alpha_0. On Z^d consider e(z)=(z-t)^T G_0(z-t). First shift t coordinatewise to [-1/2,1/2]. The trial z=0 has e<=K²d/4. Any minimizer lies in the fixed cube of radius 2+K sqrt(D), so the minimum e_* is computable there by exact enumeration. Outside a larger fixed cube, e(z)-e_*>=||z||_infty²/4, by the lower eigenvalue and the same trial upper bound. Thus

    sum_{z in Z^d} exp(-pi alpha [e(z)-e_*])

is between 1 and a fixed bound B(D,K,alpha_0). Truncating to a cube of radius C(D,K,alpha_0) sqrt(H+1) changes this sum by at most 2^{-H}. The same truncation bounds the absolute error of a complex weighted sum with phases of modulus one. This relative normalization is important: the original complex or real sums may be too small for a fixed absolute approximation before normalization. On the retained terms, rational exponents and phases can be evaluated to the desired absolute error in bit-polynomial time by dropping sufficiently large nonnegative exponents and reducing angles modulo one before evaluating. The number of retained terms is polynomial in H since d is bounded. A sum of squared normalized weights is also at least one.

### Regime A: use the dual Gaussian for the proposal

Write R=r/b (only R² is needed), and let kappa=1/[4(D+1)]. If R/q<=kappa, the off-diagonal mass b_alias in (4) is at most

    sum_{z in Z^d without zero} exp[-pi ||z||²/(2 kappa²)] < 1/2.

For the last inequality use a product of the scalar theta sums: with x=exp(-pi/(2 kappa²))<=1/[16(D+1)], the scalar mass is <=1+2x/(1-x), and the product is <exp(1/4). Therefore W>=Z_0/2 for all c.

Propose k by drawing D_(L,u) and reducing modulo qL. To evaluate a rejection coin at k use the quotient-coordinate alias list k+qZ^d. After selecting any coordinate representative of k, this is a unit grid centered at -k/q, with quadratic G_0=G/b² and precision alpha=q²/R²>=kappa^{-2}. Apply the relative summation fact to (2) and the sum of its individual squared weights from (4). The common subtracted minimum cancels in the ratio

    |A_k|² / (B² sum_{x in k+qL} rho_u(x)),

where B is the fixed upper bound for the relative amplitude mass. This is a valid coin, computed with uniform absolute accuracy and clipped into [0,1] after numerical approximation. Its average exact success probability is W/(B² Z_0)>=1/(2B²). The proposed centered D_(L,u) needs no oracle: truncate the coordinates at C max(1,R) sqrt(H+1), and propose uniformly in that integer cube, retaining with the specified Gaussian weight (at most one). Gaussian sum and integral comparison bound the deleted absolute mass by C_1 max(1,R)^d exp(-c_1 H). The original total mass is >=c_2 max(1,R)^d: for R large enough count the small cube ||z||_infty<=R/(2K sqrt(d)), where every weight is bounded below, and for bounded R use the term 0. Thus the relative tail is exponentially small in H, and the finite-cube rejection requires only polynomially many bounded attempts for that precision. Drawing a uniform integer in a binary-encoded interval does not scan it.

### Regime B: use the sparse input amplitudes for the coin

If R/q>kappa, write the exact unnormalized Fourier coefficient instead as the finite transform of (1) with all input aliases unfolded:

    sum_{j in Z^d} exp[-pi (r/q)² (j-q c_0)^T G^{-1}(j-q c_0)]
                   exp(-2 pi i <j,k>/q),                          (5)

where c_0 are the coordinates of c in the dual basis of L. This equals a single constant independent of k times (2), with consistent Fourier signs. The eigenvalues of K² b²G^{-1} are in [1,K²], and the precision in these coordinates is (R/q)²/K²>=kappa²/K². Thus the relative summation fact computes (5) after subtracting its minimum energy; the absolute sum of all normalized input amplitude weights is at most a fixed B'. Propose k uniformly from (Z/qZ)^d and accept with probability the squared normalized amplitude in (5) divided by (B')². Parseval gives an average acceptance probability at least 1/(B')²: after unfolding and refolding the **positive** input weights onto their residues, some input amplitude is at least one from the minimizing integer, so the sum of squared folded input amplitudes is at least one. There is no condition on c being on the grid in this procedure.

In both regimes the exact acceptance is bounded below by a positive constant depending only on D,K. With O_D,K(P+1) outer trials, a uniform 2^{-H} precision for individual coins and proposal draws at H=P+O(log(P+2)), and any fixed fallback after the cap, conditional coupling gives TV 2^{-P} after increasing the constants. In (5), reduce the rational j*k/q phases modulo one exactly; the integer shift removed from the center has no numerical cost beyond its bit length. Every rational number used in the two relative sums has polynomial bit length. This proves the claimed complexity even for binary scales where an unnormalized probability would underflow.

## 5. Cyclotomic interpretation and the boundary of the result

The ordinary canonical power basis of a power-of-two cyclotomic ring is orthogonal, with squared axis length n. The codifferent has the reciprocal orthogonal chart by duality. Thus either as the given L is a D=K=1 example. More generally a fixed odd prime p and arbitrary exponent a give blocks of dimension p-1 in the canonical basis of Q(zeta_(p^a)): the trace Ramanujan sums split by the exponent mod p^(a-1), with a block Gram p^(a-1)(pI-J), whose largest to smallest eigenvalue ratio is p. The inverse Gram has the same condition bound. Tensoring with a dyadic power chart merely adds orthogonal copies and a common scale. This gives further known ring and codifferent examples at fixed p, including arbitrarily many orthogonal blocks. For any polynomial row count, fresh independent sampler calls with conditional error budget epsilon divided by the count give joint TV epsilon; no claim applies to correlated quantum side information or to a non-product state.

The sampler generates a **specified ideal output** on these supplied block lattices. LPR/PRSD operate on arbitrary fractional ideals, not just those with such explicit blocks, and their quantum state must first be prepared with the relevant coherent BDD/GDP input. That preparation, access to a Ring-LWE decision oracle, the source reduction's parameters, and the distinction between a folded record and success of the underlying reduction are not removed. The classical readout theorem does not prove a classical worst-case reduction or an algorithm for general Ring-LWE. The companion script tests the exact midpoint and finite alias algebra on toy rational and Gaussian data, without reconstructing an oracle or using real cryptographic inputs.
