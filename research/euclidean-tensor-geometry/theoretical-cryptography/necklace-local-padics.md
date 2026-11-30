# Local isometries and a 3-adic fold for primitive necklace polynomials

For a positive integer $n$, let
$$
U_n(X)=\sum_{d\mid n}\mu(n/d)X^d,\qquad M_n(X)=U_n(X)/n.
$$
Thus $M_n(a)$ counts primitive necklaces with $n$ positions and $a$ colors for positive integral $a$. This note describes the local map of $U_n$ on the principal-unit disks centered at $+1$ and $-1$, not the complexity of evaluating it at a general binary index.

For a prime $\ell$ put $s=1$ if $\ell$ is odd and $s=2$ if $\ell=2$. For $n\ge3$ and $\varepsilon\in\{1,-1\}$, write
$$
c_\varepsilon=\varepsilon U_n'(\varepsilon),\qquad
P_\varepsilon(z)=\frac{U_n(\varepsilon(1+\ell^s z))}{\ell^s c_\varepsilon}.
$$

**Theorem.** The scaling denominator is nonzero and $P_\varepsilon\in\mathbb Z_\ell[z]$. It is a surjective isometry of $\mathbb Z_\ell$, except when all of the following hold:
$$
\ell=3,\qquad \varepsilon=-1,\qquad n=2m\text{ with }m>1\text{ odd},\qquad
3\nmid J_2(m)/\varphi(m).
$$
Here $J_j$ denotes the $j$-th Jordan totient. In the exceptional case put $G=P_{-1}$ and $A=J_2(m)/\varphi(m)\bmod3$. Then $G(z)\equiv z+Az^2\bmod3$. Its two noncritical residue disks each map bijectively onto $3\mathbb Z_3$. The third disk contains a unique critical point $z_c\equiv A\bmod3$; on this disk, an isometric change of coordinate identifies the map with
$$
y\longmapsto G(z_c)+c y^2,\qquad y\in3\mathbb Z_3,\qquad c=G''(z_c)/2\in\mathbb Z_3^\times.
$$

## 1. Finite coefficient expansions

Write
$$
C_j^\varepsilon=\sum_{d\mid n}\mu(n/d)\varepsilon^d d^j .
$$
On the positive disk $C_j^+=J_j(n)$. On the negative disk the formulas are
$$
C_j^-=
\begin{cases}
-J_j(n), & n\text{ odd},\\
J_j(n), & 4\mid n,\\
(2^j+1)J_j(m), & n=2m,\ m\text{ odd}.
\end{cases}
$$
For $4\mid n$ every nonzero term has even exponent, since $\mu(n/d)\ne0$ leaves at least one factor of $2$ in $d$. For $n=2m$, splitting divisors into $d$ and $2d$ for $d\mid m$ gives the last formula. In all cases under consideration $C_0^\varepsilon=0$, since $J_0(u)=0$ for $u>1$. Also $C_1^\varepsilon=c_\varepsilon$. In particular the negative disk for $n=2m$ has $c_-=3\varphi(m)$.

If $s(k,j)$ are the signed Stirling numbers of the first kind, then
$$
[u^k]U_n(\varepsilon(1+u))
=\frac{1}{k!}\sum_{j=1}^{k}s(k,j)C_j^\varepsilon
\quad (k\ge1).
$$
This is simply the expansion of $k!\binom dk$ in powers of $d$. For $j\ge1$, the integer $J_j(u)$ is divisible by $\varphi(u)$: in the local factors, $p^j-1$ is divisible by $p-1$, and $p^{j(e-1)}$ by $p^{e-1}$ for $p^e\parallel u$.

## 2. The isometric cases

Outside the case $\ell=3,\varepsilon=-1,n=2m$ with $m$ odd, every $C_j^\varepsilon/c_\varepsilon$ is integral at $\ell$. The coefficients of $P_\varepsilon$ in degrees $k\ge2$ therefore have valuation at least
$$
s(k-1)-\nu_\ell(k!)\ge1.
$$
For odd $\ell$, use $\nu_\ell(k!)\le(k-1)/2$; at $2$ use $\nu_2(k!)\le k-1$. The linear coefficient is $1$. Hence $P_\varepsilon(z)=z+\ell R(z)$ for a polynomial $R$ over $\mathbb Z_\ell$. The difference $R(z)-R(w)$ lies in $(z-w)\mathbb Z_\ell$, so the map is an isometry. It induces a permutation at each finite precision by injectivity on the finite residue ring. Passing to the compatible inverse limit gives surjectivity.

Equivalently, on such a disk
$$
\nu_\ell(M_n(x)-M_n(y))
=\nu_\ell(x-y)+\nu_\ell(c_\varepsilon)-\nu_\ell(n),
$$
and the image of $M_n$ on the disk is $(\ell^s c_\varepsilon/n)\mathbb Z_\ell$.

## 3. The negative 3-adic disk for $n=2m$

Take odd $m>1$, with $G(z)=U_{2m}(-1-3z)/(9\varphi(m))$. Here $C_1^-=3\varphi(m)$, $C_2^-=5 J_2(m)$ and $C_3^-=9 J_3(m)$. The quadratic coefficient is
$$
\frac{5 J_2(m)/\varphi(m)-3}{2}\equiv A\pmod3 .
$$
The cubic coefficient is divisible by $3$ because $2C_1^- -3C_2^-+C_3^-$ is divisible by $3\varphi(m)$. For degrees $k\ge4$ the lower bound $k-2-\nu_3(k!)\ge1$ follows from the same Stirling expansion. Thus $G\in\mathbb Z_3[z]$ and reduces to $z+Az^2\bmod3$.

For $A=0$ the preceding isometric argument applies unchanged. The nonzero case is precisely when $9\nmid m$ and no prime divisor of $m$ is $2\bmod3$, since
$$
J_2(m)/\varphi(m)=\prod_{p^e\parallel m}p^{e-1}(p+1).
$$
For $A\ne0$, the residue disks $z\equiv0,-A\bmod3$ are regular: $G'(z)$ is a unit on each and $G\equiv0\bmod3$. Hensel's lemma gives a unique solution of $G(z)=w$ in each regular disk for any $w\in3\mathbb Z_3$. The remaining disk is $z\equiv A\bmod3$. The reduction of $G'$ has a simple zero there, since $G''\equiv2A\bmod3$; Hensel's lemma gives its unique lift $z_c$. Furthermore $G(z_c)\equiv2A\ne0\bmod3$.

For $t\in3\mathbb Z_3$ the exact Taylor identity is
$$
G(z_c+t)-G(z_c)=c t^2(1+tR_1(t)),\qquad c=G''(z_c)/2\in\mathbb Z_3^\times,
$$
where $R_1(t)$ has integral 3-adic coefficients. Let $h(t)\equiv1\bmod3$ be the unique square root of $1+tR_1(t)$, supplied by Hensel. As $h(t)+h(u)$ is a unit, the difference-of-squares identity gives $\nu_3(h(t)-h(u))\ge\nu_3(t-u)$. Consequently $t\mapsto t h(t)$ is an isometry of $3\mathbb Z_3$ onto itself by the same finite-residue argument. In this coordinate the critical-disk map has the stated quadratic form; its image is $G(z_c)+9c(\mathbb Z_3)^2$. The critical value has one preimage on that disk, and every other value in that image has two.

In the nonzero case $U_n$ has exactly two simple zeros on the negative principal-unit disk centered at $X=-1$, corresponding to $z=0$ and a unique $z\equiv-A\bmod3$. The latter gives a 3-adic unit that is not a root of unity: the only roots of unity in $\mathbb Q_3$ are $1$ and $-1$. For instance $n=14$ gives $A=8\bmod3$ and
$$
U_{14}(X)=(X^7-X)(X^7+X-1),
$$
with the second factor contributing the additional root. In contrast $n=10$ gives $A=6\bmod3=0$.

## 4. Integer-color valuations

For odd integer $a\ge3$ and $n\ge3$, the two dyadic branches have $\nu_2(c_\varepsilon)=\nu_2(\varphi(n))$. Choosing the sign making $a\equiv\varepsilon\bmod4$ and comparing $a$ with $\varepsilon$ gives
$$
\nu_2(M_n(a))=\max\{\nu_2(a-1),\nu_2(a+1)\}+\nu_2(\varphi(n))-\nu_2(n).
$$
For $n=1,2$ use $M_1(a)=a$ and $M_2(a)=a(a-1)/2$. For any prime $\ell$ dividing a positive integer $a\ge2$, there is a separate single-dominant-term formula:
$$
\nu_\ell(M_n(a))=\frac n{\operatorname{rad} n}\nu_\ell(a)-\nu_\ell(n).
$$
Indeed $n/\operatorname{rad} n$ is the unique least exponent with nonzero coefficient in $U_n$, and its coefficient is $\pm1$.

## Context and checks

[Chebolu, Mináč, Nguyen and Tân, arXiv:2605.11445, §4](https://arxiv.org/abs/2605.11445) use the Jordan-totient power moments and the Taylor expansion in exponential coordinates to study real-variable behavior. [Hyde, *Cyclotomic factors of necklace polynomials*, §2](https://doi.org/10.4064/aa210304-11-5) develops the necklace-operator and root-of-unity description. The local assertions here use a finite binomial expansion, coefficient valuations, and a Hensel analysis of the exceptional disk. They do not imply a polynomial-bit algorithm for general necklace evaluation, a method to evaluate the totient scales at general binary $n$, or an integer-factorization result.

Small exact checks covered 411 ordinary choices of $(n,\ell,\varepsilon)$ at precision $\ell^2$, plus 13 cases of the negative 3-adic branch at precision $3^4$. Five of the latter had a critical disk and its image was also checked against the quadratic model. Direct integer evaluation checked 2625 dyadic cases, $1\le n\le75$ and $2\le a\le36$. The finite checks supplement the proof.
