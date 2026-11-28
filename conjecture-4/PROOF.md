# An obstruction and a prime-pair law for ASS Conjecture 4

## 1. Exact assertion

In Agrawal–Saxena–Srivastava, MFCS 2016, §6, printed p. 6:12, let n=pn' be odd, p a prime smaller than the largest prime factor q of n, and μ=Ω(n) count prime factors with multiplicity. A supplied nondegenerate integral dependency f(p,n')=0 has degree at most d and coefficient magnitudes at most n^d (the example below also obeys the stricter inequality). Their definition of nondegenerate allows any polynomial having a nonzero coefficient on a monomial X^uY^v with u≠v. Conjecture 4 asks for a prime r in
```
R(d,μ) = {r prime : 7 μ d ≤ r ≤ 10 μ d log(d+1)}
```
with three properties:
```
ord_r(q)=r−1,     e=log_(q,r) p < r/(2d),     f(q^e,n/q^e)≠0.
```
In §2 the discrete log e is the unique representative in {0,…,r−2} when q is primitive and p is a unit modulo r. The last evaluation is over Q. We use natural logs in the numerical and asymptotic statements; the counterexample applies to any fixed finite interval of auxiliary primes in r>4.

## 2. Counterexamples with every candidate q-primitive

Fix μ≥2 and d≥1. For each r∈R(d,μ), choose a generator g_r of the cyclic group (Z/rZ)^×. By the Chinese remainder theorem, there are two coprime residue classes modulo the product of these primes requiring
```
q ≡ g_r (mod r),           p ≡ g_r^(−1) (mod r)         for every r.
```
Each class contains arbitrarily large primes by Dirichlet's theorem. Choose odd primes p<q in these classes, both larger than every r. If the auxiliary set is empty, there is no candidate to begin with and take any distinct odd primes p<q.

Set
```
n=p^(μ−1)q,     n'=p^(μ−2)q,     f_(p,q)(X,Y)=X^d+Y−(p^d+n').
```
Then p<q is a prime divisor smaller than the largest one, n is odd, Ω(n)=μ, and f_(p,q)(p,n')=0. The polynomial is nondegenerate and has degree exactly d. Since n'>=5 and p>=3, p^d≤n^d/5 and n'≤n^d/3, so every coefficient has magnitude <n^d. These are supplied dependencies for counterexamples, not suggestions for finding any factor.

At each candidate r the first condition holds, while e=r−2 by the inverse residue and the canonical log range. Since r≥14>4 and d≥1, r−2>r/2≥r/(2d). Thus the second condition fails at every candidate even though all first conditions hold. There are infinitely many choices of p and q. This disproves the stated assertion, without any assumption about Artin's conjecture.

## 3. The fixed-parameter prime-pair law

Fix μ≥2 and d≥max(2,μ−1). Choose p uniformly from primes in (X,2X] and q independently uniformly from primes in (2X,4X]. Associate **to each pair its own dependency** f_(p,q) from §2. For all sufficiently large X every p and q is a unit at each candidate r. Let C_(d,μ,X) count candidate primes satisfying all three conditions.

For the third condition, put g(x)=x^d+n/x and use f_(p,q)(x,n/x)=g(x)−g(p). If e≥1 then x=q^e≥q>p and
```
g(x)−g(p)=(x−p)(∑_{i=0}^{d−1} x^(d−1−i) p^i − n/(xp)) > 0:
```
the sum is strictly greater than p^(d−1)≥p^(μ−2), whereas n/(xp)≤p^(μ−2). If e=0, equality is possible only when
```
p^(μ−2)q = 1+p+⋯+p^(d−1).
```
For μ≥3 the right side is 1 modulo p whereas the left side is divisible by p. For μ=2,d=2 the equation forces q=p+1, impossible for odd primes. For μ=2,d≥3 it forces q≥p²>4X once X>4. Thus the third condition adds no restriction in the specified boxes for all sufficiently large X.

Hold d and μ fixed. The product M of candidate primes is fixed. The prime number theorem in arithmetic progressions yields asymptotic uniformity over (Z/MZ)^× for each prime box separately, by subtracting counts at its two endpoints. The two residue vectors are therefore jointly asymptotically uniform and independent. CRT decomposes this limiting law independently across r. At one r, exactly φ(r−1) of the r−1 units are primitive, and for any such q its powers biject the exponents 0,…,r−2 onto all units. Exactly h_r=ceil(r/(2d)) such exponents satisfy the strict inequality, including e=0. Thus as X→∞ the entire law of C_(d,μ,X) converges to a sum of independent Bernoulli variables, with respective probabilities
```
b_r = φ(r−1) ceil(r/(2d)) / (r−1)^2.
```
In particular the limiting failure proportion is exactly ∏_{r∈R(d,μ)}(1−b_r), which is positive. The conclusion does not assume a fixed dependency shared across prime pairs. An empty product is interpreted as 1.

## 4. Large degree after the prime-pair limit

Let \(A=\prod_{\ell\,\mathrm{prime}}(1-1/(\ell(\ell-1)))\) be Artin's constant. The classical unconditional mean is
```
(1/π(Y))∑_{r≤Y prime} φ(r−1)/(r−1) → A.
```
For completeness, by Möbius inversion the numerator is ∑_{m≤Y} μ_M(m) π(Y;m,1)/m, with μ_M the Möbius function. For m≤T fixed, the normalized limit is ∑_{m≤T} μ_M(m)/(m φ(m)) by the prime number theorem in fixed progressions. For T<m≤sqrt(Y), Brun–Titchmarsh bounds the absolute normalized tail by a constant times ∑_{m>T}|μ_M(m)|/(m φ(m)); this converges by its absolute Euler product since ∑_ℓ 1/(ℓ(ℓ−1))<∞. For m>sqrt(Y) use π(Y;m,1)≤Y/m, since a positive prime 1 modulo m is 1+km with k≥1; the tail is then O(sqrt(Y)) before normalization. Let T→∞. The signed Euler product is precisely A. This computation is an average over the generator fraction of the varying groups, not an asymptotic about one prescribed generator over primes.

Now let d→∞ with μ fixed, **after** the X→∞ limit. Write Y=10μd log(d+1). The prime number theorem gives π(Y)∼10μd, whereas π(7μd)=o(d). Therefore
```
∑_{r∈R(d,μ)} φ(r−1)/(r−1) ∼ 10 μ A d.
```
The exact ceiling gives h_r/(r−1)=1/(2d)+O(1/r). Its total error over r in the interval is o(1). For example, split at d sqrt(log d): the primes below the split contribute at most O(d/sqrt(log d)) times O(1/d) by the prime number theorem bound; those above contribute O(d) times O(1/(d sqrt(log d))). Hence ∑_r b_r→5μ A and max_r b_r=O_μ(1/d). In particular ∑_r b_r²→0.

A Bernoulli(b) law differs from a Poisson(b) law in total variation by b(1−e^(−b))≤b²: the Bernoulli law's excess mass is at 1 alone. Taking independent products, the total variation distance is at most the sum of these distances, and passing to the sum does not increase it. The sum of independent Poisson variables is Poisson of the sum of their means. The limiting fixed-(d,μ) count laws of §3 therefore tend to Poisson(5μ A) as d→∞. In particular
```
lim_{d→∞} lim_{X→∞} Pr(C_(d,μ,X)=0) = exp(−5 μ A) > 0.
```
We do not interchange these limits, nor claim uniformity when the candidate modulus grows with X. Neither the counterexamples nor this count law determines whether any factoring algorithm succeeds on those integers.
