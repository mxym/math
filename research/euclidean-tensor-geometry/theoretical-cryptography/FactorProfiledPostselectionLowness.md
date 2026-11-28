# Robust PP lowness with input-dependent postselection scales

[Miloschewsky–Podder–Rudolph, Lemma 5.8](https://arxiv.org/html/2609.07945v1) prove robust PP lowness when the postselected preparation depends only on the input length. A length-dependent GapP denominator alone is not sufficient for arbitrary PromiseAPP: their Lemma 5.3 uses what may occur away from the promise. Here is a broader sufficient condition that allows input-dependent, exponentially small success probability. It isolates a computationally useful global bound and gives the sharp degree of the real polynomial normalizer in this model. It does not identify P with BQP or prove lowness of unrestricted PromiseAPP.

## 1. Classes and result

A promise problem is a pair of disjoint YES and NO sets; a completion is any total Boolean function agreeing on both. A language in PP robustly using a promise oracle has one polynomial-time probabilistic machine correct with strict majority for every completion, including all responses chosen on the undefined strings. All statements here concern ordinary complexity classes, not a separation relative to an additional oracle.

Define the globally bounded length-denominator model as follows. A witness consists of GapP functions A(x), H(1^n), with H(1^n)>0 and
```
0 ≤ A(x) ≤ H(1^n)                       on every string x of length n.
```
On YES the ratio is at least 2/3 and on NO it is at most 1/3. No gap is required outside the promise. Denote this promise class by G.

For a more flexible certificate format, allow an FP-computable profile i=π(x)∈{1,…,s(n)}, where s is polynomially bounded and FP-computable. There are GapP functions a(x),b(x),H(1^n,i), with every H positive, and a known positive integer polynomially bounded and FP-computable Q(n), such that
```
0 ≤ a(x) ≤ b(x) ≤ H(1^n,π(x))           on every x,
b(x) ≥ H(1^n,π(x))/Q(n)                 on promised x only.
```
Distinguish a(x)/b(x)≥2/3 from ≤1/3 on the promise. In particular b may vanish off the promise. Distinct profiles may have success rates separated by an exponential factor; a single reference H(n) is the case s(n)=1. A quantum postselection computation over an exact Hadamard/Toffoli model has a(x),b(x) as its joint and total postselection numerators after a common power-of-two scaling, so the condition applies to such computations whenever the bounds above are available. The model does not require the postselected state to be independent of x.

The two certificate formats yield the same **promise class**, since the second reduces to the first by a bounded polynomial normalizer and the first is a special case. No strict class containment is claimed relative to any other named model. Furthermore
```
PP^G = PP       with robust completion semantics.
```
The first novelty is the broad witness format, including the promise-only lower bound and many allowed scales; the final robust step follows the strategy of Lemma 5.8 cited above.

## 2. Sharp bounded normalization

For Q≥2 and a real scalar z let
```
y(z) = (Q+1−2Qz)/(Q−1),
C_m(z) = T_m(y(z))/T_m(y(0)),
F_m(r,z) = r(1−C_m(z)^2)/z,
```
where T_m is the Chebyshev polynomial of the first kind. The last expression means a polynomial, including at z=0: the numerator contains a factor z because C_m(0)=1. Its total degree is at most 2m. For 0≤z≤1 we have |C_m(z)|≤1: on [1/Q,1] the argument y is in [−1,1], and on [0,1/Q] it is in [1,y(0)], where T_m is positive and nondecreasing. Therefore
```
0 ≤ F_m(r,z) ≤ 1    on the whole triangle 0≤r≤z≤1,
F_m(0,0) = 0.
```
On z≥1/Q, it underestimates r/z by at most 1/T_m(y(0))². The exact identity arcosh y(0)=2 artanh(Q^(−1/2))≥2/√Q proves
```
0 ≤ r/z − F_m(r,z) ≤ 4 exp(−4m/√Q).
```
Thus degree O(√Q log(1/ε)) suffices for uniform additive ε on the promised part of the triangle, while retaining an exact valid probability on the entire triangle. For instance for ε=2^(−ell), use m=ceil(√Q)(ell+2), computable by integer operations. A proof that inserts a direct inverse of b without controlling what happens at b=0 off the promise would not suffice here.

### Matching lower bound for polynomial normalizers

Suppose a real polynomial P(r,z) of degree d approximates r/z to additive ε<1/2 for all z≥1/Q, 0≤r≤z≤1. The two edge values imply that the univariate polynomial
```
R(z) = 1 − (P(z,z)−P(0,z))
```
has R(0)=1 and |R(z)|≤2ε on [1/Q,1]. The Chebyshev extremal inequality outside an interval gives 1≤2ε T_d((Q+1)/(Q−1)). For reference, it follows by scaling a polynomial that violates the bound to agree with T_d at the outside point; the difference then alternates signs at the d+1 consecutive Chebyshev extrema, giving d roots inside as well as the outside root. For Q≥4, arcosh y(0)=2 artanh(Q^(−1/2))≤3/√Q, so
```
d ≥ (√Q/3) log(1/(2ε)).
```
This matches both parameters for the stated continuous polynomial model (say ε≤1/4); it does not constrain algorithms given circuit descriptions, piecewise or rational normalizers, or finite grids restricted to other inputs. For a constant YES/NO rather than approximation requirement, the same √Q obstruction also follows by applying Markov's inequality to P(z,z)−P(0,z) if P is bounded on the full triangle and separates those two edge points at z=1/Q.

## 3. Lifting the normalizer into GapP

Insert r=a/H, z=b/H for the correct profile. Work with the integer-coefficient polynomial
```
c(z)=(Q−1)^m T_m((Q+1−2Qz)/(Q−1)),
c(0)^2−c(z)^2 = ∑_(j=1)^(2m) c_j z^j.
```
Its coefficients and c(0)>0 have polynomial bit length when Q,m are polynomially bounded, by the Chebyshev recurrence. The normalized value is exactly
```
 [∑_(j=1)^(2m) c_j a(x) b(x)^(j−1) H^(2m−j)]
 ------------------------------------------------- .
                 c(0)^2 H^(2m)
```
Each term and their FP-indexed sum is GapP, by closure under signed FP multipliers, polynomial products and sums. Denominator factors need not be computable in FP. The globally valid range follows from the first part of Section 2 regardless of the input profile, including when b=0. Replace the denominator by c(0)^2 times the product of all H(1^n,i)^{2m}, multiplying the numerator by every factor except the profile assigned by π(x). This is a positive common length-denominator, still GapP, because the omitted index is computed in FP.

Choose ε=1/16 in the filter. The YES ratio is at least 2/3−1/16>1/2 and the NO ratio is at most 1/3, with fixed separation on each side of 1/2. A fixed odd majority polynomial in this probability maps the two ranges into [2/3,1] and [0,1/3], respectively, and maps the full interval [0,1] into itself. The expansion in numerator and complement numerator is again GapP with a length-dependent denominator. Thus the problem belongs to G under the exact global-boundedness convention.

## 4. Robust PP lowness

We include the reduction to specify its off-promise assumptions. Fix a PP machine using an oracle problem in G whose answer is correct under every completion. It has a signed nondeterministic sum g^O(x) with polynomially many branch bits, simulating the probabilistic machine after seeing its coins. Replacing its gap by 2g^O−1 if necessary ensures the sum is at least 1 on YES and at most −1 on NO for every completion. Choose a common polynomial integer bound T on its running time, the maximum absolute gap's log₂, the number of queries, and the query lengths (increasing T by a constant as needed).

Amplify the G probability p(q)=A(q)/H(1^|q|) by an odd majority of O(T) independent bits to promise error at most 2^(−3T−5). The amplified probability remains globally in [0,1] and is a GapP numerator divided by a positive GapP length-dependent denominator which is a power of H. As the current input x is fixed, homogenize this denominator by multiplying over all lengths ≤T. Call the resulting common positive denominator D(x), and write the numerator at query q as A_x(q).

Independently assign each potential query string of length ≤T a random answer with success bit probability A_x(q)/D(x). This is a distribution over total answer tables, so repeated occurrences of a string agree. The number of possible strings is at most 2^(T+1); with probability at least 1−2^(−2T−4) the table agrees with the promise on every potentially queryable string. On that event it extends to a completion; the robust decision has signed gap at least 1 in magnitude on the correct side. An arbitrary incorrect table contributes absolute gap at most 2^T. Hence the expectation of the signed gap has the correct strict sign.

Finally this expected gap, after multiplication by D(x)^T, is a GapP function. Sum over random branch bits and guesses for the answers, deterministically simulating the machine and checking consistency of repeated answers. For each distinct answered query use factor A_x(q) or D(x)−A_x(q) according to its guessed bit. If the branch has l distinct queries, multiply by D(x)^(T−l) to clear the denominator; unused answer-guess slots can be required to be zero so there is no extra multiplicity. The product is signed by the machine's output and summed over polynomial-length guess strings. This uses only GapP closure, no exponential-size table construction. The strict sign test is PP. The reverse containment ignores the promise oracle.

The global cap on the numerator/denominator, not a guarantee of any off-promise gap, legitimizes the Bernoulli table argument. The stronger variable-scale condition above is sufficient because the polynomial normalizer produces that cap even when b vanishes. If a/b is known to be a probability only on the promise and can violate both bounds elsewhere, the same proof need not work.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_profiled_postselection.py
```
Finite exact checks replay the normalization and integer lift, profile homogenization, amplified probabilities and a small adaptive/repeated-query tree. The uniform GapP closure and Chebyshev estimates are proved above.
