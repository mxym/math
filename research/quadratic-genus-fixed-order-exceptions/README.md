# Missing a form class in its genus at a prescribed growing factor count

Research draft. The discriminant and class group are fixed before the limit. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

Let $D<0$ be a fundamental discriminant, $K=\mathbb Q(\sqrt D)$, $G=\mathrm{Cl}(\mathcal O_K)$ in additive notation, and $H=2G$, the principal genus subgroup. Let $\mathcal S$ be the unramified rational primes split in $K$. For real $X\ge3$ and an integer $r$, choose $n$ uniformly among the squarefree integers $n\le X$ with exactly $r$ prime divisors, all in $\mathcal S$. Such $n$ are represented by at least one properly equivalent class of primitive positive definite forms of discriminant $D$, and all representing classes are in one genus. Call $n$ exceptional if it is not represented by every class in that genus. This is not a probability for one predetermined form, nor a statement about unrestricted prime factors.

If $H=\{0\}$, the exceptional probability is identically zero. Otherwise let $p$ be the least prime divisor of $|H|$, $b=p-2$, $L=\log\log X$, and
$$
 \eta_p=\begin{cases}1,&p=2,\\ (p-1)2^{p-3},&p\text{ odd}.\end{cases}
$$
For $Q\le H$ of index $p$, let $\mathcal A_Q$ consist of primes $\ell\in\mathcal S$ such that $2[\mathfrak l]\in Q$, for either prime ideal $\mathfrak l\mid\ell$. For any fixed Frobenian prime set $\mathcal A$ of positive density $\delta_\mathcal A$, put
$$
 J_\mathcal A(z)=\frac{1}{\Gamma(1+\delta_\mathcal A z)}
  \lim_{\sigma\downarrow1}\zeta(\sigma)^{-\delta_\mathcal A z}
       \prod_{\ell\in\mathcal A}(1+z\ell^{-\sigma}).
 \tag{1}
$$
It is entire in $z$ and positive for positive real $z$.

**Theorem.** Uniformly over integers $c_1L\le r\le c_2L$ for fixed $0<c_1<c_2<\infty$, the exceptional probability is
$$
 (1+o(1))\,p^{-r}\binom{r-1}{p-2}\eta_p\,
 \frac{\displaystyle\sum_{\substack{Q\le H\$$H:Q]=p}} J_{\mathcal A_Q}(2pr/L)}
      {J_{\mathcal S}(2r/L)}.
 \tag{2}
$$
In particular the rate is $p^{-r}r^{p-2}$ up to bounded positive factors, for every fixed class group, including even and noncyclic class groups. The Euler factors in (2) are not replaced by independent uniform draws. The iid comparison, at the end, shows what that replacement would lose.

## 1. Class support as a finite subset-sum set

Write $n=\ell_1\cdots\ell_r$ and choose $a_i=[\mathfrak l_i]\in G$ for one prime ideal over each $\ell_i$. The other ideal has class $-a_i$. The integral ideals of norm $n$ are exactly the products taking one of the two primes over every $\ell_i$; this is unique ideal factorization and the squarefree/unramified hypothesis. The norm-form correspondence says that the represented proper form classes are their classes, up to a global convention of inversion. Indeed if an integral ideal $\mathfrak b$ of norm $n$ lies in the inverse class of a fixed ideal $\mathfrak a$, then $\mathfrak a\mathfrak b=(\alpha)$, $\alpha\in\mathfrak a$, and $N(\alpha)/N(\mathfrak a)=n$, and conversely. Squarefree $n$ ensures every such representation is primitive. By the principal genus theorem a genus is exactly a coset of $H=2G$. In our convention the support is
$$
 -\sum_i a_i+\Sigma(2a_1,\ldots,2a_r), \qquad
 \Sigma(x_1,\ldots,x_r)=\{0,x_1\}+\cdots+\{0,x_r\}\subset H.
$$
Changing a sign translates the subset sums, so exceptional status is independent of the choices. It is precisely $\Sigma\ne H$.

The following elementary structural statement will be used quantitatively. Let $U=\{h\in H:\Sigma+h=\Sigma\}$ be the exact stabilizer of an incomplete $\Sigma$, and $d=[H:U]$. Passing to $H/U$ leaves an incomplete set with trivial stabilizer. Given any partial sumset in this quotient, if adding a nonzero increment $x$ did not strictly increase its size, its translate by $x$ would be equal to it, and $x$ would remain a nonzero period of the final set. Starting at the singleton, the final size is therefore at least one plus the number of $x_i\notin U$, and is at most $d-1$. Thus at most $d-2$ increments lie outside $U$.

In a quotient of prime order $p$, a proper nonempty partial set has no nonzero period, so $p-1$ nonzero increments force the whole group. At exactly $p-2$ nonzero increments, the final set is proper if and only if they all lie in one opposite pair $\{u,-u\}$, with the empty case for $p=2$ interpreted separately. For $p\ge5$, if final size is at most $p-1$, all steps increased size by exactly one in any order. Put any two nonzero increments first. The set $\{0,x,y,x+y\}$ has size three only when $y=\pm x$; this proves necessity. Sufficiency follows because the sums of $m$ positives and $p-2-m$ negatives in the same direction give $p-1$ consecutive residues. For $p=3$ exactly one nonzero increment suffices for the classification, and for $p=2$ no nonzero increment is allowed. This argument does not need any inverse sumset theorem.

## 2. Densities and two-colour coefficient estimate

For any subgroup $U\le H$ of index $d$, the condition $2a_i\in U$ defines a Frobenian prime set $\mathcal A_U$ of density $1/(2d)$. Indeed the Hilbert class field of $K$ is Galois over $\mathbb Q$; rational split primes have Frobenius conjugacy class $\{a_i,-a_i\}$ in the subgroup $G$ of index two, and the map $G\to H/U$ given by $a\mapsto2a+U$ is onto. For a sign-invariant subset of $H/U$ of size $j$, the union of Frobenius conjugacy classes has fraction $j/(2d)$ in the full group. In particular $\delta_\mathcal S=1/2$. For $p$ odd and $Q$ of index $p$, the primes mapped into any given nonzero opposite pair in $H/Q$ have density $1/p$ and form a set $\mathcal B_{Q,u}$ disjoint from $\mathcal A_Q$.

Here is the precise analytic input. Let $\mathcal A,\mathcal B$ be disjoint fixed Frobenian prime sets, with densities $\alpha>0,\beta>0$. For fixed $j\ge0$, the count $C_{\mathcal A,\mathcal B}(X;r-j,j)$ of squarefree $n\le X$ with $r-j$ primes in $\mathcal A$, $j$ primes in $\mathcal B$, and no others, is
$$
 \frac{X}{\log X}
 \frac{\alpha^{r-j}L^{r-j-1}}{(r-j-1)!}
 \frac{(\beta L)^j}{j!}
 \left(J_\mathcal A\!\left(\frac r{\alpha L}\right)+O(L^{-1})\right).
 \tag{3}
$$
The error is uniform in this window for $r$. The $j=0$ statement defines $C_\mathcal A(X;r)$ and requires no $\mathcal B$; it applies also when the second set is empty.

For detail, mark the two colours by $z,w$ in the multiplicative squarefree weights $f_{z,w}(\ell)=z\mathbf1_{\mathcal A}(\ell)+w\mathbf1_{\mathcal B}(\ell)$, $f_{z,w}(\ell^\nu)=0$ for $\nu\ge2$, and set $\rho=\alpha z+\beta w$. On any fixed polydisc the effective fixed-extension Chebotarev prime theorem gives
$\sum_{\ell\le Y}f_{z,w}(\ell)\log\ell=\rho Y+O_A(Y/(\log Y)^A)$ for any fixed $A>0$, uniformly in $z,w$. The coefficients are dominated by the $k$-divisor function for $k$ an integer exceeding the two radii. Apply [Granville–Koukoulopoulos, Theorem 1, eq. (1.5)](https://arxiv.org/pdf/1710.01389) with a fixed nonintegral $A>k+2$; their constants depend at most on $k,A$ and the prime-theorem error constant. The leading term is
$$
 \frac{X}{\log X}e^{\rho L}\frac{G(z,w)}{\Gamma(\rho)},\qquad
 G(z,w)=\lim_{\sigma\downarrow1}\zeta(\sigma)^{-\rho}
       \prod_\ell(1+f_{z,w}(\ell)\ell^{-\sigma}).
$$
Every higher Taylor coefficient used by that theorem is bounded uniformly on compact polydiscs. To see this, subtract the linear term $\sum_\ell(f_{z,w}(\ell)-\rho)\ell^{-\sigma}$ from the logarithm of the large-prime Euler product: all remaining terms and their fixed-order $\sigma$ derivatives converge uniformly near 1 by the square-summability of $\ell^{-\sigma}$. The finitely many small factors are kept as polynomials, not logged. The subtracted linear series and its fixed-order right derivatives at 1 converge locally uniformly by the prime-theorem error, after partial summation. This verifies the holomorphy in marking variables of $G$ and the bounded derivatives entering (1.5), also at zeros of finite local factors. For positive real $z$ and $w=0$ no local factor vanishes, the logarithm has finite real limit, and (1) is positive.

Let $m=r-j-1$. Extract $z^{m+1}w^j$. For the higher terms of (1.5) and its error use Cauchy radii $R=m/(\alpha L)$, $|w|=1/L$; $R$ stays in a positive compact interval. The terms beyond leading contribute at most $O((X/\log X)e^m R^{-m-1} L^j/\log X)$, since $\Re\rho\le\alpha R+\beta/L$, and the absolute remainder $O(X(\log X)^{k-1-A})$ is smaller. Compared to the stated scale in (3) this is $O(\sqrt m/\log X)$ by Stirling. Write $G(z,w)/\Gamma(\rho)=\rho\,\widetilde J(z,w)$ with $\widetilde J=G/\Gamma(1+\rho)$. Taylor expansion in $w$ shows that
$$
 [w^j]e^{\beta w L}\rho\widetilde J(z,w)
   =\frac{(\beta L)^j}{j!}\alpha z J_\mathcal A(z)+O_{\mathrm{an}}(L^{j-1}).
$$
For $j=0$ the error is zero. The analytic error is bounded uniformly on a larger fixed $z$-disc containing all the extraction radii. For any such analytic $g$, elementary coefficient extraction gives
$$
 [z^m]e^{\alpha L z}g(z)
    =\frac{(\alpha L)^m}{m!}\left(g\!\left(\frac m{\alpha L}\right)+O(L^{-1})\right)
$$
for bounded $g$ on the larger disc. Expand $g=\sum g_dz^d$; relative to $(\alpha L)^m/m!$ each coefficient is $g_d(m/(\alpha L))^d(m)_d/m^d$. For $d\le m$ the ratio differs from 1 by at most $d(d-1)/(2m)$, and the remaining Taylor tail is geometric by the larger radius. For the analytic $w$-error use this at $m+1$ and note that the quotient of prefactors $\alpha L/(m+1)$ is bounded; its relative effect is $O(L^{-1})$. Replacing $m/(\alpha L)$ by $r/(\alpha L)$ in $J_\mathcal A$ changes it by $O(L^{-1})$. This proves (3), including absence of any upper restriction on the fixed constant $c_2$ in the squarefree setting.

## 3. Exact dominant union and negligible overlaps

For any subgroup $U\le H$ of index $d\ge2$, the probability of exactly $j$ increments outside $U$, for fixed $j$, follows from (3) divided by $C_\mathcal S(X;r)$:
$$
 (1+O(L^{-1}))\, d^{-r}\binom{r-1}{j}(d-1)^j
        \frac{J_{\mathcal A_U}(2dr/L)}{J_\mathcal S(2r/L)}.
 \tag{4}
$$
It is $O(d^{-r}r^j)$, since both Euler factors are positive on the relevant compact positive intervals. If an exceptional $n$ has stabilizer index $d>p$, by §1 it lies in one of the cases from (4) with $j\le d-2$. There are only finitely many subgroups, so this total is $o(p^{-r}r^{p-2})$, uniformly for the displayed window. This is a bound on all such cases, not a claim that every event in (4) is exceptional.

It remains to take the union over subgroups $Q$ of index $p$ of the event that the image of $\Sigma$ in $H/Q$ is incomplete. Each such event implies the full genus is not covered; any missing event with stabilizer index $p$ occurs in the union. When $p=2$, the event is precisely zero outside increments, giving the coefficient $1$ by (4). When $p$ is odd, cases with fewer than $b=p-2$ outside increments contribute $O(p^{-r}r^{b-1})$ by (4). At exactly $b$, §1 shows that all outside primes come from a single colour $\mathcal B_{Q,u}$ and none from the other outside colours; there are $(p-1)/2$ disjoint possibilities since $b\ge1$. In (3) the ratio $\beta/\alpha$ is then $2$, rather than $p-1$ in (4), so the coefficient becomes $(p-1)2^{p-3}$.

For distinct index-$p$ subgroups $Q,Q'$, $[H:Q\cap Q']=p^2$, since the nonproportional linear functionals on $H/pH$ defining the two kernels are independent. Their incomplete-quotient events can intersect only when at most $2(p-2)$ increments lie outside $Q\cap Q'$, negligibly $O(p^{-2r}r^{2(p-2)})$ by (4). Thus pairwise overlap bounds suffice, and adding the leading terms proves (2). In particular the error is uniform with all parameters fixed as stated.

As a separate exact reference model, if $x_i$ are iid uniform in $H$, the same finite-group proof with binomial probabilities gives failure asymptotic $\#\{Q:[H:Q]=p\}\,\eta_p p^{-r}\binom{r}{p-2}$. The arithmetic-to-iid ratio is not in general constant as a function of $r/L$. For example, $D=-23$ has exactly the three reduced forms $(1,1,6),(2,\pm1,3)$, so $H=C_3$ and the index-$p$ subgroup $Q$ is unique. For any $\ell\in\mathcal A_Q$ with $\ell\ne p$, the entire function $J_{\mathcal A_Q}(2pc)$ vanishes at $c=-\ell/(2p)$. At this noninteger $c$, $J_\mathcal S(2c)$ does not vanish: its possible zeros are from $\Gamma(1+c)^{-1}$ or a local factor $1+2c/\ell'$, and $\ell/p$ is not a prime integer. The nonzero-tail factorization in §2 justifies this zero comparison. Thus the positive-real ratio cannot be identically constant. No growing-group or random-set threshold is claimed.

## 4. Prior art and independent checks

- [Golubeva, On exceptional integers for binary quadratic forms](https://www.mathnet.ru/php/archive.phtml?jrnid=znsl&option_lang=eng&paperid=888&wshow=paper) and [Schlitt, Biases towards the zero residue class, §3 and Theorem 3.1](https://arxiv.org/pdf/2308.13959) already analyze subgroup-dominated exceptional integers, in particular the least index and $p-2$ power in the cyclic odd-order setting. Schlitt counts exceptions to a given form in residue classes with no exact growing factor-count slice. Golubeva's statement and comparison here were checked from the journal abstract and Schlitt's full quoted theorem. No priority claimed for the subgroup mechanism or for their unrestricted counting results.
- [Bourgain–Fuchs, On representation of integers by binary quadratic forms, Theorem 2 and introduction](https://arxiv.org/pdf/1105.3698) use subsums and subgroup structure to bound the number of squarefree integers represented by some but not all forms in a genus, allowing growing discriminants. That is the same all-classes event but their upper bound and regime differ from the fixed-discriminant exact-order asymptotic. The increment proved here is the uniform $r\asymp\log\log X$ conditioned profile with explicit Euler factors for arbitrary fixed $2G$.
- [Loughran–Matthiesen, Lemma 2.4(3)](https://ems.press/content/serial-article-files/48228?nt=1) gives the effective fixed-extension Frobenian prime estimate. The uniform Selberg–Delange expansion used here is [Granville–Koukoulopoulos, Theorem 1](https://arxiv.org/pdf/1710.01389); the two-colour extraction is written out. Nearby [Bellaïche–Soundararajan, §2.2](https://arxiv.org/pdf/1508.02095) uses Frobenian squarefree counts and finite-group random walks for a different support question. [Ma–Tang](https://arxiv.org/abs/2602.05768) studies random subsets without replacement in increasing groups, not the fixed group tail here.
- Numerical guardrails (not proof): 73,843 exact prime-quotient nonzero increment multisets through $p=11$, plus 5,284 increment multisets in six small cyclic/noncyclic groups, confirmed the saturation, extremal sign-pair, and stabilizer assertions where tested. No numerical evidence is needed for the arithmetic limit.
