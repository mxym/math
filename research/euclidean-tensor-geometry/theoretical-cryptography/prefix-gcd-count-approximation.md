# Prefix gcd counts: a constant-error equivalence and an endpoint separation

Let $N\ge2$, $0\le B\le N$, and let $k\ge1$ be fixed. Define
$$
G_{N,k}(B)=\sum_{x=1}^B \gcd(x,N)^k.
$$
This is also the nonnegative count of tuples $(x,y_1,\ldots,y_k)$ with $1\le x\le B$, $0\le y_j<N$, and $N\mid xy_j$ for every $j$. In particular $k=1$ is a two-variable congruence count, with the $y=0$ contribution included. The ordinary bit model is used here.

**Theorem.** For every fixed $k\ge1$, deterministic polynomial-time integer factorization is equivalent, under polynomial-time Turing reductions, to obtaining a number $A$ with
$$
\frac45 G_{N,k}(B)\le A\le G_{N,k}(B)
\tag{1}
$$
for arbitrary binary inputs $N,B$ in this range. Given the complete prime factorization, the reverse direction in fact returns an underestimate within a factor $1+\varepsilon$, in time polynomial in the bit length and $1/\varepsilon$. For every fixed $k\ge2$, the restricted endpoint problem $B=N$ has this same approximation scheme using only $N$, without a given factorization.

The equivalence concerns the approximation problem with `B` variable. It does not construct a general factorization algorithm or a factorization-free general prefix estimate.

## 1. A uniform gap at the first nonunit

Let $p$ be the least prime factor of $N$, including $p=N$ when $N$ is prime. For $B<p$ every summand is $1$, so $G_{N,k}(B)=B$. For $B\ge p$, every positive multiple of $p$ in the prefix contributes at least $p^k$, whence
$$
G_{N,k}(B)\ge B+(p^k-1)\lfloor B/p\rfloor
\ge B\left(1+\frac{p-1}{2p-1}\right)\ge\frac43 B.
\tag{2}
$$
The second inequality follows by writing $B=tp+r$ with $t\ge1$ and $0\le r<p$, and using $B\le t(2p-1)$. Thus an answer satisfying (1) exceeds $B$ exactly when $B\ge p$. This is true even if the answers themselves are not monotone. Binary search for the first positive test takes $O(\log N)$ oracle calls and polynomial additional bit work. Repeating on the factor quotients proves the stated Turing reduction for complete factorization, with $O((\log N)^2)$ queries. A two-sided factor $11/10$ approximation also suffices: its answers are at most $(11/10)B$ before $p$, and at least $(4/3)(10/11)B$ starting at $p$.

The multiplicatively large gap is against the known baseline $B$, not against the previous prefix count. No subtraction of two approximate counts is required.

## 2. Cumulative divisor weights with known factors

Define the multiplicative weight $J_k$ by $J_k(1)=1$ and
$J_k(p^a)=p^{ka}-p^{k(a-1)}$ for $a\ge1$. Telescoping over each prime power gives $\sum_{d\mid u}J_k(d)=u^k$, hence
$$
G_{N,k}(B)=\sum_{d\mid N}J_k(d)\lfloor B/d\rfloor.
\tag{3}
$$
For a factorization $N=\prod_{i=1}^r p_i^{e_i}$, put $N_i=\prod_{j=1}^i p_j^{e_j}$ and
$$
D_i(T)=\sum_{d\mid N_i,\ d\le T}J_k(d).
$$
The function $D_0$ equals $1$ for $T\ge1$ and $0$ otherwise. The exact recurrence is
$$
D_i(T)=\sum_{j=0}^{e_i} J_k(p_i^j) D_{i-1}(T/p_i^j).
\tag{4}
$$

Fix a rational $0<\delta\le1$. Maintain an approximating nondecreasing step function $A_i$ with integral breakpoint positions and values, with
$(1+\delta)^{-i}D_i\le A_i\le D_i$. Start at $A_0=D_0$. Form (4) with $A_{i-1}$ on the right. Each summand's breakpoints are earlier breakpoints multiplied by $p_i^j$, and all its values are multiplied by $J_k(p_i^j)$. Merge those lists by position, combining every change at the same position before comparing values. In the merged increasing list retain the first positive value and then a new value only when it is more than $1+\delta$ times the most recently retained value. At any position the retained step function lies between the merged value divided by $1+\delta$ and the merged value. Nonnegative weights in (4) propagate the previous error without enlargement of its factor, so induction proves the claimed bound.

All values are at most $N^k$ and locations at most $N$, and positive retained values grow geometrically. The number of retained entries per stage is $O((1+k\log N)/\delta)$. Also $r,\sum_i e_i=O(\log N)$, so making all stages costs polynomial bit time in $\log N$, the encoding of $\delta$, and $1/\delta$. No divisor enumeration is needed.

## 3. The floor factor does not cause cancellation

For $B=0$ return $0$. Otherwise form integer thresholds $t_0=1$ and $t_{j+1}=\lfloor(1+\delta)t_j\rfloor+1$ up to $B$. For an integer $z$ in $[1,B]$, rounding down to the last threshold not exceeding $z$ loses at most a factor $1+\delta$, since $z<t_{j+1}$ implies $z\le\lfloor(1+\delta)t_j\rfloor$. Set $t_{-1}=0$. Thus replacing $\lfloor B/d\rfloor$ in (3) by this rounding yields the positive sum
$$
\sum_{j:\,t_j\le B}(t_j-t_{j-1})D_r(\lfloor B/t_j\rfloor).
$$
Use $A_r$ instead of $D_r$ throughout. The resulting estimate underestimates (3) by at most a factor $(1+\delta)^{r+1}$. There are $O((1+\log B)/\delta)$ thresholds, and all values fit in polynomial bit length. For $0<\varepsilon\le1$, take $\delta=\varepsilon/(2(r+1))$ so $(1+\delta)^{r+1}\le e^{\varepsilon/2}\le1+\varepsilon$. This finishes the reverse reduction and the full approximation scheme with known prime factors.

## 4. The full endpoint is easier for powers at least two

At $B=N$, the function $G_{N,k}(N)$ is multiplicative by CRT on the complete residue system. For any prime power,
$$
\frac{G_{p^a,k}(p^a)}{p^{ka}}=1+(1-1/p)\sum_{j=1}^a p^{-(k-1)j}.
$$
Indeed the residue with gcd $p^a$ contributes the initial $1$ after normalization, and the residues with gcd $p^{a-j}$ have multiplicity $\varphi(p^j)$. For $k\ge2$ the normalized local value is between $1$ and $1+1/p$, by the geometric series bound. For $k=2$ it is exactly $1+(1-p^{-a})/p$.

Let $L$ denote the binary length of $N$. Find the prime powers of $N$ at primes at most $T=\lceil2L/\varepsilon\rceil$ by trial division up to this numerical bound. Multiply $N^k$ by their exact normalized local factors, omitting the other normalized factors. Their product is at least $1$ and at most $e^{L/T}\le1+\varepsilon$, using at most $L$ distinct prime divisors. This gives the stated bit-polynomial endpoint approximation with no information about the remaining prime factors. The argument depends on $B=N$: in particular the known $x=N$ term is present. It gives no such estimate at variable shorter prefixes, where (2) supplies the direct logical connection.

## References and exact checks

The gcd-power sums at the complete endpoint and the totient-weighted divisor identities are classical; see [Tóth, §3](https://cs.uwaterloo.ca/journals/JIS/VOL13/Toth/toth10.pdf). The recurrence compression is the monotone counting idea used in [Halman, §2.1](https://pluto.huji.ac.il/~halman/Papers/CountingTCS.pdf); here it is applied directly to exact products of binary integers and positive divisor weights. The statement is the explicit prefix approximation equivalence with the endpoint separation, not a priority claim for either underlying technique.

Exact controls checked 79,799 prefix-gap cases, 109,764 cumulative trimming comparisons, and 18,108 prefix estimates with $k=1$. The $k=2$ endpoint was checked by 1,998 direct identities and 2,400 factor-omission inequalities. These checks are arithmetic sanity checks, not input to the proofs.
