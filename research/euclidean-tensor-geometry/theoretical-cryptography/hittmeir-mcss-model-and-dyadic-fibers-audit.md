# Exact and maximizing subset-sum interfaces in Hittmeir's CRT formulation

Source: Markus Hittmeir, [*Integer Factorization as Subset-Sum Problem*, arXiv:2205.10074v2](https://arxiv.org/html/2205.10074v2), particularly Definition 4.1, Theorem 4.6, §5 and the end of §6; journal DOI [10.1016/j.jnt.2023.02.010](https://doi.org/10.1016/j.jnt.2023.02.010). This note concerns only the mathematical meaning of the printed objectives, their input length, and two fixed synthetic checks. It does not propose a factorization procedure or a replacement reduction.

## 1. What the CRT formula establishes

Let the pairwise coprime moduli be $m_1,\ldots,m_k$, put $M=\prod_i m_i$, and let $A_i\subseteq [0,m_i)$ be sets of allowed residues. Write $e_i$ for the CRT idempotent equal to $1$ modulo $m_i$ and $0$ modulo every other modulus. Equation (5.2) gives a bijection between $\prod_i A_i$ and the compatible residues in $[0,M)$; it is unaffected by replacing each $a_i e_i$ by its least nonnegative residue modulo $M$. Given an integer $B<M$, denote the part of that residue set in $[0,B]$ by $A_{\le B}$.

This gives neither a singleton statement nor an independence statement about fixed labels in the interval. For $m\mid M$ in the notation of §5, with compatible local lists, the intersection of the two canonical residue sets is exactly the part of the larger-modulus set in $[0,m)$, not the part in $[0,\sqrt N]$ unless there are no compatible representatives in the gap. Even with the latter interval properly specified, (5.1) cannot be a uniform estimate **for the total number including the distinguished label** across the entire range of $O(\log N)$ added-prime choices. In the balanced setting this count is at least $1$. If $\log B_{\rm prime}=N^{o(1)}$ and $\omega(M)\ge (1/2+\delta)\log_2 N$ for fixed $\delta>0$, the last expression in (5.1), with $\Lambda=\lceil\sqrt N\rceil$, is $O(N^{-\delta+o(1)})$. Here $B_{\rm prime}$ is the paper's prime cutoff, not the interval endpoint denoted $B$ above. Such choices are not excluded by the size requirement on the number of primes. For instance, along successive odd prime pairs $p,q$ with $q/p\to1$, the balance condition holds, the initial prime cutoff is $O(\log N)$ by the prime number theorem, and the list of coprime primes may be extended to $\lceil\log_2 N\rceil$ distinct primes. This observation neither proves nor disproves a uniform bound for the number of *other* labels. The paper explicitly makes the singleton assumption in §5, and calls (5.1) heuristic when discussing §6.

An explicit-list instance has $\sum_i |A_i|$ regular entries. Ordinary binary storage for the printed classes, including the $k$ padding entries in the maximization variant, takes $O((k+\sum_i|A_i|)\log(2kM))$ bits using fixed-length weight fields and class delimiters. At least $\sum_i|A_i|$ entries must be represented in that model. Thus a bound on $\log M$ or on the number of prime powers alone is not a bound on the explicit input length. For example, the known local hyperbola sumset on $2^e$ has size $\Theta(2^e)$, whereas the binary modulus has only $e+1$ bits; see §3 below. This does not rule out short explicit lists when the moduli themselves are small. A short list description, even when available, is not a time bound for solving its multiple-choice problem.

## 2. Two different objective gaps

**Capacity maximization.** Let $A_{\le B}\ne\varnothing$. The maximizer with the printed padding class $\{0,M,\ldots,(k-1)M\}$ and capacity $(k-1)M+B$ has value exactly
\[
(k-1)M+\max A_{\le B}.
\]
Indeed, an ordinary sum $H$ of one weight from each of the $k$ regular lists has the form $jM+s$, with $0\le j\le k-1$ and compatible canonical residue $s$. If $s\le B$ the padding $(k-1-j)M$ reaches the last slab below the capacity. If $s>B$ the capacity forces it into an earlier slab, where its value is less than $(k-1)M$. This proves the formula. In particular, the objective works for the asserted label **if the singleton assumption is granted**. It is not in general the minimization over (5.2) once that assumption is dropped.

Here and below write $A_m=\{[x+Nx^{-1}-L]_m:x\in(\mathbb Z/m)^\times\}$ with $L=\lceil2\sqrt N\rceil$ and $[\,]_m$ the least nonnegative representative, as in §5. For the fixed toy $N=39$, $L=13$, $B=6$, $m_1=7,m_2=11$, the local lists are $\{3,4,5,6\}$ and $\{2,3,4,5,9\}$, so $A_{\le B}=\{3,4,5\}$, with distinguished reference label $3$. The weight lists modulo $77$ are $\{11,33,55,66\}$ and $\{14,35,42,49,70\}$. The smallest ordinary sum is $25$, so the lower capacity $6$ has no feasible tuple, and the maximum at the higher capacity $83$ is $82=77+5$, with or without the padding. The toy does not test the heuristic for asymptotically chosen moduli.

**Exact ordinary target.** In the second printed construction, the equality verified before the class definitions is a congruence modulo $V$. An ordinary exact-target MCSS instead asks for integer equality. With the same nonnegative-residue convention as above, the two sets of regular weight classes have nonnegative weights, as does the padding class $\{0,U,\ldots,kU\}$. An ordinary sum of $0$ then requires a zero choice in every class. The singleton assumption does not imply that.

For the fixed toy $N=65$, $L=17$, $B=8$, take $U=11,V=17$, both larger than $\sqrt N$ and coprime to $N$. Here
\[
A_U=\{1,4,5,6,9\},\qquad A_V=\{1,2,3,8,9,14,15,16\}.
\]
Their only compatible label in $[0,B]$ is $1$, the distinguished reference label. With one modulus on the $U$-side, its CRT idempotent is $1$. Hence that regular class in the exact-target formulation is $\{[a]_{17}:a\in A_U\}=A_U$, which lacks $0$. The printed nonnegative exact-$0$ instance is infeasible even though the stated uniqueness and modulus-size hypotheses hold. The same sets also exhibit the canonical-intersection gap in §1: $9$ is in the small and large supports, but outside $[0,\sqrt{65}]$.

This refutes a reading as the printed lists with ordinary exact integer equality. It does not refute the modular identity, all possible subset-sum reductions, or the separate parameterized bit bound in Theorem 4.6 (its $\Delta$ is $\Lambda_{1,1}$ of (4.1), not the raw factor difference or a polylogarithmic uniform upper bound). No conclusion about general worst-case polynomial time follows from §5 or the heuristic part of §6.

## 3. Support versus collision in the local forward map

For a supplied odd parameter $T$, $X$ uniform on odd residues modulo $2^e$, and $S=X+TX^{-1}$, let $n_e(2t)$ count the inputs yielding $2t$, for $t$ modulo $2^{e-1}$. Translation changes neither the support size nor the collision probability. For the weighted sum $kx+y$ modulo $2^e$ with supplied odd $N,k$ and $xy=N$, the change $X=kx$ gives $T=kN$.

The support cardinalities are already given by Bower, Evans, Luo and Miller, [*Coordinate Sum and Difference Sets of $d$-dimensional Modular Hyperbolas*](https://arxiv.org/pdf/1212.2930), Lemmas 2.2–2.3 and Theorem 3.3, including the cases recorded in Hittmeir's Remark 7.5. The additional calculation here is the multiplicity and exact collision probability of the **forward** distribution. For $e\ge5$ and an independent copy $S'$,
\[
\Pr(S=S')=
\begin{cases}
2^{3-e},& T\equiv 3\pmod4,\\
2^{4-e},& T\equiv 5\pmod8,\\
2^{2-e}(2e-8),& T\equiv 1\pmod8.
\end{cases}
\tag{1}
\]

To see the full multiplicity, take $D=t^2-T\bmod 2^e$. Completing the square gives $(X-t)^2=D$, and every root gives an odd $X$ because $T$ is odd. A different lift of $t$ gives the same count. When $D=0$, there are $2^{\lfloor e/2\rfloor}$ roots. Otherwise a root requires even valuation $2j<e$ and a square odd part modulo $2^{h}$ with $h=e-2j$. The count then is $2^j r_h$, where $r_1=1,r_2=2,r_h=4$ for $h\ge3$. The factor $2^j$ counts lifts after dividing out $2^j$ from a root. The squaring homomorphism on units has kernel of size $r_h$: for $h\ge3$, the two even numbers $u-1$ and $u+1$ have one valuation exactly $1$, so the other must be divisible by $2^{h-1}$ for $u^2=1$. The unit-square image has size $2^{h-1}/r_h$; for $h\ge3$ it is exactly the units congruent to $1\bmod 8$ because all odd squares are congruent to $1\bmod 8$. All other fibers are empty.

If $T\equiv3\bmod4$, odd $t$ gives valuation $1$ and cannot occur; among even $t$, one class modulo $4$ meets $t^2-T\equiv1\bmod8$. Thus there are $2^{e-3}$ fibers, of size $4$ each. If $T\equiv5\bmod8$, even $t$ is excluded. Odd $t$ gives valuation $2$, and $t^2\equiv T+4\bmod32$ selects two classes modulo $16$; there are $2^{e-4}$ fibers, of size $8$ each. These give the first two cases of (1).

If $T\equiv1\bmod8$, only odd $t$ can occur. Squaring $t$ modulo $2^e$ on the odd classes modulo $2^{e-1}$ hits each $1\bmod8$ class modulo $2^e$ twice: the original squaring map on units modulo $2^e$ hits each four times and identifies the two lifts of $t$. Consequently each $D$ divisible by $8$ is attained twice. Besides $D=0$, the contributing valuations are $2j$ with $j=2,\ldots,\lfloor(e-1)/2\rfloor$. For fixed $j$ there are $2^{e-2j-1}/r_{e-2j}$ choices of the square odd part. Summing squared fiber sizes gives
\[
\sum_t n_e(2t)^2
=2^{2\lfloor e/2\rfloor+1}+
 2^e\sum_{j=2}^{\lfloor(e-1)/2\rfloor}r_{e-2j}
=2^e(2e-8).
\]
In the last equality the sum over $r_h$ is $2e-10$ for even $e$ and $2e-9$ for odd $e$; the first term divided by $2^e$ is $2$ and $1$, respectively. Division by $(2^{e-1})^2$ proves (1). Since the known support size is $2^{e-4}/3+(-1)^{e-1}/3+3$, in this class the ratio of the collision probability to the collision probability of the uniform law on that same support is asymptotic to $e/6$. The other two classes are uniform on their support. These are finite-ring probability statements, not statements about how any distinguished integer label behaves across primes.

**Self-check.** Direct finite-ring forward evaluation agreed with the fiber formula at all 349,525 even output positions over the 1,023 pairs $(T,e)$ consisting of every odd residue $T$ for $1\le e\le10$. For $e\ge5$ the same check verified the support and collision totals, and independently evaluated the local lists and objectives of the two fixed toys above.
