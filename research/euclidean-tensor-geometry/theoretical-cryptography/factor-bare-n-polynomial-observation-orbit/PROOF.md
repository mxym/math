# Polynomial observations on a common multiplicative orbit

**Theorem.** Fix an integer a ≥ 2 and a nonempty list P_1,…,P_s ∈ Z[X] of polynomials having positive leading coefficients b_i and degrees d_i ≥ 1. Call N ≥ 2 a member if there exists t ∈ Z_{>0} such that for every prime p dividing N there exists a pair (i,j), with i in the list and j ∈ Z_{≥0}, satisfying p = P_i(a^j t). Only N is supplied. Membership and, for members, the full prime-power factorization are computable in deterministic time polynomial in the binary length L of N, with constants depending on the fixed list and a. Neither the number of distinct primes nor their multiplicities is bounded independently of L.

## 1. A uniform root displacement

Put B_i = sum of the absolute values of all nonleading coefficients of P_i and C = max_i ceil(B_i/b_i). If x ≥ 1 and p = P_i(x) > 0, put u = (p/b_i)^(1/d_i), the positive real root. Then

    |u^d_i − x^d_i| = |P_i(x)/b_i − x^d_i| ≤ (B_i/b_i)x^(d_i−1).
    |u^d_i − x^d_i| = |u−x| ∑_{h=0}^{d_i−1} u^h x^(d_i−1−h).

The sum contains x^(d_i−1) and all other terms are nonnegative. Thus |u−x| ≤ B_i/b_i ≤ C. This works for every positive value at x ≥ 1, without any sign requirement on lower coefficients, any monotonicity assumption, or removal of small x. Nonpositive values are not eligible prime observations.

For a positive prime observation p ≤ N with x=a^j t, the bound gives x ≤ C + (N/b_i)^(1/d_i) ≤ N+C, since b_i is a positive integer. Consequently t ≤ N+C and j ≤ H = floor(log_a(N+C)), an exact integer bound found by repeated multiplication. If K is any fixed nonnegative integer with a^K ≥ C+1 then H ≤ floor(log_a N)+K.

## 2. The aggregate identity and its size

Choose one witnessing pair (i,j) for each distinct prime in a represented N, and assign all occurrences of that prime to that pair. Duplicate observations just give other possible assignments. Write e_ij for resulting multiplicities, M_i = ∑_j e_ij, D = ∑_i d_i M_i, J = ∑_{i,j} d_i j e_ij. Then 1 ≤ ∑_i M_i = Ω(N) ≤ L and 1 ≤ D ≤ L max_i d_i. The quantity

    R = ( N / [ a^J ∏_i b_i^M_i ] )^(1/D)

is the weighted geometric mean of the positive numbers (P_i(a^j t)/b_i)^(1/d_i) / a^j, with weights d_i e_ij. Each lies within C/a^j of t by §1. A positive weighted geometric mean is between the smallest and largest input, so |R−t| ≤ C. No lower endpoint of the interval t±C needs to be positive for this last inference.

There are O(L^s) choices of (M_1,…,M_s). The elementary bound J ≤ D H already gives O(L²) choices of J. A linear bound is useful: choose fixed K_1 ≥ 1 such that a^K_1 ≥ 2C+2. If j ≥ K_1 then x ≥ 2C+2, so u ≥ x−C ≥ x/2 ≥ a^j/2. Therefore p = b_i u^d_i ≥ (a^j/2)^d_i, whence d_i j ≤ log_2 p + d_i, since a≥2. If j<K_1 then d_i j ≤ (max_i d_i) K_1. Summing these bounds over occurrences yields the integer bound J ≤ (1+K_1 max_i d_i)L. The search over M and J therefore has O(L^(s+1)) summaries. In particular a^J ∏_i b_i^M_i has O(L) bits.

## 3. Exact membership and factorization

For every summary satisfying 1 ≤ ∑_i M_i ≤ L and the bound on J, compute r = floor R by binary search on the integers 0,…,N. The comparison is exact: v ≤ R if and only if v^D a^J ∏_i b_i^M_i ≤ N. For every summary the endpoint N is valid because the denominator is an integer at least 1. For a true summary, r−C ≤ t ≤ r+C since t and C are integers. Test those integer candidates for t in [1,N+C].

For a fixed t, evaluate every P_i(a^j t) with 0 ≤ j ≤ H. Discard values outside [2,N], and retain only actual prime divisors of N, using exact division and deterministic polynomial-time primality testing. Deduplicate values before counting their multiplicities by repeated division into the original N. Accept and output this factorization if the remaining cofactor is 1. This test proves that the given t accounts for all prime divisors; it does not require the summary that suggested it to be correct. Conversely every promised N admits at least one true summary, and the corresponding t is tested and succeeds. When no t succeeds the input is not a member. This covers primes, powers, off-promise composites, all repeated labels, and nonmonotone polynomial values at small x.

The search has polynomially many summaries, O(L) comparisons per exact root, and at most 2C+1 trial values of t per summary. The powers v^D in the comparisons have O(L²) bits even without early cutoff. Each t and a^j with j ≤ H has O(L) bits; each evaluation uses fixed degree and O(L)-bit integers. There are s(H+1)=O(L) values per t. There are at most L exact divisions to determine the positive multiplicities, besides the tests for membership and primality. This proves a uniform bit-polynomial cost for the fixed data and invokes no oracle, randomization, modular small-root routine, or other factorization routine.

## 4. A single affine orbit and examples

The theorem continues to hold for a fixed finite list in Q[X] with positive rational leading coefficients, if nonintegral outputs are discarded. The root displacement is exactly the same. Choose a fixed integer F ≥ max_i (1,1/b_i). For every positive prime observation, x ≤ F N+C, so use that replacement in the ranges. In the large-j bound for J include the fixed term max_i ceil(log_2(max(1,1/b_i))) in the per-occurrence constant. The aggregate scale is now a rational with numerator and denominator of O(L) bits, and clearing its denominator gives the same exact root comparison. Its denominator is at most F^L, so the upper bound R ≤ F^L N (with O(L) bits) safely brackets every root in the bisection.

In particular, take an integer c with q_{j+1}=a q_j+c. If (a−1)q_0+c>0, then q_j=P(a^j t) for t=(a−1)q_0+c and P(X)=(X−c)/(a−1). Arbitrary missing indices and repeated powers are allowed. If one additionally requires q_0 to occur as the smallest prime in the support, test that P(t) is one of the retained primes. When the smallest observed index was positive, the representation can be re-anchored there because multiplying t by a power of a leaves a positive integer. With c=0 this linear example cannot supply different prime values from one seed. A single fixed affine relation for two prime factors also already gives an elementary quadratic equation and is not a novelty claim.

For example with a=2, t=2, P(X)=X²+X+1 has observations 7 and 73 at indices 0 and 2, with the intervening composite 21. A second observation polynomial Q(X)=X+1 at the same anchor contributes 3 and 17 at indices 0 and 3. These fixed examples illustrate missing indices, more than one degree, and repeated powers if used with multiplicity; they imply no conjecture about infinitely many simultaneous prime polynomial values.
