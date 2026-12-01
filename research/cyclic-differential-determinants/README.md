# Exact determinants of cyclic first-order differential operators

Let $N\ge2$ be given in binary, let $f(x)=\sum_{i=0}^d a_i x^i\in\mathbb Z[x]$, and set
\[
R_N=(\mathbb Z/N\mathbb Z)[x]/(x^N-1),\qquad
\Delta_N(f)=\det_{\,\mathbb Z/N\mathbb Z}\bigl(\partial_x+f(x):R_N\longrightarrow R_N\bigr).
\]
The derivative is defined on this quotient because $N=0$ in the coefficient ring; $f(x)$ denotes multiplication. The determinant is one residue, not the determinant of an expanded integer lift.

For a coefficient ring $R$, let $C_j(G)$ denote multiplication by $G(y)$ on $R[y]/(y^j-1)$ in the cyclic monomial basis. Write
\[
\mathcal N_j(G)=\det C_j(G)=\operatorname{Res}(y^j-1,G).
\]
Write $\mathcal A_j(G)$ for entry $(0,0)$ of $\operatorname{adj} C_j(G)$ over $\mathbb F_2$, with the argument reduced modulo 2. This cofactor is 1 for a $1$-by-$1$ matrix, even when its entry is zero.

## 1. Prime-power formulas and complexity

For $p^e\parallel N$, put $m=N/p$ and
\[
F_p(y)=\sum_{i=0}^d a_i^p y^i-
         \sum_{\substack{0\le i\le d\\p\mid i+1}}a_i y^{(i+1)/p-1}.
\tag{1}
\]

**Theorem.** For every odd $p\mid N$,
\[
\Delta_N(f)\equiv\mathcal N_m(F_p)\pmod{p^e}.
\tag{2}
\]
For $p=2$, the complete list of formulas modulo $2^e$ is
\[
\Delta_N(f)\equiv\mathcal N_m(F_2)+
\begin{cases}
0,&e=1,\\
2\,\mathcal A_m(yF_2),&e=2,\\
2^{e-1}\bigl(\mathcal A_m(yF_2)+\mathcal A_{m/2}(yF_2)^2\bigr),&e\ge3.
\end{cases}
\tag{3}
\]
The cofactor expression in the correction is read in $\mathbb F_2$.

For odd $p>d+1$ the second sum in (1) is absent and the right side of (2) equals $\mathcal N_N(f)$ modulo $p^e$. Thus all odd prime powers with $p>d+1$ can be handled together, by one norm modulo the remaining odd cofactor. Only primes up to $\max(2,d+1)$ are separated individually.

From $N$ and the explicit coefficient list, $\Delta_N(f)$ can be calculated in deterministic polynomial bit time when $f$ is monic, or more generally has unit leading coefficient modulo $N$. For arbitrary coefficients the bound is $2^{O(d)}$ times a polynomial in the bit lengths of $N$ and the coefficient list. Neither bound expands the dimension $N$. The calculation concerns this first-order operator, not general differential systems.

## 2. Two determinant facts for cyclic multiplication

Fix $p^e\parallel N$ and $m=N/p$. Write $E=\operatorname{diag}(0,1,\ldots,m-1)$ in the cyclic basis. Two elementary estimates used below are consequences of the trace identity
\[
\log\det(I+pZ)=\sum_{\ell\ge1}\frac{(-1)^{\ell+1}p^\ell}{\ell}\operatorname{tr}(Z^\ell).
\tag{4}
\]
The identity follows first for an indeterminate in place of $p$ by taking logarithmic derivatives; it then converges in a $p$-adically complete ring of integral coefficients.

We can use (4) even to prove congruences for noninvertible cyclic matrices. Work first with universal cyclic coefficients over $\mathbb Z_{(p)}$, invert the determinant of a generic cyclic matrix, and work in the $p$-adic completion of that localization. The determinant is nonzero modulo $p$ (for example the matrix can specialize to $I$), so multiplication by it is injective modulo $p^e$ on the universal polynomial ring. This follows by reducing first modulo $p$, which is a domain, and then inducting on $e$. Once every inverse in the claimed answer has been cleared to yield a polynomial identity modulo $p^e$, the congruence descends to the polynomial ring and may be specialized. When needed for two blocks $C$ and $C+I$, their determinant product is likewise nonzero on the generic polynomial ring modulo $p$.

**Norm stability.** If two cyclic coefficients $G,G'$ agree modulo $p$, then
\[
\mathcal N_m(G)\equiv\mathcal N_m(G')\pmod{p^e}.
\tag{5}
\]
For $e=1$ this is immediate. Otherwise universally write $C_m(G')=C_m(G)+pC_m(H)$ and use (4) for $Z=C_m(G)^{-1}C_m(H)$. Each $Z^\ell$ is cyclic multiplication, so its trace is a multiple of $m$, of valuation at least $e-1$. Since $\ell-v_p(\ell)\ge1$, every term of (4) is divisible by $p^e$. For odd $p$, log and exp are inverse on $1+pR$ and $pR$ in the completed ring. For $p=2,e\ge2$, the determinant ratio is in $1+4R$ since its reduction modulo 4 is $1+2\operatorname{tr}Z$; log and exp are inverse on that smaller group. This proves (5), and descent gives the statement for arbitrary cyclic coefficients.

**Euler perturbation.** Let $C$ be an invertible generic cyclic matrix and set $Z=C^{-1}E$. For $e\ge2$, $\operatorname{tr}(Z^\ell)$ is divisible by $p^{e-2}$ for every $\ell\ge1$. Indeed, on writing $C^{-1}$ as a sum of cyclic shifts, each summand in a trace is a product of shift coefficients times a sum over $i=0,\ldots,m-1$ of products of integers of the form $(i+k)\bmod m$. Modulo $p^{e-2}$ these can be replaced by $i+k$ since $p^{e-1}\mid m$. For any polynomial $P$ with integral coefficients, its sum on an interval of length $p^b$ is divisible by $p^{b-1}$ for $b\ge1$. To see this, group the integer arguments by their residues modulo $p^{b-1}$; the sum is congruent to $p$ times the preceding sum modulo $p^{b-1}$. Induction and a partition of the $m$ arguments into intervals of length $p^{e-1}$ give the claimed trace bound.

Let $q_k$ be the cyclic coefficients of $C^{-1}$, with indices modulo $m$. The first trace is exactly $q_0m(m-1)/2$. For odd $p$ its valuation is at least $e-1$; for $\ell\ge2$, $\ell-v_p(\ell)\ge2$. Thus (4) gives
\[
\det(C+pE)\equiv\det C\pmod{p^e}\qquad (p\text{ odd}).
\tag{6}
\]
This also holds for $e=1$ by reduction and for any specialized $C$ by polynomial descent.

For $p=2,e=2$, the expansion modulo 4 gives the ratio $1+2q_0$, since $m/2$ is odd. For $p=2,e\ge3$, only the first two terms of (4) can contribute modulo $2^e$. The ratio lies in $1+4R$ by the first trace bound modulo 2. In this case, $m$ is a multiple of $4$ and its exact valuation is $e-1$. Modulo $2^{e-1}$ both $\sum_i i$ and $\sum_i i^2$ equal $2^{e-2}$. Therefore
\[
\operatorname{tr}(Z^2)=\sum_{k\bmod m}q_k q_{-k}
  \sum_{i=0}^{m-1} i\,((i+k)\bmod m)
\equiv 2^{e-2}\bigl(q_0^2+q_{m/2}^2\bigr)\pmod{2^{e-1}}.
\]
In fact the normalized inner sum modulo 2 is $1+k$. The terms from $k$ and $-k$ with $k\ne-k$ cancel, leaving just $0,m/2$, both even. The log, congruent to $2\operatorname{tr}Z-2\operatorname{tr}(Z^2)$, is divisible by $2^{e-1}$, so exponentiating gives
\[
\frac{\det(C+2E)}{\det C}
\equiv 1+2^{e-1}\bigl(q_0+q_0^2+q_{m/2}^2\bigr)\pmod{2^e}
\qquad(e\ge3).
\tag{7}
\]

We need (7) only for the pair $C=C_m(H)$ and $C_m(1+H)$. Set $P=H^2+H$ modulo 2. The sum of the inverse cyclic coefficients of the two blocks, modulo 2, is the coefficient vector $w_k$ of $P^{-1}$ in the length-$m$ cyclic ring, because $H^{-1}+(1+H)^{-1}=P^{-1}$ there. After multiplying the ratios and then multiplying by the unperturbed determinant product, the normalized correction at $e=2$ is $\det C_m(P)\,w_0=\mathcal A_m(P)$ modulo 2. At $e\ge3$ the normalized correction is
\[
\det C_m(P)\bigl(w_0+(w_0+w_{m/2})^2\bigr)
    =\mathcal A_m(P)+\mathcal A_{m/2}(P)^2.
\tag{8}
\]
The quotient to length $m/2$ sends $w_0+w_{m/2}$ to the constant coefficient of the inverse there. In characteristic two $\mathcal N_m(P)=\mathcal N_{m/2}(P)^2$, since $y^m-1=(y^{m/2}-1)^2$. This proves (8) in the localization; the right side is polynomial in the cyclic coefficients, so the combined correction descends and requires no invertibility hypothesis.

## 3. Artin–Hasse conjugation and proof of the formulas

Work modulo $p^e$, with the coefficients $a_i$ independent formal variables. The Artin–Hasse power series
\[
\mathsf E_p(z)=\exp\!\left(\sum_{h\ge0}\frac{z^{p^h}}{p^h}\right)
\]
has $p$-integral coefficients. For example, it equals $\prod_{p\nmid k}(1-z^k)^{-\mu(k)/k}$: the logarithmic coefficient at $z^r$ is $r^{-1}\sum_{k\mid r,\,p\nmid k}\mu(k)$, as required. Each exponent is $p$-integral and the binomial expansion is $p$-integral by continuity from integral exponents.

For $s=i+1$ with $p\nmid s$, put $z_s=a_{s-1}x^s/s$ and take
\[
U(x)=\prod_{1\le s\le d+1,\ p\nmid s} \mathsf E_p(z_s).
\]
It is a unit in the formal coefficient topology. We never specialize its infinite series numerically. Its logarithmic derivative is
\[
U'(x)/U(x)=\sum_{p\nmid s}\sum_{h\ge0}
  s(a_{s-1}/s)^{p^h}x^{s p^h-1}.
\]
Consequently multiplication by $U$ conjugates $\partial_x+f(x)$ to $\partial_x+f(x)-U'/U$. Put $y=x^p$ and
\[
B(y)=\sum_{p\mid s}a_{s-1} y^{s/p},\qquad
G(y)=\sum_{p\nmid s}\sum_{h\ge1}s(a_{s-1}/s)^{p^h} y^{s p^{h-1}},\qquad H=B-G.
\]
Here and below the index $s$ ranges from 1 to $d+1$. The conjugated operator is $x^{-1}(x\partial_x+H(y))$. In the components $x^r(\mathbb Z/p^e\mathbb Z)[y]/(y^m-1)$, $0\le r<p$, the latter operator inside the parentheses has blocks $C_m(r+H)+pE$.

By (6), for odd $p$ we can replace these blocks in the determinant by plain cyclic multiplication. For $p=2$ this gives the uncorrected determinant at $e=1$, and at higher $e$ the difference is the cofactor correction just computed. The unperturbed determinant product is $\mathcal N_m(\prod_{r=0}^{p-1}(r+H))$. By (5) only its argument modulo $p$ matters. There $\prod_r(r+H)=H^p-H$. Each $s$ prime to $p$ satisfies $s^{1-p^h}\equiv1\pmod p$, so $G-G^p$ telescopes modulo $p$ to $\sum_{p\nmid s}a_{s-1}^p y^s$. It follows that
\[
H^p-H = B^p-B+(G-G^p) \equiv yF_p(y)\pmod p.
\]
This is also the polynomial $P$ in (8) for $p=2$. The factor $\det(x^{-1})=(-1)^{N-1}$ combines with $\mathcal N_m(y)=(-1)^{m-1}$ to give $+1$ for odd $p$ and for $p=2,e\ge2$; signs coincide modulo 2 at $e=1$. This proves (2) and (3). The final expressions are polynomial in the $a_i$, so the identity in formal coefficients gives an identity for every actual specialization.

If $p>d+1$, the polynomial $F_p$ from (1) has only the coefficientwise $p$-th powers. The transitivity of norms writes $\mathcal N_N(f)$ as $\mathcal N_m$ of the relative norm along $x^p=y$. The relative norm modulo $p$ is exactly $\sum a_i^p y^i$: generically $x^p-y$ has one root of multiplicity $p$, and the equality is polynomial, so it holds also in the possibly nonreduced quotient. By (5), $\mathcal N_m$ of that relative norm equals $\mathcal N_m(F_p)$ modulo $p^e$. This proves the asserted combined large-prime calculation.

## 4. The computations on small polynomials

For a monic polynomial $F$ of degree $d$, the ordinary norm $\mathcal N_j(F)$ is $(-1)^{jd}\det(C_F^j-I)$, where $C_F$ is the degree-$d$ companion matrix. Binary powering and a small determinant give polynomial bit time. A unit leading coefficient can be scaled out; for $d\ge1$ the local transformation (1) has leading coefficient $a_d^p$, as the subtracted terms have strictly lower degree. Constants are immediate.

For arbitrary leading coefficient the determinant still has a division-free expression useful when $d$ is small. Let $C_F$ be the generic companion over the localization at its leading coefficient $a_d$. The matrix $A_s=a_d\bigwedge^s C_F$ has polynomial entries in all the coefficients, since the only denominators in the companion lie in its last column and a minor uses that column at most once. Take $A_0=[a_d]$. Then
\[
\mathcal N_j(F)=(-1)^{jd}\sum_{s=0}^d(-1)^{d-s}\operatorname{tr}(A_s^j).
\]
For generic roots this follows by expanding $a_d^j\prod_{\lambda:F(\lambda)=0}(\lambda^j-1)$, with the resultant sign as displayed. Thus the identity holds by specialization even if the leading coefficient is a nonunit or is zero in the ring. These matrices give a $2^{O(d)}$ operation bound times a polynomial in $\log j$. For $d=0$ simply use $\mathcal N_j(a_0)=a_0^j$.

The cofactor $\mathcal A_j(P)$ for $P\in\mathbb F_2[y]$ also needs only its degree and $\log j$ as size parameters. The nullity of $C_j(P)$ equals $\deg\gcd(P,y^j-1)$, calculated using binary powering modulo $P$ if $P\ne0$. If the nullity is at least two, the cofactor vanishes. If the nullity is exactly one, the gcd is $y+1$, so both kernels are spanned by the all-ones vector. The adjugate is nonzero at rank $j-1$ and is therefore the all-ones matrix, giving cofactor 1. The case $P=0$ is immediate.

If the nullity is zero, the cofactor is the constant coefficient of the cyclic inverse, since a nonzero determinant over $\mathbb F_2$ is 1. Factor $P=y^v Q$ with $Q(0)=1$ and take the coefficient at $v\bmod j$ of the inverse of $Q$ in the length-$j$ cyclic quotient. Choose $B_0$ of degree less than $\deg Q$ so that $B_0(y)(y^j-1)\equiv-1\bmod Q$; for $Q=1$ take $B_0=0$. Then the cyclic inverse in degree less than $j$ is $[1+B_0(y)(y^j-1)]/Q(y)$. For any index below $j$ the coefficient equals the corresponding ordinary power-series coefficient of $(1-B_0(y))/Q(y)$. That coefficient follows from a linear recurrence of order at most $\deg Q$, by binary powering, without constructing the full series or inverse.

Finally, separate prime powers only at primes at most $\max(2,d+1)$ by bounded enumeration and elementary division, leaving the remaining odd modulus intact. Evaluate the local formulas and the single large-prime norm, then use the Chinese remainder theorem. This gives the stated bit bounds.

## Boundaries, precedence, and checks

- At $N=p$ odd and $f=x^{p-1}$ the ordinary norm is 1, whereas $\partial_x+x^{p-1}$ is a single cyclic shift with weights $i+1$, one of which vanishes modulo $p$. Thus the cutoff $p>d+1$ for dropping the correction to the coefficient polynomial cannot be replaced by $p\ge d+1$.
- At $N=8,f=1+x$ the local polynomial is $F_2=y$. The ordinary norm is $\mathcal N_4(y)=-1\equiv7$, while $\Delta_8(f)=3$. Indeed, for $P=y^2$ the cofactor at length 4 is zero and at length 2 equals 1. The half-length term cannot simply be dropped.
- The coefficient correction in characteristic $p$ is the familiar rank-one $p$-curvature expression from [Jacobson's derivation formula](https://doi.org/10.1090/S0002-9947-1937-1501922-7), in the form recorded as [Theorem 3.12 in the arithmetic survey](https://xavier.caruso.ovh/papers/publis/pcurv-survey.pdf#page=27). The p-integral gauge uses the classical Artin–Hasse exponential and its product formula; see [the Artin–Hasse integrality discussion](https://people.math.harvard.edu/~lurie/205notes/Lecture7-Exponential.pdf#page=3). The monic companion formula belongs to the classical theory of [cyclic resultants](https://arxiv.org/abs/math/0411414). These precedents do not supply the Euler determinant congruences modulo higher prime powers or the two-adic cofactor calculation above.
- Internal checks, separate from the proof: direct determinants of the full cyclic differential matrix agreed with 2,130 odd-prime nonresonant cases, 3,520 odd-prime cases allowing resonance and degree larger than the cycle length, and 1,664 two-adic cases. A separate 3,200 small cases compared the cofactor rule to direct minors over $\mathbb F_2$. These are finite checks of the identities, not an external review.
