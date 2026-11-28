# Moving-weight limits for Frobenian valuation supports

## 1. Support model and theorem

Fix a dimension r and a weight vector w in the positive real orthant. At each rational prime p let S_p be a nonempty subset of the nonnegative integer lattice Z_{>=0}^r. Set

    V = {h in Z_{>=1}^r : v_p(h) in S_p at every p},
    H_a(h) = product_i h_i^{a_i},      A_a(x) = #{h in V:H_a(h)<=x}.

Valuations of a vector are componentwise. Outside a fixed finite set of bad primes assume:

* 0 belongs to S_p, and every nonzero e in S_p has w.e >= L for a fixed L>0.
* There is a nonempty set B of distinct exponent vectors of weight L. For each b in B a fixed Frobenian set of good primes P_b, of positive density delta_b, specifies exactly the primes with b in S_p. There are no other weight-L vectors at good primes.

A Frobenian prime set here agrees, outside finitely many primes, with a union of conjugacy classes in a finite Galois extension of Q. The finitely many sets may overlap, and we can take one common splitting extension. No additive closure or shape assumption is made on any S_p. The minimum layer alone is Frobenian. At bad primes zero need not be allowed. Put

    N_b(h) = product of the good primes p with v_p(h) exactly b  (b in B).

These are genuine marks of the output, not arbitrary factorizations. In particular they are pairwise coprime and squarefree. Fix positive weights w_x -> w as x -> infinity, and write T=log x,

    L_x = min_{b in B} w_x.b,
    epsilon_b = (w_x.b)/L_x - 1,
    lambda_b = T epsilon_b.

Assume that each lambda_b has a limit in [0,infinity], and let
P={b:lambda_b -> ell_b<infinity}, Q=B minus P. Then P is nonempty, contains a direction with ell_b=0, and epsilon_b>0 eventually for b in Q. Let delta_P=sum_{b in P}delta_b, and let Z have the Dirichlet law with parameters (delta_b)_{b in P}; for one direction take the point mass at 1. Define

    M_P(ell) = E exp(-sum_{b in P} ell_b Z_b / L).

For b in B put F_b(s)=prod_{p in P_b}(1-p^{-s})^{-1}, and

    c_b = lim_{u down to 0} u^{delta_b} F_b(1+u) >0.
    H_0 = prod_p [ (1-p^{-1})^{#{b:p in P_b}}
                    sum_{e in S_p} p^{-w.e/L} ] >0.

In the factor at a bad prime the exponent outside the sum is zero. The product defining H_0 is absolutely convergent after these finitely many factors are set aside. Then

    A_{w_x}(x) ~ H_0 * (product_{b in B} c_b) / Gamma(delta_P)
                    * M_P(ell) * x^{1/L_x}
                    * (T/L_x)^{delta_P-1}
                    * product_{b in Q} epsilon_b^{-delta_b}.     (1)

For a uniformly chosen output under this bound, the three parts of

    ( (L_x log N_b/T)_{b in P},
      (epsilon_b log N_b)_{b in Q},
      T - log H_{w_x}(h) )

converge jointly to independent blocks. The first block has the Dirichlet law of Z tilted by exp(-sum ell_b Z_b/L) and normalized by M_P(ell). The second block consists of independent shape-delta_b, rate-one Gamma random variables. The last is exponential of rate 1/L. These assertions include empty Q and a one-direction P.

Unmarked output angles satisfy

    (log h_i/T)_i  ->  sum_{b in P} (b/L) Z_b^{tilt}             (2)

in law, even when the directions are linearly dependent. The coordinates outside the marked primes contribute only a tight vector of unscaled logarithms. The qualifiers w_x -> w and convergence of the finitely many lambda_b are important. No rate or uniformity across changing support data is claimed.

## 2. The coordinatewise signed correction

Lift each exponent at a good prime to (e,m(e)) in dimension r+|B|: m(e) is the b-coordinate unit vector if e=b in B and is zero otherwise. At bad primes use m(e)=0. The admissible marked vector is thus exactly (h,(N_b(h))_b), with no multiplicity. Products and series of exponent vectors are taken formally, with coefficientwise addition and multiplication of monomials; prime data compose by coordinatewise multiplication of the corresponding integer vectors. Write X^u for a formal monomial indexed by u. At p factor the marked local series as

    D_p(X) = sum_{e in S_p} X^{(e,m(e))}
           = [product_{b:p in P_b} (1-X^{(b,unit_b)})^{-1}] C_p(X).
                                                                    (3)

Define C_p by multiplying out its finite product of binomials. At good primes the constant coefficient is 1, and every nonconstant coefficient of first-block weight at most L cancels. This is a coefficient identity in the marked lattice, not only an identity after the weights are specialized. Directions that have different marks can remain separated even when other exponent sums collide. Every term of C_p is a source exponent plus some of the balanced marked rays; therefore for each of its exponents (e,m) the residual e-sum_b b m_b is componentwise nonnegative. It is zero for the entire baseline in square brackets. The coefficients of C_p can be signed.

There is a positive gap g to the next possible weight above L, or one can choose g>0 with no lattice weight in (L,L+g), since w is positive and bounded weight admits only finitely many lattice vectors. Choose g also at most L. The number of absolute local correction coefficients, counted with multiplicity and restricted to first-block weight <=u, is O((1+u)^r) uniformly in p: source exponent vectors have this bound and the multiplier has at most 2^{|B|} terms. Hence local weight>0 at good primes costs at least L+g, and the sum over primes of the absolute positive-weight terms evaluated at p^{-sigma w}, with marks set to 1, converges for sigma>1/(L+g). Each bad-prime factor converges for sigma>0, by the same polynomial count; its constant term can vanish. Multiplication over all primes gives signed coefficients beta(d) indexed by expanded vectors d. Write d_0 for its first r coordinates. We have

    sum_d |beta(d)| H_w(d_0)^(-sigma) < infinity
                           for sigma>1/(L+g).                  (4)

Only finitely many vectors enter any product cutoff: their first-coordinate weights control both original and correction mark exponents, since each mark contributes nonnegative weight at least L to the first block. In fact one can construct beta by its prime exponent coefficients without using analytic continuation. By (4),

    sum_d beta(d) H_w(d_0)^(-1/L) = H_0,

and H_0 is positive since its local factors are positive and the good-prime factors differ summably from 1.

Define f_b(n) to be the characteristic function of integers all of whose prime factors lie in P_b, including n=1. It has series F_b(s); the factor in square brackets in (3) is its local series with output coordinates n^b and mark n. Thus the full weighted sum over true outputs is the exact signed convolution of beta and the baseline with tuple weight product_b f_b(n_b), first block product_b n_b^b, and marks n_b. For a term indexed by d, the available baseline budget is x/H_{w_x}(d_0); its marks are multiplied by the fixed mark coordinates of d. Several baseline tuples may yield the same unmarked h; the exact marked identity, rather than a count of possible decompositions, is why the convolution counts actual outputs.

The absolute margin is uniform for the varying weights. In detail, choose small eps_0>0 with (1/L-2 eps_0)>1/(L+g). For all sufficiently large x, every first-block lattice vector e satisfies

    (1/L_x-eps_0) w_x.e >= sigma_* w.e

for one fixed sigma_*>1/(L+g), since w_x tends coordinatewise to w>0, and L_x tends to L. Consequently

    sum_d |beta(d)| H_{w_x}(d_0)^(-1/L_x+eps_0) = O(1),          (5)

with termwise domination by (4) at sigma_*.

## 3. One-dimensional input and a product law

For a nonempty set I of marks, put delta_I=sum_{b in I}delta_b and let B_I(y) be the weighted number of tuples (n_b)_{b in I} with product <=y. Dirichlet convolution of the f_b is nonnegative multiplicative with prime values #{b in I:p in P_b}. Its higher prime-power coefficients are bounded by those of the |I|-fold divisor function. They satisfy the required subpolynomial and exponential-in-prime-power bounds in the Frobenian mean-value theorem [LM, Lemma 2.8]. Thus

    B_I(y) ~ C_I y (log y)^{delta_I-1}, C_I>0,
    B_I(y) << y (1+log y)^{delta_I-1}       for y>=1.              (6)

Partial summation in (6) for a single color gives
F_b(1+u) ~ Gamma(delta_b) C_{ {b} } u^{-delta_b} as u down to 0. Indeed use the integral of t^{-2-u} B_{ {b} }(t), rescale u log t, and bound the near-origin piece using delta_b>0. This proves existence and positivity of c_b and, by applying the same argument to (6) and multiplying the F_b, gives

    C_I = product_{b in I} c_b / Gamma(delta_I).                (7)

We need the product-angle limit for the baseline, and give an elementary version from (6). If a tuple on I is sampled with probability proportional to product f_b under the product cutoff y, then

    (log n_b/log y)_{b in I} -> Dirichlet((delta_b)_{b in I}).    (8)

In support simplex coordinates, the total tends to 1 since B_I(y^{1-eta})/B_I(y) -> 0 for every fixed eta>0. If |I|=1 this proves (8). Otherwise designate one last index k. For every other b the weighted measures

    (log y)^(-delta_b) sum_{n<=y} [f_b(n)/n] delta_{log n/log y}

converge on [0,1] to C_{ {b} } t^{delta_b-1}dt. This follows by partial summation at each upper endpoint y^t, with no atom at t=0 because delta_b>0. On all compact subregions of the open simplex of the first |I|-1 coordinates, the remaining bound y/product_{b!=k} n_b is at least y^eta for some eta>0. Sum the last variable using (6), uniformly at these arguments, and insert the weak limits of these harmonic measures. After normalization by (6) for I, the limiting interior density is

    [Gamma(delta_I)/product_b Gamma(delta_b)]
       * product_{b!=k} t_b^{delta_b-1}
       * (1-sum_{b!=k}t_b)^{delta_k-1}.

This density has total mass 1 by the Dirichlet beta integral. Testing on functions vanishing near the boundary and increasing cutoffs to the full open simplex therefore leaves vanishing mass at the boundary. This proves (8). The same argument works for arbitrary finite overlaps of the prime sets, since the baseline counts tuples and its Dirichlet series is the product of the separate F_b.

There is also an independent radial limit. For cutoff Y and exponent a_x -> L, put y=Y^{1/a_x} and sample the unperturbed tuple under product <=y. The residual R=log Y-a_x sum_b log n_b converges to Exp(rate 1/L) independently of the angles in (8). Indeed, adding R>=q for fixed q>=0 just replaces y by y exp(-q/a_x). Ratio of counts tends to exp(-q/L) by (6), and changing the log-angle denominator by this bounded shift has no effect. This gives the joint limit by applying the observation to each angular continuous test and each radial interval.

## 4. Bounded and diverging gaps for the baseline

Write a=L_x, T=log x. First take a variable baseline budget Y with log Y/T ->1. All estimates below remain uniformly bounded for log Y in [T/2,T], with bounds independent of Y; the limit itself is used only when log Y/T ->1. Treat the two collections of marks separately.

### Bounded gaps (P)

At a leftover budget exp(l), where l/T ->1, start from the unperturbed P cutoff a sum_{b in P} log n_b <= l. Put Z'=(a log n_b/l)_{b in P} and R=l-a sum_P log n_b. The actual eligibility is exactly

    R >= (l/T) sum_{b in P} lambda_b Z'_b.

By (8) and its radial consequence, joint convergence holds and this event has a boundary of probability zero, since the limiting exponential residual has a continuous density independent of Z. Its limiting probability is M_P(ell). The allowed angles are the stated exponential tilt. The new residual after subtracting the right-hand side is independent of that angle and has the same exponential law, by the exponential survival ratio. This also covers the case when the threshold vanishes identically. Thus the count at exp(l) is asymptotic to

    C_P exp(l/a) (l/a)^{delta_P-1} M_P(ell),                    (9)

with the stated joint law, whenever l/T ->1. For every l>=0 an upper bound is given by the corresponding unperturbed count, hence is at most a constant times exp(l/a)(1+l)^{delta_P-1} by (6), uniformly in a near L.

### Diverging gaps (Q) and control of the endpoint

If Q is empty set U=0 and ignore the following auxiliary distribution. Otherwise draw its tuple independently under the probability masses

    f_b(n) n^{-1-epsilon_b}/F_b(1+epsilon_b),  b in Q.

The variable epsilon_b log n_b converges to Gamma(delta_b,1): its Laplace transform at t>=0 is F_b(1+(1+t)epsilon_b)/F_b(1+epsilon_b) -> (1+t)^{-delta_b}. These limits are independent. Put U=sum_{b in Q}(w_x.b) log n_b. Here U/T ->0 in probability because each epsilon_b log n_b is tight and T epsilon_b=lambda_b -> infinity. The power-bias factors arose exactly by multiplying out exp((log Y-U)/a) from the P count for the remaining budget. Factoring out
Y^{1/a}(T/a)^{delta_P-1} product_Q F_b(1+epsilon_b),
the remaining average is over this independent Q distribution with the normalized P kernel, zero if U>log Y. Its absolute value for bounded tests is at most a constant times

    [(1+log Y-U)/T]^{delta_P-1}  if U<=log Y.                   (10)

This is bounded when U<=log Y/2 for the stated Y range, but need not be bounded near the endpoint when delta_P<1.

For that endpoint use a unit log interval. For a single b in Q and z>=0, (6) at exp(z+C) gives, for any fixed C>0,

    Pr(log n_b in [z,z+C]) << epsilon_b^{delta_b}
                   exp(-epsilon_b z) (1+z)^{delta_b-1}.

Here the denominator is asymptotic to c_b epsilon_b^{-delta_b}, and the numerator is at most exp(-(1+epsilon_b)z) B_{ {b} }(exp(z+C)). In the region log Y/2 < U <= log Y, at least one of the |Q| nonnegative contributions to U is >=T/(4|Q|). For a prescribed unit interval for U, fix all the other coordinates; the chosen coordinate's permitted log interval has bounded length and, after intersection with the large-contribution condition, lies at log n_b comparable to T, uniformly in the other coordinates. On this region the preceding probability is at most

    (C'/T) lambda_b^{delta_b} exp(-c lambda_b)

for fixed c,C'>0. Conditional averaging over the other coordinates and summing over the possible large coordinate bounds the probability in each unit U bin by o(1/T), uniformly over these bins and Y. To weight by (10), bin according to the residual log Y-U. The sum of its bin suprema is O(T), because delta_P>0 and

    sum_{0<=j<=T} ((1+j)/T)^{delta_P-1} = O(T).

Thus the entirety of the endpoint contribution tends to zero, even if different lambda_b diverge at arbitrarily different speeds. No estimate that loses a power of T times exp(-c min lambda_b) is used.

Away from the endpoint the kernel is bounded and U/T ->0. For log Y/T ->1, the leftover l=log Y-U satisfies l/T ->1 in probability. The convergence from (9) holds along every deterministic sequence of such l, so the normalized conditional count and bounded continuous angle/radial tests converge in probability to their stated limits. More explicitly, convergence in probability permits a deterministic eta_x->0 with Pr(|l/T-1|>eta_x)->0, and the sequential convergence gives uniform convergence on that shrinking interval. The normalized kernel is bounded there, and the discarded probabilities go to zero after the endpoint estimate. Combining with the weak limit of the independent Q variables gives the joint law, first for products of tests in Q and P/radial variables, and then for arbitrary bounded continuous tests by tightness and product approximation on compact sets. Replacing a log n_b/l in P by a log n_b/T changes its limit by the factor l/T ->1. We have proved the baseline asymptotic

    C_P M_P(ell) Y^{1/a}(T/a)^{delta_P-1}
         product_{b in Q} F_b(1+epsilon_b)                       (11)

whenever log Y/T ->1, plus all claimed laws for the marked baseline. The normalized baseline count is uniformly bounded for log Y in [T/2,T] by the interior bound and unit-bin argument. For all 1<=Y<=x, a crude bound, obtained by dropping the eligibility constraint after (10) before taking the expectation, is

    O( Y^{1/a} (1+T)^{max(delta_P-1,0)}
          product_{b in Q} F_b(1+epsilon_b)).                   (12)

All constants are for the fixed support data, weights w, and finite collections of limits; no relation between the diverging gap speeds is required.

## 5. Transfer to real marks and output angles

Apply (11)--(12) to the exact convolution (3) at Y=x/H_{w_x}(d_0). Terms with Y<1 vanish. For terms with H_{w_x}(d_0)>x^{1/2}, the crude estimate (12) and (5), after factoring out x^{1/a}(T/a)^{delta_P-1} product_Q F_b(1+epsilon_b), bound the absolute tail by

    O( x^{-eps_0/2} (1+T)^{max(1-delta_P,0)} ) = o(1).

In the other range the uniform bound from (11) leaves each summand dominated by a constant times |beta(d)| H_w(d_0)^(-sigma_*). For fixed d its log Y/T tends to 1, and H_{w_x}(d_0)^(-1/a) tends to H_w(d_0)^(-1/L). A fixed mark multiplier contributes a negligible shift to both angle and Gamma scales since 1/T and epsilon_b tend to zero. The actual residual for the product including d is the baseline residual at Y, exactly. Applying absolute dominated convergence both to counts and to bounded test functions therefore multiplies the baseline limit by H_0. This proves (1) using (7) and the one-variable expansions of F_b. The same argument proves the joint marked laws. Negative correction coefficients do not yield a probability model; they have only been used inside an exact identity with absolute bounds before taking the limit.

For any expanded vector define its residual log vector by subtracting sum_b b log N_b from log h. Baseline rays have zero residual; every correction term has the nonnegative residual shown in Section 2. The same dominated-convergence bound gives tightness of this vector in the actual output law: for any fixed finite collection of correction vectors its residual has a fixed bound, and the normalized absolute contribution of its complement can be made arbitrarily small by (4)--(5), (11)--(12). In the result the diverging marks each have log N_b/T ->0 in probability because lambda_b->infinity. Projecting the remaining marks and the tight residual proves (2).

One may also prescribe finitely many allowed local exponents. Keep the original baseline and change just those local D_p in (3) to the restricted series. The same proof changes H_0 by the product of local positive ratios at w/L, leaving all limit laws unchanged. In particular any fixed finite list of local exponent vectors is asymptotically independent of the marked limit, with the product probabilities proportional to p^{-w.e/L} on S_p. This applies to actual output exponents, not to arbitrary color assignments in the baseline.

## 6. A critical-scale ratio and an application

For fixed u in R^r take w_x=w+u/log x. Write nu_b=u.b and nu_* = min_B nu_b. Then all gaps are bounded, with lambda_b -> (nu_b-nu_*)/L. The factor x^{1/L_x-1/L} tends to exp(-nu_*/L^2). Consequently if Z has the untilted full Dirichlet law and Y=sum_B (b/L)Z_b,

    A_{w+u/log x}(x)/A_w(x) -> E exp(-u.Y/L).

The angular distribution is tilted by this same factor. In the diverging-gap regime the exact exponential x^{1/L_x} in (1) must be kept: expanding its reciprocal only to first order can be wrong when the gap scales are much larger than the square root of log x.

For joint polynomial gcd outputs in a fixed integral congruence class, the earlier joint census identifies their support with V and computes the first rays either by geometric Taylor orders or a log principalization. This theorem then gives the full moving-weight law without any additional number-theory assumption. As a simple illustration, for the gcds of (X,Y) and (X,Y-1) the output vectors are all coprime pairs. At w=(1,1), the two rays have delta_b=1, and the angular limit is uniform on the line x+y=1, with independent rate-one deficit. At w_x=(1,1+t/log x), t fixed, the count ratio is (1-exp(-t))/t (value 1 at t=0). For t>0 tending to infinity but t=o(log x), the second coordinate is a diverging mark and (t/log x) log N_2 tends to the rate-one exponential law, while the first takes asymptotically all the logarithmic height. This last Gamma limit applies even when t tends to infinity arbitrarily slowly.

For a mixed finite-and-diverging example, let V be the ordered triples of pairwise coprime integers. The three rays are the coordinate vectors, present at every prime with delta_b=1 and c_b=1. The correction at w=(1,1,1) is H_0=product_p (1-3/p^2+2/p^3), since a local exponent can lie on only one axis. At w_x=(1,1+t/T,1+tau/T), with fixed t>=0 and tau tending to infinity but tau=o(T), (1) becomes

    A_{w_x}(x) ~ H_0 x T^2 / tau * (1-exp(-t))/t.

The angle of the first two marks has the corresponding tilted uniform law, and (tau/T) log N_3 and the radial deficit converge to two independent rate-one exponentials, both independent of that angle. The formula uses true single-valuation marks even though the baseline allows powers and shared divisors.

The proof does not study the distribution of prime factors in a fixed integer, or count each parameter point of a polynomial family equally. It makes no algorithmic claim about hidden arithmetic data, and uses neither multivariable analytic continuation nor uniform estimates over changing Frobenian sets.
