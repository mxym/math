# One-query balancing by a known square

## 1. The problem and the result

Write bit(T) for the bit length of a positive integer T. Fix a positive integer A. The **relative-window search** problem takes just an integer T with a promise that some positive integers U,V satisfy

    UV = T,     max(U,V)/min(U,V) <= 1 + bit(T)^(-A).                 (1)

It returns any such pair. Both U and V are allowed to be composite. The promise does not designate one pair or reveal any of its bits. The threshold in (1) is determined by the bit length of the **query** integer T; no auxiliary input to the search is needed.

**Theorem 1 (one known square and no spurious answer).** For every fixed A, a deterministic polynomial-bit-time preprocessing on a composite integer N either already returns a proper divisor, or constructs an explicitly known odd square M, coprime to N, such that:

1. N/144 < M <= N/16, and T=MN is odd, with bit(T) <= 2 bit(N).
2. Every split N=pq with 1<p<=q has a lift to some pair in (1) of the form ((M/b)p,bq) with b dividing M.
3. Every output (U,V) satisfying (1) gives a proper divisor gcd(U,N) of N.

The multiplier can itself be factored in deterministic polynomial bit time. In particular, splitting a composite integer reduces to one promised query to relative-window search, followed by exact verification and a gcd. Repeating with primality tests gives complete factorization with at most bit(N)-1 such split queries. This is **not** a polynomial-time algorithm for computing an answer to the query. It is also not a reduction to a search accepting only two prime factors, nor a claim that deciding whether (1) has a witness solves the search problem.

The squarefree kernel defined by prime valuations modulo 2 is unchanged by multiplication by M. The prime support is not unchanged: the perfectly known multiplier introduces small primes. A routine returning an arbitrary proper factor of T could therefore be useless. Property 3 applies to the relative-window search, not to such a routine.

## 2. A fine divisor net inside a prescribed height

The local geometry needed here is different from bounding all consecutive-divisor ratios from 1 to M. The following net uses only a controlled internal range, with all points dividing one small explicitly constructed integer.

**Lemma 2.** Let B>=33 be odd and k>=1. Define the sets of odd positive integers

    D_1 = {B+2t : 0 <= t <= B},
    D_j = {B^j+2t : -4B <= t <= 4B},       2 <= j <= k,
    H   = product over j and d in D_j of d,
    R   = B^(k(k+1)/2).                                               (2)

The sets are indexed separately in the product, even if an integer occurs in more than one set. For every real x in [1,3] there is a divisor h of H such that

    |h/R - x| <= 4 B^(-k).                                           (3)

All prime divisors of H are at most max(3B,2B^k). Also,

    log_2 H <= (9/2) k(k+5) B log_2 B.                               (4)

**Proof.** Choose d_1 nearest to Bx in D_1. The endpoints are included, and odd integers have spacing 2, so |d_1/B-x|<=1/B. Suppose d_i have been chosen through j-1 and x_{j-1}=(product d_i)/B^(1+...+j-1) differs from x by at most 4B^(-(j-1)). Then 7/8 <= x_{j-1} <= 25/8. Round

    (B^j/2)(x/x_{j-1}-1)

to a nearest integer t, choosing either at a tie. Before rounding, its absolute value is at most (16/7) B; thus |t|<=4B. After multiplying by d_j/B^j with d_j=B^j+2t, the new error is at most x_{j-1}/B^j<=4B^(-j). Iteration gives (3) with h=product d_i. That product divides H because H includes every indexed choice in (2). For j>=2 each d_j lies in [B^j-8B,B^j+8B], a positive interval contained in [1,2B^j]. The first set is contained in [B,3B]. Every set has at most 9B elements whose logs are at most (j+2)log_2 B. Summing proves (4). ∎

This lemma is only an existence statement about the location of a divisor of H for each x. The approximating point x used below is hidden. The algorithm does not try to compute x, apply the rounding to an unknown real, or enumerate the divisors of H.

## 3. Proof of Theorem 1

Put n=bit(N), k=A+1, and L=ceil(log_2(n+1)). Choose B to be the largest odd integer at most

    floor(n/(128 k(k+5)L)).

For all sufficiently large n (with A fixed), B>=33, B is of order n/log n, and 16(2n)^A <= B^k. These are effective integer guards. If either guard fails, use exhaustive trial division in that finite set of input lengths. This remains a polynomial-time algorithm with a possibly large constant depending only on A. The parameters H and R are those of (2). The exact numerical constants are for definiteness; (4) gives log_2 H <= (9/256)n < n/16.

Try all possible nontrivial divisors through 64R, stopping before N itself. A return here is already a verified split. As A is fixed, R <= n^(k(k+1)/2); this is a polynomial number of divisions on O(n)-bit integers. In the remaining case every proper divisor of N greater than 1 exceeds 64R. Thus N is odd, and all primes in H or in the scale factor 3 are coprime to N.

Choose the largest integer s>=0 for which

    16 (3^s H)^2 <= N,

and set M=(3^s H)^2. There is such an s for all sufficiently large n by the bound on H. Maximality yields N/144<M<=N/16. Also \(\log_2 3^s = (\log_2 M)/2-\log_2 H > (n-1-\log_2 144)/2-n/16\), so H<=3^s for all sufficiently large n. These assertions can likewise be guarded by exact integer comparisons and a finite-length trial-division fallback. M is odd and coprime to N. Writing M uses at most n bits, and T=MN has at most 2n bits. To factor the multiplier if desired, factor the O_A(B) explicitly listed integers d in (2) by trial division and append the known power of 3. Their largest value is n^O_A(1), so this does not assume a factoring routine for N.

For a genuine split choose its orientation \(1<p<=q\) and set

    Z = sqrt(Mp/q) = p sqrt(M/N).                                    (5)

Then p/12 < Z <= p/4 and Z<=sqrt(M), because p<=sqrt(N). The trial step gives Z>R. Therefore there are e>=0 and x in [1,3) with Z=3^e R x. Since 3^e<=Z/R<=sqrt(M)=3^s H<=3^(2s), one has e<=2s. Use the divisor h supplied by Lemma 2 and set b=3^e h. It divides \(3^{2s}H^2=M\); there is no coprimality assumption between h and 3.

The pair \(U_0=(M/b)p,\ V_0=bq\) has product T and ratio U_0/V_0=(Z/b)^2. By (3), |b/Z-1|<=4 B^(-k)=eta. For eta<=1/4,

    max((b/Z)^2,(Z/b)^2) <= 1+4 eta.

For the increasing square use 2 eta+eta^2<=4 eta; for the inverse square use (2 eta-eta^2)/(1-eta)^2<=4 eta. The integer guard now gives

    max(U_0,V_0)/min(U_0,V_0) <= 1+16 B^(-k)
                               <= 1+(2n)^(-A) <= 1+bit(T)^(-A).

This proves existence for each hidden split. The reduction computes only T; it does not compute p,q,b,e, or the witness.

Finally, suppose an arbitrary admissible answer U,V is received. If gcd(U,N)=1, all of U divides M, and V>=N. If gcd(U,N)=N, all of V divides M, and U>=N. In either case the answer has ratio at least N/M>=16, contradicting (1), whose ratio is at most 2. Thus the gcd is a proper factor. This argument includes repeated prime powers: it is about the whole gcd, not merely which distinct primes occur on one side. The product and the inequality in (1) can be checked by integer multiplication and by comparing bit(T)^A max(U,V) with (bit(T)^A+1) min(U,V). Every directly computed object has O_A(n) bits except for a polynomial-sized count of operations; each operation is standard integer arithmetic. ∎

## 4. A finer window if a large split exists

The identical construction gives a quantitative strengthening without a factor-size list or exponentially many trial divisions. Fix a rational \(0<\alpha<1/2\).

**Theorem 3 (square-root bit exponent on a large-split promise).** There is an effectively fixed positive rational \(\gamma_\alpha\) such that if an n-bit composite N has any split \(N=pq\) with \(2^{\alpha n}<=p<=q\), deterministic polynomial-bit-time preprocessing either finds a proper divisor or constructs an odd square M with the size, parity, coprimality and all-answer properties in Theorem 1. One query on \(T=MN\) now suffices to the search task with relative window

    1 + 2^(-floor(gamma_alpha sqrt(bit(T)))).

Every admissible answer still gives a genuine split. The preprocessing does not know p or q. It requires existence of a large split, not that every prime divisor of N be exponentially large. Unlike Theorem 1, it asserts no polynomial-time algorithm to write the prime factorization of M; M itself is explicitly given as a product and a square.

**Proof.** Set B=33. Use \(k=\lfloor\sqrt{n/C_\alpha}\rfloor\), for a large fixed positive integer \(C_\alpha\), in (2). For k>=1, (4) and \(\log_2 B<6\) imply \(\log_2 H<=162 B k^2\), and \(\log_2 R<=6k^2\). For example, fix \(C_\alpha >= \max(32\cdot162B,12/\alpha)\). Hence \(\log_2 H<=n/32\) and \(\log_2 R<=\alpha n/2\). For all sufficiently large n every individual factor d in (2) is less than N, because \(\log_2 d=O_\alpha(\sqrt n)\). Test gcd of N with 2, with 3, and **separately** with every such d. A nonunit gcd with any of these integers is already proper. Otherwise \(N\) is odd and coprime to \(3H\). This uses only \(O_\alpha(\sqrt n)\) tests, each on O(n)-bit integers, and does not try all integers through R.

Choose s and M exactly as in Section 3. The same height estimates give \(N/144<M<=N/16\), \(H<=3^s\), and bit(T)<=2n. In the promised split, \(Z>p/12>=2^{\alpha n}/12>R\) for large n. For every such split the same h and b argument supplies a pair of ratio at most \(1+16B^{-k}\). Take \(\gamma_\alpha=1/(4C_\alpha)\). The inequality \(16B^{-k}<=2^{-\lfloor\gamma_\alpha\sqrt{2n}\rfloor}\) holds for sufficiently large n, since \(k>=\sqrt{n/C_\alpha}-1\). It implies the promised window at the query bit length. The integer search exponent is isqrt(bit(T)) divided with rounding down by the integer 4C_alpha. All necessary finite-length guards are exact: if alpha=a/c in lowest terms, for example, the bound 12R < 2^(alpha n) is checked by comparing (12R)^c with 2^(a n). The height comparisons and the window comparison are integer tests as well. Finitely many small lengths, including k=0, can again be handled by trial division. The all-answer gcd proof is unchanged; this theorem only changes existence and the window. ∎

This still has a subexponent of the bit length in the narrowness of the window, not a fixed negative power of T. Neither theorem makes the search known to be polynomial-time.

## 5. Exactly what this says about an observable radix carry

Let T be large and let U,V satisfy (1). Put \(g=\sqrt T,\ b'=\lceil g\rceil\), and let \(a=U-b',\ c=V-b'\). If \(d=\operatorname{bit}(T)^{-A}\), then |a|,|c|<=d b'+1. For large T these are legal centered radix-b' digits, in the half-open integer interval

    [-floor(b'/2), ceil(b'/2)-1].

Thus \(U,V\) have the primitive signed digit polynomials \(X+a\) and \(X+c\), and their raw product is \(ac+(a+c)X+X^2\). In ordinary low-to-high normalization, at a step with integer value v one chooses its unique digit r in the indicated interval and outputs the carry (v-r)/b'. Let c_0 be the carry from the constant column. Then

    |c_0| <= d^2 b' + 2d + 1/b' + 1/2.

For all sufficiently large T, the value \(a+c+c_0\) is strictly between -b'/2 and b'/2; it causes no carry. The leading 1 and later zeros cause none either. The only potentially nonzero carry is c_0. It satisfies the stronger identity

    ac = -b'(U+V-2g) + (b'-g)^2,
    |c_0 + (U+V-2g)| <= 1/2 + 1/b'.                                 (6)

The first line follows by substituting UV=g^2, and the second by the choice of the centered remainder. This is the arithmetic-minus-geometric mean surplus, not a new observable. Equivalently,

    U+V-2g = (U-V)^2/(U+V+2g).

The preconditioner guarantees one carry and gives the upper bound O(d^2 b' + 1) in place of O(b'). It does not recover that carry. At a fixed relative inverse-polynomial window the guaranteed absolute range is still exponential in the bit length. Computing the particular carry is not replaced by rounding a computable known coefficient; trying every integer in its allowed range is not a polynomial-time conclusion. A window of order \(T^{-1/4}\) up to a polylogarithmic factor would instead make the classical number of integer-sum candidates polynomial by the same identity.

A fixed-radix integer filter cannot reduce a large isolated carry just by rescaling or smoothing. More precisely, fix a base b>=3, let \(\Phi\) be the centered digit polynomial of an observed integer, of degree D, and suppose its raw polynomial P has carry \(C=\tau\), a constant. Thus \(P-\Phi=(b-X)\tau\). For a nonzero filter \(\Gamma\in\mathbb Z[X]\), let \(R_\Gamma\) be the centered digit polynomial of \((\Gamma P)(b)\), and write \(\Gamma P-R_\Gamma=(b-X)C_\Gamma\). Then

    C_Gamma = tau Gamma + K_Gamma,
    K_Gamma = (Gamma Phi - R_Gamma)/(b-X),
    ||C_Gamma||_infinity >= (|tau|-b(D+2)/(2(b-1))) ||Gamma||_infinity.     (7)

Indeed \(R_\Gamma\) is also the centered normalization of \(\Gamma\Phi\). Its raw coefficient at any position has absolute value at most \(b(D+1)\|\Gamma\|_\infty/2\). With the initial incoming carry zero, the recurrence for \(K_\Gamma\) bounds each absolute outgoing carry by \(|K_{\rm prev}|/b+(D+1)\|\Gamma\|_\infty/2+1/2\). Sum the geometric series, use \(\|\Gamma\|_\infty\ge1\), and apply the triangle inequality. In the two-factor signed lift \(P\) is monic and primitive. Even a rational polynomial filter preserving an integral raw product \(\Gamma P\) gives nothing more here: a prime dividing a least common denominator of \(\Gamma\) would leave two nonzero polynomial factors modulo that prime after clearing the denominator, which cannot multiply to zero. Thus the filter was integral. Formula (7) is a fixed-base amplitude obstruction; it does not exclude genuinely different arithmetic transformations or changes of radix or output representation.

## 6. Height limit for a shared menu of padding multipliers

The next statement limits an attempt to force the exponentially finer window just mentioned by placing many factored multipliers in a small shared menu. It does not restrict arbitrary adaptive maps of the full integer N.

**Proposition 4.** Let X tend to infinity and let \(\mathcal M_X\) be a set of positive integers of cardinality \(X^{o(1)}\), each at most \(X^C\) for a fixed C. Put \(0<d_X<=1\). Consider distinct primes p,q in [X,2X]. The fraction of unordered pairs for which some \(M\in\mathcal M_X\), coprime to \(pq\), permits a genuine split

    U=(M/b)p, V=bq, b|M, with max(U,V)/min(U,V)<=1+d_X,

is at most

    min(1, X^{o(1)}(d_X+X^(-1))).                                    (8)

The same bound holds if the method is allowed to choose any M in the shared menu after seeing N=pq, or if the menu contains only known smooth squares. In particular, \(d_X=X^{-c}\) for fixed c>0 succeeds for at most \(X^{-\min(c,1)+o(1)}\) of these pairs.

**Proof.** Account first for ordered p,q. Every genuine factor pair separates p from q and has the displayed form in some orientation, because of coprimality of M with pq. Each pair (M,b) offers only one target ratio \(\theta=M/b^2\). Compatibility requires

    \theta/(1+d_X) <= q/p <= \theta(1+d_X).

If this interval intersects the possible range [1/2,2], then \(\theta<=4\). Its width is at most \(2\theta d_X<=8d_X\). For each of the at most X+1 candidate integers p, the corresponding interval for q has width at most 16X d_X, and hence contains at most \(1+\lfloor16X d_X\rfloor\) integers. We have not assumed any prime distribution in short intervals.

Uniformly for M<=X^C, its divisor count is \(X^{o(1)}\). To see this for C>0, fix eps>0. For primes r above a fixed bound depending on C and eps, \(a+1<=2^a<=r^{a\epsilon/(2C)}\); the product of their contributions is at most \(X^{\epsilon/2}\). The finitely many smaller primes each have exponent O_C(log X), and thus contribute at most a fixed power of log X. This proves the uniform bound; C=0 is immediate. Consequently the entire number of possible target ratios is at most \(X^{o(1)}\). A union bound over them counts at most \(X^{1+o(1)}(1+Xd_X)\) ordered integer pairs. The prime number theorem gives \(\Theta(X^2/\log^2 X)\) ordered distinct prime pairs in [X,2X]. Dividing and passing to unordered pairs proves (8). ∎

For the construction in Theorem 1 the H at each bit length is fixed and there are only O(n) possibilities for s. It is therefore within the shared-menu model of this proposition. The upper and lower statements serve different purposes: the theorem gives any fixed inverse-polynomial relative precision for every remaining composite, whereas the lower bound excludes replacing that precision by any fixed negative power of the **value** using a shared subexponential menu. It is not a lower bound for classical factoring, for relative-window search itself, or for an algorithm obtaining new arithmetic information from an input rather than merely selecting from a specified menu.
