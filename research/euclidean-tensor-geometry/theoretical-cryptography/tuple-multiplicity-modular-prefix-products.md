# Exact modular prefix products of difference lists with repeated progression representations

This is a deterministic algorithm for a supplied arithmetic representation, not a construction of prime covers or an unconditional factoring algorithm. It concerns finite arithmetic progressions and exact arithmetic in an arbitrary residue ring.

## 1. Statement

There are two boxes of index tuples, each with at least one coordinate. Their coordinates specify finite arithmetic progressions, all given by a binary starting term $a_i$, signed step $b_i$, and positive length $l_i$. A tuple gives the integer sum of its chosen progression terms. Let $S,T$ be the sets of represented integer sums of the two boxes. The maps from tuples to sums need not be injective. Order the pairs of tuples lexicographically, with the coordinates of the $T$ tuple first, and write $A_j=s-t$ for the difference at index $j$. The same integer list is defined for every modulus. A repeated value occurs once per representing pair of tuples; it is not discarded.

Let $D$ be the total number of coordinates, $U$ the encoding length of their descriptors, $\tau=1+\sum_i\lceil\log_2 l_i\rceil$, and $K=|S|+|T|$. For $m\ge2$ in binary, write $\lambda=\lceil\log_2(m+1)\rceil$. The tuple-pair list has length $V=\prod_i l_i$, with $\log_2 V<\tau$.

**Theorem.** Given the descriptors, $m$, and any $0\le J\le V$, the product of the first $J$ differences modulo $m$ is computable deterministically in
$$
 \widetilde O\!\left(U+(D+1)^2(K+1)(\lambda+\tau)^4\right)
 \tag{1}
$$
bit operations. No factorization of $m$ is required. One can replace $K$ in the bound by the sum of the support sizes of the two full boxes **modulo $m$**. In particular the cost does not require enumerating the $V$ pairs, or even all the representing tuples on either side. The assertion permits negative differences, repeated residues, and zero differences. It computes an exact residue, not just the set of primes dividing the product.

## 2. Exact residue multiplicities by an interval sweep

Let $\mu(x)$ be the number of tuples in the processed coordinates that have sum $x\in\mathbb Z/m\mathbb Z$. Store only positive counts and their residue positions; initialize with a single count at $0$. To add one coordinate $a+jb$, $0\le j<l$, start by translating the existing residues by $a$. Let $g=\gcd(b,m)$ and $q=m/g$. If $q=1$, each translated count is multiplied by $l$.

Otherwise in a coset $r\bmod g$ the residues have a reversible coordinate $z\in\mathbb Z/q\mathbb Z$, defined by $x=r+bz\bmod m$. An inverse for $b/g$ modulo $q$ is obtained by the extended Euclidean algorithm because it is coprime to $q$; no unknown ring division is needed. Write $l=Qq+R$ with $0\le R<q$. Each old count $w$ at coordinate $z$ contributes $Qw$ at every coordinate of that coset and one further $w$ at every point in the cyclic interval
$$
 [z,z+R)\pmod q .
$$
Here $R=0$ gives the empty interval. This follows by counting the integers $j<l$ in each residue class modulo $q$.

For each coset, accumulate the common base contribution and weighted endpoints of these intervals, splitting a wrap at $q$. Sort the endpoints and traverse adjacent endpoint intervals. Between endpoints the new count is constant. Enumerate only the intervals where that count is positive, so zero stretches of an enormous coset are not scanned. The number of endpoints is linear in the old support, and time for listing positive counts is linear in the new support, up to sorting and bit operations on the counts and labels. Intermediate and terminal counts have at most $\tau$ bits. The magnitude of accumulated signed endpoint weights is also bounded by total tuple mass. This computes the histogram exactly even if the new coordinate repeats a residue very many times.

For a nonempty box of restricted coordinate intervals, every partial support injects by translation into the final support of that box: fix one choice in each later coordinate. The final support is a subset of the full-box support. Thus no intermediate support size exceeds the full-box support on that side modulo $m$. The same argument works if some restrictions fix a coordinate to one index. All endpoint coordinates and residues have $O(\lambda)$ bits. Each expansion, leaving aside its support size, operates on bit lengths $O(\lambda+\tau)$ after the descriptors are reduced modulo $m$.

## 3. Weighted difference products over a composite residue ring

For one box of pairs, the restrictions on the $S$ and $T$ coordinates are independent. Write $\mu(u)$ and $\nu(v)$ for their residue multiplicities found by the previous computation. The product for this box is
$$
 \prod_{u,v}(u-v)^{\mu(u)\nu(v)}\pmod m ,
 \tag{2}
$$
over positive counts. For binary positions $e,f$, let $U_e$ be the residues at which bit $e$ of $\mu$ is one, and let $V_f$ be the residues at which bit $f$ of $\nu$ is one. Then (2) equals
$$
 \prod_{e,f}
 \left(\prod_{u\in U_e,\,v\in V_f}(u-v)\right)^{2^{e+f}}\pmod m .
 \tag{3}
$$
Indeed, expanding the two binary integers multiplies their place values and yields the exact exponent of every ordered residue pair. This identity holds in the multiplicative monoid, including when a difference is zero or not a unit. Empty bit sets contribute an empty product.

For a bit pair, form the monic polynomial $\prod_{v\in V_f}(Z-v)$ by a product tree, evaluate at $U_e$ by the usual monic remainder tree, and multiply the evaluations. This does not rely on the invertibility of differences between evaluation points. Fast monic division uses a reversed divisor whose constant coefficient is $1$, so formal series inversion by product truncation works over $\mathbb Z/m\mathbb Z$, including at even and non-squarefree moduli. Polynomial multiplications on degree $s$ inputs cost $\widetilde O((s+1)(\lambda+\log(2+s)))$ bit operations: pack bounded representatives using coefficient slots of width $O(\lambda+\log(2+s))$, multiply integers, and reduce the extracted coefficients. The tree operations therefore give a soft-linear cost in the number and bit lengths of the points. No ring-factorization algorithm is used.

There are at most $\tau^2$ bit pairs, and at most $2\tau$ squarings per pair for the power in (3), independent of the *numerical* weights. Forming their point sets by processing all positive counts is also bounded by a factor polynomial in $\tau$ times the support sizes.

## 4. Prefixes and complete cost

Use the mixed radices $l_i$ for the $J$-th tuple, with indices starting at zero. If $0<J<V$, tuples preceding it are a disjoint union of at most $D$ boxes: take the first differing coordinate, fix all preceding coordinates to their boundary digits, take all smaller digits on that coordinate, and leave later coordinates unrestricted. A coordinate with boundary digit zero contributes no box. The case $J=0$ gives an empty product and $J=V$ one full box. Each box begins and ends at explicit coordinate restrictions, so translating its progression starts can be done entirely after reducing the original descriptors.

This union concerns tuples, not represented sums. Thus it partitions the multiplicities correctly even if boxes have common residue labels or common integer output values. Apply (2)–(3) on every retained box and multiply their residues. For time accounting, reading and reducing the starts and steps once costs $\widetilde O(U+D\lambda)$ by fast integer remainder; lengths and indices remain as binary integers of at most $\tau$ bits. Subsequent translations, mixed-radix operations, gcds, and inverses use only the reduced labels or these lengths. There are at most $D$ joint boxes, each with at most $D$ histogram stages, and their supports are bounded as in Section 2. The sorting and sweeps cost $\widetilde O(D^2(K+1)(\lambda+\tau)^2)$, a deliberately generous bound. Each box also uses at most $\tau^2$ product/evaluation trees of size $O(K+1)$ and at most $O(\tau^3)$ squarings. The number of represented sums satisfies $\log_2 K\le \tau+1$; alternatively, the modular support sum is at most $2m$. These observations yield (1), including index and endpoint arithmetic. The result charges the actual descriptor length once, not once per emitted residue.

## 5. Relation to prime covers and prior work

[Umans–Wang, arXiv:2511.10851v1, Lemmas 5.3–5.4 and Appendix A.1–A.2](https://arxiv.org/pdf/2511.10851v1) use modular reduction of progression coordinates and fast pairwise products to evaluate interval products for their cover framework. The enumeration budget in Appendix A.1 identifies the number of representing tuples with $|S|$. The identity is valid for injective presentations, but for a box of sums with repeated representations its two sides can differ exponentially in the number of coordinates. The present claim concerns exact products of the **tuple-ordered** list instead of requiring a fast enumeration in the published distinct-sum order. The modular histogram and bit-plane weighting permit that change without a multiplicity error. The product/remainder tree itself is the standard subroutine used by the source. The interval sweep is specialized to one progression update; no priority is claimed for output-sensitive sumset computation or sparse convolution in general, for which see, e.g., [Bringmann–Nakos](https://arxiv.org/abs/2105.03968).

Suppose a prime cover shared across a bit-length band is given by such boxes, with all integer differences nonzero. Repeating values by using the tuple list does not change what primes are covered; the height of the difference list is unchanged. This exact evaluator can therefore supply the prefix premise of the [first-hit prime-cover theorem](prime-cover-first-hit-density-one.md). Its labels are defined by the fixed tuple order independent of the input integer or its modulus. Actual zero differences are permitted by the evaluation theorem but excluded in this particular application, where zero would invalidate the leaf height argument. A nonzero difference becoming zero *modulo the supplied modulus* is not excluded.

In the customary scale parameter $n$, if descriptor coordinates have $n^{\alpha+o(1)}$ bits in total, $D,\tau=n^{o(1)}$, the integer supports are bounded by $n^{\beta+o(1)}$, and $\lambda=O(\log n)$, the prefix cost is $n^{\max(\alpha,\beta)+o(1)}$. This supplies exact prefix evaluation from the described boxes, including non-injective presentations. It does not construct prime-cover boxes at that scale, show how to obtain them uniformly, or follow from their existence at infinitely many lengths alone. It is not a claim of unconditional factoring, worst-case factoring without auxiliary premises, or a proof of a divisor-cover conjecture. Unlike [exact modular interval sums](modular-interval-sumset-count.md), the cost here is charged to the full residue support and the output is an ordered difference-list product, not a target probability with a different assumed compressibility.

## 6. Finite arithmetic checks

For 184 fixed small progression pairs and moduli, the residue histograms were compared with a direct tuple count. All 2,392 tested prefixes and 5,609 constituent box products agreed with direct products, including repeated sums, negative steps, nonunit steps, composite moduli, and zero differences. Direct polynomial evaluation was used for these small checks, not to claim a benchmark for (1). Three extra cases with enormous repeated representation counts and constant support checked exact histogram mass and weighted products. These cases are synthetic and do not use any external input.
