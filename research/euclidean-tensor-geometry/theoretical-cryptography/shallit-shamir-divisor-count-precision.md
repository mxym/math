# Exact divisor counts and precision of unlabeled exponent signatures

This is a scope audit of an exact counting-oracle theorem and a quantitative comparison of abstract count profiles. It does not compute divisor counts, produce a prime label or divisor, or give a factorization algorithm.

## 1. What the exact theorem gives

[Shallit–Shamir, *Number-theoretic functions which are equivalent to number of divisors* (1985), DOI 10.1016/0020-0190(85)90084-5](https://doi.org/10.1016/0020-0190(85)90084-5), [author-hosted text](https://cs.uwaterloo.ca/~shallit/Papers/ne0.pdf), Theorems 1–2 and Lemma 3, concerns $d(N)=\#\{a>0:a\mid N\}$, not the sum of the divisors. Theorem 2 equates computing $d(N)$ and computing the **multiset** $E(N)=(e_i)_i$ of positive prime exponents under deterministic polynomial-time Turing reductions. The primes carrying the exponents are not output. As a small illustration, $d(8)=d(6)=4$, but the respective multisets are $(3)$ and $(1,1)$. The oracle is not a promise giving only $d(N)$.

For $B=\operatorname{bitlen}(N)$ and a positive integer $u$, the proof relies on the exact identity
$$
 P_E(u)=d(N^u)=\prod_{a\in E}(1+au),\qquad \sum_{a\in E}a\le B.
$$
In the source's A2–A3 and Lemma 3, the query exponents are small primes, of size $O(B\log(B+1))$, and the values are exact binary integers. This means each written query has $O(B^2\log(B+1))$ bits, not $O(\log B)$ bits. The answer length is at most $1+B\log_2(1+u)$ by $1+au\le(1+u)^a$. Under the lemma's stated query-count bound and its product-of-primes requirement, both writing queries and reading replies are polynomial bit costs. This is separate from the work to provide the oracle answers.

For clarity, the coefficient invariant behind the source proof is this: if $c_0,\ldots,c_{j-1}$ are the known lower coefficients of $P_E(X)$, then $\big(P_E(q)-\sum_{i<j}c_iq^i\big)/q^j$ is an integer congruent to $c_j$ modulo $q$, including the first nonconstant coefficient $j=1$. Taking enough coprime $q$ to make their product exceed the coefficient bound gives uniqueness. All coefficients up through the true degree are positive, and the next is zero; the degree of $P_E$ is $\omega(N)$, not $\Omega(N)=\sum a$. Repeated exponents remain repeated roots in the source's reciprocal-polynomial characterization. The empty multiset for $N=1$ is a trivial separate case. Neither the one-call squarefreeness theorem nor its Möbius corollary is the one-call assertion for the complete multiset; the latter is posed as a separate question in the author copy. Nothing below resolves that question.

[Du–Volkovich, FSTTCS 2021, Lemma 4, Theorems 1 and 6 and Corollary 7](https://doi.org/10.4230/LIPIcs.FSTTCS.2021.17) explicitly distinguishes the Shallit–Shamir exact multiset result from approximation of an arithmetic **output** using an exact *totient* oracle. Neither is an error guarantee for approximate **divisor-count answers**. That is the different model below.

## 2. A precision threshold for the count-only model

Let $B\ge2$. Let $\mathcal E_{B,r}$ be the set of exponent multisets realizable by integers of bit length at most $B$ and using at most $r$ distinct positive exponent values. Here $r$ bounds the number of *values* (the support of the multiset), not its cardinality. In the count-only model, one may ask for $P_E(k)$ at any positive integer $k$. One receives a positive number $y_k$ within log error $\delta$:
$$
 |\log y_k-\log P_E(k)|\le\delta.
$$
There is no consistency or independence condition on errors, and prime labels and the integer realizing $E$ are **not** additional information in this model. Define
$$
 \Delta_{B,r}=\inf_{E\ne F\in\mathcal E_{B,r}}\ 
                 \sup_{k\ge1}|\log P_E(k)-\log P_F(k)|.
$$

**Theorem (separation and indistinguishability).** For any distinct multisets with $\sum E,\sum F\le B$, put $s=|\operatorname{supp}(E-F)|$. Some $k\in\{1,\ldots,s+1\}$ gives a log gap at least
$$
 \frac{[2s(s+1)]^{-2(s-1)}}{16sB(B+1)^{2s}}.
 \tag{1}
$$
In particular, $\Delta_{B,r}\ge B^{-24r}$, and the same lower bound already holds using the fixed list $1,\ldots,2r+1$.

Conversely, for $B\ge2^{64}$ and $1\le m\le\lfloor\log_2(B)/32\rfloor$, there are distinct $E,F\in\mathcal E_{B,\,2(m+2)}$ with the same cardinality, the same sum and the same product, such that for **every** integer $k\ge1$,
$$
 |\log P_E(k)-\log P_F(k)|\le B^{-m/4} k^{-m}.
 \tag{2}
$$
Thus for $6\le r\le 2(\lfloor\log_2(B)/32\rfloor+2)$,
$$
 B^{-24r}\ \le\ \Delta_{B,r}\ \le\ B^{-r/28}.
 \tag{3}
$$
In this range the order of log-scale accuracy required for worst-case identifiability is $\Theta(r\log B)$ precision bits, or $\Theta((\log B)^2)$ when $r$ is of order $\log B$. This refers to $\log_2(1/\delta)$, not total output length. A gap larger than $2\delta$ separates two response sets. In the other direction even the exact *integer* count of one of the examples is an admissible common reply for the two examples if $\delta\ge B^{-m/4}$. That observation applies to arbitrary adaptive choices of $k$ as well as fixed lists. This is an identifiability statement, not a polynomial-time decoder, a noisy-oracle reduction, or a lower bound for algorithms additionally given $N$.

## 3. Proof of separation

Write $c_a$ for signed multiplicity (in $E$ minus in $F$) and $S=\{a:c_a\ne0\}$. Then $s=|S|\le B$, $a\le B$, and $\sum|c_a|\le2B$. At $x=1/k$, the log ratio is the value of
$$
 f(x)=\sum_{a\in S}c_a\log(x+a)-\Big(\sum_{a\in S}c_a\Big)\log x.
$$
Let $H(x)=\prod_{a\in S}(x+a)$ and write
$$
 f'(x)=\frac{Q(x)}{xH(x)},\qquad
 Q(x)=x\sum_{a\in S}c_a\prod_{b\in S\setminus\{a\}}(x+b)
        -\Big(\sum_{a\in S}c_a\Big)H(x).
$$
The leading terms cancel, so $Q$ has degree at most $s-1$. For every $a\in S$, $Q(-a)=(-a)c_a\prod_{b\ne a}(b-a)\ne0$. In particular, the numerator is a nonzero integer polynomial, even if $|E|=|F|$. Among the $s$ disjoint open intervals $I_j=(1/(j+1),1/j)$, $1\le j\le s$, one contains no zero of $Q$. Thus $f'$ has constant sign there.

Set $D=2s(s+1)$ and let $x_0$ be the midpoint of that interval. Its denominator is at most $D$, so $|Q(x_0)|\ge A=D^{-(s-1)}$. The coefficient absolute sum bound $4B(B+1)^s$ for $Q$ gives $|Q'(x)|\le M=4sB(B+1)^s$ on $[0,1]$. Here $M\ge D$, and the interval length is at least $2/D$. Hence the segment of radius $A/(2M)$ about $x_0$ is within $I_j$ and has $|Q(x)|\ge A/2$. With $xH(x)\le(B+1)^s$, integrate without sign cancellation between the endpoints to get a difference at least $A^2/[2M(B+1)^s]$. One endpoint has absolute value at least half of this, giving (1). For (3)'s lower bound, use $D\le B^4$, $16sB\le B^6$, $B+1\le B^2$ and $s\le2r$.

## 4. Proof of close profiles

Let $L=\operatorname{lcm}(1,\ldots,m+2)$ and take $U$ to be the smallest positive multiple of $L$ that is at least $\sqrt B$. The elementary bound $\operatorname{lcm}(1,\ldots,n)\le4^n$ follows by induction: if $n=2t$ (respectively $2t+1$) the ratio to the lcm at $t$ (respectively $t+1$) divides $\binom{2t}{t}$ (respectively $\binom{2t+1}{t}$). For each prime in that ratio, the newly included prime power has a numerator floor of one and both denominator floors zero, and the ratio contains that prime only once. The even binomial is at most $2^{2t}$; the odd one is at most $2^{2t}$ since there are two equal central coefficients. It follows here that $L\le4^{m+2}\le\sqrt B$ and $\sqrt B\le U\le2\sqrt B$.

For $i=0,\ldots,m+1$, set
$$
  u_i=\frac{U}{i+1},\qquad c_i=(-1)^i\binom{m+1}{i}(i+1).
$$
Form a signed multiset with weight $c_i$ at $u_i$ and $-c_i$ at $2u_i$, adding weights at coincident values. Take its positive and negative parts for $E,F$. Its cardinality difference is zero. The sum difference is $-\sum_i c_i u_i=0$ by the alternating binomial identity. The product ratio is $2^{-\sum_i c_i}=1$, since $\sum_i c_i=0$ for $m\ge1$. For $j\ge1$ the difference $D_j$ of the inverse-power sums is
$$
 D_j=(1-2^{-j})U^{-j}
       \sum_{i=0}^{m+1}(-1)^i\binom{m+1}{i}(i+1)^{j+1}.
$$
The $(m+1)$st finite difference of a polynomial of degree at most $m$ vanishes, while for the monic polynomial of degree $m+1$ it equals $(m+1)!$ with the corresponding sign. Consequently $D_j=0$ for $1\le j<m$ and $D_m=(1-2^{-m})U^{-m}(-1)^{m+1}(m+1)!\ne0$. This proves that the profiles are distinct even after all coincidences.

Each cardinality is at most $\sum_i|c_i|=(m+3)2^m$, and each exponent sum is at most $3U2^m$: the latter is half the sum of *both* original block absolute weights times the corresponding exponent, using equality of the positive and negative sums and dropping cancellations. To show realizability, assign distinct successive primes to the multiset entries in either example. Bertrand's postulate gives $\log_2 p_j\le j$ for the $j$th prime, so each such integer has
$$
 \log_2 N\le 3U(m+3)4^m\le6(m+3)B^{9/16}\le B/2.
$$
For the last inequality, $m+3\le B^{1/8}$ and $B^{5/16}\ge12$ in the stated range. No primality schedule or numeric integer is an input to the count model.

Put $h=U/(m+2)\ge B^{3/8}$. Because cardinalities and products agree, the $\log k$ and $\sum\log a$ terms cancel in the log ratio, leaving only the absolutely convergent series from $\log(1+1/(ka))$. Its terms of orders $1,\ldots,m-1$ vanish. Since $kh\ge 2$ and the total absolute multiplicity is at most $2(m+3)2^m$, the tail is bounded by
$$
 4(m+3)2^m(kh)^{-m}
 \ \le\ B^{-m/4}k^{-m}.
$$
Here $4(m+3)2^m\le32^m\le B^{m/8}$. Each multiset uses at most $2(m+2)$ exponent values. For (3) take $m=\lfloor r/2\rfloor-2$, for which $m\ge r/7$ when $r\ge6$.

## 5. Checks and limits

Exact finite checks used only pre-supplied multisets and products: 18,915 pairs of partitions of total at most 11 (including the empty partition), 57,857 negative-pole numerator identities, and 18 finite-difference profile pairs with 108 integer-evaluation ratio checks. To keep the checks rational, if $R\ge1$ is the larger/smaller count ratio, $(R-1)/R\le\log R\le R-1$. These checks are illustrations, not a substitute for the uniform proofs.

The source equivalence has a full-integer exact oracle; the new precision comparison deliberately strips away the underlying integer and examines only unlabelled count profiles. It says nothing about implementing an exact or approximate divisor-count oracle on a given integer, complexity of a decoder, exact-one-call equivalence, or error under other oracle models. Even exact identification of an exponent multiset does not by itself identify any prime carrying those exponents.
