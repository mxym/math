# A quantitative lower bound on gaps between integers with at most two prime factors

Research note with a written proof and author checks. This version has not received independent whole-proof review or external peer review. No priority claim is made.

## 1. Statement and scope

Let $\Omega$ count prime factors with multiplicity. Let $G_{\le2}(X)$ be the largest gap with both endpoints at most $X$ in the increasing sequence of positive integers $n$ with $\Omega(n)\le2$ (including $1$). Unconditionally, for all sufficiently large $X$,
$
G_{\le2}(X)\gg
\frac{\log X\,\log_2 X\,\log_4 X}{\log_3 X}.
\tag{1}
$
Here $\log_j$ denotes $j$-fold natural logarithm. The scale coincides with Ford–Green–Konyagin–Maynard–Tao's 2018 lower bound for the maximal ordinary prime gap; their theorem is not used as a black box, and a prime-free gap need not be semiprime-free. The qualitative #1139 statement was already proved in 2026. For (1), a small set of zero-hit offsets receives two prime divisors in disjoint bands, whereas the larger set of one-hit offsets receives one in their union. Nothing here treats pointwise upper bounds, exact asymptotic order, or $\Omega\le k$ for $k\ge3$.

## 2. A mixed short-translates lemma

Put $Q=\prod_{p\le x}p$, $z=x^6$, $y_1=\exp((\log x)^{3/2})$, and $y=\exp(x/(\log x)^5)$. Define three possible prime bands $I_F=(z,y]$, $I_L=(z,y_1]$, $I_H=(y_1,y]$. Let $x<H_0\le x(\log x)^2$ and $0\le b<Q$. There are two finite disjoint sets $S_1,S_0\subseteq [1,H_0]\cap\mathbb Z$, of cardinalities $k_1,k_0$, respectively. Ask that each $b+Qt+s$, $s\in S_1$, have a prime divisor in $I_F$, and that each $b+Qt+s$, $s\in S_0$, have one in each of $I_L,I_H$. For some absolute $\delta>0$ these requirements have a simultaneous solution $1\le t\le e^x$ whenever
$
k_1+k_0\frac{\log x}{\log_2 x}\le\delta x.
\tag{2}
$
All estimates are uniform over the offset sets and the shift $b$. The two hits asked of a single offset are necessarily distinct primes. The proof follows the reciprocal-logarithm square-weight strategy of OpenAI's short-translates proposition, but redoes the heterogeneous cost and covariance steps.

### 2.1. One-band estimates

For a band $(Z,Y]$ among the three, let $P$ be its prime product and put
$
B=\sum_{d\mid P,\ d>1}\frac1{\varphi(d)\log d},\qquad
a(1)=1,\quad a(d)=-\frac1{B\log d}\quad(d>1).
$
Write $\beta=1/\log y$ and $A_\gamma=\sum_{d\mid P}a(d)^2d^\gamma/\varphi(d)$, with $A=A_0$. Uniformly across the three bands,
$
B=V(Z)\log\!\frac{\log Y}{\log Z}+O(1/\log Z),\quad
V(Z)=\prod_{p\le Z}(1-1/p)\asymp1/\log Z.
\tag{3}
$
Indeed, Ford's sieve summation theorem (Theorem 4.4, p. 47) applied to $g(p)=1_{p>Z}/p$ has dimension 1 and loss $L\ll\log Z$, with other hypotheses absolute by Mertens. Thus $\sum_{d\le v,\ (d,\prod_{p\le Z}p)=1}\mu^2(d)/\varphi(d)=V(Z)\log v+O(1)$ uniformly for $v\ge2$. Partial summation up to $Y$ gives (3) for $d\le Y$. For $d>Y$, the total is $\ll U_0/\log Y\ll1/\log Z$ where $U_\gamma=\prod_{Z<p\le Y}(1+p^\gamma/(p-1))$. Mertens gives $U_0\asymp\log Y/\log Z$, and $U_\gamma/U_0\ll1$ for $0\le\gamma\le2\beta$, since $\log(U_\gamma/U_0)\le\sum_{p\le Y}(p^\gamma-1)/p\ll\gamma\log Y$. In particular
$
B_F\asymp 1,\qquad B_L\asymp\frac{\log_2 x}{\log x},\qquad B_H\asymp\frac1{\sqrt{\log x}},
\tag{4}
$
and all $B\log Z$ tend to infinity, so $|a(d)|\le1$ for large $x$. The defining cancellation is $\sum_{d\mid P}a(d)/\varphi(d)=0$.

The following uniform estimates hold for $0\le\gamma\le2\beta$:
$
\sum_{d\mid P,\ d>1}\frac{|a(d)|d^\gamma}{\varphi(d)}\ll1,\qquad
1\le A\le A_\gamma\le A+C\gamma/B,\qquad
\sum_{d\mid P,\ p\mid d}\frac{|a(d)|}{\varphi(d)}\ll1/p.
\tag{5}
$
For the first, $d\le Y$ contributes at most $e^2$ by normalization; the tail is $\ll U_\gamma/(B\log Y)\ll 1/(B\log Z)$. For the second, use $d^\gamma-1\le\gamma d^\gamma\log d$ and $a(d)^2\log d=|a(d)|/B$. For the last, write $d=pe$ with $e\mid P/p$; the $e=1$ contribution is $\ll1/(pB\log Z)$, and $\log(pe)\ge\log e$ for $e>1$ gives $\ll1/p$ by normalization. No lower bound of constant size on the two smaller band values $B_L,B_H$ has been assumed.

### 2.2. Mixed-coordinate square weight and mean

Index each requirement by a label $i$, so there are $k=k_1+2k_0$ labels; a repeated offset has disjoint allowed prime bands. Label $i$ uses the linear form $L_i(t)=b+Qt+s_i$, its own $P_i,B_i,a_i,A_{i,\gamma}$, and on allowed primes
$
\psi_{i,p}(t)=\frac{1-p\,1_{p\mid L_i(t)}}{p-1},
\qquad
\psi_{i,d}=\prod_{p\mid d}\psi_{i,p}.
$
Use $T=\lfloor e^x\rfloor$, $D=e^{\kappa x}$ with absolute $0<\kappa<1/3$, and $u=\beta\log D=\kappa(\log x)^5$. Let $R$ be the sum of $\prod_i a_i(d_i)\psi_{i,d_i}(t)$ over $d_i\mid P_i$ with pairwise coprime $d_i$ and $\prod_i d_i\le D$. Let $\mathbb E$ denote the average over the complete period modulo the product of all auxiliary primes; let $\mathbb E_T$ denote the average over $[1,T]\cap\mathbb Z$. The case $k=0$ is immediate and excluded below.

Expanding $R$ in indicator products, the sum of absolute coefficients is at most
$
\sum_{n\le D,\ p\mid n\Rightarrow p>z}k^{\omega(n)}\prod_{p\mid n}\frac{p+1}{p-1}\le D^{3/2}
\tag{6}
$
for large $x$, where the sum may be restricted to squarefree $n$. Indeed each prime has at most $k$ label choices, the displayed product is at most 2 since $\omega(n)\le\log D/\log z$, and $k=O(x)$ by (2). Each compatible indicator system is one residue class modulo a squarefree product, not a union of classes; errors in the incomplete averages of these terms are bounded by $1/T$. Consequently $\mathbb E_T R^2=\mathbb E R^2+O(D^3/T)$.

For the complete moments, $\psi_{i,p}$ is centered with variance $1/(p-1)$, and when the same prime occurs in two distinct labels their offsets are different. In fact, repeated offsets never share allowable primes, and differing offsets differ by $<H_0<z$. Thus distinct simultaneous label assignments at this $p$ have covariance $-1/(p-1)^2$, or correlation $-1/(p-1)$. A prime appearing in just one divisor tuple forces zero cross-term. If both tuples have product $n$, sum the normalized absolute off-diagonal correlations against a fixed tuple by at most $\prod_{p\mid n}(1+(k-1)/(p-1))-1\ll k\log D/z$. Symmetry and $2|ab|\le a^2+b^2$ then bound the whole off-diagonal by $O(k\log D/z)$ times the diagonal, even with arbitrary real tuple coefficients and with any label omitted.

Let $\mathcal A=\prod_i A_{i,0}\ge1$, $\mathcal B=\sum_i 1/B_i$. By (4), $\mathcal B\le C_1\delta x$ in (2). The unrestricted diagonal mass is $\mathcal A$. The discarded part with product $>D$ has mass $\le D^{-\beta}\prod_i A_{i,\beta}\le\mathcal A\exp(-u+C\beta\mathcal B)$ by (5). The parts with a shared prime among two labels have mass $\ll\mathcal A k^2\sum_{p>z}p^{-2}\ll\mathcal A k^2/z$ by (5) and $|a|\le1$. Choose $\delta$ absolute so that $2C\mathcal B\le\log D$ for all covered data. The complete-moment comparison and (6) then give
$
\mathbb E_T R^2=(1+o(1))\mathcal A.
\tag{7}
$

### 2.3. Mixed defects and simultaneous placement

On the event that label $i$ has no divisor from its band, replace $\psi_{i,d}$ by $1/\varphi(d)$, obtaining a sum $R_i$ with ${R^2}1_{\{\text{label }i\text{ unhit}\}}\le R_i^2$. In the indicator expansion this sets all indicators *of the omitted label* to zero; the absolute coefficient budget (6) is still valid. For a tuple of the other labels with product $m\le D$, its coefficient is multiplied by
$
\epsilon_i(m)=\sum_{\substack{d\mid P_i,\ (d,m)=1\\d\le D/m}}\frac{a_i(d)}{\varphi(d)}.
$
Full cancellation and (5) yield $0\le\epsilon_i(m)\ll(m/D)^\beta+\log D/z$: the first part is the tail beyond $D/m$, the other is the union over primes dividing $m$. Apply the arbitrary-coefficient complete-moment bound to $R_i$, and then drop restrictions on the remaining tuples. Uniformly in $i$,
$
\mathbb E_T R_i^2
\ll \mathcal A\!\left(e^{-u}+(\log D/z)^2\right)+D^3/T .
\tag{8}
$
Here $D^{-2\beta}\prod_{j\ne i} A_{j,2\beta}\le\mathcal A e^{-u}$ uses $2C\mathcal B\le\log D$. The sum of (8) over $k=O(x)$ is $o(\mathcal A)$. If all $t$ had an unhit label, that sum would be at least (7). This proves the mixed lemma. Treating the two labels of a repeated offset as overlapping bands would break the local covariance argument and would also permit their hits to be the same prime; the disjoint split is essential.

## 3. Creating sparse sets of zero and one small hits

Use $H_0=\lfloor\eta x(\log x)\log_3 x/\log_2 x\rfloor$ for a fixed small absolute $\eta>0$, $w=(\log x)^4$, and $v=H_0^{\log_3 x/(5\log_2 x)}$. For large $x$, $2H_0/x<w<v<x/2$, and $\log H_0\sim\log x$. Assign zero residue modulo $p$ for $p\le w$ or $v<p\le x/2$. For primes $w<p\le v$, choose independent uniform residues. For the remaining primes $x/2<p\le x$ any residues are allowed; for analysis count only hits from $p\le x/2$. Let $C_j$ count offsets with exactly $j\in\{0,1\}$ fixed-zero hits before the random stage.

We use a classical smooth bound $\Psi(H_0,v)\ll H_0/(\log x)^3$, matching OpenAI §3. For completeness, $u_0=\log H_0/\log v=5\log_2 x/\log_3 x$ and $\sigma=1-\log u_0/\log v$. Rankin bounds $\Psi(H_0,v)\le H_0^\sigma\prod_{p\le v}(1-p^{-\sigma})^{-1}\ll H_0\log v \exp(-u_0\log u_0+O(u_0))$. The last estimate uses Mertens and $p^{1-\sigma}-1\le (u_0-1)\log p/\log v$; the sums of terms quadratic in $p^{-\sigma}$ are bounded uniformly because $\sigma\to1$. Since $u_0\log u_0=(5+o(1))\log_2 x$, the claimed saving follows.

If no fixed-zero prime hits an offset, an offset with a prime factor $q>x/2$ must itself equal that prime: otherwise the complementary factor lies in $[2,2H_0/x]\subset[2,w]$, giving a small hit. The remaining offsets are $v$-smooth. Thus $C_0\ll H_0/\log x$.

For a single fixed-zero hit, there are two cases.
* If the prime is $p\le w$, write $n=p^a m$, $(p,m)=1$. The part where $m$ has no prime $>x/2$ is $v$-smooth. If $m$ has a prime $q>x/2$, then $m=q$, since any other prime divisor of $m$ exceeds $w$. Necessarily $p^a\le2H_0/x$. The count of such offsets is $\ll (H_0/\log x)\sum_{p\le w}\sum_{a\ge1}p^{-a}\ll (H_0/\log x)(1+\log\log w)$.
* If the hit is $v<p\le x/2$, write $n=p^a m$, where all prime factors of $m$ lie in $(w,v]$. A prime $>x/2$ in $m$ would give $n>H_0$. Terms $a\ge2$ contribute $O(H_0/v)$ using $\sum_{p>v}\sum_{a\ge2}p^{-a}\ll1/v$. For $a=1$ and $m\le\sqrt{H_0}$, the count is $\ll(H_0/\log x)\sum_m m^{-1}\ll(H_0/\log x)\log v/\log w$, summing over this multiplicative semigroup. For $m>\sqrt{H_0}$, use $\pi(H_0/m)\ll H_0/(m\log v)$ whenever $H_0/m\ge v$; otherwise it contributes zero. Put $\theta=1/\log v$. The harmonic tail on this semigroup is
$
\sum_{m>\sqrt{H_0}}m^{-1}
\le e^{-u_0/2}\prod_{w<p\le v}(1-p^{-1+\theta})^{-1}
\ll e^{-u_0/2}\frac{\log v}{\log w}.
$
Indeed the ratio to the unshifted product is $O(1)$ by $\sum_{p\le v}(p^\theta-1)/p=O(1)$ and bounded-away-from-zero Euler denominators. The extra factor $\log x/\log v=O(u_0)$ is then absorbed by $e^{-u_0/2}$.

These cases prove $C_1\ll(H_0/\log x)\log v/\log w$, since this logarithmic ratio dominates $1+\log\log w$ and the other small terms.

For any fixed offset, the probabilities of zero and exactly one random hit are
$
\rho=\prod_{w<p\le v}(1-1/p)\asymp
\frac{\log w}{\log v}\asymp\frac{(\log_2 x)^2}{\log x\,\log_3 x},
\qquad
\rho'\,=\,\rho\sum_{w<p\le v}(p-1)^{-1}\ll \rho\log_2 x.
$
Dependence between different offsets is immaterial for expectation. If $Z_j$ counts those with exactly $j$ combined hits, now
$
\mathbb E Z_0=C_0\rho\ll \eta x\,\frac{\log_2 x}{\log x},
\quad
\mathbb E Z_1=C_0\rho'+C_1\rho\ll \frac{H_0}{\log x}
\ll \eta x\,\frac{\log_3 x}{\log_2 x}.
\tag{9}
$
The first term in the second expectation has the claimed bound because $\rho\log_2 x=o(1)$. By two Markov inequalities there is an assignment where both counts satisfy (9), e.g. after multiplying the two thresholds by 4. Use these $Z_1$ and $Z_0$ offsets as $S_1$ and $S_0$. Fix $\eta$ small enough that the absolute constants in the two bounds ensure (2) for all sufficiently large $x$.

## 4. Interval and endpoint

CRT supplies $0\le b<Q$ realizing the small-prime residue assignments as $b\equiv-a_p\pmod p$. For $N=b+Qt$ chosen by the lemma, every $N+s$ with $1\le s\le H_0$ has two distinct certified prime divisors, coming from small hits, auxiliary hits, or both. The product of these two primes is $\le y^2<Q<N+s$ for large $x$, because $2\log y=o(x)$ and $\log Q\sim x$. Thus each value has a nontrivial quotient by the product and indeed $\Omega(N+s)\ge3$, not merely $\ge2$. Also $N+H_0\le\exp((2+o(1))x)$ by PNT. Taking $x=(\log X)/3$ permits a prime in $(N+H_0,2(N+H_0)]$ below $X$ by Bertrand; the last eligible integer at or below $N$ exists since $1$ is eligible. The argument gives a gap $\ge H_0$ for every sufficiently large $X$, establishing (1).

## 5. Nearest source comparison and proof checks

* OpenAI, “Improved long gaps between primes” (2026), §3 for the one-hit smooth cutoff and §4, Lemmas 4.1–4.3, for the singly sourced weight, including the auxiliary prime bounds. It is the primary technical antecedent and should be credited accordingly. Proposition 1.2 itself covers one prime band per distinct offset, not the two-band requests in §2 here. https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/long_gaps.pdf
* Kevin Ford, Sieve Methods notes, §4.3 Theorem 4.4, p. 47; the $L$-dependent error is essential for the band estimates. https://ford126.web.illinois.edu/sieve2023.pdf
* Logan Eberwein, “Erdős Problem #1139: An Alternative Proof via Short Translates,” November 2026, entry with release-notes proof comparison: https://github.com/loganeberwein/open-problems/releases/tag/1139-v2.0 . The direct archive PDF was not accessible in this check. The author's release describes the top-prime patch and one short translate for singly hit positions; its stated result is qualitative. Bruce Lee's independently checked formal proof solves that same limsup statement, reported in the merged Formal Conjectures PR https://github.com/google-deepmind/formal-conjectures/pull/8263 ; it uses CRT, randomized residues, bands and a second-moment bound, and patches with reserve squares. Liam Price's June 2026 earlier qualitative proof using the Green–Tao linear forms theorem is credited in both sources; original manuscript not retrieved. Direct quantitative matches were not found by this targeted check, but source access limits prohibit a priority or record claim.
* Ford–Green–Konyagin–Maynard–Tao, “Long gaps between primes,” JAMS 31 (2018), 65–105 (https://arxiv.org/abs/1412.5029), provides the historical scale comparison for primes only. None of these comparisons supplies the desired semiprime-free interval from a prime-free interval alone.
* Critical checks: pre-sieve counts hits at distinct primes; $p^a$ is handled despite one hit and not assumed to be two. Single-hit medium cases require the separate harmonic large-$m$ tail. Two auxiliary requirements for one offset use disjoint bands; the full band belongs only to different offsets. $\sum B_i^{-1}$, not the number of forms, controls the mixed truncation. The product of the two forced divisors must be strictly smaller than the values, and both gap endpoints below $X$.
