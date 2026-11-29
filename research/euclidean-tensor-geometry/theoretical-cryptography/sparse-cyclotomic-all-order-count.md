# Counting all cyclotomic zeros of a sparse polynomial without factoring the order

**Theorem.** Given a positive binary integer $N$ and a nonzero integer polynomial $F=\sum_{i=1}^s a_i X^{k_i}$ in sparse form, one can compute
$$
D(N,F)=\deg\gcd_{\mathbb Q[X]}(F,X^N-1)
$$
deterministically in $s^{O(s)}\operatorname{poly}(L)$ bit operations, where $L$ is the total input length. A second bound is $(1+\log_2 N)^{\omega(N)}\operatorname{poly}(L)$, where $\omega(N)$ is the number of distinct prime divisors. In particular, for bounded prime support the time is polynomial in sparsity and bit length, even with unbounded prime-power exponents. Neither the prime factors of $N$ nor $\omega(N)$ are additional inputs. The output is just the degree, not the dense gcd. If $F=0$, return $N$; below merge like monomials and discard zero coefficients.

## 1. Single-order test by residue partitions

Trial-strip the prime powers for primes at most $s$ from $N$, obtaining $N=MR$ where $M$ is fully factored and all prime divisors of $R$ are greater than $s$. For $b\mid R$, let $P_b$ partition the term indices by equality of exponents modulo $b$.

For $m\mid M$, $b\mid R$, write $\zeta_{mb}=\zeta_m^u\zeta_b^v$ where $ub+vm=1$. A primitive root of large-prime-power order $p^h$ has at most $s<p$ distinct powers in any projected set of our $s$ terms, and those distinct powers are linearly independent over $\mathbb Q$. Indeed, a nonzero polynomial of degree below $p^h$ divisible by $\Phi_{p^h}=\sum_{j=0}^{p-1}X^{jp^{h-1}}$ has at least $p$ terms: its multiplier has degree below $p^{h-1}$ and the translated supports are disjoint. Coprime-order cyclotomic fields have tensor product equal to their compositum by the multiplicative degree formula. Taking tensor products of the independent subsets, any at most $s$ distinct $b$-th roots of unity are therefore independent, including over $\mathbb Q(\zeta_m)$. The order $b=1$ is immediate.

Hence $F(\zeta_{mb})=0$ iff every block sum $\sum_{i\in B} a_i\zeta_m^{k_i}$ for $B\in P_b$ is zero: the factor $\zeta_b^{v k_i}$ is constant on each block and distinct across blocks, and $u$ acts by a Galois automorphism on the smaller field. Equivalently $H_m(P_b)=0$, where
$$
H_m(P)=\sum_{B\in P}\sum_{i,j\in B}a_i a_j
             \frac{c_m(k_i-k_j)}{\varphi(m)} .
$$
Here $c_m(z)$ is the Ramanujan sum. Each block contributes the average squared modulus of its sum over the Galois conjugates. For a prime $p\mid M$ the normalized factor $c_{p^u}(z)/\varphi(p^u)$ equals $1$ for $u=0$; for positive $u$ it is $1$, $-1/(p-1)$, or $0$ according as $p^u\mid z$, only $p^{u-1}\mid z$, or neither. This is the character sum over all residues minus that over nonunits. Multiply these factors across distinct primes. Thus each zero test uses exact rational arithmetic in polynomial bit time; it never constructs the cyclotomic field.

## 2. Aggregate all orders with a sparsity parameter

For any partition $P$ compute $g_P$ as the gcd of $R$ and the differences $k_i-k_j$ of pairs in a single block of $P$ (start the gcd at $R$). Write $Q\succeq P$ for coarsening. Since $P_b\succeq P$ iff $b\mid g_P$, the exact partition masses obey
$$
W(P)=\sum_{b\mid R:\,P_b=P}\varphi(b),\qquad
\sum_{Q\succeq P} W(Q)=\sum_{b\mid g_P}\varphi(b)=g_P .
$$
The last equality counts the $g_P$-th roots of unity by exact order. Subtract strictly coarser masses, starting at the coarsest partition. At most $s^s$ partitions and even all pairwise coarsening checks fit the bound.

For each $p^E$ exactly dividing $M$, partition the exponents $0,\ldots,E$ into consecutive intervals on which all the normalized Ramanujan factors for all pairs of exponents are constant. There are at most $1+s(s-1)$ intervals: each distinct pair changes at most twice and zero differences never change. The mass of the interval $[a,h]$, summed over exact order, is $p^h$ for $a=0$ and $p^h-p^{a-1}$ otherwise. For each box of intervals across the small primes, take any representative divisor $m$ and multiply its interval masses. Add that product times $W(P)$ when $H_m(P)=0$. Independence of the coprime root orders and the single-order criterion prove that the resulting sum is precisely $D(N,F)$. There are at most $(1+s(s-1))^s$ boxes, and all counts and exact rational tests have polynomial bit length. This proves the first bound.

## 3. Aggregate with a prime-support parameter

Alternatively compute the pairwise coprime basis $B_j>1$ and power-product coordinates for the list containing $R$ and all $g_{i\ell}=\gcd(R,k_i-k_\ell)$. This is polynomial time by Bernstein's integer coprime-basis algorithm using gcd and exact division. Write $R=\prod_j B_j^{A_j}$ and $g_{i\ell}=\prod_j B_j^{C_{i\ell;j}}$. Each $B_j$ divides $R$ and can be composite.

Each divisor $b$ of $R$ has unique components $b_j\mid B_j^{A_j}$. Let $v_j$ be the least nonnegative integer with $b_j\mid B_j^{v_j}$. The residue partition is determined by $(v_j)_j$: indices $i,\ell$ coincide iff $v_j\leq C_{i\ell;j}$ for every $j$. The mass of a level $v_j$ is $1$ if $v_j=0$ and $B_j^{v_j}-B_j^{v_j-1}$ otherwise, again by counting the roots of unity in two nested divisor sets. Multiply the masses across components. Enumerate the vectors $0\leq v_j\leq A_j$ and the exact exponents of divisors $m$ of $M$. For each resulting partition use the same test and accumulate the corresponding mass times $\varphi(m)$. There are at most $\omega(N)$ coordinates because the bases are pairwise coprime and have no prime in $M$. All exponent cutoffs are at most $\log_2 N$. This gives the second bound, including $R=1$ and empty coordinate sets.

## Scope and prior work

The single-order step follows the structure behind sparse cyclotomic identity testing: [Cheng, Tarasov, and Vyalyi (2010), Section 2.1](https://doi.org/10.1007/S00224-008-9158-2) and [Balaji, Perifel, Shirmohammadi, and Worrell, arXiv:2007.13179v2, Section 5](https://arxiv.org/abs/2007.13179v2). [Filaseta and Schinzel, Theorems 1–3](https://people.math.sc.edu/filaseta/papers/cycltestpap.pdf) treat cyclotomic-divisor existence and prescribed cyclotomic divisibility. [Bernstein (2005)](https://cr.yp.to/lineartime/dcba-20040404.pdf) supplies the separate coprime-basis step. The addition here is an exact count aggregated over all orders dividing an unfactored input by assigning masses to entire partition fibers in the stated parameter regimes. No priority is claimed for testing a single order. A small exact check compared the partition formula against dense rational polynomial gcd in 392 cases, covering 45 distinct output degrees.

**Not an integer factoring result.** In particular, when $N=pq$ with distinct $p,q>s$, if every exponent-difference gcd with $N$ is either $1$ or $N$, the partitions for $p,q,N$ are identical. The value is then $1$ or $0$ according as $F(1)=0$ or not, plus $N-1$ exactly when the residue of $F$ modulo $X^N-1$ vanishes. These tests do not distinguish the two prime orders. This does not give a method to generate a separating signal from $N$ alone.
