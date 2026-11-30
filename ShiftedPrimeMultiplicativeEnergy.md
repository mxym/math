# Nontrivial multiplicative energy of a box of shifted primes

Let \(I=(A,B]\subset(0,\infty)\) be a fixed interval with \(A<B\), and let \(\mathcal P=\{p\text{ prime}:p\in HI\}\). Put \(L=\log H\). We count **ordered** quadruples of four distinct primes \(p,q,r,s\in\mathcal P\) such that
\[
 (p-1)(q-1)=(r-1)(s-1).
 \tag{1}
\]
On this equation, having four distinct primes is equivalent to \(p\ne q\), \(r\ne s\), and \(\{p,q\}\ne\{r,s\}\): sharing any one prime across the sides forces the remaining primes to agree as well.

**Theorem.** The count \(E_I(H)\) of these quadruples satisfies
\[
 E_I(H)\asymp_I \frac{H^2}{(\log H)^3}.
 \tag{2}
\]
More locally, if \(E_I(H;D)\) imposes additionally
\(D\le\gcd(p-1,r-1)<2D\), then
\[
 E_I(H;D)\ll_I H^2/L^4 \qquad (D\ge1),
 \tag{3}
\]
and for each fixed \(0<\xi<1/4\),
\[
 E_I(H;D)\gg_{I,\xi} H^2/L^4
 \qquad (H^\xi\le D\le H^{1/2-\xi}).
 \tag{4}
\]
The constants and the large-\(H\) thresholds are independent of \(D\) in their respective ranges. This determines an order of magnitude, not an asymptotic constant.

## 1. The unique ratio parametrization

Given (1), write
\[
 d=\gcd(p-1,r-1),\qquad p-1=da,\qquad r-1=db,\qquad (a,b)=1.
\]
The equality implies \(a(q-1)=b(s-1)\); hence for a unique \(c\ge1\) we have \(q-1=cb\) and \(s-1=ca\). In fact \(c=\gcd(q-1,s-1)\). Thus
\[
 (p,q,r,s)=(da+1,\;cb+1,\;db+1,\;ca+1).
 \tag{5}
\]
If \(a=b\) then \(p=r,q=s\). If \(c=d\) then \(p=s,q=r\). Conversely these exhaust the shared-prime cases across the sides. In a shell \(d\in[D,2D)\), the fixed box gives \(c\asymp_I D\) and \(a,b\asymp_I H/D\), since all four shifted values are between two positive constant multiples of \(H\). Every ordered quartet with (1) yields exactly one tuple in (5), and the half-open dyadic shells for \(d\) are disjoint.

## 2. The uniform upper bound

For distinct positive integers \(u,v\), put
\[
 F(n)=\prod_{\ell\mid n,\ \ell\ {\rm prime}}(1-1/\ell)^{-2},\qquad
 \Delta=uv|u-v|.
\]
The two forms \(ut+1,vt+1\) are primitive, distinct and admissible: \(t=0\bmod \ell\) is never a root, and \(\Delta\ne0\). The uniform upper-bound sieve for two linear forms (e.g. [Ford, *Sieve methods*, Theorem 2.5](https://ford126.web.illinois.edu/sieve2023.pdf#page=19)) bounds the number of \(1\le t\le U\) where both are prime by
\[
 \ll \frac{U}{\log^2 U} F(\Delta)\qquad(U\ge3).
 \tag{6}
\]
The sieve constant here is independent of the coefficients. All primes not dividing \(\Delta\) have the ordinary two-root local factor (at \(2\), two distinct nonzero roots are impossible and \(2\mid\Delta\)). A coarse bound for the contribution of the bad primes is \(F(\Delta)\).

The square of the local factor in (6) has a bounded mean over a square of coefficients. For each fixed \(j>0\),
\[
 \sum_{n\le V}F(n)^j\le C_j V.
\]
Indeed \(F(n)^j=\sum_{d\mid n}g_j(d)\) with \(g_j\) nonnegative supported on squarefree integers, \(g_j(\ell)=(1-1/\ell)^{-2j}-1=O_j(1/\ell)\), and \(\sum_d g_j(d)/d=\prod_\ell(1+g_j(\ell)/\ell)\) converges. Thus, since \(F(uv|u-v|)\le F(u)F(v)F(|u-v|)\), Hölder's inequality gives
\[
 \sum_{\substack{1\le u,v\le V\\u\ne v}} F(uv|u-v|)^2 \ll V^2.
 \tag{7}
\]
In detail, the three sums of sixth powers over \((u,v)\) are each \(O(V^2)\); for \(|u-v|\) a positive difference has at most \(2V\) ordered pairs. This avoids taking a maximum for the local factors.

In the shell of (3), freeze the pair of coefficients among \((a,b)\), \((c,d)\) on the smaller scale \(\min(D,H/D)\), enlarging ranges by constants depending on \(I\). The other pair is bounded by \(U\asymp_I\max(D,H/D)\), with \(\log U\gg L\) for all nonempty shells. The frozen coefficients are distinct by the four-distinct requirement. For each of the other two variables, (6) controls the two simultaneous primality requirements independently of the choice of the other variable, so the product bound is \(O(U^2 L^{-4} F(\Delta)^2)\). Summing over the small coefficients by (7) gives (3), because the two coordinate scales have product \(H\). Integer ceilings at the ends only change the fixed constants; any shell with \(D>BH\) is empty.

## 3. A lower bound throughout the middle scales

Fix \(\xi\) as in (4) and \(D\) in its stipulated range. Let
\[
 A_D=H/D,\qquad
 J_H=\int_{AH}^{BH}\frac{dt}{\log t}\asymp_I H/L,\qquad
 P_e=\#\{p\in\mathcal P:p\equiv1\bmod e\}.
\]
For even \(d\in[D,2D)\), we count ordered pairs \((a,b)\) with \((a,b)=1\) and \(da+1,db+1\in\mathcal P\). Write \(T_d\) for the count. A union bound over prime divisors of \(\gcd(a,b)>1\) gives
\[
 T_d\ge P_d^2-\sum_{\ell\ {\rm prime}} P_{d\ell}^2.
 \tag{8}
\]
Our use of even \(d\) makes the uncontrolled effect of the prime \(2\) small: \(\varphi(d)/\varphi(2d)=1/2\) rather than \(1\). We now bound the three portions of the sum in (8).

Fix a large integer \(B_0\), independent of \(H,D\), and a small constant \(\eta>0\), for example \(\eta=1/100\). By the [Bombieri–Vinogradov theorem](https://ford126.web.illinois.edu/sieve2023.pdf), at the two endpoints of \(HI\), all but \(o_{I,\xi,B_0,\eta}(D)\) of the integers \(d\in[D,2D)\) satisfy
\[
 P_{d\ell}=\frac{J_H}{\varphi(d\ell)}(1+O(\eta))
 \quad \text{with error at most }\eta\text{ relatively, for }\ell=1
 \text{ and each prime }\ell\le B_0.
 \tag{9}
\]
For a fixed \(\ell\) the moduli \(d\ell\) are distinct and \(d\ell\le2B_0 H^{1/2-\xi}\). Each exception exceeds \(\eta J_H/\varphi(d\ell)\gg_{I,B_0,\eta}H/(DL)\) in absolute error. The sum of errors is \(O_{I,\xi}(H/L^3)\), making the number of exceptions \(o(D)\); the finite union is uniform. For the good even \(d\), (9) bounds the part \(\ell\le B_0\) of the sum in (8) by
\[
 (1+\eta)^2\left(\frac{J_H}{\varphi(d)}\right)^2
 \left(\frac14+\sum_{\ell\ge3,\ \ell\ {\rm prime}}\frac1{(\ell-1)^2}\right)
 \le
 (1+\eta)^2\left(\frac{J_H}{\varphi(d)}\right)^2
 \left(\frac14+\frac{\pi^2}{24}\right).
 \tag{10}
\]
For odd primes, we used \(\varphi(d\ell)/\varphi(d)\ge\ell-1\) and bounded their sum over all integers of the form \(2j=\ell-1\). The constant in (10) leaves a fixed positive margin below \((1-\eta)^2\).

For \(B_0<\ell\le H^\xi\), the modulus \(d\ell\le2H^{1/2}\). Brun–Titchmarsh in the box gives \(P_{d\ell}\ll_I J_H/\varphi(d\ell)\), since the box length is a fixed positive multiple of \(H\) and the reduced progression is \(1\bmod d\ell\). Consequently the sum of the squares here is
\[
 \ll_I \left(J_H/\varphi(d)\right)^2/B_0.
 \tag{11}
\]
For \(\ell>H^\xi\), every counted prime has the form \(1+md\ell\) with \(m\ge1\), so there are at most \(BH/(d\ell)\) such integers; there is no additive one error. Therefore the remaining sum of squares is
\[
 \ll_I (H/d)^2 H^{-\xi}
   =o_{I,\xi}\left((J_H/\varphi(d))^2\right),
 \tag{12}
\]
uniformly in the shell. First fix \(B_0\) large in (11), then take \(H\) large. Equations (8)–(12) show
\[
 T_d\gg_{I,\xi} (A_D/L)^2
\]
for all the good even \(d\), of which there are \(\gg D\). In particular their total incidence count \(T=\sum_{d\ {\rm good,\ even}}T_d\) is \(\gg_{I,\xi} A_D^2D/L^2\).

For each primitive ordered pair \(a,b\), let \(t_{a,b}\) be the number of its good even \(d\)'s. Only \(O_I(A_D^2)\) pairs occur, and \(a=b\) is impossible: coprimality would give \(a=b=1\), contrary to \(a,b\asymp_I A_D\to\infty\). Cauchy–Schwarz gives
\[
 \sum_{a,b} t_{a,b}(t_{a,b}-1)
 \ge c_I \frac{T^2}{A_D^2}-T
 \tag{13}
\]
For each such ordered pair \(d,c\) of **distinct** good even denominators, (5) gives four primes in the box satisfying (1). The possibilities \(p=q\) or \(r=s\) impose, respectively, \(da=cb\) or \(db=ca\); for each triple \((a,b,d)\), each equation allows at most one \(c\). Their total cost is at most \(2T\). The exclusion \(c=d\) in (13), together with \(a\ne b\), already excludes every equal unordered pair. Since \(T/A_D^2\gg D/L^2\to\infty\) uniformly here, these \(O(T)\) losses are lower order. The unique parametrization now gives
\[
 E_I(H;D)\gg_{I,\xi}\frac{T^2}{A_D^2}
   \gg_{I,\xi}\frac{A_D^2 D^2}{L^4}=\frac{H^2}{L^4},
\]
as required.

Summing (3) over \(O_I(L)\) dyadic shells proves the upper half of (2). For any one fixed \(\xi\in(0,1/4)\), the range in (4) contains \(\gg_\xi L\) such shells. Since the integer \(d=\gcd(p-1,r-1)\) is intrinsic to the ordered quartet, no quartet is shared between their contributions. This proves the lower half.

## 4. Context and limits

- [Erdős, *Some remarks on Euler's \(\varphi\) function and some related problems* (1945), Lemma 1 and pp. 542–543](https://www.renyi.hu/~p_erdos/1945-08.pdf) already considers the same four shifted-prime equation when one prime of each pair is small on a subpower scale. His argument bounds collisions from above to count distinct values in the full, mainly unbalanced range. His [1936 paper](https://www.renyi.hu/~p_erdos/1936-08.pdf) proves the existence of individual values with very high multiplicity, a different statistic. In particular, neither the equation nor the use of a gcd and a two-form upper-bound sieve is new.
- [Maier–Pomerance, *On the number of distinct values of Euler's \(\varphi\)-function*](https://doi.org/10.4064/aa-49-3-263-275) and [Ford, *The distribution of totients*, Lemma 5.1](https://arxiv.org/abs/1104.3264) use comparisons between shifted-prime products with restrictions on prime-factor layers and normality. The [2026 public manuscript on counting totients, §4](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/An-asymptotic-formula-for-the-number-of-totients-September-25-2026.pdf) similarly compares separated large-factor layers and uses a squarefreeness condition on the common product. Our one-box estimate has no such anatomical restrictions.
- [Deshouillers's report on work with Eyyunni and Gun](https://www.cirm-math.fr/RepOrga/2228/Abstracts/abstract_CAM2020_Deshouillers.pdf) studies the upper Banach density of the unrestricted set of products of two shifted primes, not their box multiplicities. [Ayyad–Cochrane–Zheng](https://www.sciencedirect.com/science/article/pii/S0022314X96901055) give an asymptotic for the multiplicative energy of an interval of **all** integers.

The quantitative scope here is the unconditional, matching logarithmic order for the nontrivial energy in a fixed common box, with the middle-scale gcd refinement (4). The lower bound is a statement about the number of colliding quadruples, not a matching lower bound on the number of distinct multiply represented values. No assertion is made for arbitrary disjoint prime boxes, shrinking boxes, or limiting constants.
