# A mixed-radix Gaussian chart for the given rank–modulus experiment

**Scope.** This is a forward Gaussian-preparation result, not a decision or search algorithm. All rings, radices, widths and signal multipliers are stipulated. The signal multipliers are part of the generator, not to be inferred. There is no use of deployed parameters or protocols.

The one-block case of [Albrecht–Deo, Theorem 1 and Corollary 1](https://eprint.iacr.org/2017/612.pdf) prepares a shifted Gaussian on a rank-k lattice before passing to a rank-one coefficient. Their Corollary 1 already gives the upper triangular basis and its Gram–Schmidt length for equal radices. We give a coordinate-wise budget for arbitrary radices within one block, and implement the given-coset preparation by k shifted base-ring draws and a bidiagonal carry. No dense rank-k basis, Gram–Schmidt factorization, modular factorization, or search is performed. This is a specialization of the usual sequential Gaussian idea; it is not a new general sampler or a claimed improvement over all implementations of the equal-radix result.

## 1. Known lattices and the finite chart

Let R be a ring of integers in its Euclidean canonical embedding V of dimension n (a complex pair uses the usual sqrt(2) scaling), with codifferent R^vee. Let k≥1, q_i≥2 be supplied integers, Q=prod_i q_i and g_i=prod_{j<i} q_j. Define

    D = direct sum_i (1/q_i)R,
    L = R^k + (g/Q) R,
    T = diag(q_i) - shift,    shift_{i,i+1}=1.

Here g is a column, and all scalar matrices act by blocks on V^k. The upper triangular inverse of T satisfies

    (T^{-1})_{ij} = 1/(q_i ... q_j)   for i≤j, and is zero otherwise.

Indeed T takes consecutive carries; multiplying these matrices gives the identity. Each column j belongs to L modulo R^k: it agrees with the last column times prod_{h>j} q_h in rows i≤j, while the extra coordinates in rows i>j are integral. Conversely, T is integral (so R^k is contained in T^{-1}R^k) and the last column is g/Q. Thus L=T^{-1}R^k. Both D/R^k and L/R^k have Q^n elements. The rank-one coordinate map is the additive isomorphism

    R/QR -> L/R^k,   a' -> (g/Q)a' mod R^k.

The inverse is a'=Q y_1 mod QR for any representative y of the output coset. Fix an integral basis of R and use a fixed rational representative of x∈D/R^k throughout.

## 2. Uniformly accurate sampling with base-ring calls

For positive r_i set rho_r(f)=exp(-pi sum_i ||f_i||²/r_i²); D_{C,r} denotes the normalized mass on an affine lattice C. Fix epsilon_i>0 with delta=sum_i epsilon_i≤1/16 and assume

    q_i r_i / sqrt(2) >= eta_{epsilon_i}(R)                     (1)

where eta_epsilon(R) uses Gaussian dual mass with weights exp(-pi s²||w||²). For x as above, prepare y in L backward as follows. Starting at y_{k+1}=0, independently draw at each conditional step

    z_i from the lattice R with center q_i x_i - y_{i+1}
        and Gaussian width q_i r_i;
    y_i = (z_i+y_{i+1})/q_i.                                   (2)

This returns f=y-x. The conditional exponent at step i is precisely -pi||f_i||²/r_i². Poisson summation bounds every step normalizer by 1±epsilon_i times (q_i r_i)^n/det R, uniformly over its center. Thus the product of normalizers is between exp(-2 delta) and exp(delta) times Z_0=prod_i (q_i r_i)^n/(det R)^k. The same bounds hold for rho_r(L-x): sum first over z_1 for each fixed z_2,...,z_k, then over z_2, and so on, applying these uniform bounds at each elimination. The likelihood ratio between (2) and D_{L-x,r} lies between exp(-3 delta) and exp(3 delta). In particular the total variation distance is at most 4 delta. A uniform per-call TV error tau_i in (2) adds at most sum_i tau_i, by sequential coupling. This is not an assertion of exact product independence.

Recover Q y_1 by Horner carries, u_1=z_1 and u_j=q_j u_{j-1}+z_j, then reduce u_k modulo QR. The forward chart takes O(k) scalar-by-ring carry steps besides the k shifted samplers. There is no rank-k lattice object to factor. All carry denominators divide Q.

In the power-of-two cyclotomic ring of degree n, the given integral power basis is orthogonal with squared axis length n. Base-ring sampling in (2) is therefore n shifted one-dimensional calls at width q_i r_i/sqrt(n) and rational centers. For completeness, these scalar calls at width sigma≥1 and rational sigma² can be approximated to 2^{-b} in randomized bit time polynomial in b and the input bit lengths, uniformly in the center. Truncate to |z-c|≤C sigma sqrt(b+1)+2 using a rational outer bound within constant factors. Gaussian tail integration and comparison with the mass on |z-c|≤sigma give TV error <2^{-b-2} for a sufficiently large fixed C. Use a uniform integer proposal on the interval, accepting with the truncated Gaussian weight, rounded to a nonnegative binary fraction with O(b+log length(interval)) bits of absolute accuracy. The aggregate weight error is then small compared with even the nearest-integer mass. An interval of length O(sigma sqrt(b+1)+1) contains Omega(sigma) points of weight bounded below, so a polynomial proposal cap leaves error <2^{-b-2}. Ordinary rational operations, approximating the bounded exponential and sampling a uniform interval offset suffice; no scan of the interval is needed. Apply per-coordinate errors b increased by O(log(nk)). This describes finite discrete preparation; it does not compare a discrete record to a continuous measure in TV.

## 3. Full coefficient and full-torus references

Draw x uniformly from D/R^k and start by using the exact f from D_{L-x,r}. In the coordinates (v,f), v=y mod R^k, any f∈D+v corresponds to a unique source coset x=v-f mod R^k. Consequently its joint probability is

    Q^{-n} rho_r(f)/rho_r(L-x).

Compare with uniform v on L/R^k and f conditional on v from D_{D+v,r}. Its probability has the same numerator and denominator rho_r(D+v). The latter normalizer has the same bounds relative to Z_0, as D is a direct sum and each scaled coordinate satisfies (1). Thus this is a joint TV comparison, at most 4 delta, not merely a comparison of the coefficient marginals. Including (2) gives at most 8 delta + sum tau_i. If the independently provided phase is Haar on the entire V/R^vee, then adding any independent wrapped padding leaves it exactly Haar, jointly independent of v. In particular the reference is uniform rank-one coefficient times **full** torus Haar, not Haar on a restricted image.

For the stipulated signal experiment take known s_i∈R^vee with all canonical embeddings at most B_i in absolute value and input phase sum_i x_i s_i + E mod R^vee, where E is independent spherical continuous Gaussian of width alpha. Declare S=sum_i g_i s_i. Under the preceding joint reference the generated phase with independent spherical padding F of width beta differs from a'S/Q by

    E + F - sum_i f_i s_i mod R^vee.

Indeed y is a representative of v, and y_i-(g_i/Q)a'∈R. Assume beta>0 and beta²≥sum_i r_i² B_i². With f_i=r_i h_i let A map h to -sum_i r_i M_{s_i}h_i, where M_{s_i} is canonical multiplication. Then AA*≤beta² I. Even singular A causes no difficulty. Conditional on v the h-lattice is a translate of H=direct sum_i (1/(q_i r_i))R with unit Gaussian weight. In the density of Ah+F, completing the square gives conditional quadratic form P=I+A*A/beta²≤2I. By Poisson summation the completed lattice sum differs multiplicatively from its continuous integral by an error bounded by

    sum_{w in H*, w!=0} exp(-pi||w||²/2)
    <= product_i(1+epsilon_i)-1.

Equivalently its ratio to the density integral is in [exp(-2 delta),exp(delta)]: directly bound the completed Fourier product by the factorized envelope and use 1-(exp(delta)-1)≥exp(-2 delta) for delta≤1/16. The normalization of the original discrete Gaussian obeys the same bounds. The marginal density therefore differs from the centered continuous Gaussian with width-square operator beta² I + AA* by TV at most 4 delta, uniformly over v. Add E, wrap and restore the indicated mean, all by data processing. In particular the full supplied signal pair is within 12 delta + sum tau_i of uniform a' with the corresponding independent centered Gaussian noise of operator

    alpha² I + beta² I + sum_i r_i² M_{s_i} M_{s_i}*.

For sum_i r_i² B_i²>0, equality in the choice of beta gives maximum width-square at most alpha²+2 sum_i r_i² B_i². If all B_i vanish one may omit this Gaussian comparison (there is no f-dependent signal). On multiple fresh rows, condition on the declared common label/width data and use fresh draws. The joint errors add over rows; for m rows take delta+sum tau_i≤2^{-b}/(16m), if b output bits of TV accuracy are required. A common measurable recording of both experiments inherits the bound. This does not treat a fixed unknown Gaussian ellipse or certify error on an arbitrary pre-existing batch.

## 4. Exact comparison and remaining assumptions

For equal q_i=q and equal r_i=r, the lattice in §1 and the equal-radix width-square budget are exactly the one-output-block specialization of Albrecht–Deo. Their stated sufficient width follows in (1), taking epsilon_i=epsilon/k, from the usual Gram–Schmidt upper bound eta_epsilon(R)≤||Btilde_R|| sqrt(log(2n(1+1/epsilon))/pi). Their Theorem 1 already performs the joint probability calculation underlying §3 in equal radix and invokes Gaussian convolution; Corollary 1 already explicitly triangularizes the lattice. The increment here is the heterogeneous radix/width forward formulation and its separate shifted-call and heterogeneous error budgets. In particular, a common certified smoothing factor C with r_i=C/q_i gives padding controlled by C² sum_i B_i²/q_i², not the worst-block upper bound k C²(max B_i)²/(min q_i)².

Compare also [Genise–Micciancio, Faster Gaussian Sampling for Trapdoor Lattices with Arbitrary Modulus](https://cseweb.ucsd.edu/~daniele/papers/Sampling.pdf), a different setting with already established sparse triangular gadget-sampling methods; we do not claim the carry technique itself as new. In this note the lattice is the given *fractional* rank-switching chart, and the phases and error law tested are completely described forward experiments.

S is defined from **stipulated lifts**. It need not have any conventional uniform or fixed-width prior. If the given lifts are coordinatewise ordinary digits in a fixed integral basis of R^vee, the mixed-base map of the digits to S mod Q R^vee is the familiar set bijection, not a general statement about arbitrary representative sets or orthogonality of noise in that basis. Nothing here removes a decision oracle or any upstream quantum worst-case step in the source results, and nothing implies unknown-label recovery, a reduction from a large-modulus problem to a fixed small-modulus one, or a polynomial-time solution to Ring-LWE.

The companion standard-library check uses exact rational arithmetic for the chart, carry, source/target coset bijection, and selected covariance inequalities over small openly generated mathematical inputs. It does not establish the smoothing or TV estimates, proved above.
