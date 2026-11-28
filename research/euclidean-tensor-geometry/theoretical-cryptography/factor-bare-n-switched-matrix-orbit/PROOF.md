# Polynomially many integer word states around an expanding line

## 1. Fixed public model

Fix a dimension d, a nonempty alphabet of r integer d-by-d matrices A_g, an integer row ℓ, a fixed nonnegative integer c, and a nonempty list P_i ∈ Z[X] (i=1,…,s) of nonconstant polynomials. Write d_i and b_i>0 for their degrees and leading coefficients. All these data are independent of the input.

Use a fixed embedded real number field K, given by a primitive-element minimal polynomial and an isolating rational interval for its real embedding. Fix a column w and a row λ over K such that w_1=1, ℓw=1 and λw=1. For each generator assume
```
A_g w=α_g w,     λ A_g=α_g λ,     α_g∈K, α_g>1.
```
Thus Π=wλ is a projection and U=ker λ is invariant. Assume for fixed integer constants C>=1, k>=0 that every word of length m satisfies
```
||A_word u||_∞ ≤ C(1+m)^k ||u||_∞      (u∈U).
```
The empty word is allowed. Products use the action order: the last action is the leftmost matrix. This is an absolute bound on the transverse product, not merely smallness after division by its expanding scalar. A finite sufficient certificate for the bound is given in §5. The theorem does not ask the input to include a growth test or a matrix family.

For N>=2 of binary length L, call an integer vector v eligible if the integer t=v_1 is positive, ||v−tw||_∞≤L^c, and the real spectral coordinate τ=λv is at least 1. These coordinates are not interchangeable: τ need not be an integer, and v−tw need not belong to U. For an eligible v and word z put x_z=ℓ A_z v. A prime observation is p=P_i(x_z) with x_z≥1 and p a positive prime. The promise class consists of all N for which every prime divisor is a prime observation for one common eligible v. No word, prime, type, exponent, factorization, or part of v is supplied.

**Theorem.** There is a deterministic polynomial-bit-time algorithm in L for recognizing this class and returning the full prime-power factorization on membership, with no fixed bound on support or multiplicity. More generally, for any given eligible v of O(L) bits per coordinate, all its reachable exact states through depth O(L) can be listed in polynomial bit time, including all differences from word order, without listing the words.

## 2. One-dimensional aggregate from N

Let B=L^c. For eligible v, |τ−t|≤||λ||_1 B and ||(I−Π)v||_∞≤C_0 B for a fixed integer C_0 which bounds the norm of I−Π, since (I−Π)w=0. For the count vector ν(z) and a_z=∏_g α_g^ν_g(z), we have A_z Π=a_z Π. Hence
```
x_z = a_z τ + ε_z,             |ε_z| ≤ C_1 B (1+m)^k
```
for fixed C_1 and m=|z|. Put η=min_g α_g>1.

For x≥1 and p=P_i(x)>0 the positive real root u=(p/b_i)^(1/d_i) satisfies |u−x|≤C_2, with C_2=max_i ceil[(∑_{h<d_i}|[X^h]P_i|)/b_i]. Indeed the absolute difference of the d_i-th powers is at most C_2 x^(d_i−1), while the geometric sum in the difference-of-powers formula contains x^(d_i−1) and nonnegative terms. When p≤N this also gives x≤N+C_2.

All words realizing a prime divisor of N have m≤H=h L for a fixed integer h. To see this, when m≥L the absolute observation error is at most C_1(1+m)^(k+c). Choose fixed m_0 so that this is at most η^m/2 for m≥m_0. A fixed effective choice exists: choose rational 1<η_0<η in the given embedding, and beyond a fixed threshold the ratio of successive terms (1+m)^(k+c)/η_0^m is bounded above by a rational less than one; continue until the inequality holds and then it persists. For m≥max(L,m_0) we obtain x_z≥a_z/2, so η^m≤2(N+C_2). Choose h≥m_0+1 with η_0^h>4(1+C_2); then m>h L would contradict that inequality, using N<2^L. This bound does not require monotonicity of observations along any word.

For any prime observation with x_z≥1, the normalized root satisfies
```
|u/a_z − τ| ≤ [C_2 + C_1 B(1+m)^k]/η^m ≤ C_3 B
```
for a fixed integer C_3. The last supremum is finite and can be bounded by the same elementary ratio test. Each normalized root is positive.

For each prime divisor in a valid representation, choose one pair (i,z), including if several labels yield the same prime; use its actual multiplicity e. Write M_i for the total multiplicity of type i, D=∑_i d_i M_i, and J_g=∑ d_i e ν_g(z), summing over those chosen observations. The number
```
R = (N / [ ∏_i b_i^M_i · ∏_g α_g^J_g ])^(1/D)
```
is the weighted geometric mean of the normalized roots, with weights d_i e. Therefore |R−τ|≤C_3 B. The unknown M_i are between 0 and L with 1≤∑M_i≤L, and each J_g≤DH=O(L²). Enumerating just these vectors takes O(L^(s+2r)) possibilities, with repetitions harmless. No ordering of any word is guessed at this stage.

## 3. Exact comparison and the integer initial-vector box

Each trial scale S=∏ b_i^M_i ∏ α_g^J_g lies in K, is positive and at least 1. Calculate j_0=floor R by comparisons S q^D≤N and integer bisection in [0,N]. All computations involving the fixed field are exact. To spell out their bit bound, express field elements in a fixed power basis, using a fixed multiplication table. A common fixed denominator for the constants' coefficients and for the table shows that a product of n fixed elements has a representation with numerator and denominator bit size O(n+1), by successive multiplication. The coefficient growth at each multiplication by a fixed element is bounded by a fixed linear operator, after clearing its fixed denominators. Thus S has O(L²) bits per coordinate. Including q^D gives O(L²)-bit rational coordinates, and additions with the fixed factors below preserve polynomial size. Zero is tested by coefficient equality.

For a nonzero field element written f(θ)/b with f∈Z[X] of degree less than [K:Q] and coefficient/binary denominator bit size T, the modulus of the value in the designated embedding is at least 2^(−O(T+1)). Indeed the resultant of the fixed integer minimal polynomial of θ with f is a nonzero integer and is its leading coefficient to a fixed power times the product of f evaluated at its conjugates. All other conjugate values are at most 2^(O(T+1)), hence the claimed bound after dividing by b. This reasoning also applies if the chosen primitive element is not integral. The sign follows by refining the isolating interval of the simple real root to O(T+1) bits and evaluating with rational error bounds; the derivative of f on the fixed interval is at most 2^(O(T+1)). Bisection makes O(T+1) steps in the fixed interval and exact comparisons of the fixed minimal polynomial choose the root side. For the rational field the comparisons are ordinary rational ones. Thus the sign cost is polynomial in L and ties including exact algebraic integers are handled correctly.

For a true summary,
```
||v−j_0 w||_∞ ≤ ||(I−Π)v||_∞ + |τ−j_0| ||w||_∞ ≤ C_4 B
```
for fixed integer C_4. In each coordinate use `floor(j_0 w_h)` and a fixed integer margin C_4 B+1; calculate floors by integer bisection with exact sign, within a fixed constant times N range. Enumerate the Cartesian product of the resulting integer intervals, at most O(B^d) vectors per summary, and enforce eligibility using exact comparisons in K. Each candidate coordinate is O(L) bits. No assertion is made that τw or an element of U has integer coordinates. It is the full vector that is integral.

## 4. Counting exact states instead of words

For an eligible v, fix the word length m≤H and count vector ν. Every state A_z v with that ν is an **integer** vector in the box centered at (∏ α_g^ν_g)τw with sup radius C C_0 B (1+m)^k. Each real interval of length 2R contains at most floor(2R)+1 integers, regardless of where its center lies. Thus the number of states in one count fiber is O((B(1+m)^k+1)^d). There are O((H+1)^r) possible count vectors across all lengths through H. This proves a polynomial bound in L independent of the exponentially large absolute magnitudes of the centers. Similarly, applying the argument to all coordinate columns shows at most O((1+m)^(k d²)) distinct full product matrices per fixed count vector, centered at (∏ α_g^ν_g)Π, with no hypothesis directly on the number of semigroup elements.

To list the states, start with (0,v) and apply each A_g by left multiplication to every stored state, incrementing its count coordinate. Deduplicate pairs (ν,A_z v) using exact integer equality. This is an exact layered search, not an approximation after grouping counts: equal states with the same count have exactly the same possible continuations, and different states in one count fiber are retained. Induction on word length gives the whole list through H. Integers stay O(L) bits, since both v and every length-H integer product have that bound under multiplication by a fixed finite list. Each transition, comparison and storage operation is polynomial in L. Together with the count bound this makes the total search over summaries, candidate anchors and states polynomial in L.

For each candidate v evaluate all fixed P_i on those observations x≥1. Retain only prime divisors of N by exact division and a deterministic polynomial-time primality test. Deduplicate and remove their full multiplicities. Accept only if their powers multiply back to N. This proves membership and returns the unique complete factorization, irrespective of which summary produced a successful v. Conversely a true summary produces an eligible v whose realized prime divisors occur among the listed states by the word-length bound, so it succeeds. The proof invokes neither a factorization oracle nor approximations to any factor supplied as input.

## 5. A finite certificate; an infinite noncommuting example

One sufficient finite certificate for the standing transverse bound is a fixed basis over K with an invariant direct split of U into two blocks. The first block has generator sup-operator norms at most 1 in those coordinates. On the second, each generator is I+T_g with T_g lowering a common finite flag by one step. For a flag U_0 ⊇ U_1 ⊇ … ⊇ U_(k+1)=0 with T_g U_j ⊆ U_(j+1), every product of k+1 lowering maps vanishes. If each ||T_g|| is bounded by D_0, expansion in position order bounds the product by ∑_{j=0}^k binom(m,j)D_0^j without commuting any factors. Change of basis gives the stipulated ambient bound. The basis, invariance, norms and flag conditions use fixed exact field computations. This certificate is not necessary; the theorem applies to any fixed matrices with a proved bound.

For a concrete case let F=((1,1),(1,0)) and φ=(1+√5)/2. Take the two matrices F⊕(I+2E_12) and F²⊕(I+E_23), with the lower blocks of size 3. They have common expanding line w=(1,φ−1,0,0,0), eigenvalues φ and φ², and common invariant transverse space consisting of the other Fibonacci eigenspace plus the 3-dimensional lower block. The first of those blocks is contractive and the other is unitriangular with nilpotence degree three in its strictly upper triangular part. They are noncommuting and generate an infinite transverse semigroup. Observe the sum of first upper and first lower coordinates. Let v=(3,2,−2,0,1), c=1 and N=3²·11·13. The coordinate tube holds because |2−3(φ−1)|<1, the largest other displacement is 2, and L≥2; τ=(2+3φ)/(2φ−1)>1. For the polynomial P(X)=X, the first matrix alone gives 3, and the two matrix products in opposite orders give 13 and 11 respectively. Thus both opposite-order states with the same count vector are observable as distinct genuine primes. The first lower coordinate changes by twice an ordered-pair statistic, which can grow without bound as words get longer. This finite fixture is not a claim of infinitely many prime observations.

## 6. Why a relative spectral gap alone does not give compression

Take two integer 3-by-3 matrices acting by 3 on the first coordinate, and respectively (x,y)↦(2x,y) and (x,y)↦(2x+y,y) on the transverse coordinates. On the transverse block the norm of any length-m product is O(2^m), so its ratio to 3^m decreases exponentially. Start from v=(1,0,1) and observe the first plus the second coordinate. After m steps the resulting x is exactly the binary numeral of the action word read from first applied to last, with y=1. The binom(m,floor(m/2)) different words with balanced fixed counts of the two letters produce that many different integer states, and the same number of observations. Thus even with a uniform expansion-rate gap, count fibers can be exponential if the absolute polynomial transverse bound is removed. This is a counterexample to this state-compression inference only, not a complexity lower bound for factoring or a claim about how many observed values are prime.
