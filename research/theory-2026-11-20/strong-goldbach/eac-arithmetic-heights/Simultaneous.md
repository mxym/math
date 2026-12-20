# What simultaneous comparison sees in the mixed rows

This note uses the [notation and rational height input of MovingHalf](MovingHalf.md). The matrix identities and the divisibility in (3) are unconditional. The conversion to a lower bound for the labels in Theorem 5 uses the assumed effective $abc$ inequality. The proof identifies which steps also have elementary proofs.

## 1. The quantifiers and a direct test

[OpenAI's simultaneous adelic comparison theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L242) supplies a common geometric functional and one law per prime, valid for all nonzero integral placed tensors and every positive scale. Its height inequality bounds the **sum of expected losses for each tensor**. There is no assertion that an arbitrary family of tensors shares one Frobenius norm bound.

Place the two legs of an integral rank-$n$ square matrix $T$ one unit apart. For a prime $q$ write $D_q(T)$ for its first-order loss at scale $0^+$. By the [first-order formula](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L998-L1042), the normalized loss is nonincreasing in scale, and the Smith factors give
$$
 n D_q(T)=\nu_q(\det T)\log q,\qquad
 \sum_q D_q(T)=\frac{\log|\det T|}{n}\le \log\|T\|_{\rm F}.           \tag{1}
$$
These values are deterministic for rational matrices. For $T=\operatorname{diag}(U_x:x\in C)$ the sum is exactly
$$
 \frac1k\sum_{x\in C}\sum_{q\in C}\nu_q(U_x)\log q
 = \frac1k\sum_{x\in C}\log U_x .
$$
The Frobenius bound exceeds this by at least $\tfrac12\log k$ by the quadratic mean inequality. No positive scale improves the normalized left side. Tensor products of these tests also give additive losses and additive logarithmic norms by the [product rule](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L174-L185). This is a limitation of this construction. It gives no impossibility assertion about other tensors.

## 2. A matrix for repeated factors across rows

Fix any $n\ge2$ distinct odd inputs $x_1<\cdots<x_n\le B$ with $U_{x_i}>0$. Put $t_i=(x_i-x_1)/2$ and $T_{ij}=\binom{t_i}{j}$ for $0\le j<n$. By the leading coefficients of the binomial polynomials,
$$
 \Delta=\det T=\frac{\prod_{i<j}(t_j-t_i)}{\prod_{j=1}^{n-1} j!},
 \qquad
 G=\log\Delta=n\sum_q D_q(T).                                       \tag{2}
$$
The factorial removes divisibility present for *every* set of distinct integral inputs.

For an odd prime $q$ and $a\ge1$, set $r_{q,a}=\#\{i:q^a\mid U_{x_i}\}$ and $e_{q,a}=(r_{q,a}-\lceil n/q^a\rceil)_+$. Then
$$
        \prod_{q\ {\rm odd\ prime}} q^{\sum_{a\ge1}\binom{e_{q,a}+1}{2}}
                  \ \mid\ \Delta .                                  \tag{3}
$$
Indeed the numerator's valuation at level $m=q^a$ counts pairs of $t_i$ equal modulo $m$. The denominator's contribution is the corresponding count for $0,1,\ldots,n-1$. These residues minimize the number of pairs, by balancing the class sizes. One class has size $r_{q,a}$ since 2 is invertible. If it exceeds $u=\lceil n/m\rceil$ by $e>0$, move one entry at a time from it to a class of size at most $u-1$. Such a class exists while the first size exceeds $u$. At a size $u+j$ this decreases the pair count by at least $j$. The excess over the minimum is thus at least $e(e+1)/2$. Summing over powers proves (3).

For a finite alphabet $P$ of odd primes write $F=\prod_{q\in P}q$, $f=\log F$ and $b_x=\prod_{q\in P,\ q\mid U_x} q$. Retaining the density of inputs in their interval gives
$$
 \sum_i\log b_{x_i}
 \le f+\log((n-1)!)+\sqrt{2 f G},
 \qquad 0\le G\le \binom n2\log(B/n).                               \tag{4}
$$
For the first inequality use $r_{q,1}\le 1+\lfloor(n-1)/q\rfloor+e_{q,1}$ and Cauchy–Schwarz in (3). The floor contributions are at most $\log((n-1)!)$. For the second, group the ratios $(t_j-t_i)/(j-i)$ by $h=j-i$. For fixed $h$ their sum is at most $t_n-t_1$, since each consecutive gap is used at most $h$ times before division by $h$. Across all pairs the mean ratio is at most $2(t_n-t_1)/n<B/n$. Apply the arithmetic-geometric mean inequality.

We also use a simpler variant with $G_0=\sum_{i<j}\log(t_j-t_i)$. This corresponds to the monomial matrix $T'_{ij}=t_i^j$ with the constant column 1. Each $q$ contributes at least $\binom{r_{q,1}}2\log q$ to $G_0$. As $(r-1)_+^2\le 2\binom r2$, the same argument yields
$$
 \sum_i\log b_{x_i}\le f+\sqrt{2 f G_0},\qquad
 G_0\le\binom n2\log B .                                            \tag{5}
$$
The raw pair count is related to the repository's [moving-median argument](../EACMovingMedian.md). Equations (2)–(5) can be verified by determinants alone. Here the exact first-order losses organize the simultaneous divisibility data. Replacing $G$ by the Frobenius upper bound in (1) would discard part of that information.

## 3. A uniform bound when the excess exceeds one

**Theorem 5.** Take the $s$ smallest labels $P$ of an EAC, $B=p_s$, $n=2s-k\ge2$. With $L=L_2$ as in [MovingHalf, Section 1](MovingHalf.md), we have
$$
 \frac n2\log\frac{N-B}{LB}
 \le f+\min\left\{
   \sqrt{n(n-1)f\log B},\
   \log((n-1)!)+\sqrt{n(n-1)f\log(B/n)}
 \right\}.                                                         \tag{6}
$$
For any $\eta>0$, at sufficiently large $N$ uniformly in $k,s$,
$$
 p_s\ge N^{(1-\eta)/(1+2s/n+2\sqrt{s})}.                             \tag{7}
$$
For $2s-k\ge\sqrt s$ and $n\ge2$ the denominator can therefore be replaced by $1+4\sqrt{s}$. In particular $p_k\ge N^{(1-\eta)/(3+2\sqrt{k})}$ by setting $s=k$ in (7).

**Proof.** Each prime outside $P$ appears in at most one of the $s$ small rows. Choose $n$ smooth rows among them. For any two of these, (1) of MovingHalf gives
$$
    b_{x_i} b_{x_j}\ge\operatorname{rad}(U_{x_i}U_{x_j})
                  \ge (N-B)/(LB).
$$
Multiplying over all unordered pairs shows that the left side of (6) is at most $\sum_i\log b_{x_i}$. Now apply both (4) and (5). For (7), take the first bound in (6), use $f\le s\log B$ and $N-B\ge 2N/3$, then choose $\epsilon$ small enough that $3L/2\le N^\eta$ for all sufficiently large $N$. $\square$

## 4. What this would take to reach Goldbach

By [Bożek, Theorem 2.6 and Table 1](https://arxiv.org/pdf/1909.09900), a Goldbach counterexample forces an EAC. The reverse implication fails. For example $2200=3+13^3=13+3^7$ admits the closed pair $\{3,13\}$ and also equals $1097+1103$.

A failure would impose a global condition. Every odd prime $x<N-1$ coprime to $N$ would have a composite complement. Each such complement has all its prime divisors in the same set, since $\gcd(N,N-x)=1$. Thus the whole set would be closed with composite rows. An individual terminal component tests only a subset. The size bounds here neither exclude the two alternatives in MovingHalf nor force a prime complement elsewhere. The uniform lower bounds may be weak for rapidly growing $k$.
