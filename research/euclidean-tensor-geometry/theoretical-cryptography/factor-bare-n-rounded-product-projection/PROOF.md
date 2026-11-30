# One stable block in a rounded multiplicative product with hidden real parameters

A product of several rounded trajectories can be nonmonotone, even when its unrounded product is strictly monotone in a suitable coordinate. There can also be many free coordinates that are invisible to the product. It is not necessary to invert any of those coordinates to recover a block: it suffices that the logarithm of **one** block depends stably on the aggregate logarithm.

This note concerns abstract integers with a stated structural promise. The output is one verified proper integer divisor, not necessarily a prime. No generic factorization, membership test for the promise, or input-independent coverage is asserted.

## 1. Uniform input-only model and result

Let N≥2 be the only input and L its binary length. Fix an integer c≥1. A fixed deterministic public rule, on N, produces an explicitly encoded list of templates in time polynomial in L. A template consists of s rows and d columns, with 2≤s≤L, d≥1, and positive binary rational numbers c_i and a_ij. No factor, parameter, or additional instance advice is given to the rule. Repeated identical rows are allowed and charge a separate copy.

For a template write

    U_i(t) = c_i exp(Σ_j log(a_ij) t_j),          t∈R^d,
    C = ∏_i c_i,          B_j = ∏_i a_ij,
    Φ(t) = ∏_i U_i(t) = C exp(Σ_j log(B_j) t_j).                 (1)

Logs are natural, and bases may be less than, equal to, or greater than 1. Assume there is a template and a real t, of any magnitude, such that the m_i=floor U_i(t) are integers ≥2 and ∏_i m_i=N. They need not be distinct or coprime. Define

    δ = log(Φ(t)/N) ≥ 0.

For any column ℓ with B_ℓ≠1, and any row i, define the projection coefficient, center, and residual along the hidden parameters:

    λ_iℓ = log(a_iℓ)/log(B_ℓ),
    Y_iℓ = c_i exp(λ_iℓ log(N/C)),
    E_iℓ(t) = Σ_j [log(a_ij) − λ_iℓ log(B_j)] t_j.               (2)

Only E_iℓ(t), not Y_iℓ, depends on the hidden parameters.

**Theorem.** Set K=(L+2)^c. If at least one such row and column satisfy

    (m_i+1)( |λ_iℓ| δ + |E_iℓ(t)| ) ≤ K,                         (3)

there is a deterministic algorithm of polynomial bit complexity, using N alone, that returns a verified proper divisor of N. Outside the promise it either returns a verified proper divisor or returns no result. It never returns a false divisor. No upper bound on d or s independent of L, or on the real variables t_j, is needed. The bit bound measures the actual explicit length of the template list, which is polynomial by hypothesis.

The point of (3) is that it measures rounding slack and directions lost by the aggregate **only for the row being extracted**. Ratios of the logarithmic slopes for other rows can be arbitrarily large. In particular one does not need the rounded product to be monotone, nor each row to depend on the same one-dimensional combination of the parameters.

## 2. Projection, and a structural sufficient condition

For a witnessing row write m=m_i, Y=Y_iℓ and U=U_i(t). Subtract the log of the center from the log of the block to obtain the exact identity

    log(U/Y) = λ_iℓ δ + E_iℓ(t).                                  (4)

If m+1≤2K, the factor is in the explicit small-integer list [2,2K]. Otherwise (3) bounds the absolute value of (4) by K/(m+1)<1/2. On [−1/2,1/2] one has |exp(z)−1|≤2|z|. Since m≤U<m+1,

    |Y−U| ≤ 2U K/(m+1) ≤ 2K,        |Y−m| ≤ 2K+1.               (5)

The algorithm enumerates the small-integer list and, for every row and every eligible column in every template, the integers in a window of radius 2K+2 around an absolute-error-at-most-1 approximation to Y. Section 3 describes safe truncation when Y is enormous. Retain only 2≤v<N and v dividing N, using exact arithmetic. The genuine m is proper because at least one other block is ≥2. Even incorrect templates cannot produce an invalid output.

Here is a sufficient condition that requires no numerical smallness on the hidden t. The row vector v_i=(log a_ij)_j is parallel to the nonzero aggregate vector β=(log B_j)_j if and only if log U_i is constant on each fiber of log Φ over all of R^d. Indeed, constancy is exactly v_i vanishing on ker β; that annihilator is the span of β. For this row E_iℓ(t)=0 at every eligible pivot ℓ. Also, writing m_min=min_j m_j,

    0 ≤ δ = Σ_i log(U_i/m_i) ≤ Σ_i 1/m_i ≤ s/m_min.              (6)

Consequently the theorem applies, for example, if a smallest block has a row parallel to β and its coefficient satisfies |λ_iℓ|≤K/(2s). A row need not be smallest if it satisfies the stronger explicit certificate |λ_iℓ| s(m_i+1)/m_min≤K. None of these sufficient conditions needs bounded elasticity for the *other* rows. The case β=0 has no eligible pivot and is not asserted.

It is not necessary to decide a general equality between products of real logarithms. The algorithm uses all eligible pivots, and (3) is a sufficient promise, not a filter. In the special case of rational λ=u/v, v>0, the structural equalities can independently be certified by the power identities a_ij^v=B_j^u over Q. One may either use ordinary integer powers for small exponents or the standard polynomial-time comparison for equality of product-of-powers representations for binary exponents [Etessami–Stewart–Yannakakis, Proposition 2.1](https://www.pure.ed.ac.uk/ws/files/17370828/Etessami_Stewart_ET_AL_2014_A_note_on_the_complexity_of_comparing_succinctly_represented_integers_with_an_application_to_maximum_probability_parsing.pdf). Nor must E vanish exactly: for a stipulated coordinate box |t_j|≤R_j, any certified bound on Σ_j R_j |log a_ij−λ_iℓ log B_j| bounds |E_iℓ(t)|. For instance an enclosure at most K'/(N+1) supplies at most K' to the weighted residual in (3). The uniform template encoding and any R_j in this optional check must have polynomial bit length.

## 3. True bit cost for the centers, including a pivot near 1

First form C and every B_j as exact rationals by multiplication, and check B_ℓ≠1 exactly. For any row and pivot, let R≥2 bound the bit lengths of the numerator and denominator of c_i, a_iℓ, B_ℓ, and N/C after these computations. These lengths, including products of up to L rational entries, are polynomial in L. For a p/q with those lengths the logarithm has absolute value at most R; if p≠q then

    |log(p/q)| ≥ |p−q|/max(p,q) ≥ 2^(−R).                         (7)

There is no numerical condition that B_ℓ be bounded away from 1.

To approximate x=log Y_iℓ to absolute precision 2^(−A), approximate each of the four logs of rational inputs in its formula to precision 2^(−(A+4R+20)). The pivot reciprocal has size at most 2^R, and a perturbed pivot differs from it in reciprocal by at most 2^(2R+1) times the perturbation of the pivot log, since the latter stays at least 2^(−R−1) in magnitude. The numerator logs are at most R+1 in magnitude. Direct multiplication, addition and division of the rational approximations then give error less than 2^(−A). Even an x of magnitude exponential in R has a polynomial-size rational approximation at this absolute precision.

All elementary functions can be evaluated here with a simple rational enclosure. For log, reduce a positive rational to 2^k z with 1≤z<2 by integer size comparisons; |k|≤R+1. On [1,2] use

    log z = 2 Σ_(j≥0) w^(2j+1)/(2j+1),      w=(z−1)/(z+1)≤1/3.

A geometric tail bound gives any b-bit accuracy in O(b+log(R+2)) terms when the k log 2 contribution is included. Exact rational series operations, with ordinary denominators and no unit-cost giant integer, suffice: the powers, integer indices, and common denominators of polynomially many terms have polynomial bit length.

Put W=L+ceil(log_2(16(K+1)))+10 and take A=4(W+2). If the approximate x exceeds W−1, then Y>exp(W−2)>N+2K+2 and no genuine v≤N lies in (5); skip it. If the approximate x is below −W+1, then Y<1 and zero is an acceptable error-at-most-1 approximation. Otherwise both the approximate and true x have absolute value at most W+1. Taylor expansion of exp at 0 to polynomially many terms (e.g. 10(W+2)^2) has absolute remainder <1/4 on this range by the usual factorial tail bound. The log approximation contributes <1/4 by the mean value theorem, since exp(W+2)<2^(2(W+2)). A rational approximation of absolute error at most 1 suffices throughout. In particular, exact equality tests between real expressions and integers, taking the exact floor of a real exponential, and expanding a rational power of huge numerical degree are not used.

There are only polynomially many row-pivot pairs, and the radius of each integer window is polynomial in L. Candidate divisibility uses at most L-bit integers after clipping. This proves the bit complexity even on inputs outside the promise. No claim of faster-than-polynomial arithmetic is necessary.

## 4. Two independent directions and failure under cancellation

For a small exact nonmonotone example take U_1(t)=3·2^t and U_2(t)=8·(3/4)^t. Their smooth product is 24(3/2)^t, strictly increasing. The rounded product has values 24, 21, and 36 at t=0,1/4,1, respectively; the middle floors follow by exact fourth-power comparisons.

**One usable row, with a nearly canceled pivot.** On N's bit length L, let R=2^L and b=(R+1)/R. Use three unrounded blocks

    U_1=b^t,        U_2=2^t 2^u,        U_3=(b^4/2)^t (1/2)^u.

Here Φ=b^(5t), and canceled column u is invisible to the aggregate. Only the first row is parallel to β, its coefficient in the first column is 1/5, and the ratios for the other rows in that column grow on the order of R. Neither of those rows is constant in u.

Take any sufficiently large integer A and any integer J in [A²,3A²/2], and make the synthetic product

    N = A J floor(A^4/J).

Choose the real parameters giving b^t=A and 2^(t+u)=J. These parameters are not used in the computation. The three blocks are A,J,floor(A^4/J), the first is smallest, and the N-only center for the first row is N^(1/5). No individual relation between the first block and either large block is fixed: J ranges freely over a quadratically large window. Both factors of the displayed proper split A·(N/A) are superpolynomial in the bit length of the synthetic input as A grows.

In fact N∈(A^5−(3/2)A³,A^5], so the displayed factor A is even within one integer of N^(1/5) for all sufficiently large A. On a dyadic size range [Q,2Q), there are at least Q^(3/5−o(1)) distinct synthetic integers of this form. Choose A with A^5 in an internal constant-fraction subinterval of [Q,2Q); for each A there are Θ(Q^(2/5)) choices of J. The short product intervals are disjoint across A for large A. For fixed A an identical resulting cofactor can occur at most τ(N/A)=Q^o(1) times, since J divides that cofactor. This count is for arbitrary synthetic integer blocks, not a claim about factors selected from an unconditioned prime distribution.

**The rounding slack cannot simply be discarded.** Take synthetic A→∞ and the two-row one-parameter template

    c_1=A+1/2,  c_2=2A+3/2,     a_11=2,   a_21=(1+1/A)/2.

At t=0 the rounded product is N=A(2A+1), and B_1=1+1/A. Both rows are aligned because there is just one parameter, but λ_11∼A log 2 and A δ→3/4. Formula (4) yields Y_11/A→2^(−3/4) and Y_21/(2A+1)→2^(3/4). Thus both centers can be displaced by Θ(A), much more than any polynomial-in-L additive window. This only disproves a slack-free guarantee for the centers; it is not a lower bound on factoring this family by other means.

## 5. Scope and prior work

For fixed length-only template lists, the exact-alignment promise does not capture typical products of two distinct primes p,q in [X,2X]. Such a representation necessarily uses two integer blocks. If one log row is parallel to the aggregate and the aggregate is nonzero, then both rows are parallel, since their sum is the aggregate itself. Both rounded blocks are then monotone (with possibly opposite senses) in the single real scalar β·t. While both lie in [X,2X], each changes value only O(X) times. Including simultaneous threshold events can add only O(X) further pairs, even when one coordinate is decreasing. Therefore one length-only template accounts for O(X) balanced pairs and a polynomial-size length list for X polylog(X) pairs, versus Θ(X²/log² X) possible prime pairs by the prime number theorem. No such count is asserted for arbitrary N-dependent templates, or for the approximate-alignment branch of the theorem.

[Blake, *Rational Base Descent*, arXiv:2605.08846](https://arxiv.org/abs/2605.08846) uses a prescribed rational base and one factor close to an integer power in a semiprime model, treating the other factor asymmetrically. This is not a claim of novelty for the use of exponential approximations, geometric averages, short integer windows or exact divisibility. The mechanism here concerns joint rounded products, independent free real directions, mixed signs, and one projected block with a controlled amplified slack. In this repository [superlinear composition](../factor-bare-n-superlinear-composition/PROOF.md) and [typed power graphs](../factor-bare-n-typed-power-graphs/PROOF.md) already invert aggregate degree summaries for relations on orbits or connected prime support. Those statements have their own exact prime-output and recognition guarantees, which are not asserted here. This note uses neither a supplied orbit nor a graph, an integer latent parameter, a bounded number of distinct values, nor a bounded additive offset between factors.

The accompanying checker only checks some finite exact rational inequalities and synthetic instances. It is not a factoring implementation and accepts no inputs.
