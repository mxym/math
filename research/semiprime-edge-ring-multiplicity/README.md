# The Hilbert multiplicity of the semiprime edge ring

Research note with a written proof and author checks. This version has not received independent whole-proof review or external peer review. This is an asymptotic for an abstract graded algebra.

## Theorem and scope

Write $\pi_{\rm pr}(u)$ for the prime counting function and $\pi$ for the circle constant. For real $X\ge4$, any field $K$, and one variable $x_p$ per prime $p\le X/2$, consider the standard graded algebra
$
\mathcal R_X=K[x_p x_q:\ p,q\text{ prime},\ pq\le X],\qquad\deg(x_p x_q)=1.
$
Squares are included. Its multiplicity $e_X$ is the leading Hilbert coefficient multiplied by $(\dim\mathcal R_X-1)!$. Equivalently, for fixed $X$, the number of distinct products of $d$ semiprimes each at most $X$, with repeated semiprimes allowed, is $e_Xd^{r-1}/(r-1)!+O_X(d^{r-2})$ as $d\to\infty$, where $r=\pi_{\rm pr}(X/2)$ (with the one-dimensional case interpreted as Hilbert function identically 1).

Put $R=\sqrt X,\ L=\log R$. Then
$
\boxed{\quad
\log e_X
=\frac R L\left[\pi+\frac{\pi}{L}
+\frac{2\pi+\pi^3/8}{L^2}+O(L^{-3})\right]
=\pi\pi_{\rm pr}(R)+\frac{\pi^3}{8}\frac R{L^3}+O(R/L^4).
\quad}
$
All logs are natural. The constants in the big O are absolute. In particular $\log e_X\sim 2\pi\sqrt X/\log X$. No claim is made for the squarefree-only algebra or for jointly growing $d$ and $X$.

## 1. A volume and an exact weighted path formula

Let $p_1<\cdots<p_c$ be the primes at most $R$; all remaining variables have primes $q$ in $(R,X/2]$. The latter are ordered increasingly, and group $i$ consists of the $q$'s with exactly $i$ neighbors, namely $p_1,\ldots,p_i$ with $p_jq\le X$. Every small-small pair, including each repeated prime, is allowed; no large-large pair is allowed. Let $x_i$ denote a nonnegative real exponent coordinate on a small prime, $y_q$ one on a large prime, $z_i=\sum_{q\text{ in group }i}y_q$, and $s_i=\sum_{h\le i}x_h$.

An integer vector in the hyperplane $\sum x_i+\sum_q y_q=2d$ is a degree-$d$ monomial of the algebra exactly when
$
 s_i\ge \sum_{h\le i}z_h \qquad(1\le i\le c).                 \tag{1}
$
Necessity counts the units on the large primes in the first $i$ groups. For sufficiency, process the large groups in increasing order. At each stage all previously assigned units used small neighbors within the current prefix; the inequality leaves at least $z_i$ free units among its small primes. Match accordingly. The remaining small units have even total; pair arbitrarily, allowing repeated types. This proves sufficiency over the integers without any further congruence. The simplex region (1) in total 2 contains the affine independent exponent vectors $2\mathbf e_{p_1}$ and $\mathbf e_{p_1}+\mathbf e_p$ for all $p\ne p_1$, so it has dimension $r-1$. Counting its integer dilates by ordinary lattice Riemann sums (or Ehrhart volume) gives the stated Hilbert leading coefficient. In free coordinates the total-2 simplex has volume $2^{r-1}/(r-1)!$. Independent rate-1 exponentials, divided by their total, are uniform on the total-1 simplex, and (1) is homogeneous. Thus
$
 e_X=2^{r-1}\Pr\{(1)\text{ for independent rate-1 exponential coordinates}\}.  \tag{2}
$

Set $\rho_i=s_i-\sum_{h\le i}z_h\ge0$, $\rho_0=0$. At fixed $y$, this triangular change has determinant 1, and $x_i\ge0$ is $\rho_{i-1}\le\rho_i+z_i$. Total exponent equals $\rho_c+2\sum_q y_q$. In (2) give $\rho_c$ the rate-1 exponential density and each $y_q$ an independent rate-2 exponential density; the resulting factor is $2^{c-1}$ times the expected volume in $\rho_1,\ldots,\rho_{c-1}$. Define
$
 u_j=2\Big(\rho_c+\sum_{h=c-j+1}^c z_h-\rho_{c-j}\Big),\qquad 1\le j\le c-1.
$
The conditions become $0\le u_1\le\cdots\le u_{c-1}$, and
$
 u_j\le E_0+\sum_{a=1}^{A_j}E_a,\qquad
 A_j=\pi_{\rm pr}(R^2/p_{c-j+1})-\pi_{\rm pr}(R),                \tag{3}
$
where $E_0=2\rho_c$ is rate $1/2$ and $E_a=2y_{q_a}$ are rate 1. Specifically, group $h\ge c-j+1$ means $q\le R^2/p_{c-j+1}$, hence a prefix in increasing $q$. The Jacobian cancels $2^{c-1}$. Split the u-region by the successive intervals of lengths $E_0,E_1,\ldots$. If $a_j$ denotes the interval of $u_j$, each tuple obeys $0\le a_1\le\cdots\le a_{c-1}$, $a_j\le A_j$; equalities at endpoints have measure zero. Within each interval with $m$ points the ordered volume is $E_a^m/m!$. Its expectation is 1 for $a>0$, $2^m$ for $a=0$, independently. Consequently
$
 e_X=\sum_{\substack{0\le a_1\le\cdots\le a_{c-1}\\a_j\le A_j}}2^{\#\{j:a_j=0\}}.               \tag{4}
$
An empty tuple contributes 1. The primes with just one small neighbor are absent from (3) and (4) as expected. The exact formulas (1)–(4) apply for each real $X\ge4$, including $R$ prime; the boundary uses non-strict $\le X$.

## 2. Very small primes are negligible on the logarithmic scale

Take $b=6$, $p_0=R/L^b$, and $J=\#\{p:p_0\le p\le R\}$, initially for sufficiently large $R$ that $J<c-1$. Let $E_{\rm head}$ be (4) with only $j\le J$. Taking all remaining entries equal to $a_J$ is permitted by monotonicity of $A_j$, so $e_X\ge E_{\rm head}$. For an upper bound ignore all cross-block monotonicity in the tail, paying at most a factor $2$ per tail coordinate for its own zero weight.

For $p_{c-j+1}$ in a dyadic block $(R2^{-k-1},R2^{-k}]$ above $R^{1/2}$ and below $p_0$, the number of coordinates is $n_k\ll (R/L)2^{-k}$; all entries in the block are at most $B_k\ll (R/L)2^k$. These bounds use $\pi_{\rm pr}(t)\ll t/\log t$, since the relevant $p$ and $R^2/p$ are at least $R^{1/2}$. The count per (possibly partial) block is at most $\binom{B_k+n_k}{n_k}$, with logarithm $\ll (R/L)2^{-k}(1+k)$, by $n\log(e(1+B/n))$ and monotonicity in both arguments. This bound also covers the last such dyad at the cutoff by keeping its portion above $R^{1/2}$. Below $R^{1/2}$ there are at most $R^{1/2}$ positions, each of size at most $\pi_{\rm pr}(R^2/2)\le R^2$, costing $O(R^{1/2}L)$ logarithmically. Summing dyads from $2^k\gg L^b$, the tail cost, including all possible factors 2, is
$
 0\le\log e_X-\log E_{\rm head}
 \ll (R/L)L^{-b}\log L +R^{1/2}L=o(R/L^4).                  \tag{5}
$

## 3. Head count has a smooth entropy formula with quantitative error

Use the classical zero-free-region PNT
$\pi_{\rm pr}(t)=\operatorname{Li}(t)+O(t\exp[-c_0\sqrt{\log t}])$, with $\operatorname{Li}$'s conventional additive constant immaterial. Parametrize by real rank
$
 s=\operatorname{Li}(R)-\operatorname{Li}(p),\qquad
 F(s)=\operatorname{Li}(R^2/p)-\operatorname{Li}(R).
$
Define $F$ down to $p=p_0/2$, so both $J$ and
$U=\operatorname{Li}(R)-\operatorname{Li}(p_0)$ are in its domain for large $R$. The derivative is
$
 v(s)=F'(s)=\frac{R^2}{p^2}\frac{\log p}{\log(R^2/p)}.        \tag{6}
$
It grows from 1 and is $O(L^{2b})$ uniformly: the logarithmic p-derivative of the right hand side is $-2+1/\log p+1/\log(R^2/p)<0$. By the PNT, there is $D_R=O(R\exp[-c_1\sqrt L])$, with fixed $c_1>0$, such that
$
 |A_j-F(j)|\le D_R\quad(1\le j\le J),\qquad |J-U|\le D_R.     \tag{7}
$
Indeed $j=\pi_{\rm pr}(R)-\pi_{\rm pr}(p_{c-j+1})+1$, so the real rank differs by $O(1+R\exp[-c_0'\sqrt L])$ on this range. The derivative $O(L^{2b})$ moves this error through $F$. Subtracting $\pi_{\rm pr}(R)$ from $\pi_{\rm pr}(R^2/p)$ incurs $O(R L^b\exp[-c_0'\sqrt L])$ since $R\le R^2/p\le R L^b$ on the head. Reduce $c_1$ to absorb those powers of $L$ and ceilings. The smooth domain extends from $U$ by order $p_0/L$, much larger than the error.

Define $H(v)=(1+v)\log(1+v)-v\log v$ for $v>0$, and $\lambda(s)=\log(1+1/v(s))$. The claim is
$
 \log E_{\rm head} = \int_0^U H(v(s))\,ds+o(R/L^4).         \tag{8}
$

**Upper bound.** Write $d_j=a_j-a_{j-1}\ge0,\ a_0=0$, $\lambda_j=\lambda(j)$, which decreases from at most $\log 2$. Summation by parts gives the prefix bound
$
 \sum_{j\le J}\lambda_j d_j
 \le B=\lambda_J A_J+\sum_{j<J}(\lambda_j-\lambda_{j+1})A_j .
$
Multiply the contribution of every tuple by the upper bound $\exp(B-\sum\lambda_j d_j)\ge1$, then drop all prefix constraints. The resulting sum is
$
 \exp(B)\prod_{j\le J}(1-e^{-\lambda_j})^{-1}\,\mathbb E\,2^\ell
$
where the $d_j$'s are independent with geometric law $\Pr(d_j=k)=(1-e^{-\lambda_j})e^{-k\lambda_j}$, $k\ge0$, and $\ell$ is the initial run of zeros. Since $\Pr(d_j=0)\le1/2$,
$\mathbb E2^\ell=1+\sum_{k=1}^J 2^{k-1}\Pr(\ell\ge k)\le1+J/2$.
Thus the exceptional rate-$1/2$ first interval is not allowed to change the exponential rate. Replacing $A_j$ by $F(j)$ in $B$ costs $O(D_R)$ because the nonnegative coefficients sum to $\lambda_1$. After summation by parts the resulting $B$ is $\sum\lambda_j(F(j)-F(j-1))$. That differs from $\int_0^J\lambda(s)v(s)\,ds$ by at most $\sup v$ times the total variation of $\lambda$, i.e. $O(L^{2b})$. Similarly $-\log(1-e^{-\lambda(s)})=\log(1+v(s))$ is increasing with variation $O(\log L)$, so the sum of this function differs from its integral by $O(\log L)$. The identity $H(v)=v\lambda+\log(1+v)$ and $H(v)=O(\log L)$ now give the upper bound in (8), including the change from $J$ to $U$ by (7). All these errors are $o(R/L^4)$.

**Lower bound.** Let $m=\lfloor R/L^6\rfloor$ and $K_0=\lfloor J/m\rfloor$. For completed rank blocks of $m$ consecutive positions, set the first block to zero. On block $k=2,\ldots,K_0$, choose arbitrary nondecreasing entries from $[b_{k-2},b_{k-1}]\cap\mathbb Z$, where $b_0=0$, $b_i=\max(0,\lfloor F(im)-D_R\rfloor)$. Every such entry is permitted by (7) because the rank is already $>(k-1)m$, so one entire rank block of delay enforces every prefix budget. The ranges are ordered across blocks. Put remaining entries equal to the last chosen entry. The number of choices is at least
$\prod_{i=1}^{K_0-1}\binom{m+\Delta_i}{m}$ with $\Delta_i=b_i-b_{i-1}$, regardless of their weights. Since $v\ge1$ and $D_R=o(m)$, all $\Delta_i/m\ge1/2$. The first width differs from $F(m)-F(0)$ by $O(D_R+1)$, and all others differ from their smooth increments by $O(1)$. Stirling's formula, uniform here because $m/2\le\Delta_i\ll m L^{2b}$, gives each log as $m H(\Delta_i/m)+O(L)$. Since $H'\le\log 3$ for $v\ge1/2$, restoring ideal widths loses at most $O(D_R+K_0)$. Concavity of $H$ then bounds each ideal term below by $\int_{(i-1)m}^{im} H(v(s))\,ds$. The integral from $(K_0-1)m$ to $U$ costs $O((m+D_R)\log L)$, and $K_0L=O(L^6)$. Both are $o(R/L^4)$. This proves (8).

Combining (5), (6), and (8) yields the intermediate integral with a quantified arithmetic reduction:
$
 \log e_X=\int_{R/L^6}^R
 H\!\left(\frac{R^2}{p^2}\frac{\log p}{\log(R^2/p)}\right)\frac{dp}{\log p}
 +o(R/L^4).                                                \tag{9}
$

## 4. Constant evaluations

Set $p=Rt,\ A=-\log t,\ v_0=t^{-2}$. The argument of $H$ becomes $v_0(1-A/L)/(1+A/L)$, and the measure is $(R/L)(1-A/L)^{-1}dt$. On $t\ge L^{-6}$ the ratio $A/L=o(1)$ uniformly. Taylor expansion, with $|vH'|\le1$, $|v^2H''|\le1$, $|v^3H'''|\le2$, yields the integrand after removing $R/L$:
$
 H(v_0)+\frac{A}{L}\{H(v_0)-2v_0 H'(v_0)\}
 +\frac{A^2}{L^2}\{H(v_0)+2v_0^2H''(v_0)\}
 +O((1+A)A^3/L^3).
$
Here $H(v_0)\ll1+A$, all derivative bounds also hold at comparable arguments, and the integrated remainder is $O(L^{-3})$ because $\int_0^1(1+A)A^3dt<\infty$. Extending the three coefficient integrals to $(0,1)$ costs $O(L^{-6}(1+\log^3L))$ in each coefficient.

Write $h=\log(1+t^2)$ and $G=(t-t^{-1})h$. Then $H(v_0)=2A+(1+t^{-2})h$ and
$G'=(1+t^{-2})h+2-4/(1+t^2)$. Both endpoints of $G$ vanish. The first coefficient is $2-2+4\arctan(1)=\pi$. For the next one,
$
 I_1=\int_0^1 A\{2A+(1-t^{-2})h\}\,dt .
$
Expanding $h(t)=\int_0^t2u/(1+u^2)\,du$ and interchanging the nonnegative integrals for $\int A(t^{-2}-1)h$, the inner t-integral equals $(A_u-1)/u+u(A_u+1)$, $A_u=-\log u$. Multiplying by $2u/(1+u^2)$ gives $2A_u+2-4/(1+u^2)$; its integral is $4-\pi$. Because $\int_0^1 A^2dt=2$, this yields $I_1=\pi$.

For the third coefficient use $v_0^2H''(v_0)=-1/(1+t^2)$:
$
 I_2=\int_0^1 A^2\{2A+G'-2+2/(1+t^2)\}\,dt .
$
The boundary term $A^2G$ vanishes; integration by parts makes $\int A^2G'=2\int A(1-t^{-2})h=2(\pi-4)$. The remaining constant terms give $2\pi+2\int_0^1 A^2/(1+t^2)\,dt$. The last integral is $2\sum_{k\ge0}(-1)^k/(2k+1)^3=\pi^3/16$ (by absolute termwise integration and the sine series $\sum_{n\ge1}\sin(nx)/n^3=\pi^2x/6-\pi x^2/4+x^3/12$ on $[0,2\pi]$, at $x=\pi/2$). Thus $I_2=2\pi+\pi^3/8$. Formula (9) proves the displayed expansion. Expanding $\operatorname{Li}(R)$ through $2R/L^3$ by integration by parts proves its equivalent form using $\pi_{\rm pr}(R)$.

## Prior art and focused checks

- Corso, Nagel, Petrović and Yuen, *Blow-up algebras, determinantal ideals, and Dedekind–Mertens-like formulas*, Forum Math. 29 (2017), 799–830, [arXiv:1502.03484](https://arxiv.org/pdf/1502.03484), §§2, 6, especially Lemma 6.1 and Theorem 6.2(b), already give finite Hilbert-series formulas for this specialized Ferrers class. Indeed their shape parameters here are $\lambda_i=\pi_{\rm pr}(X/p_i)$, $\mu_i=i-1$ for $1\le i\le c$. The abstract ring/class and existence of a finite multiplicity formula are not claimed as new. Their constant-row Example 6.10 includes a Veronese case, not the prime-hyperbola limit.
- Pitman and Stanley, *A polytope related to empirical distributions, plane trees, parking functions, and the associahedron*, Discrete Comput. Geom. 27 (2002), 603–634, [Theorem 1](https://math.mit.edu/~rstan/pubs/pubfiles/117.pdf), already give the volume polynomial for the prefix-simplex construction of §1. The elementary interval proof above is included to make the two exponential rates and integer degree normalization checkable. Krattenthaler's handbook chapter [Lattice Path Enumeration, §10.7](https://www.mat.univie.ac.at/~kratt/artikel/encylatt.pdf) treats exact path counts with arbitrary boundaries. Targeted searches for semiprime/prime-hyperbola Ferrers multiplicity, the asymptotic scaling, and this weighted path boundary yielded no direct prior arithmetic asymptotic; this is not a priority claim.
- Independent finite multiplication checks expanded degree-$d$ monomial sets directly, then took $(r-1)$-st finite differences at each of $d=0,1,2$. These agreed with the separate (4) count for $X=4,6,9,10,15,18,21,25,26,30,34,35$, respectively $e_X=1,1,2,2,3,3,4,6,6,6,8,10$. Larger exact path counts (no fit used in proof) give $\log e_X/\pi_{\rm pr}(R)=1.73616,2.44444,2.74285,2.97467$ at $X=10^3,10^4,10^5,10^6$, respectively. The sign of small-X residuals is not an asymptotic claim.
- Minimal falsification checks: if the group boundary in (3) were shifted by one small prime, $X=25$ or $35$ rejects it. Missing the rate-1/2 initial interval already gives the wrong answer at $X=9$; counting it as $2^j$ independent of the rank would alter the leading rate and violates the exact upper bound $\mathbb E2^\ell\le1+J/2$. Bounds only on fixed compact rank ranges would not justify the two lower-order terms: (5), (7), and the rank block size in (8) cover the moving cutoff.
