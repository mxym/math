# A lower bound for the full even moment at a Goldbach target

Write K for [Karalis and Cleveland, *A bilinear estimate at a Goldbach target*, v4](https://doi.org/10.5281/zenodo.24915629) ([PDF, Remark 17.5(i)](https://zenodo.org/records/24915629/files/A-bilinear-estimate-at-a-Goldbach-target.pdf#page=154)). We answer the lower-bound question raised there about the model. In particular, passing to the full signed moment and averaging the actual position restrictions cannot improve its exponent in $L$. This does not bound the signed pairing from below.

## 1. Statement

Use fixed $k\ge1$, $L=\log N$, $J=\lfloor L^\iota\rfloor$, $R=\lceil L^\varrho/2\rceil$, $0<\iota<\varrho<1$, $n=J+1$. Use pairwise disjoint fixed bands
$$
 \mathcal P_i=\{p\text{ prime}:L^{u_i}<p\le L^{v_i},\ p\nmid N\},
 \qquad 3< u_i<v_i .
$$
Write $\mathcal A$ for the products of one prime in each band, $V_i=\sum_{\mathcal P_i}1/p$, $V=\prod V_i$, $\kappa_J=(n!)^k/V^n$. A label $c$ is a product of $n$ distinct primes in each band. Write $w_*=(1,0)$. Allow a measurable exceptional set of ratios $B_c\subset\mathbb R/\mathbb Z$ at each label, possibly depending on the scales $Y,D$, with $\sup_c |B_c|=o(1)$ uniformly. Assume $\sum_i u_i>3A_0$, so K (3.6) gives $H_{\min}(b-a;a,b)=1+o(1)$ uniformly on the scales in use.

**Theorem 83.** Take $M_1M_2=X\in[\eta N,N]$ for fixed $\eta>0$. There exist dyadic scales $Y,D$ meeting the multiplier and pad ranges such that, with $H=DY$, $U=HM_1$, the model of K, Definition 7.1, with the position factor (7.1) and the above exceptional sets, satisfies
$$
 \left(\int_0^1 M_R^{\sharp}(Us,M_2t,r)\,dr\right)^{1/(2R)}
       \gg \frac{1}{n^{k/2}\sqrt{\log L}}
 \quad (1.1\le s,t\le 1.2).                                      \tag{1}
$$
For that model the full-storage, no-return exact matrix of K (C.4) also has a row of Euclidean norm $\gg n^{-k/2}(\log L)^{-1/2}$ for some $r$. There is no zero hypothesis.

In particular take $u_i=7^{i-1}B$, $v_i=2u_i$ with $B$ sufficiently large and the strongly good tests (G1$^\sharp$), (G2) of K. The assumption on $B_c$ follows from K (17.1), independently of (17.2). For $M_i\ge N^\delta$, $\delta>0$ fixed, using the completion comparison in K, Proposition 7.2 and Section 17, Step 1, we further have for the **arithmetic** moment (5.10) at these scales
$$
          \left(\frac{T_R^\sharp}{UM_2}\right)^{1/(2R)}
               \gg \frac1{n^{k/2}\sqrt{\log L}} .                  \tag{2}
$$
The model conclusion also applies to the clustered bands and tests of [Proposition 81](SevenCompact.md). The constants can depend on all fixed band endpoints and parameters, on $\eta$, and on the partition function $\varphi$ of K.

## 2. A positive representation that keeps the repeated primes

Fix $x=Us$, $y=M_2t$, $r\in[0,1)$. Let $\tau(w)=w_1+rw_2$ and $\rho(w)=\tau(\bar w)/\tau(w)\bmod1$ for $\det(w,\bar w)=1$. Retain the primitive vectors in K's strip $|w|\le 2^8H$ with
$$
 U\le x\tau(w)\le16U,\qquad M_2\le y\tau(w)+Nw_2/x\le2M_2.
$$
Independently at each mark $p\in\bigcup_i\mathcal P_i$ choose a uniform line $\ell_p\in\mathbb P^1(\mathbb F_p)$. Keep a state $(w,c)$ if $\rho(w)\notin B_c$ and $[w]_p=\ell_p$ for all $p\mid c$.

On counting measure use the matrix $T$ with zero rows and columns at deleted states, and entries between retained states $(w,c),(w',c')$ equal to
$$
   \frac{D}{d}\frac{\varphi(a/Y)\varphi(b/Y)}{n^k V}
     H_{\min}\left(\frac{\det(w,w')}{d};a,b\right),
 \quad d=(c,c')\in[D,2D),\quad c=bd,\quad c'=ad,\quad a,b\in\mathcal A .
                                                                    \tag{3}
$$
All other entries are zero. The line conditions imply $d\mid\det(w,w')$. The symmetry of the arcs and of the cutoff makes $T$ real symmetric. Let $u$ be the indicator of retained states at $w_*$. Then
$$
       M_R^\sharp(x,y,r)=\kappa_J\,\mathbb E_\ell\langle u,T^{2R}u\rangle .
                                                                    \tag{4}
$$
Indeed in the path expansion each prime at any number of states costs exactly $1/(p+1)$ if all its lines agree and gives zero otherwise. The two endpoint labels are free, as required in K (A.6).

For each label $c$ let $\mathcal E_c$ be the event that the marks whose lines equal $[w_*]_p$ are precisely the primes dividing $c$. These events are disjoint, and
$$
      \Pr(\mathcal E_c)=\frac1c\prod_p\frac p{p+1}\asymp \frac1c
$$
where the product runs over the marks, of bounded total reciprocal mass. On $\mathcal E_c$, $u$ is either the unit basis vector $e_c$ at $(w_*,c)$ or zero. In the latter case $Te_c=0$. Thus the spectral theorem and convexity give $\langle u,T^{2R}u\rangle\ge\|Te_c\|^{2R}$ on $\mathcal E_c$. Off their union the integrand in (4) is nonnegative. Applying convexity again, now to $r$ and the remaining random lines, gives
$$
   \int_0^1 M_R^\sharp\,dr
    \gg \kappa_J\sum_{c\in\mathcal C}\frac1c
       \left(\int_0^1\mathbb E_\ell[\|Te_c\|^2\mid\mathcal E_c]\,dr\right)^R
                                                                    \tag{5}
$$
for any subset $\mathcal C$ of labels. This avoids discarding individual signed paths.

## 3. Choosing the scales

Fix $z\in(1,4)$ at which $\varphi(z)>0$. Choose a small fixed right neighbourhood $I_z$ of $z$ where $\varphi$ is bounded below, of length at most $.01\eta$. Put $m_i=(u_i+v_i)/2$. Choose $Y$ dyadic so $zY/L^{\sum m_i}\in[1,2)$. Inside each band take a multiplicative interval $(P_i,(1+\epsilon)P_i]$ with $P_i=L^{m_i}$ for $i<k$ and $P_k=zY/\prod_{i<k}P_i$. Here $\epsilon>0$ is fixed so $[z,z(1+\epsilon)^k]\subset I_z$ and $(1+\epsilon)^k<2$. Every $b$ formed from these intervals has $b/Y\in I_z$. Each interval has reciprocal mass $\gg1/\log L$ by the prime number theorem, even after removing the primes of $N$ and any $kn$ further primes.

Take labels built entirely from these intervals. Summing over ordered choices without replacement and dividing by $(n!)^k$ shows that their $\kappa_J/c$ mass is at least $(c_0/\log L)^{kn}$ for a constant $c_0>0$. For each such $c$, among the $n^k$ divisors $b\in\mathcal A$ at least half have $d=c/b$ in a single dyadic range. Assign one such $D$ to $c$. There are $O(n\log L)$ possible $D$. Keeping the largest mass gives a common $D$ and a set $\mathcal C$ with
$$
       \kappa_J\sum_{c\in\mathcal C}\frac1c
           \ge \exp(-O(n\log\log L))=\exp(-o(R)).                   \tag{6}
$$
We use all $b$ in the assigned range for each label.

## 4. Many arrivals with primitive positions

Fix $c,b,d$ as above. With $\phi$ denoting Euler's function, we claim
$$
   \sum_{\substack{a\in\mathcal A,\ (a,c)=1\\ a/Y\in I_z}}
       \frac1a\,\frac{\phi(|d(b-a)|)}{|d(b-a)|}
                 \gg \frac1{\log L}.                               \tag{7}
$$
For $i<k$ choose primes in $(L^{m_i-\xi},L^{m_i+\xi}]$ coprime to $Nc$, with $\xi>0$ small and fixed. Their products $A$ have total reciprocal mass $\gg1$ (take $A=1$ if $k=1$). Put $P=zY/A$. Choose the final prime $p$ in $(P,(1+\epsilon)P]$, excluding factors of $Nc$. This stays inside the last band by taking $(k-1)\xi<(v_k-u_k)/2$ and $\xi$ small enough for the first bands. Its reciprocal mass is $\asymp1/\log L$. We have $a=Ap\ne b$.

Give the final primes probability proportional to $1/p$. For primes $\ell\le P^{1/2}$ with $\ell\nmid A$, the condition $\ell\mid b-Ap$ confines $p$ to one residue class. If it is a nonunit the class has no such prime. Otherwise Brun–Titchmarsh bounds the probability by $O(1/(\ell-1))$, since $\log(\epsilon P/\ell)\gg\log P$. If $\ell\mid A$ it cannot divide $b$. The contribution from $\ell>P^{1/2}$ to $\sum_{\ell\mid b-Ap}1/\ell$ is $O((\log L)/\sqrt P)$ pointwise. Thus the expectation of this sum is bounded. Since $\sum_{\ell\mid d}1/\ell=o(1)$, Jensen's inequality applied to $\exp(-2\sum_{\ell\mid d(b-a)}1/\ell)$ proves (7). The same restricted family of $a$ has total reciprocal mass $O(1/\log L)$.

For such $a$ put $h=d(b-a)$ and $w'=(j,h)$. Take $j$ with $\gcd(j,h)=1$ and $\tau'=j+rh\in I=[1.04,1.10]$. There is at most one $j$ for each $r$. The strip and both position bounds follow from $|h|\le .02\eta H$, $|j|\le2+|h|$, $N|h|/(xM_2)\le .02$ and the ranges of $s,t$. The measure of the allowed $r$, before good-state tests, is exactly $|I|\phi(|h|)/|h|$. Indeed for each fixed $\tau'\in I$ the integers $j$ giving $0\le(\tau'-j)/h<1$ run through a full set of residues modulo $|h|$, and $dr$ has absolute Jacobian $1/|h|$.

The source test removes at most $|B_c|$, since $\rho(w_*)=r$. For the target choose $jv-hu=1$. Then
$$
         \rho(w')=\frac vh-\frac1{h\tau'}\pmod1,\qquad
                        \frac{d\rho(w')}{dr}=\frac1{(\tau')^2}.
$$
As $I$ lies strictly between $1$ and $2$, the possible integers $j$ are the same full residue system throughout $I$. Their inverses run through the unit residues. The corresponding arcs have bounded overlap, since they are translates at spacing at least $1/|h|$ of an arc of length $<1/|h|$. Hence the target test costs $O(|B_{ad}|)$, uniformly in $h$. Altogether the two losses, summed with the weights $1/a$ over the restricted family, are $o(1/\log L)$.

## 5. Finishing the bound

For $p\mid d$ the line of $w'$ is $[w_*]_p$ by primitivity. For $p\mid a$ we have $p\nmid h$, so the line is different from $[w_*]_p$. Conditional on $\mathcal E_c$, the latter line conditions therefore hold with probability exactly $1/a$. Different $b,a$ give different target labels since $d=(c,ad)$. Every retained entry (3) just constructed has modulus $\gg n^{-k}$. Consequently (7), summed over at least $n^k/2$ choices of $b$, gives
$$
    \int_0^1\mathbb E_\ell[\|Te_c\|^2\mid\mathcal E_c]\,dr
                     \gg n^{-k}/\log L.                              \tag{8}
$$
Combining (5), (6), (8) proves (1).

For the row statement use the source with empty memory, storing all primes of $b$ and retrieving none. In the counting basis of K (C.4), a live entry from (A.7) with exact kernel has modulus
$$
        \frac{D}{d}\frac{\varphi(a/Y)\varphi(b/Y)}{n^k}
                 \sqrt{\varpi(a)}\asymp n^{-k}a^{-1/2},
 \qquad \varpi(a)=\prod_{p_i\mid a}\frac1{V_i(p_i+1)} .
$$
The deterministic integral of the squared row norm thus satisfies the same lower bound as (8). Some $r$ attains at least this order.

Finally K's completion comparison gives
$$
  \frac{T_R^\sharp}{UM_2}
   =\frac{\kappa_N}{\zeta(2)}
       \int_1^{16}\int_1^2\int_0^1 M_R^\sharp(Us,M_2t,r)\,dr\,dt\,ds
         +O_{E_*}(L^{-2E_*R}),\qquad
       \kappa_N=\prod_{\ell\mid N,\ \ell\ {\rm prime}}(1+1/\ell)^{-1}.
$$
It uses the test boundaries and the path count, independently of the later upper estimate for the moment. Take $E_*>\iota k/2$. Since $\kappa_N\gg1/\log L$ and (4) is nonnegative everywhere, (1) on the fixed subbox proves (2).

In particular an upper bound $O(L^{-2RF})$ uniform in $Y,D$ for either normalized moment requires $F\le\iota k/2$. For $k=6$ this is strictly below $3$ for any fixed $\iota<1$, whereas the error accounting in K, Remark 10.7 requires $F>3$. Improvements using the endpoint coefficients, the summation over product ranges, or an altered moment are outside this obstruction.

## 6. What happens if every state is sieved?

One can keep much more than the unrestricted moment in (2). We give a one-edge proof in the integers. This also quantifies the possible gain from moving the support of Vaughan's coefficients inside the powers.

Take $M_1M_2=N/3$, $M_i\ge N^\delta$ with $0<\delta<1/2$ fixed, the strongly good tests of (2), and
$$
      0<\xi<1,\qquad Z=\exp(L^\xi),\qquad
      0<\sigma<10^{-6}\delta,\qquad V_0=N^\sigma .
$$
On a state $(\Lambda,u,c)$ put $m=u_1/c,\ s=u_2$, and let the diagonal $P$ have entries
$$
    1_{\{m\sim M_1,\ s\sim M_2,\ (ms,N)=1,\ P^-(ms)>Z\}}
       |\mu(m)|\,\frac{1}{L}\sum_{\ell\mid s,\ \ell>V_0}\Lambda_{\rm vM}(\ell).
$$
Here $\sim M$ means $(M,2M]$ and $\Lambda_{\rm vM}$ is the von Mangoldt function. Also require $u$ to be primitive in $\mathbb Z^2$. This uses the absolute values of the two rough [Vaughan coefficients of K, Section 8](https://zenodo.org/records/24915629/files/A-bilinear-estimate-at-a-Goldbach-target.pdf#page=50), with the indicated choice of the second cutoff. No assertion for $V_0=N^{1/10}$ is needed. The diagonal is between 0 and 1.

In the arithmetic moment (5.10) replace $A^\sharp$ by $B=PA^\sharp P$ and call the result $T_R(P)$. One can also zero out the transition unless **both** cross products $ms',m's$ belong to $[N/3,2N/3]$, writing $m'=u'_1/c',s'=u'_2$ at the other end. With or without this restriction, for the scales in part 3 we have
$$
        \left(\frac{T_R(P)}{UM_2}\right)^{1/(2R)}
          \ \ge\ L^{-k\iota/2-\xi-o(1)} .                           \tag{9}
$$
The same argument works for the support indicator in place of $P$. In particular there is a limit on how much a uniform moment bound alone can gain by imposing the two roughness conditions.

### 6.1. A completion detail at powers and divisors of the target

We use the completion $g_v=(v,\bar v)$ of determinant $N$ and the set $\mathcal R$ of primitive base points of K, Sections 5 and 6. Its shorter coordinate is required to be a unit modulo $N$ (choose the first in a tie). In K, Proposition 6.1, allow a general modulus $S_0$. For a prescribed residue matrix require determinant $N$ modulo $S_0$ and that the shorter entry of its first column be a unit at all $p\mid (S_0,N)$. In the main term use the uniform probability among just these matrices. Their number is
$$
 S_0^3\prod_{\substack{p\mid S_0\\p\nmid N}}(1-p^{-2})
        \prod_{p\mid(S_0,N)}(1-p^{-1}).
$$
The error for one matrix is still $O_\epsilon(UM_2 S_0^4 \tau(N)m_*^{-1/10+\epsilon})$, where $m_*=\min(U,M_2)$. We detail the modification since powers and primes of $N$ were excluded in that proposition.

In the fixed shorter coordinate argument let that coordinate be $x$ and $S_1=\prod_{p\mid x}p^{v_p(S_0)}$. For $p^e\parallel S_0$ and $p^a\parallel x$ with $a>0$, the right side of the product congruence in K (6.3) is a unit since $(x,N)=1$. There are $p^a$ lifts of the prescribed first factor to modulus $p^{e+a}$, all units, and the other factor is then unique with the required residue by determinant compatibility. At $p\mid S_0$ with $p\nmid x$ everything is fixed modulo $p^e$. At primes of $x$ outside $S_0$ use the ordinary unit count. Thus the number in the complete box modulo $xS_0$ remains $x\prod_{p\mid x,p\nmid S_0}(1-1/p)$. In the incomplete box proof the constraint on the unit modulo $xS_1$ is imposed by characters of the additive group modulo $S_1$. The frequency shifts are still multiples of $x$, so the greatest common divisor bound $S_1(h,k,x)$ in K, Step 3 is unchanged. The factor modulo $S_0/S_1$ contributes a phase. This gives the same (6.4). In summing over $x$, the unit condition at $p\mid(S_0,N)$ is automatic. Restrict the divisor of $N$ in Step 4 to be coprime to $S_0$, which removes the Euler factor $1-1/p$ at these primes from the unrestricted density. This gives exactly the count above with the original overall density $\kappa_N/\zeta(2)$. For the second coordinate shorter use (6.5) instead of (6.3), with the same lift count and the same moving rectangles of Step $2'$. No property of $S_0$ is needed in that last subdivision.

### 6.2. The two ends of an exact transition

Fix $c,b,d,a,h,w'=(j,h)$ as in parts 3–4, and write
$$
        v=(cm,s),\qquad g_v w'=(ad\,m',s'),\qquad c'=ad .
$$
Use $1.1\le m/M_1,s/M_2\le1.2$ at the source, so in part 4 the first scaled coordinate $v_1/U$ now ranges in $(c/H)[1.1,1.2]\subset[1,16]$. Its width is bounded below. The ratio test is unchanged. On the strip in part 4 we have
$$
     \frac{m'}{M_1}=\frac{b}{a}\frac m{M_1}\tau',
       \qquad
     \frac{s'}{M_2}=\frac s{M_2}\tau'+\frac{Nh}{v_1 M_2} .
$$
The last summand has modulus at most $.02$ and $a/b,b/a\in[.99,1.01]$. Thus the target lies in the required dyads and both cross products are central.

First impose $c\mid v_1$, $ad\mid (g_vw')_1$ and, at every prime up to $Z$, require that the four reduced coordinates $m,s,m',s'$ be units. The following probabilities refer to the local distributions in 6.1, independently at distinct primes for the uniform residue model.

* At $p\mid cad$ the two primitive directions coincide for $p\mid d$ and are distinct for $p\mid ab$. The kernel of the first row must be the direction of each vector whose first coordinate requires divisibility by $p$. This has probability $1/(p+1)$. Exact valuation one at the required coordinates and nonvanishing of the second coordinates together cost at most a further $O(1/p)$ in conditional probability. In fact, given the matrix modulo $p$, the two entries of the first row lift freely by one digit with equally many second row lifts, since the first row is nonzero. Each extra divisibility excludes one linear condition on these digits. Modulo $p$ the second kernel is uniform off the first. As $p\ge L^{\min u_i}$ on these marks, their joint factor is $\gg1/(ca)$.
* For $p\nmid cadN$ the two row kernels are uniform distinct lines. If the two directions occupy $j_p$ lines, the probability that both kernels miss them is
$$
                 \left(1-\frac{j_p}{p+1}\right)
                 \left(1-\frac{j_p}{p}\right),\qquad j_p\in\{1,2\}.
$$
Here $p\ge3$ and the probability is at least $(1-1/p)^4(1-O(1/p^2))$, with a positive constant adjustment at small primes.
* For $p\mid N$ the first column has one prescribed unit requirement. The probability that the other entry is a unit is $1-1/p$. The second column is a uniform scalar multiple of the first, so the further probability that $g_v w'$ has both coordinates nonzero is at least $1-1/p$ by primitivity of $w'$.

By Mertens these probabilities multiply to at least a constant times $L^{-4\xi}/(ca)$. To make the two von Mangoldt sums large impose two additional conditions, $p_1\mid s$ and $p_2\mid s'$, at distinct primes in $(N^\sigma,N^{2\sigma}]$ not dividing $N$. They exceed $Z$ and $|h|$ for large $N$, with factors $1/(p_i+1)$. Summing over the choices gives a positive constant by Mertens. Each point is counted at most $1/\sigma^2$ times, and each normalized logarithmic factor is at least $\sigma$.

Here is the transfer of this local lower estimate. Put the squared product of the distinct primes in $ca$ in the modulus, as well as $p_1p_2$. At the remaining primes through $Z$ use the odd Bonferroni polynomial on local failures, of order the first odd integer above $200\log L$. The sum of failure probabilities is at most $5\log L$ for large $N$. The factorial bound on the next elementary symmetric function gives error $o(L^{-10})$ relative to the **unconditioned unit scale** at just these remaining primes. For any fixed $c,a,b$ the number of $j$ and of real interval pieces is $N^{o(1)}$. Indeed the strip gives $O(H)$ choices for $j$. The strongly good tests have $N^{o(1)}$ boundaries as in K, Section 7.3 and Section 17, and the target ratio is monotone modulo one with bounded derivative on the strip. The new position restrictions use only fixed intervals in $m/M_1,s/M_2$. The number of extra squarefree divisors used in Bonferroni is at most $Z^{O(\log L)}=N^{o(1)}$.

Every modulus thus has size $\le N^{4\sigma+o(1)}$. Summing 6.1 over at most $S_0^4$ matrices per modulus, the primes $p_1,p_2$, and all these pieces costs at most
$$
             UM_2\,N^{36\sigma-\delta/10+o(1)}
$$
per $c,b,a$, using $\tau(N)=N^{o(1)}$. This is negligible even after all label choices and normalization, whose logarithms are $o(L)$. The integral over $r$, summed over $a$ with $1/a$ weights, is $\gg1/\log L$ for each $c,b$ by part 4. Including the density $\kappa_N/\zeta(2)$, for fixed $c,b$ this yields a count of source and target pairs, summed over $a$, of at least
$$
                       \frac{UM_2}{c} L^{-4\xi-o(1)}.               \tag{10}
$$

For the last restrictions use the exact identity
$$
       bms'-am's=(b-a)N,\qquad
             ms'=N-aq,\quad m's=N-bq
$$
with $q$ a positive integer, by $(a,b)=1$. For fixed $a,b,c$ a quadruple specifies the base point and the relative position uniquely. Its multiplicity at $q$ is at most $\tau(N-aq)\tau(N-bq)$. A prime above $Z$ dividing $N$ and one coordinate forces $p\mid q$. A square of such size, meaning $p^2$ with $p>Z$, dividing $m$ or $m'$ forces the corresponding product to be divisible by $p^2$. In total the affected $q$ number $O(NL/Z)$ by counting multiples up to $N$. Cauchy and the ordinary fourth divisor moments on the two products bound their weighted count by $NL^{O(1)}Z^{-1/2}$. This is negligible in (10), since $UM_2/c\asymp N$ and the number of $a$ is polynomial in $L$. We now have the required squarefreeness and unit conditions. Target primitivity over the integers follows since a common prime of its coordinates must divide $N$ by primitivity of $w'$ and $\det g_v=N$. Thus (10) holds with both diagonal weights at least $\sigma$.

### 6.3. From one edge to all even powers

For fixed $c\in\mathcal C$ let $\mathcal R_c$ consist of the base points with this label and nonzero $P$ at the source. Then
$$
          \#\mathcal R_c\ll (UM_2/c)L^{-2\xi}
$$
by the elementary upper sieve separately in $m,s$. For instance, use the even truncation immediately above $200\log L$ in each variable with $O(1)$ counting error per divisor. On each of these sources the label is unique because all marks are below $Z$ and the remaining first coordinate is rough. In counting norm let $e_v$ be the basis vector there. Distinct $a,b$ at a source give distinct target labels since $d=(c,ad)$, and for fixed $a,b$ there is at most one $j$ in our strip. Each counted transition has modulus $\gg_\sigma n^{-k}$, since it lies on the exact determinant and the major-arc subtraction is $o(1)$. Hence
$$
    \sum_{v\in\mathcal R_c}\|B e_v\|^2
         \gg (UM_2/c)n^{-k} L^{-4\xi-o(1)}
$$
by (10) and the $n^k/2$ choices of $b$. Convexity first in the spectral measure and then over these sources gives
$$
 \sum_{v\in\mathcal R_c}\langle e_v,B^{2R}e_v\rangle
 \ge
 \frac{\big(\sum_{v\in\mathcal R_c}\|B e_v\|^2\big)^R}
      {(\#\mathcal R_c)^{R-1}} .
$$
Summing over $c$ with the factor $\kappa_J$ of the arithmetic inner product, (6) proves (9).

For example, with six bands a uniform normalized root bound $O(L^{-F})$ using this moment requires $F\le 3\iota+\xi$. To reach $F>3$ this forces $\xi>3(1-\iota)$. If one budgets a separate sieve divisor through $Z$ for each step and asks for $Z^{2R}=N^{o(1)}$ in the completion, one instead needs $\xi+\varrho<1$, incompatible since $\varrho>\iota$. This rules out that particular combination of a moment estimate and a per-step size budget. It does **not** rule out estimates using cancellation between different edges or sums over moduli beyond that budget. In particular the lower bound is on a power of a self-adjoint matrix. It gives no lower bound for the signed sum with the original Möbius factors.
