# Counting distinct joint polynomial gcd values by weighted height

## 1. Statement

Fix integers m,r>=1, a modulus M>=1 and a in Z^m. For each i=1,...,r let (f_{ij})_j be a finite nonempty tuple of nonzero polynomials in Z[T_1,...,T_m] with no common nonconstant factor over Q. For an integral t in a+M Z^m put g_i(t)=gcd_j |f_{ij}(t)|. Discard t if any g_i(t)=0. Let V consist of the distinct vectors (g_i(t))_i, and fix positive integer weights w_i. Write

    A_w(X) = #{h in V : product_i h_i^{w_i} <= X}.

This counts vectors, not parameters, and two different vectors with the same product are counted twice.

Let I_i be the corresponding ideals of Q[T] and I their product. If all I_i are unit ideals, V is finite. Otherwise take a characteristic-zero log principalization pi:Y -> A^m_Q of I, isomorphic off V(I). Use a strict simple normal crossings divisor, with distinct smooth Q-irreducible components E_j in the support of the transform of I. On Y write

    I_i O_Y = O_Y(-sum_j N_ij E_j),   N_j=(N_1j,...,N_rj) != 0.

Equivalently, its two exponents can be computed without a resolution, using just ordinary Taylor orders on the base. For x in A^m(Qbar) put

    m_i(x) = min_j ord_x(f_ij),     m(x)=(m_i(x))_i.

Take the finitely many nonzero multidegrees m(x), and for each such vector b partition its constructible level into finitely many smooth locally closed Q-strata. Use a finite Galois field splitting all geometric components of these strata. Then L is the least w.b of the nonempty levels, and delta is the mean over Frobenius of the number of distinct such minimizing b for which at least one stratum of its level has a fixed geometric component. In particular the two exponents can be read off from finitely many Taylor-order strata, not from their p-adic volumes.

For the resolution formulation, for each subset J of component labels set E_J^o = (intersection_{j in J} E_j) minus (union_{j notin J} E_j), with the empty intersection equal to Y. Choose a finite Galois extension K/Q splitting the geometric components of these finitely many strata. Write G=Gal(K/Q) and set

    L = min_j w . N_j.
    a_w(sigma) = #{distinct vectors N_j of weight L for which
                    sigma fixes a geometric component of E_{ {j} }^o}.
    delta = (1/|G|) sum_{sigma in G} a_w(sigma).

Here repeated vectors are discarded even if they come from different divisors. Then L>=1, delta>0, and there is C_w>0 such that

    A_w(X) = C_w X^{1/L} (log X)^{delta-1} (1+O(1/log X)).

In particular L and delta do not depend on the residue class a or M, and they do not depend on the chosen resolution. The constant in general does depend on the class. As w ranges over positive weights, L is the lower envelope of finitely many integral linear forms, and delta depends only on which distinct vectors minimize. There is no uniform asymptotic in changing weights or polynomials.

The proof also gives an exact local criterion for V, geometrically describes its local exponent supports at good primes, and supplies C_w via an absolutely convergent correction factor and a Frobenian mean-value constant.

## 2. Exact local-to-global support

For a prime p write U_p=a+M Z_p^m and set

    S_p = {e in Z_{>=0}^r : some u in U_p has min_j v_p(f_ij(u))=e_i for every i},

using v_p(0)=+infinity. A finite e specifies a relatively clopen set in U_p determined by residues at precision p^k with k=max(v_p(M),1+max_i e_i). It is nonempty exactly when its relative Haar measure is positive. We claim that a positive integer vector h lies in V precisely when

    (v_p(h_i))_i belongs to S_p at every p.                         (1)

Necessity is immediate. For the converse, fix h, and let alpha_p be the conditional Haar measure of its required local exponent set in U_p. By CRT, the density relative to a+M Z^m of the simultaneous conditions at any finite set of primes is the product of their alpha_p's. Consider integer parameter boxes [1,B]^m and let B tend to infinity first.

We recall the unconditional coprime-pair sieve of Poonen (Lemma 5.1 in [P]): for two polynomials coprime over Q, the upper box density of integer t for which some p>A divides both values tends to zero as A tends to infinity. The same assertion holds after restricting to our fixed class: the numerator is bounded by that on the full box, while the denominator is asymptotic to B^m/M^m. To apply it to group i choose a nonzero polynomial f in the tuple and a single integral linear combination g of the tuple avoiding every distinct irreducible factor of f. Each avoidance excludes a proper rational linear subspace of the coefficient vector; finitely many such subspaces cannot cover the integer lattice. Thus (f,g) is a coprime pair and a simultaneous zero modulo p of the tuple implies divisibility of both f and g. If the tuple has a nonzero constant, one can use that constant to dispose of all sufficiently large p directly. The same argument uses a finite union over the groups. It also excludes parameters at which any whole tuple vanishes, since then divisibility holds at all p for that tuple.

For sufficiently large p, the common zero scheme of each of these coprime pairs in A^m_Fp has codimension at least two, and the number of its F_p-points is O(p^{m-2}), as in the proof of [P, Thm. 3.1]. For m=1 the common zero scheme is empty outside finitely many p. Enlarge the exceptional set by primes dividing M or any h_i. Then alpha_p=1-O(p^{-2}) at all remaining p. The large-prime sieve and finite CRT densities therefore prove the exact relative density prod_p alpha_p for the fixed value vector. It is positive if all factors are positive. This proves (1) without a uniform-in-h density assertion. In particular, no CRT step is being used to assert that primes beyond the specified modulus are absent.

Criterion (1) is a finite test for a supplied h. Take one nonzero polynomial per tuple. Outside the primes of their contents, M and prod_i h_i, all required e_i are zero and selected reductions are nonzero. When p additionally exceeds the sum of their total degrees, their union of zero sets has fewer than p^m points by the elementary finite-field polynomial zero bound. At each remaining prime, one can test the finite residue condition stated above. No efficiency in the size of h or the input polynomials is asserted. If all I_i are units, clearing denominators in a unit-ideal identity in each I_i shows that g_i(t) divides a fixed nonzero integer; this gives the finite case of the theorem.

## 3. Exact supports from the resolution

The standard log principalization theorem [W] applies to I on smooth affine space, with centers above its vanishing locus. All blowups are proper. Each I_i O_Y is invertible: locally in the domain O_{Y,y}, a factor A in a product AB=(d) != 0 has fractional inverse d^{-1}B. An invertible ideal in a local ring is principal. Because Y is regular, its divisor is effective and supported on the divisor of the product. This gives the numerical vectors in the statement.

Remove finitely many primes (including all p dividing M) so the blowup sequence, open isomorphism, smooth varieties, strict relative normal crossings and ideal identities extend over Z with those primes inverted. These are ordinary spread-out properties of the finitely presented data. We call the remaining primes good, allowing this set to be shrunk finitely often. At a good prime U_p=Z_p^m. Take a u with all its local exponents finite. It lies off V(I) over Q_p, so the open isomorphism lifts it to Y(Q_p). Properness extends this lift over Z_p by the valuative criterion. Its reduction belongs to a unique E_J^o(F_p). In an étale coordinate chart at that reduction, each E_j for j in J has one coordinate z_j as local equation. All other branch equations are units at the lifted point. Evaluation of each integral ideal identity therefore gives

    e = sum_{j in J} k_j N_j,  k_j=v_p(z_j)>=1.                    (2)

The valuations are finite, because the generic point of the lift is outside the divisors. Conversely, fix a rational point in E_J^o(F_p). In the same coordinates prescribe z_j=p^{k_j} for arbitrary positive k_j and choose lifts of the remaining coordinates. The formal lifting property of the étale chart gives a Z_p point lifting the specified residue point with exactly these coordinates. Its image under pi meets (2), including finite valuations. Thus exactly

    S_p = union_{J : E_J^o(F_p) nonempty}
          {sum_{j in J} k_j N_j : integers k_j>=1}.                (3)

For J empty the summand is {0}; the complement is nonempty modulo all sufficiently large p by the common zero bound or by (1)'s finite-field argument. Formula (3) is a union of supports; it is not the monoid generated by all jointly visible labels. Two branch directions may be realized separately without their sums being realized.

All the E_J^o are smooth. In particular their geometric irreducible components are disjoint, and are the same as the geometric connected components. After splitting these components over K and omitting finitely many additional primes, their reductions remain geometrically integral, remain disjoint in each stratum, and carry the induced Frobenius permutation. This follows by spreading out the finite geometric decomposition and geometric integrality on an open subset of the base. A rational point lies on a Frobenius-fixed component. Conversely, at sufficiently large p every fixed component has a rational point: in positive dimension apply Lang--Weil [LW] to the fixed geometric family of components over finite fields (the complexity is bounded), and in dimension zero a fixed geometric point is already rational. This proves that (3) is determined by the conjugacy class of Frobenius, outside a fixed finite set. It also explains why a mere stable union of conjugate components is not the correct test; disjointness rules out rational points arising at intersections of conjugates.

Every nonzero good-prime exponent vector has weight at least L. At weight exactly L, (2) must have one term with k_j=1, since every N_j has positive weight. Thus the number of exponent vectors of that weight is exactly a_w(Frob_p). The identity in G fixes all geometric components, and each singleton open stratum is nonempty (a divisor is not contained in the union of the other distinct divisors). Hence delta>0. The passage from a volume formula for simultaneous ideal norms to (3) is standard; see [VZ, Thm. 2.10] and [Vo, Thm. 2.1 and Ex. 2.1]. The object that will enter the census is the deduplicated support, without the local measure attached to an exponent.

## 4. The first layer directly on the base

We prove the alternative Taylor-order formula. Write the integral Taylor coefficients using the polynomial identity

    f_ij(T+U) = sum_beta f_{ij,beta}(T) U^beta

so that no factorial denominators are needed. The i-th Taylor order at x is the least total degree of a nonzero coefficient among the f_ij. Nonzero polynomials ensure this is finite at every characteristic-zero point and is at most the largest degree in the group. Its prescribed value is described by vanishing of all lower coefficients and nonvanishing of at least one coefficient at the stated degree. Thus each order-vector level is locally closed. Iteratively taking the smooth locus of its reduced variety and treating the lower-dimensional complement gives the asserted finite smooth stratification over Q. The zero vector is included in this stratification but not in the minimum.

Spread out those strata and order-vector formulas to an open of Spec Z. The claims about which coefficients vanish, the partition, and emptiness of any omitted level hold for every geometric point of the retained fibers: any failure is a constructible subset of the ambient model with empty geometric generic fiber. By constructibility of its image on Spec Z only finitely many primes need be omitted. We may also ensure every stratum is smooth over the base. As in Section 3, geometric components of each stratum then have the rational-point criterion of a Frobenius fixed component, after finitely many further exclusions.

At a retained prime take t in Z_p^m with finite exponent vector e and residue x. The stratum containing x has the order vector b in the reduced Taylor formulas. Smoothness gives a lift x_0 in that stratum over Z_p; equivalently lift successively mod p^a by formal smoothness on an affine neighborhood and pass to the complete limit. At x_0 the below-order Taylor coefficients vanish exactly, and a coefficient of degree b_i in some generator of group i is a unit. Therefore Taylor expansion of t=x_0+p v gives e_i>=b_i. Conversely pick one such generator for each i. Its homogeneous form in v of degree b_i, after removing p^{b_i} and reducing mod p, is nonzero. For p larger than the sum of the maximum degrees of the groups, some residue v avoids the union of the zero sets of those forms. Then t=x_0+p v realizes e=b exactly. In particular if x is outside the base locus then b=0 and every t reducing to x has e=0. If x is in the base locus then b!=0.

Put L_* equal to the least weight among nonzero characteristic-zero order vectors. The preceding argument shows that no positive good-prime weight is less than L_*, and weight L_* occurs precisely at the visible minimizing order vectors: coordinatewise e>=b and all w_i are positive, so equality of weight implies e=b. Some minimizing stratum is nonempty and hence visible at the identity Frobenius for all large split primes. The same holds for the minimizing divisors in Section 3. Comparing the two good-prime first layers, for example at large primes split in both fields, gives L=L_*; then at all remaining primes the two first-layer counts agree. Chebotarev gives equality of the means. This proves the resolution-free formula and shows that different local volumes or different higher valuation layers with the same first layer cannot change the two census exponents.

## 5. From valuation support to weighted-height count

Put D_p(s)=sum_{e in S_p} p^{-s w.e}. For a fixed integer k, there are O_r((1+k)^r) possible e of weight k, uniformly in p, because each coordinate is at most k. Consequently D_p converges absolutely for Re(s)>0, and for good p, D_p(s)=1+O(p^{-L Re(s)}) there with a uniform bound for Re(s) bounded below by a positive constant. By (1) and absolute convergence,

    sum_{h in V} (product_i h_i^{w_i})^{-s}
       = product_p D_p(s),       Re(s)>1/L.                      (4)

The Euler product is valid even if some bad factors have no constant term: put all bad primes in every finite expansion before passing to the absolute limit. The coefficient at n is the number of distinct vectors of height n, not simply an indicator of n.

Set a(p)=a_w(Frob_p) at good primes and 0 at bad primes. Define

    R(z)=product_p (1-p^{-z})^{-a(p)}=sum_{n>=1} rho(n)n^{-z}.
    H(s)=product_p (1-p^{-Ls})^{a(p)}D_p(s).

The coefficients rho(n) are nonnegative multiplicative, with rho(p)=a(p). If A=max_p a(p), then rho(p^k) <= A^k, by distributing k positions into A colors and forgetting their order, and rho(n) <= d_A(n) <<_epsilon n^epsilon. (Here A>=1 by Chebotarev; d_A is the ordered A-fold divisor function.) The prime values are Frobenian of mean delta. The Frobenian mean value theorem [LM, Definitions 2.6--2.7, Lemma 2.8] gives

    B(y):=sum_{n<=y} rho(n)
         = c_rho y (log y)^{delta-1} + O(y (log y)^{delta-2}), c_rho>0.  (5)

This is a classical Selberg--Delange input, not a claim about the distribution of the original parameter t. At good primes the coefficient at exponent L in (1-p^{-Ls})^{a(p)}D_p(s) cancels exactly; all other positive exponents below L+1 vanish. The remaining coefficients are polynomially bounded in the exponent, uniformly in p, by the bound just proved and the bounded binomial factor. Hence H(s)=sum_{d>=1} b_d d^{-s} is absolutely convergent for Re(s)>1/(L+1), including the finitely many bad factors. The b_d may be signed. At 1/L all local factors are positive, their good-prime product converges absolutely, and therefore H(1/L)>0.

By (4), and coefficient convolution with R(Ls),

    A_w(X) = sum_{d<=X} b_d B((X/d)^{1/L}).                       (6)

For completeness choose 0<epsilon<1/L-1/(L+1). The sum of |b_d|d^{-1/L+epsilon} converges. Uniformly for y>=1, (5) gives B(y) << y(1+log y)^{max(delta-1,0)}. Thus the terms d>X^{1/2} in (6) contribute at most

    O(X^{1/L-epsilon/2} (1+log X)^{max(delta-1,0)}),

which is lower order even when delta<1. For d<=X^{1/2}, divide by X^{1/L}(log X)^{delta-1}. The resulting summands are bounded in absolute value by a constant times |b_d|d^{-1/L}, since log(X/d) >= (log X)/2. For each fixed d their limit is c_rho L^{1-delta} b_d d^{-1/L}. Dominated convergence proves the claimed asymptotic. In fact the error is relatively O(1/log X) for fixed data: inserting (5) into this lower range gives an O(1/log X) error after normalization, and replacing (log(X/d)/log X)^{delta-1} by 1 costs at most O((log d)/log X) per summand by the mean value theorem. Both weighted sums converge by the absolute margin above. The constant is

    C_w = c_rho L^{1-delta} H(1/L) > 0.

Uniqueness of the two exponents shows their independence of the chosen principalization or splitting field. Changing a or M only changes which primes are treated as exceptional and the finitely many corresponding correction factors. It cannot change the mean of the Frobenian prime pattern. The piecewise statement in the theorem follows directly from the finite set of multiplicity vectors. In the scalar case r=1, at weight L there is at most one exponent, so delta is a positive density at most 1; in the joint case the mean counts distinct tied directions and can exceed 1.

## 6. Examples

1. Let the two tuples be (X,Y) and (X,Y-1). Their output pairs are exactly the coprime positive pairs (u,v). Indeed a common prime would divide both Y and Y-1; conversely choose X=uv and Y congruent to 0 mod u and 1 mod v. Blowing up the two disjoint rational centers gives vectors (1,0),(0,1). For arbitrary weights the Euler series is zeta(w_1 s) zeta(w_2 s)/zeta((w_1+w_2)s). When w_1=w_2=1, L=1 and delta=2, giving X log X / zeta(2). When w_1<w_2, L=w_1 and delta=1; the second direction is not counted at the first exponent.

2. Let the tuples be (Y^2,(X^2-2)^2) and ((Y-1)^3,(X^2-3)^3). At the two disjoint smooth zero loci of the underlying unsquared and uncubed pairs, a single blowup principalizes the respective local powers. The exceptional multiplicity vectors are (2,0),(0,3), over Q(sqrt(2)) and Q(sqrt(3)) respectively. For p>3 a positive first exponent is any positive multiple of 2 if 2 is a square mod p, and none otherwise. Similarly the second exponents come from 3 and are multiples of 3. Both cannot be positive together, because Y and Y-1 cannot both vanish modulo p. At p=2 the support is {(0,0),(2,0),(0,3)}, since the root congruences for 2 and 3 have no lifts modulo 4. At p=3 it is {(0,0),(0,3)}, since 2 is not a square modulo 3 and 3 has no square root modulo 9. These descriptions can also be proved directly: to realize an exponent k for an underlying gcd, choose an appropriate root X mod p^k and force the corresponding Y or Y-1 to have valuation exactly k. At p=23 both quadratic conditions hold, but (2,3) is absent. In particular visible directions cannot simply be added. For w=(1,1), L=2 and delta=1/2. For w=(3,2), L=6 and delta=1, because the two distinct tied directions each have density 1/2, irrespective of their overlap.

3. For comparison, use the single tuple (Y,(X^2-2)(X^2-3)). Both disjoint quadratic centers now give the same multiplicity vector (1). At good primes where both quadratics split, the first support coefficient is still 1, not 2. Splitting of at least one occurs on three of the four Frobenius classes of Q(sqrt(2),sqrt(3))/Q, so the census has L=1 and delta=3/4. This illustrates why the first-layer count takes a union for one repeated vector but adds genuinely different tied vectors.

The theorem is about attainable arithmetic values and their census. It is not a complexity result for large-modulus searches, an asymptotic for parameter counts uniform in the prescribed value, or a claim about finding factors of an input integer.
