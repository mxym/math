# Almost-prime counting concatenations and Campbell's RH question

**Status:** Proof note, internally checked; not externally refereed. The almost-prime results and the combinatorial statements are unconditional. The result for the prime-counting concatenation is conditional on the Riemann hypothesis (RH).

For a set $A$ of positive integers, write $A(x)=|A\cap[1,x]|$. Concatenate the ordinary base-$b$ numerals of $A(1),A(2),\ldots$, without separators or leading zeroes (the numeral for zero is one digit). This is the inverse of the usual Copeland–Erdős construction: a count $m$ occurs repeatedly, once for each integer in the corresponding gap of $A$.

* For every fixed $k\ge2$ and base $b\ge2$, the concatenation of the counting function of the integers with $\Omega(n)=k$ is normal in base $b$. The same is true if only squarefree integers with $\Omega(n)=k$ are counted. Here $\Omega$ counts prime factors with multiplicity.
* Under RH, the prime-counting concatenation is normal in its base of construction. This gives an affirmative answer to the explicitly conditional question at the end of §3 of [Campbell's preprint](https://arxiv.org/pdf/2309.13520#page=10); it does not establish unconditional normality of the prime-counting concatenation.
* These results hold in total variation for the simultaneous distribution of all overlapping words of length $r=o(\log X/\log\log X)$ in the prefix output by the counts through $X$. The assertion is not about frequencies relative to each individual word's probability.
* Accurate global counting asymptotics do not suffice: a set with the same smooth main term and arbitrarily prescribed stationary digit law can be built. Even the fair law can occur while almost every subpower-length window is empty.

## 1. Transfer from the mass of long gaps

Put $L=\lfloor\log_b X\rfloor$, and let $U_{b,r}$ be the uniform law on the $b^r$ digit words of length $r$. Let $\nu_{A,X,r}$ be the law of the word starting at a uniformly chosen admissible starting position in the concatenation of $A(1),\ldots,A(X)$, counting overlapping words, and let $D_{A,r}(X)=\|\nu_{A,X,r}-U_{b,r}\|_{\rm TV}$. For an integer $1\le H\le X$ set

$$
E_A(X,H)=\#\{1\le n\le X:A\cap(n,n+H]=\varnothing\}.
$$

**Theorem 1.** Suppose $A(x)=x^{1-o(1)}$. For all sufficiently large integer $X$ (with the onset allowed to depend on $A,b$), all $1\le H\le X$, and all integers $1\le r\le L/4$,

$$
D_{A,r}(X)\ll_b
\sqrt{\frac{r\log(2HL)}{L}}+\frac{E_A(X,H)}{X}+\frac rL.
\tag{1}
$$

In particular, no bound on the maximum gap is required if $H=X^{o(1)}$ and $E_A(X,H)=o(X)$. For a fixed $r$, this condition gives normality; for growing $r$ it suffices that $r\log(2HL)=o(L)$.

**An overlapping-word concentration fact.** Fix any set $S$ of $r$-words, put $p=|S|/b^r$, and choose a uniformly random length-$\ell$ digit string, allowing leading zeroes. Write $K=\ell-r+1$ and let $Z_j$ be the indicator that its word at position $j$ lies in $S$. Each $Z_j$ has mean $p$. Positions in any one residue class modulo $r$ use disjoint digits, so the $Z_j$ in that class are jointly independent. Apply Hölder with $r$ factors, one per class, and the Bernoulli Hoeffding bound:

$$
\mathbb E e^{t\sum_{j=1}^{K}(Z_j-p)}
\le \prod_{c=0}^{r-1}
\left(\mathbb E e^{rt\sum_{j\equiv c\ (r)}(Z_j-p)}\right)^{1/r}
\le e^{rKt^2/8}.
$$

Markov's inequality with both signs of $t$, optimized over its magnitude, bounds the probability that the inside-word frequency is more than $v$ away from $p$ by $2\exp(-2Kv^2/r)$. This bound has **the same constants for every $S$**.

**Proof of (1).** Let $w_m$ be the multiplicity of the count $m$ among $1\le n\le X$. Its appearances, if nonempty, form one integer interval. Its first $(w_m-H)_+$ positions have empty future window $(n,n+H]$, because $n+H$ still belongs to that same interval. In particular, this holds in the final interval cut by $X$, regardless of what lies beyond $X$. Thus

$$
\sum_m(w_m-H)_+\le E_A(X,H).
\tag{2}
$$

Drop the contributions of all but at most $H$ numeral copies of each $m$, and drop those output by $n\le X/L^2$. The resulting change in the total **count of internal starts** is at most $(L+1)(E_A(X,H)+X/L^2)$. This is an accounting step, not a new string: no joins of the remaining copies are introduced. Starts across the original joins number at most $(r-1)(X-1)$. The total number of admissible starts is $\asymp_b XL$, since all but $O(X/L^2)$ numerals have length at least $L/2$. Indeed, $A(X/L^2)\ge (X/L^2)^{3/4}$ for all large $X$. The remaining numeral lengths lie between $L/2$ and $L+1$, so $K\ge L/4$.

Fix $S$ for the proof of the discrepancy. At length $\ell$, call an index bad if its inside-word frequency for $S$ is more than

$$
v=4\sqrt{\frac{r\log(2HL)}{L}}
$$

away from $p$. Among all length-$\ell$ numerals the number of such indices is at most $2b^\ell(2HL)^{-8}$, by the concentration fact applied to the larger collection allowing leading zeroes. Summing over the allowed lengths gives $\ll_b X(2HL)^{-8}$ bad indices, since the sum of $b^\ell$ up to $L+1$ is $\ll_b X$. Their retained copies have at most $H$ per index and at most $L+1$ starts per copy. They contribute $O_b(L^{-1})$ or less to the normalized discrepancy. All other retained starts, grouped by their numeral copies, have aggregate discrepancy at most $v$. The accounting errors from discarded copies and original joins contribute $O_b(E_A(X,H)/X+r/L)$. This proves the right side of (1) as a bound for $|\nu_{A,X,r}(S)-p|$ for each $S$, with constants independent of $S$. Taking the supremum *after* this deterministic count gives (1); there is no union bound over the possible tests.

At digit cutoffs between two count numerals there are at most $O_b(\log X)$ further digits, compared with $\asymp_b X\log X$ already output. For a fixed $r$, this proves normality along all digit cutoffs when the bound tends to zero. The same estimate of the change applies if a growing $r$ in the stated range is held fixed while completing the final numeral.

## 2. Almost primes (unconditional) and the prime case (conditional)

Let $A$ be either $\{n:\Omega(n)=k\}$ or its squarefree subset, with $k\ge2$ fixed. Choose $Q$ to be the product of $k-2$ distinct fixed primes, or $Q=1$ for $k=2$. [Matomäki and Teräväinen, Theorem 1.1](https://arxiv.org/pdf/2207.05038#page=1), give some $\delta>0$ such that for all but $O(Y/(\log Y)^\delta)$ integer starts $u\in[2,Y]$, the interval $(u,u+(\log u)^{2.1}]$ contains a product $p_1p_2$ with $(\log u)^{1.09}<p_1\le(\log u)^{1.1}$. Their theorem in fact supplies a quantitative lower count; only existence is used. For all sufficiently large $u$, both primes exceed the primes of $Q$ and $p_2>p_1$, since $p_2>u/(\log u)^{1.1}$. Thus $Qp_1p_2$ is squarefree with exactly $k$ prime factors.

For $n$ put $u=\lfloor n/Q\rfloor$. An integer $p_1p_2>u$ gives $Qp_1p_2>n$, and $Qp_1p_2\le n+Q(\log X)^{2.1}$ if $n\le X$. At most $Q$ values of $n$ correspond to each exceptional $u$, with only $O_k(1)$ further small starts to discard. Hence for $H=\lceil Q(\log X)^{2.1}\rceil$ one has

$$
E_A(X,H)\ll_k X/(\log X)^\delta.
\tag{3}
$$

This also proves $A(X)=X^{1-o(1)}$ without needing a full counting asymptotic: aside from $E_A(X,H)$ exceptional starts and at most $H$ starts at the right edge, a witness in $[1,X]$ can account for at most $H$ starts. Apply (1). In particular uniformly for $1\le r\le L/4$,

$$
D_{A,r}(X)\ll_{b,k}\sqrt{\frac{r\log\log X}{\log X}}+(\log X)^{-\delta}.
\tag{4}
$$

For the **prime-counting concatenation**, use RH. Write $\vartheta(y)=\sum_{p\le y}\log p$. The Selberg mean-square estimate can be used in the form

$$
\int_1^{2Y}|\vartheta(y+\lambda y)-\vartheta(y)-\lambda y|^2\,dy
\ll \lambda Y^2(\log Y)^2;
$$

see [Cully-Hugill and Dudek, equation (1) and Theorem 1](https://arxiv.org/pdf/2206.00433#page=2), which give both the attribution to Selberg and a uniform explicit version. Take $Y$ a dyadic integer scale of size between a constant times $\sqrt X$ and $X$, $H=\lceil(\log X)^3\rceil$, and $\lambda=H/(4Y)$. If the integer window $(n,n+H]$ is prime-free with $Y\le n<2Y$, then for every real $y\in[n,n+1)$ the interval $(y,y+\lambda y]$ is contained in that prime-free window: $y+\lambda y<n+1+H/2\le n+H$ for large $X$. Its $\vartheta$ increment vanishes and $\lambda y\ge H/4$. The displayed integral therefore bounds the number of such integer starts in $[Y,2Y)$ by $O(Y(\log Y)^2/H)$. Sum the dyadic scales and discard $O(\sqrt X)$ early starts. This yields $E_{\mathbb P}(X,H)\ll X/\log X$ on RH. As before, the witness count alone guarantees $\pi(X)=X^{1-o(1)}$. Equation (1) gives the analogue of (4) with exceptional term $(\log X)^{-1}$, under RH.

Campbell's displayed maximal-gap estimate obtained under RH was too large for the smooth-interpolation argument used for his Cramér-conditional theorem. The difference here is that (2) estimates the *input mass* of excess multiplicities, so a mean-square short-interval estimate suffices. RH and Cramér's maximal-gap conjecture are different hypotheses; no logical implication from one to the other is asserted. For growing $r$ the results are total-variation estimates, not uniform relative asymptotics for all extremely rare individual words. They assert normality in each base for the corresponding numeral concatenation, not absolute normality of one fixed real across different bases.

## 3. An arbitrary limiting digit law under a prescribed counting curve

The transfer above does not reduce to a global asymptotic even if that asymptotic comes with an extremely small relative error.

**Theorem 2.** Fix $b\ge2$, $0<\eta<1$, and any shift-invariant probability law $\mu$ on one-sided strings over the $b$-digit alphabet. Suppose $F$ is eventually positive, continuously differentiable and strictly increasing, with

$$
F(x)=x^{1-o(1)},\qquad F(x)=o(x),\qquad xF'(x)\asymp F(x).
$$

There is a set $A$ of positive integers with

$$
A(x)=F(x)+O\!\left(F(x)e^{-c(\log x)^\eta}\right)
\tag{5}
$$

for some $c>0$, whose counting concatenation has overlapping word limiting frequencies $\mu$ at every fixed length and along all digit cutoffs. For this same construction, for every integer $1\le H=H(X)=X^{o(1)}$ one has $E_A(X,H)=(1-o(1))X$. The set may depend on the specified base and law. Examples of $F$ include the logarithmic integral and the classical Landau main term $x(\log\log x)^{k-1}/((k-1)!\log x)$ for fixed $k\ge2$.

**Finite words realizing the law.** For each large $s$ choose a length-$s$ word $v^{(s)}$ whose empirical frequencies converge to $\mu$ at every fixed word length. This applies even to a nonergodic $\mu$: take $\lfloor s/d\rfloor$ independent length-$d$ blocks with law given by the length-$d$ marginal of $\mu$, where $d=\lfloor\sqrt{s}\rfloor$, concatenate them and fill the remainder by zeroes. For a word of length $r\le\lfloor(\log_b s)/8\rfloor$, its frequencies within the separate sampled blocks are bounded independent variables with mean $\mu[u]$, by shift invariance. Their average has variance $O(1/\sqrt{s})$. Chebyshev at threshold $s^{-1/16}$ and a union bound over $O_b(s^{1/8})$ words of the indicated lengths give failure probability $O_b(s^{-1/4})$. Starts crossing joins and those in or next to the remainder have relative number $O(r/d+d/s)$. This proves existence of the required deterministic choices for all large $s$.

**Realization by gaps.** Write $t=F^{-1}$ on the eventual range. Then $t(y)=y^{1+o(1)}$, $t(y)/y\to\infty$, and

$$
t'(y)\asymp t(y)/y,
$$

so $t'(y)>1$ eventually. In the shell of indices with $\ell$ base-$b$ digits, put $h_\ell=\lfloor\ell^\eta\rfloor$ and split the shell into complete cells of size $q=b^{\ell-h_\ell}$ by their leading $h_\ell$ digits. Every cell $[M,M+q)$ contains exactly one distinguished index with suffix $v^{(\ell-h_\ell)}$ (including any zeroes at the start of that suffix). We now define an increasing integer sequence $a_m$ by its gaps $w_m=a_{m+1}-a_m$ so that $A=\{a_m:m\ge1\}$. Start at a sufficiently large shell, choosing any increasing initial segment ending at the required first endpoint; this is possible since $t(y)/y\to\infty$.

At every cell boundary set $a_M=\lfloor t(M)\rfloor$. Within $[M,M+q)$ assign gap 1 to each nondistinguished index and gap

$$
\lfloor t(M+q)\rfloor-\lfloor t(M)\rfloor-(q-1)
$$

to the distinguished index. This is a positive integer since $t'>1$ on this range; summing the gaps hits the next prescribed boundary exactly. Both $a_m$ and $t(m)$ stay within that cell's two endpoint values, allowing a rounding error at most 1. Integrating $t'(y)\ll t(y)/y$ over the cell, on which $q/M\ll_b b^{-h_\ell}$, shows that its endpoint difference is $O(t(m)b^{-h_\ell})$. Consequently $a_m=t(m)+O(t(m)b^{-h_\ell})$. For any $x$ with $a_m\le x<a_{m+1}$ the same estimate for $x-t(m)$ holds: $t(m+1)-t(m)=O(t(m)/m)$, and $h_{\ell(m+1)}$ differs by at most one from $h_{\ell(m)}$ at shell boundaries. On this relative neighborhood of $t(m)$, $F'(u)\ll m/t(m)$ by the assumed derivative bounds, or equivalently by integrating $(\log F)'(u)\asymp 1/u$. Thus $|F(x)-m|=O(m b^{-h_\ell})$. Since $m=A(x)$ and $\log m\sim\log x$, this proves (5).

Nondistinguished indices contribute at most one numeral copy per index, hence only $O(A(X)+1)=o(X)$ of the first $X$ copies, apart from a fixed initial segment. Each copy has $O_b(\log X)$ digits and the total has order $X\log X$, by (5), so the nondistinguished digit mass is negligible. The word frequencies in each sufficiently large distinguished index tend uniformly (over that shell's prefixes) to $\mu$: it starts with just $h_\ell=o(\ell)$ free digits, followed by the chosen suffix. To pass to the full string, omit $O(rX)$ starts at its numeral joins; this is negligible at each fixed $r$. A finite initial group of indices has finite total multiplicity, and a partial final numeral adds $O_b(\log X)$ digits. This proves the limiting law at all cutoffs. Conversely, whenever all word-frequency limits of an infinite string exist they must be stationary, since the counts after shifting differ at only the ends. Thus the possible limits at the prescribed counting accuracy include exactly all stationary laws.

Finally the number of distinguished indices up to $A(X)$ is at most $O_b((1+\log X)b^{O((\log X)^\eta)})=X^{o(1)}$. After capping multiplicities at any $H=X^{o(1)}$, the total remaining number of copies is $O(A(X)+1)+H X^{o(1)}=o(X)$. By (2), $E_A(X,H)\ge X-o(X)$; the opposite upper bound is automatic. Choosing a constant-zero law gives nonnormality at the stated counting accuracy, while choosing the uniform Bernoulli law gives normality with vanishing subpower-window coverage. In the prime-like example this concerns artificial sets with a smooth prime counting main term, not any replacement for arithmetic information about the primes.

## References and checks

* A. H. Copeland and P. Erdős, [Note on normal numbers](https://users.renyi.hu/~p_erdos/1946-01.pdf), Bull. Amer. Math. Soc. 52 (1946), 857–860. Their density theorem concatenates the elements of a set, not its possibly heavily repeated counting values. The use of digit-word concentration is a version of the classical normal-number counting argument.
* P. Szüsz and B. Volkmann, [A combinatorial method for constructing normal numbers](https://eudml.org/doc/141745), Forum Math. 6 (1994), 399–414; J. M. Campbell, [The prime-counting Copeland–Erdős constant](https://link.springer.com/article/10.1007/s10474-024-01437-8), Acta Math. Hungar. 173 (2024), 101–111. Campbell's Cramér-conditional Theorem 2 and the RH question can be read in his [open preprint](https://arxiv.org/pdf/2309.13520), §3. The specific placement of the question here is cited to the preprint.
* K. Matomäki and J. Teräväinen, [Almost primes in almost all short intervals II](https://doi.org/10.1090/tran/8869), Trans. Amer. Math. Soc. 376 (2023), 5433–5459, Theorem 1.1. The analytic prime-product estimate is their work.
* A. Selberg, *On the normal density of primes in small intervals, and the difference between consecutive primes*, Arch. Math. Naturvid. 47 (1943), 87–105. For the precise integral form used above see M. Cully-Hugill and A. W. Dudek, [An explicit mean-value estimate for the PNT in intervals](https://arxiv.org/abs/2206.00433), equation (1) and Theorem 1.

As finite consistency checks, the exact truncation inequality was tested for 23,040 combinations of a subset of the first nine integers and cutoffs, the independence of digits on 221 finite residue grids, and the exact cell-gap endpoint rule on 399 finite cells. These checks concern proof identities and endpoint conventions; they are not evidence for RH and do not substitute for the analytic theorems or limiting arguments.
