# Removing leaf factorizations from a prime-cover framework in natural density one

This note gives a conditional result about deterministic bit complexity on binary integers. Its premise is a common cover with a fast prefix-product evaluator; neither is constructed here. The result does not claim unconditional factorization, a bound for every input, or the resolution of a divisor-cover conjecture.

## 1. Shared-list theorem

Fix an integer $X\ge4$, put $n=\lfloor\sqrt X\rfloor$, and let $A_1,\ldots,A_k$ be a fixed ordered list of nonzero integers, $k\ge1$, with $|A_i|\le2^h$ for an integer $h\ge1$. The same list is used for every $2\le N\le X$; it is not selected separately for each $N$. Fix an integer $2\le B\le n$. Assume:

1. Every prime $B<p\le n$ divides at least one $A_i$.
2. For each $2\le N\le X$ and $0\le j\le k$, an available procedure returns the exact residue of $P_j=\prod_{i\le j}A_i$ modulo $N$, with $P_0=1$.

No factorizations of $A_i$ are supplied. No prefix product is expanded as an integer. The procedure only needs to evaluate prefixes modulo the original input $N$, never an arbitrary interval or the changing residual modulus.

**Theorem.** There is a deterministic partial procedure that returns the full prime factorization or reports unknown. The factorizations it returns are correct. Covering primes larger than $n$ is not required. For each covered prime $p>B$ let
$$
\ell(p)=\min\{i:p\mid A_i\}.
$$
Under the two assumptions, the procedure reports unknown precisely for the inputs divisible by two distinct primes $p,q>B$ with the same finite label $\ell(p)=\ell(q)$. In particular, with $E_X$ the set of such exceptional inputs,
$$
 \frac{|E_X|}{X}\ \le\
 \frac{\max(0,\lfloor h/\log_2 B\rfloor-1)}{2B}
 \sum_{B<p\le X}\frac1p\
 \le\ \frac{h\log X}{2B\log_2 B},
 \tag{1}
$$
where $\log X$ in the last expression is natural. Repeated prime factors do not contribute to $E_X$ merely by being repeated.

Write $L=\lceil\log_2(X+1)\rceil$ and let $W$ be a uniform upper bound on the bit cost of one prefix evaluation. There are $O(L(1+\log_2 k))$ prefix calls. Apart from list preparation, a total bound in bit operations is
$$
 O\!\left(L(1+\log_2 k)\big[W+\operatorname{poly}(L+\log_2(2k))\big]\right)
 + L^{O(1)}(1+\sqrt B).
 \tag{2}
$$
Any uniform construction cost for the evaluation data is additional. The dependence on $B$ here is on its numerical value, not on its bit length.

## 2. Readout and exact exceptional condition

Remove all prime factors at most $B$ with their full multiplicities; keep the original input modulus $N$ for prefix evaluations. Let $M$ be the remaining positive integer. If $M=1$ or is prime, no further prefix calculation is needed. Otherwise $M$ has a prime divisor at most $\lfloor\sqrt M\rfloor\le n$, and that prime exceeds $B$. Consequently, at least one prefix has gcd greater than one with $M$.

Since $M\mid N$, reducing a prefix product modulo $N$ does not change its gcd with $M$. The test $\gcd(P_j,M)>1$ is monotone in $j$. It therefore identifies the least such $j$ by binary search in $O(1+\log_2 k)$ prefix evaluations. At this least index, $\gcd(P_{j-1},M)=1$. Thus
$$
 g=\gcd(P_j,M)=\gcd(A_j,M)>1 .
$$
We never need to evaluate $A_j$ separately. Among the distinct prime factors of $M$, the ones dividing $g$ are exactly those with label $j$: a smaller label would contradict minimality, and a larger or nonexistent label excludes divisibility by $A_j$. In particular, the full multiplicity of a prime in $M$ need not be present in $g$.

If $g$ is a power of a prime, the base prime is thereby found, and we remove its entire prime power from $M$ by exact division. Checking whether $g$ is a prime power, including a prime itself, takes deterministic bit-polynomial time: test the exponents $1,\ldots,\lfloor\log_2 g\rfloor$ by exact integer roots and test any possible base for primality. This also handles a residual $M$ that itself happens to be a prime power. If $g$ has two distinct prime factors, return unknown rather than factoring the leaf. One can check a successful output using deterministic primality tests and multiplication back to $N$.

If the labelled primes dividing the initial rough remainder have distinct labels, every selected $g$ has exactly one distinct prime divisor. When a composite remains, a new label is always available by coverage. If instead two primes have the same finite label, neither of them can be removed before their common label is the least available one. Removing other primes does not change these labels. Both primes are then still present and the test reports unknown (or encounters another colliding label earlier). The presence of both primes precludes an early prime termination. This proves both directions of the exceptional condition. Unlabelled primes are harmless: each such prime factor exceeds $n$, and two factors exceeding $n$ cannot occur in a number at most $X$.

## 3. Uniform count and bit cost

For each label $i$, let $C_i=\{p:B<p\le X,\ \ell(p)=i\}$. These sets are disjoint, whether or not a prime divides multiple list terms. The product of the distinct primes in $C_i$ divides $|A_i|$, so $|C_i|\le\kappa=\lfloor h/\log_2 B\rfloor$. This applies to arbitrary signs, repeated terms and unit terms, but not to a zero term. Every failure is therefore contained in a union of divisibility events $pq\mid N$ with $p,q$ in the same $C_i$. The number of positive integers at most $X$ divisible by $pq$ is $\lfloor X/(pq)\rfloor$, including zero when $pq>X$. For each pair sum,
$$
 \sum_{\{p,q\}\subset C_i}\frac1{pq}
 =\frac12\sum_{p\in C_i}\frac1p
           \sum_{q\in C_i\setminus\{p\}}\frac1q
 \le \frac{\max(0,\kappa-1)}{2B}\sum_{p\in C_i}\frac1p.
$$
Summing over the disjoint classes and bounding the reciprocal sum by the ordinary harmonic sum establishes (1). There is no independence assumption and no requirement that the order be random. In the opposite direction, without removing small factors, a fixed shared leaf containing two fixed small primes as their first occurrence can cause failure on a positive density of inputs. The density estimate concerns this procedure, not an impossibility for other methods of reading a leaf.

For the small-prime stage, [Bostan–Gaudry–Schost (2007), Lemma 13](https://specfun.inria.fr/bostan/publications/BoGaSc07.pdf) gives a deterministic prime-divisor cutoff test for $b<M$ in bit time
$$
 O\!\left(\mathsf M_{\rm int}(\sqrt b\log_2 M)+
       \log_2 b\,\mathsf M_{\rm int}(\log_2 M)\log_2\log_2 M\right).
$$
Here $\mathsf M_{\rm int}$ is the cost of multiplying integers of the indicated bit length. Apply it with $b=\min(B,M-1)$ as long as a factor may remain, allowing at most $O(L)$ calls and exact divisions. Terminal small cases are direct. This costs $L^{O(1)}(1+\sqrt B)$. This note uses the published cutoff theorem, not a new method for long factorial products. Each subsequent iteration removes one distinct prime or reports unknown, so there are at most $L$ iterations. Prefix indices are stored in $O(1+\log_2 k)$ bits; residues and residuals are $O(L)$ bits. Gcd, integer-root tests, exact division, and [deterministic primality](https://annals.math.princeton.edu/2004/160-2/p12) have bit-polynomial cost at those argument lengths. Counting these operations and all index searches gives (2).

## 4. What changes in the Umans–Wang framework

[Umans–Wang, arXiv:2511.10851v1, Theorem 5.2 and Section 5.1](https://arxiv.org/pdf/2511.10851v1) first split the input into divisors supported on individual leaves of a list. They analyze a **worst-case** factorization algorithm given its interval-products and leaf-factorization procedures. Their full prime coverage is obtained in the larger framework from an all-integers divisor property. In their Theorem 5.5 they use a strengthened, prefactored conjecture to get the corresponding worst-case time bound.

At the alternate objective of density-one success, one can keep the prefix part of the same interface, drop the individual leaf-factorization procedure, and ask only for small-prime coverage. The first-hit choice and the height cap, not a generic factorization of a leaf, are what replace the deleted step. This is a weakening of the interface for a weaker output guarantee, not a proof of the original worst-case result. In particular, it does not require a list element divisible by the product of any two prescribed primes. This differs from the project's [arithmetic-progression covering bound](many-progression-divisor-covers/PROOF.md), which concerns all-divisor coverage by a restricted geometric form and is an obstruction, not this readout.

To make the density statement precise, for each input length $L$ take $X_L=2^L-1$, $n_L=\lfloor\sqrt{X_L}\rfloor$, and a common list with known height bound $h_L$. Take
$$
 B_L=\min(n_L,\max(2,\lceil h_L L^2\rceil)).
$$
If $B_L=n_L$, the small-prime cutoff suffices on the whole band. Otherwise (1) gives $O(X_L/L)$ exceptions on the full range up to $X_L$ for this list, hence also on the length-$L$ band. The extraction time after construction is (2) with $B=B_L$. For example, suppose for **every sufficiently large length** the list cover and deterministic prefix evaluator are available by a uniform construction costing $n_L^{\gamma+o(1)}$ bit operations, each prefix has cost $n_L^{\gamma+o(1)}$, $\log k$ is polynomial in $L$, and $h_L\le n_L^{\alpha+o(1)}$ with $0\le\alpha\le\gamma$. Then (2) has size $n_L^{\gamma+o(1)}=N^{\gamma/2+o(1)}$ on that band: the cutoff costs at most $n_L^{\alpha/2+o(1)}$. In particular, under these explicit uniform premises the exponent $\gamma=\max(\alpha,\beta)$ in the published framework can be retained without its leaf-factorization premise on a density-one set. The output remains unknown on its exceptional set.

The union of exceptional integers has natural density zero under the all-sufficiently-large-length hypothesis. Indeed, if $2^{L-1}\le X<2^L$, summing $O(2^j/j)$ over all length bands $j\le L$ gives $O(X/\log X)$; initial finite bands do not matter. If suitable data exist only on an unbounded subsequence of scales, the finite-band assertion holds where those data are available; a conclusion about every length or natural density does not follow from that subsequence alone. An existential short list is not a uniform algorithm for making or evaluating it. No such new evaluator is provided by this theorem.

## 5. Scope checks

The proof was checked with 28 fixed small lists at $X=2500$, varying the cutoff and including overlapping prime supports, non-squarefree terms, some covered primes above $\lfloor\sqrt X\rfloor$, and terms equal to one. It compared directly known small prime factorizations with the predicted failure condition on 69,972 list–integer pairs. The 2,855 failures were exactly the colliding-label pairs of data and integers. In 2,482 successful removal steps the selected gcd carried smaller exponent than the full multiplicity stripped, exercising the difference between finding a prime base and finding its full valuation at a prefix. These finite checks do not supply a fast large-scale evaluator, a proof by samples, or measurements on any external integers. The argument is entirely the exact finite rule and count above.
