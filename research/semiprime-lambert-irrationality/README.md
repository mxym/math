# The Lambert sum on all semiprimes is irrational in every integer base

Research manuscript. The written proof received an independent internal mathematical review. It has not been externally peer reviewed. No priority claim is made.

**Theorem.** For every fixed integer $b\ge2$, the real number
$
L_b=\sum_{\Omega(d)=2}\frac1{b^d-1}
$
is irrational. The function $\Omega$ counts prime factors with multiplicity, so the support includes both $pq$ for distinct primes and $p^2$ for primes $p$. This is the *semiprime-support case*, not the prime-support case, nor the assertion for every infinite set of positive integers.

**Proof overview.** The coefficient of $b^{-m}$ is $\binom{\omega(m)}2+\omega_2(m)$, where $\omega_2(m)$ counts the primes whose square divides $m$. Rationality forces all base-$b$ tails into one lattice. We combine tails using a signed array with every early-depth projection canceled, every retained later shift separated, and row count below $2^{K/2}$. Equalized prime-divisor increments make the early cancellations valid for the quadratic coefficient. At later depths, a small-prime model linearizes the coefficient at a large mean, producing a random sum whose second and fourth moments cannot concentrate near a translate of the integer lattice.

**Literature and source access.** P. Erdős, “On arithmetical properties of Lambert series,” J. Indian Math. Soc. (N.S.) 12 (1948), 63–66, treats the full support; see the broader [Erdős Problem #257](https://www.erdosproblems.com/257), also cited to Erdős–Graham (1980) and Erdős (1988). This problem's general assertion is about all infinite supports at base $2$, not the single support considered here. Tao and Teräväinen, [Quantitative correlations and some problems on prime factors of consecutive integers](https://arxiv.org/html/2512.01739v2), Theorem 1.3 and §5, prove irrationality for *prime* support using the linear coefficient $\omega(n)$; §1.3 notes the other integer bases and the full prime-power version, the latter with additive coefficient $\Omega(n)$. Kovač and Tao, [On several irrationality problems for Ahmes series](https://arxiv.org/abs/2406.17593), treat broader questions about the sums. Duverney and Tachiya, [Refinement of the Chowla–Erdős method and linear independence of certain Lambert series](https://danielduverney.fr/documents/theorie-des-nombres/DuverneyTachiya190522.pdf), Corollary 1.2 and Example 1.1, treat bounded prime exponents on multiplicatively generated supports, including all squarefree integers in the indicated bases; that is not a fixed-total-$\Omega$ support. The modern signed-array and residue-transfer antecedent is twinheterodox, [Prime Lambert sums at powers of one base](https://hexagonmath.org/2611.01468v1), §§3–5, Lemma 4, for linear prime-divisor sums. The 12-direction small array is that of Viviana Ghiglione, [Switching Components in Discrete Tomography](https://mediatum.ub.tum.de/doc/1453778/882647.pdf), TUM dissertation accepted 2019, Table 3.2 (printed p. 56). Its preceding notation for the direction sets $S,S'$ is needed to read the entry. The fixed-length AP theorem is E. Szemerédi, [Acta Arith. 27 (1975), 199–245](https://doi.org/10.4064/aa-27-1-199-245).

The Ghiglione PDF and the twinheterodox PDF were inspected in indexed text; direct PDF rendering and some link variants were intermittently unavailable. The entire finite polynomial expansion and projection calculations needed here are included below, so they can be checked without either PDF. The general #257 webpage was available through its indexed text though direct access returned 403; only its problem scope and bibliographic context are used. No unverified statement from that page enters the proof.

## 1. Integer tails

Put $f(m)=\binom{\omega(m)}2+\omega_2(m)$, where $\omega_2(m)=\#\{p:p^2\mid m\}$. Geometric-series expansion gives $L_b=\sum_{m\ge1}b^{-m}f(m)$; the double sum has nonnegative coefficients and converges since $f(m)\ll(\log(2m))^2$. Suppose $L_b\in\mathbb Q$. Fix a positive integer $d_0$ with $d_0L_b\in\mathbb Z$. For each $m\ge0$ the tail $d_0\sum_{k\ge1}b^{-k} f(m+k)$ is an integer, by shifting this expansion and subtracting its finite integer prefix.

Let $K$ run through sufficiently large positive integers and put $H=K^2$. Sections 2–4 construct $s=s(K)$ rows of integers $(u_i,v_i)$ with signs $\sigma_i\in\{-1,1\}$, distinct $u_i>0$ and $v_i\ge0$, such that:
- each signed fiber of $ku_i-v_i$ vanishes for all $1\le k\le K$, in particular $\sum_i\sigma_i=0$;
- the projections $ku_i-v_i$ are pairwise distinct at every $K<k\le K+H$;
- $\log(2+\max_i(u_i+v_i))=O(K\log K)$, and $s^2 2^{-K}$ decays exponentially.

The only elementary input to the analytic part specific to the base is this last decay bound. Throughout the proof the base and the hypothetical denominator $d_0$ are fixed before $K\to\infty$.

## 2. Exact small array, clearance of vertical pairs, and integer depths

Use the Laurent polynomial
$
P(X,Y)=\prod_{(c,d)\in S}(1-X^cY^d),
\quad S=\{(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-3),(1,-2),(2,-3),(3,-2),(3,-1)\}.
$
Each factor pairs equal projections with opposite signs on lines parallel to its direction; equivalently, for any rational linear form $\ell$ killing $(c,d)$, the signed projection of $P$ along $\ell$ is zero. This is the polynomial identity $(1-z^0)\prod_{\rm other}(1-z^{\ell(c',d')})=0$ after clearing a fixed denominator (or simply the convolution of signed point masses).

For independent arithmetic verification the following lists all nonzero coefficients, grouped by first exponent $x$; omitted values give zero. The expansion uses $c_j(x,y)=c_{j-1}(x,y)-c_{j-1}(x-c,y-d)$, starting at $c_0(0,0)=1$. The intermediate support sizes in the listed factor order are $2,4,6,8,12,12,20,36,40,52,68,60$; all nonzero coefficients at each stage have size one.

| $x$ | $y$ at coefficient $+1$ | $y$ at coefficient $-1$ |
|---:|:---|:---|
| 0 | 0 | 1 |
| 1 | 3 | -3 |
| 2 | -5,-2 | 1,4 |
| 3 | 1 | -3 |
| 4 | -5,3,5 | -8,-6,2 |
| 5 | -9,-1 | -3,5 |
| 6 | -5 | 0 |
| 7 | -9 | 3 |
| 8 | 0,2,4 | -11,-9,-7 |
| 10 | -12,-10,-8 | -1,1,3 |
| 11 | 1 | -11 |
| 12 | -3 | -8 |
| 13 | -7,1 | -13,-5 |
| 14 | -13,-11,-3 | -10,-2,0 |
| 15 | -9 | -5 |
| 16 | -6,-3 | -12,-9 |
| 17 | -11 | -5 |
| 18 | -8 | -9 |

There are $30+30$ points. Set $U=x+13y$. A collision between two different points would require the first exponents differ by $13$ (range $0$ to $18$), and the corresponding second exponents differ by $-1$ in that order. The only row pairs to inspect are $(0,13),(1,14),(2,15),(3,16),(4,17),(5,18)$; the table excludes each. Thus all horizontal coordinates are distinct. Now choose $L=400!$ and take vertical coordinate $V=Ly$. For every pair their nonzero horizontal difference has absolute value at most $18+13\cdot18=252<400$, by the table, so every pair slope $(V'-V)/(U'-U)$ is an integer. The same is true of the transformed directions $(c+13d,Ld)$ from $S$, since $c+13d\ne0$ for each displayed vector and $|c+13d|<400$. Denote their 12 distinct slopes by $D$. The matrix $\left(\begin{smallmatrix}1&13\\0&L\end{smallmatrix}\right)$ is invertible, so these directions remain distinct and the signed fibers of $kU-V$ vanish for each $k\in D$.

Let $D'$ be the fixed integer set of all $\binom{60}{2}$ pair slopes (as a set, not a multiset). Then $D\subseteq D'$: at any direction in $D$, a supported point cannot be alone in its fiber, because its coefficient is nonzero and the fiber sum must vanish. One could also include $D$ explicitly in the definition of $D'$. Thus $D'$ takes account of both designated cancellations and every unwanted collision direction, with no vertical direction remaining.

## 3. Almost all consecutive depths using fixed pattern translates and dilates

Put $d_{\min}=\min D'$, $d_{\max}=\max D'$, and $L_{\rm AP}=d_{\max}-d_{\min}+1$. These numbers are fixed once and for all before $K$, even though the bound on $L_{\rm AP}$ above is very large. Start with $E=[1,K]$. Whenever $E$ contains a positive-step $L_{\rm AP}$-term AP $a,a+d,\ldots,a+d(L_{\rm AP}-1)$, set $t=a-dd_{\min}$ and keep one copy of the lattice array using
$
(U,V)\longmapsto(U,tU+dV),\quad d\in\mathbb Z_{>0}.
$
Remove only the 12 positions $t+dD$ from $E$, not the entire AP. For a pair,
$
\frac{(tU'+dV')-(tU+dV)}{U'-U}=t+d\,\frac{V'-V}{U'-U},
$
and for a direction $k=t+dk_0$ the new projection equals $d(k_0U-V)$. Thus the signed cancellations are exactly sufficient on $t+dD$, while all possible pair collisions $t+dD'$ are contained in the witnessing AP, hence in $[1,K]$. Copies' *designated* 12-sets are disjoint by removal; overlapping unused positions of different witnessing progressions are immaterial. This process terminates with $r=r(K)$ positions still unused. The leftover contains no $L_{\rm AP}$-term AP, so $r=o(K)$ by Szemerédi with the length held fixed. There were exactly $(K-r)/12$ retained copies. Add a 2-point signed array $\{(0,0,+),(1,k,-)\}$ at each unused $k$; its only pair collision is $k$.

Horizontal coordinates in all these local arrays remain distinct. For each local array translate the horizontal and vertical coordinates separately to make them nonnegative; this modifies projections only by a constant independent of the point and does not change slopes. Horizontal local coordinates are $O(1)$ and vertical ones are $O(K)$; the absolute constants may depend on the already fixed $D'$ and small array. Indeed $a,d=O(K)$, $|t|=O_{D'}(K)$, and the original $U,V$ are fixed. The conclusion uses neither a quantitative convergence rate in Szemerédi nor an assumption that the AP length grows with $K$.

## 4. Combining the local arrays without creating any new coincidences

Index the local arrays by $j=0,\ldots,m-1$, with $m=(K-r)/12+r\le K$. Form all choices of one point in each, and for a chosen tuple define
$
u=1+\sum_{j=0}^{m-1} B^j U_j,\qquad
v=\sum_{j=0}^{m-1} B^j V_j,\qquad
\sigma=\prod_{j=0}^{m-1}\sigma_j,
$
with an integer radix $B$ greater than every absolute local horizontal difference and every absolute local projection difference $|k(U'_j-U_j)-(V'_j-V_j)|$ for $1\le k\le K+H$. We may take $B=\lceil c(K+H+1)\rceil$ with a sufficiently large absolute $c$. Therefore $\log(2+\max(u+v))=O(K\log K)$.

Distinct choices cannot have the same $u$: use the lowest radix place at which they differ, whose horizontal difference is a nonzero integer with modulus less than $B$. The same argument forbids coincident projections at every retained $k>K$, because in each local array a pair of distinct points has no such collision (its pair slopes were put inside $[1,K]$). This argument uses differences, not a nonnegative-digit assumption on the projection. All signs remain $\pm1$. For $k\le K$ at least one local array has vanishing signed fibers at $k$. Fix all the choices in the other arrays and sum over this array; target projections are an affine injective function of its local projection, so every signed fiber sum remains zero. Summing over the other choices preserves zero regardless of any extra early carry overlaps. In particular the signed sum over all rows is zero. The row count is exactly
$
s=60^{(K-r)/12}2^r,\qquad
\log s=\tfrac{K}{12}\log60+o(K).
$
Consequently $\log(s^2 2^{-K})=\tfrac{K}{6}\log(60/64)+o(K)$, which is eventually bounded by $-\epsilon K$ for an absolute $\epsilon>0$.

## 5. Scale factors with controlled early increments

Choose $P_0$ greater than all $|k(u_i-u_j)-(v_i-v_j)|$ for $1\le k\le K+H$, as well as every $u_i$, $K+H$, and $2$, with $\log P_0=O(K\log K)$. We construct a positive integer $A>H$ with $\log A\le\exp(O(K\log K))$, so $q_i=1+Au_i$ are pairwise coprime and
$
\omega(q_i)=J+e_i,\qquad J=\lceil sK^4\rceil,\qquad e_i\ge0,\qquad \sum_i e_i=O(sK\log K).
\tag{1}
$
First prescribe $A\equiv0\pmod p$ for every prime $p\le P_0$. Give each row $i$ its own disjoint set of $J$ primes $p>P_0$, on which require $A\equiv-u_i^{-1}\pmod p$. There are enough such primes below $(P_0+sJ+2)^4$ by an elementary prime lower bound. These requirements specify one progression $A=a+Mt$ by CRT, $0\le a<M$, and $\log M\le\exp(O(K\log K))$. Each prescribed large prime divides its own $q_i$ only, since the $u_i$ differences are nonzero of magnitude below that prime. No prime $p\le P_0$ can divide any $q_i$, and a common prime divisor of two $q_i$'s would divide $u_i-u_j$, impossible.

To control the unprescribed prime count take $t$ uniformly from an interval of length $T=M^2(1+\max_i u_i)^2$ within $[T,2T]$. For $p\le T$, $p\nmid M$, each event $p\mid1+(a+Mt)u_i$ has probability at most $1/p+O(1/T)$ (zero if $p\mid u_i$). The total expected count is $O(1+\log\log T)=O(K\log K)$ per row by Mertens, using at most $T$ primes in the error. Primes $p>T$ contribute $O(1)$ per row since $q_i\ll T^2$. The primes dividing $M$ contribute exactly the $J$ prescribed per row. Choose one $t$ with total extra count no greater than its average, proving (1) and the size bound. For sufficiently large $K$, $K e_i\le J+e_i$ in every row.

Write $B_i=A v_i$, and arrange $m_i=(n-B_i)/q_i$ to be positive integral by imposing congruences on $n$, as follows. In row $i$, give each early $k\in[1,K]$ a disjoint group of exactly $e_i$ primes dividing $q_i$; prescribe $m_i\equiv-k\pmod p$ on its group and $m_i\equiv0\pmod p$ on all other primes of $q_i$. Fix any lift modulo $p^2$ for each. This specifies $m_i\equiv a_i\pmod{(\operatorname{rad}q_i)^2}$, hence impose $n\equiv B_i+q_i a_i\pmod{q_i(\operatorname{rad}q_i)^2}$. These row constraints are jointly solvable by pairwise coprimality. Since all row primes exceed $K+H$, exactly $e_i$ of them divide $m_i+k$ at each early $k$, and none divide $m_i+k$ at the retained depths $K<k\le K+H$.

Let $\rho_{i,k}=kq_i-B_i=k+A(ku_i-v_i)$, so $n+\rho_{i,k}=q_i(m_i+k)$. For $k\le K$ exactly $J$ new distinct primes are introduced by this multiplication, independently of $i,k,n$. The corresponding change in $\omega_2$ is a constant $\eta_i(k)$ on the progression, since $m_i\bmod p^2$ was fixed for $p\mid q_i$; all other primes are unaffected. Thus
$
f(m_i+k)=\binom{\omega(n+\rho_{i,k})-J}{2}+\omega_2(n+\rho_{i,k})-\eta_i(k)\quad (k\le K).
$
On each fiber of $ku_i-v_i$ the first two terms are common, so the signed sum is constant at every early depth. By the integer-tail identity it follows that
$
d_0\sum_i\sum_{k>K}\sigma_i b^{-k}f(m_i+k)
\quad\text{lies in one fixed translate of }\mathbb Z
\tag{2}
$
for all relevant $n$ on the progression (the translate depends on $K$, but not $n$).

## 6. Free residues at fixed primes and the sampling scale

The $sH$ shifts $\rho_{i,k}$ with $K<k\le K+H$ are all distinct: at a single depth use projection separation; at different depths reduce modulo $A>H$. Let $W$ be the product of all $q_i(\operatorname{rad}q_i)^2$ times the product of all nonzero positive differences of the retained shifts. Then $\log W\le\exp(O(K\log K))$, since the number of factors is exponential in $K$ times a polynomial and each factor has logarithm at most $\exp(O(K\log K))$. The same size bound holds for $\log(2+\max_i(q_i+B_i))$.

No prime factor of any $q_j$ divides $m_i+k$ at a retained depth. For $j=i$ this is the residue prescription. For $j\ne i$, suppose $p\mid q_j$. One has $n\equiv B_j\pmod p$, $p\nmid q_iA$, and
$
n+\rho_{i,k}\equiv A(k(u_i-u_j)-(v_i-v_j))\not\equiv0\pmod p,
$
using $kq_j\equiv0\pmod p$, the nonzero same-depth projection difference, and its magnitude below $P_0<p$. This is why the CRT first made **all** row primes, not only the assigned ones, large.

For primes $p\mid W$ outside the row primes, choose $n\bmod p$ independently uniformly, with any compatible lifts to $W$. For each retained $(i,k)$ the count of these primes dividing $m_i+k$ is the corresponding count dividing $n+\rho_{i,k}$, a sum of independent Bernoulli variables of parameters $1/p$. The sum $\sum_{p\mid W}1/p$ is $O(\log K)$: apply Mertens up to $(2+\log W)^2$, and bound everything beyond by $(\log W/\log 2)/(2+\log W)^2$. Thus its exponential moment of order 1 is $e^{O(\log K)}$. A union bound over the $sH$ pairs yields one permissible residue $n=n_0\bmod W$ such that the fixed-prime contribution
$
a_{i,k}=\#\{p\mid W:p\mid m_i+k\}
$
is at most $3K$ for every retained pair, for all sufficiently large $K$. Freeze this residue.

Put $w_{i,k}=d_0\sigma_i b^{-k}$ on retained pairs and $\Lambda=\sum_{i,k}w_{i,k}^2=d_0^2 s b^{-2K}\sum_{h=1}^H b^{-2h}$. Let $R$ be the first prime $R\nmid W$ for which $\Lambda\mu^3\ge\nu=1/12$, where $\mu=\sum_{p\le R,\ p\nmid W}1/p$. Such an $R$ exists by divergence of the reciprocal sum of the primes, with the finite set dividing $W$ removed. Step sizes of $\mu$ are at most $1/2$, whence
$
\mu\asymp_{b,d_0}(b^{2K}/s)^{1/3},\qquad \Lambda\mu^3=\nu+o(1).
\tag{3}
$
The upper Mertens bound on $\mu$ gives $\log\log R\ge\mu-O(1)$, so $W=R^{o(1)}$, each $q_i+B_i=R^{o(1)}$, and $R\to\infty$. Set $X=R^{16}$ and sample $n$ uniformly in $(X,2X]$ in the fixed progression modulo $W$. This guarantees positive $m_i$, with $m_i+k\le 2X+k$ for all $k\ge1$. The progression contains $M_X=X/W+O(1)$ terms, and $M_X\asymp X/W$; this follows from $W=R^{o(1)}$. Along consecutive progression points, every period $h$ coprime to $W$ visits its residues in complete blocks of $h$. Thus a fixed single residue has probability $1/h+O(M_X^{-1})$, while the mean of any function bounded by 1 and depending only on that residue class modulo $h$ differs from its complete-period mean by $O(h/M_X)$. These bounds do not require a bound on the chosen starting representative $n_0$ other than the congruence. All limits henceforth are $K\to\infty$ with $b,d_0$ fixed.

## 7. Approximation of the quadratic tail

For any row and depth define $x_{i,k}=\sum_{p\le R,\ p\nmid W}1_{p\mid m_i+k}$, which is the same count at $n+\rho_{i,k}$. CRT and interval counting for each one- or two-prime condition give, uniformly in the shift,
$
\mathbb E x_{i,k}=\mu+O(RW/X),\qquad
\mathbb E(x_{i,k}-\mu)^2\ll 1+\mu .
\tag{4}
$
In the second estimate the error from CRT is $O(R^2W/X)$, allowing also the centering cross term since $\mu\le R$. A product condition at distinct primes has exactly one residue modulo their product and hence probability $1/(pq)+O(W/X)$ per pair. Similarly, the expected number of $p\le R,p\nmid W$ with $p^2\mid m_i+k$ is $O(1)$, by counting the single residue mod $p^2$.

For primes $p>R$ the total count dividing $m_i+k$ is at most $16(1+\log(k+2)/\log X)$, by comparing their product with $2X+k$. In particular it is bounded uniformly at retained depths. At all larger depths the fixed-prime count is at most $\omega(W)$; consequently
$
\mathbb E f(m_i+k)\ll (1+\mu+\omega(W)+k)^2
$
by (4). Thus all depths $k>K+H$ in (2) cost
$O_{b,d_0}(s b^{-K-H}(1+\mu+\omega(W)+K+H)^2)=o(1)$ in expected absolute size, since $\log(2+\omega(W))=O(K\log K)$ and $H=K^2$.

For each retained pair write $\omega(m_i+k)=x_{i,k}+a_{i,k}+y_{i,k}$, where $y_{i,k}$ counts only $p>R,p\nmid W$. We have $0\le y_{i,k}\ll1$, $0\le a_{i,k}\le3K$. Omitting $y_{i,k}$ in the binomial costs $O(1+\mu+K)$ in mean. Also $\mathbb E\omega_2(m_i+k)=O(1+K)$, by (4)'s prime-square count, the fixed-prime bounds and the uniform bound for large primes. Now expand
$
\binom{x_{i,k}+a_{i,k}}{2}
=\binom{\mu+a_{i,k}}2+
\mu(x_{i,k}-\mu)+(a_{i,k}-1/2)(x_{i,k}-\mu)+\tfrac12(x_{i,k}-\mu)^2.
$
After removing the deterministic constants, replace all retained terms by
$Y=\mu\sum_{i,k}w_{i,k}(x_{i,k}-\mu)=\mu\sum_{i,k}w_{i,k}x_{i,k}$, using $\sum_i\sigma_i=0$. The expected absolute error of this replacement, by (4), is
$
O_{b,d_0}\big(s b^{-K}(\mu+K\sqrt{\mu}+K+1)\big)=o(1).
$
Indeed $\mu$ grows exponentially, and
$
s b^{-K}\mu\asymp_{b,d_0}(s^2b^{-K})^{1/3}\le C_{b,d_0}(s^2 2^{-K})^{1/3}\longrightarrow0
$
exponentially by Section 4. The remaining terms have ratios $O(K/\sqrt{\mu}+(K+1)/\mu)=o(1)$ to this dominant bound. Thus the estimate includes $b=2$. By (2) and these comparisons, for some fixed translate $\theta=\theta_K$ we have $\mathbb E\operatorname{dist}(Y-\theta,\mathbb Z)=o(1)$.

## 8. Moment contradiction

For independent uniform residues $U_p\bmod p$, $p\le R,p\nmid W$, use the independent model
$
Z_p=\mu\sum_{i,k}w_{i,k}1_{U_p+\rho_{i,k}\equiv0\bmod p},\qquad Y^*=\sum_{p\le R,\ p\nmid W}Z_p.
$
By the choice of $W$, at most one retained shift contributes for each residue. The signs give $\mathbb E Z_p=0$ and $\mathbb E Z_p^2=\mu^2\Lambda/p$. The uniform bound $|Z_p|\le d_0\mu b^{-K-1}=o(1)$ follows from (3). Independence gives $\mathbb E(Y^*)^2=\Lambda\mu^3\to\nu$ and $\mathbb E(Y^*)^4\le3\nu^2+o(1)$, since the fourth-power diagonal sum is bounded by $\max_p\|Z_p\|_\infty^2\sum_p\mathbb E Z_p^2$.

For each moment of order $1\le m\le4$, expand by ordered prime tuples. Each summand as a function of $n$ is bounded by $1$ for large $K$ and periodic with modulus at most $R^m$, coprime to $W$. CRT identifies its full-period mean with the model's expectation. The period is the product of the *distinct* primes in the tuple, and the complete-period mean remains the model expectation for repeated primes. The progression samples complete periods with a remainder of length less than that product, so the finite-interval error is $O(R^m/M_X)=O(R^m W/X)$ per summand. With at most $R^m$ summands the moment discrepancy is $O(R^{2m} W/X)=o(1)$ for $X=R^{16}$ and $W=R^{o(1)}$.

Let $Y'$ be an independent copy from the actual progression and $\Delta=Y-Y'$. Then $\mathbb E\operatorname{dist}(\Delta,\mathbb Z)=o(1)$ by the distance estimate with the common translate, while moment comparison gives $\mathbb E\Delta^2=2\nu+o(1)$, $\mathbb E\Delta^4\le12\nu^2+o(1)$. Here $\mathbb E Y=o(1)$ and its third moment is bounded by its fourth moment, so the odd cross terms in the fourth-moment expansion vanish asymptotically. Since $x^2-x^4\le2\operatorname{dist}(x,\mathbb Z)$ for every real $x$ (the left side is nonpositive outside $[-1,1]$, and inside write $t^2-t^4=t(1-t)t(1+t)$ for $t=|x|$), one obtains $2\nu-12\nu^2\le o(1)$. This contradicts $\nu=1/12$ and completes the proof.
