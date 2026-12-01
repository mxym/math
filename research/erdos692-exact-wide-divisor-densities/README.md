# Exact wide-window densities and maximizer localization for Erdős 692

**Research note, 1 December 2026.** We study the natural densities of integers with exactly one or two divisors in \((y,z]\), with \(y,z\) fixed before taking the density limit. The results below do not give a finite-\(x\) asymptotic when \(y,z\) grow with the integer-counting cutoff \(x\). This written proof has not received external refereeing or formal verification.

Write \(D_r(y,z)\) for the natural density of integers with exactly \(r\) divisors in \((y,z]\). The relevant event is periodic, so this density exists for every fixed finite pair of endpoints. Let \(\gamma\) be Euler's constant and \(a=e^{-\gamma}\).

**Theorem A (one divisor).** Uniformly for integers \(y\ge3\) and real \(z\ge y^2\),
\[
 D_1(y,z)=\frac{a}{\log z}
  \left\{\log\!\frac{\log z}{\log y}
       +a\left(1+\frac{\log y}{\log z}\right)\log\log y+O(1)\right\}.
 \tag{1}
\]
The error in braces is absolutely bounded. In particular, for each fixed \(c\ge2\),
\[
 D_1(y,y^c)\sim \frac{e^{-2\gamma}}{c}\left(1+\frac1c\right)
                  \frac{\log\log y}{\log y}.
 \tag{2}
\]

**Theorem B (two divisors).** For fixed \(c\ge4\),
\[
 D_2(y,y^c)=\frac{e^{-2\gamma}}{2c}\left(1+\frac1c\right)
                    \frac{(\log\log y)^2}{\log y}
             +O_c\!\left(\frac{\log\log y}{\log y}\right).
 \tag{3}
\]

**Theorem C (the maximizer question).** There are absolute constants \(1<b_1<2<b_2\) such that for all sufficiently large integers \(n\), every global maximizing integer endpoint \(m\) in [Erdős Problem 692](https://www.erdosproblems.com/692) satisfies
\[
 b_1 n<m-1<b_2 n,
 \qquad
 \max_m \delta_1(n,m)\asymp
   \frac{1}{(\log n)^\delta(\log\log n)^{3/2}},
 \quad
 \delta=1-\frac{1+\log\log 2}{\log2}.
 \tag{4}
\]
Here \(\delta_1(n,m)=D_1(n,m-1)\) uses the problem's open interval. This locates the maximizing scale, not an exact maximizing integer or a limiting ratio.

## 1. The rough harmonic estimates used below

For a prime \(p\), set \(V(p)=\prod_{\ell<p}(1-1/\ell)\), where \(\ell\) is prime, and let
\[
 U_p(T)=\sum_{\substack{k\le T\\P^-(k)\ge p}}\frac1k,\quad T\ge1,
 \qquad P^-(1)=+\infty.
\]
Use \(U_p(T)=0\) for \(T<1\). The following estimates have absolute constants:
\[
 U_p(T)=V(p)\log T+O(1)\quad(T\ge1);
 \tag{5}
\]
\[
 U_p(B)-U_p(A)
 =V(p)\log(B/A)
  +O\!\left(e^{-c_0\log y/\log p}+y^{-c_0}\right)
 \quad
 \left\{\begin{array}{l}
 p\le y^{1/3},\\
 y/p\le A\le B\le y.
 \end{array}\right.
 \tag{6}
\]
In particular \(U_p(y)-U_p(y/p)\ll1\) for every \(p\le y\). More generally, (5) bounds \(U_q(B)-U_q(A)\) by \(O(1+V(q)\log(B/A))\) for \(0<A\le B\), even if an endpoint lies below \(1\), by clipping the logarithm in (5) and using \(U_q(1)=1\).

Here is a derivation to specify uniformity. The fundamental lemma of the sieve, for example [Granville–Soundararajan, Theorem 1.4.2, p. 37](https://dms.umontreal.ca/~andrew/PDF/Book.To1.4.pdf#page=42) with \(q=1\), applied to primes strictly less than \(p\), gives for \(t\ge p^2\) and \(u=\log t/\log p\)
\[
 \#\{k\le t:P^-(k)\ge p\}/t
 = V(p)\{1+O(e^{-c u})\}+O(t^{-c'}),
\]
where absolute \(c,c'>0\) suffice. Indeed \(u^{-u/2}\ll e^{-cu}\) for \(u\ge2\), and the source's uniform additive error allows any fixed \(c'<1/4\). Below \(p^2\) the reciprocal sum is \(O(1)\), since the only rough integers there are \(1\) and primes, and \(\sum_{p\le \ell\le p^2}1/\ell=O(1)\). Partial summation above \(p^2\) gives (5) because \(V(p)\log p=O(1)\); the relative error has integral \(O(V(p)\log p)\) and the additive error is integrable. The same partial summation restricted to an interval as in (6), of logarithmic length at most \(\log p\), gives (6) with a smaller \(c_0\). In particular the sum of the errors in (6), after weighting by \(1/p\) over \(p\le y^{1/3}\), is \(O(1)\): group primes with \(\log p\in (2^{-j-1}\log y,2^{-j}\log y]\). Each such group has bounded reciprocal mass by Mertens' prime-reciprocal estimate, while \(e^{-c_0\log y/\log p}\) decays exponentially in \(2^j\).

We use the standard Mertens estimates
\[
 \sum_{p\le t}\frac1p=\log\log t+\mathfrak B+O(1/\log t),\quad
 \prod_{p\le t}(1-1/p)=\frac{a}{\log t}\{1+O(1/\log t)\},\quad
 \sum_{p\le t}\frac{\log p}{p}\ll\log t .
 \tag{7}
\]
In particular \(V(p)\log p=a+O(1/\log p)\). As usual the estimates are understood with adjusted constants at bounded arguments.

## 2. The single-divisor decomposition

Set \(W_z=\prod_{p\le z}(1-1/p)\). In the natural-density model, the valuations of the primes \(p\le z\) are independent, with \(\Pr(v_p=j)=(1-1/p)p^{-j}\). This is an exact CRT law, not an approximation: use independent residues modulo the prime powers in \(\operatorname{lcm}(1,\ldots,\lfloor z\rfloor)\), which give the stated geometric valuations after the appropriate truncation. Geometric variables continued beyond the truncation give the same divisor event.

Write \(s\) for the part supported on \(p\le y\) (the \(y\)-smooth part), and call primes in \((y,z]\) middle primes. All larger primes are irrelevant. If the exponent pattern of middle primes is fixed, its probability together with a specified \(s\), divided by \(W_z\), is \(1/s\) times the product of \(p^{-e}\) over its nonzero middle exponents. Unrestricted positive exponent at \(p\) therefore contributes \(1/(p-1)\). There cannot be two different middle primes when there is exactly one divisor.

Define
\[
 \mathcal M_y=\{d>y:P^+(d)\le y,\ d/P^-(d)\le y\},\qquad
 A_1(y)=\sum_{d\in\mathcal M_y}\frac1d,\quad
 B_1(y)=\sum_{2\le s\le y}\frac{\log P^-(s)}s .
\]
Thus \(\mathcal M_y\) consists of the smooth integers minimal under divisibility among those exceeding \(y\), and \(d\le y^2\) for its members. If there is no middle prime and \(s\) has just one visible divisor \(d\in(y,z]\), that divisor lies in \(\mathcal M_y\). Conversely \(s=d\in\mathcal M_y\) always works for \(z\ge y^2\). Extra prime factors \(r\mid s/d\) must satisfy \(r>z/d\), else \(dr\) is a second visible divisor. They must also satisfy \(r\ge p=P^-(d)\): if \(r<p\), write \(d=pu\), and \(r>z/d\ge y/u\) since \(z\ge y^2\) and \(p\le y\). Then \(ru\) would be a second visible divisor, strictly between \(y\) and \(d\). Therefore the extra normalized contribution is at most
\[
 \sum_{d\in\mathcal M_y}\frac1d
 \left\{\prod_{\substack{r\text{ prime},\,r\le y\\ r\ge P^-(d),\,r>z/d}}(1-1/r)^{-1}-1\right\}.
\]
For \(p=P^-(d)\le\sqrt y\), \(z/d\ge y/p\); by (7) the braces are \(O(\log p/\log y)\). For \(p>\sqrt y\), they are \(O(1)\). Writing \(d=pu\) yields
\[
 A_1(y)=\sum_{p\le y} \frac{U_p(y)-U_p(y/p)}p .
 \tag{8}
\]
The inner difference is \(O(1)\) by (5), so the extra contribution is \(O(1)\) using (7). If \(z\ge y^3\) none is possible, since \(dr\le y^3\) for every \(d\in\mathcal M_y,r\le y\).

If one middle prime \(p\) occurs, one must have \(s\le y\); any \(y\)-smooth \(s>y\) contains a divisor in \((y,y^2]\), found by multiplying its prime factors until first exceeding \(y\). For \(s=1\), one needs exponent one when \(p^2\le z\), otherwise any positive exponent. For \(2\le s\le y\), one needs \(p>z/P^-(s)\ge\sqrt z\), which both prevents a second visible divisor of the form \(p r\) and makes higher powers of \(p\) irrelevant. This proves the normalized formula
\[
 \frac{D_1(y,z)}{W_z}
 =
 A_1(y)+\sum_{y<p\le z}\frac1p
 +\sum_{\sqrt z<p\le z}\frac1{p(p-1)}
 +\sum_{2\le s\le y}\frac1s
       \sum_{z/P^-(s)<p\le z}\frac1{p-1}
 +O(1).
 \tag{9}
\]
In (9) the final error is just the nonnegative extra smooth contribution and equals zero for \(z\ge y^3\).

By (6), (7), and the bounded contribution of primes \(p>y^{1/3}\) in (8),
\[
 A_1(y)=a\log\log y+O(1).
 \tag{10}
\]
For clarity, on \(p\le y^{1/3}\) the main inner term is \(V(p)\log p=a+O(1/\log p)\); its weighted error is summable and the errors from (6) have bounded weighted total. Outside that range the reciprocal prime mass is \(O(1)\). Similarly, factoring out the least prime of \(s\) and applying (5) gives
\[
 B_1(y)=\sum_{p\le y}\frac{\log p}{p}U_p(y/p)
      =a(\log y)\log\log y+O(\log y).
 \tag{11}
\]
The terms lost by replacing \(\log(y/p)\) by \(\log y\) are \(O(\log y)\), since \(V(p)\log p=O(1)\) and \(\sum_{p\le y}\log p/p\ll\log y\). We will also use
\[
 \sum_{2\le s\le y}\frac{(\log P^-(s))^2}{s}
   =\sum_{p\le y}\frac{(\log p)^2}{p}U_p(y/p)
   \ll(\log y)^2,
 \tag{12}
\]
from \(U_p(y/p)\ll 1+\log y/\log p\).

Put \(L=\log z\). In the last double sum in (9), uniformly for \(2\le s\le y\) the prime sum is
\[
 \log\!\left(\frac{L}{L-\log P^-(s)}\right)
 +O(1/L)
 =\frac{\log P^-(s)}L
  +O\!\left(\frac{(\log P^-(s))^2}{L^2}+\frac1L\right).
\]
This follows from (7), since \(L-\log P^-(s)\ge L/2\), and replacing \(1/p\) by \(1/(p-1)\) costs \(O((z/y)^{-1})\) per inner sum. Its total error after weighting is \(O(1)\), by (12) and \(L\ge2\log y\). The third sum in (9) is \(O(z^{-1/2})\); the second is \(\log(L/\log y)+O(1)\). Inserting (10) and (11) proves (1), because multiplying the bracket by the \(1+O(1/L)\) correction from (7) changes it by \(O(1)\) uniformly even when \(z\) has no upper bound. This also proves (2).

## 3. The two-divisor constant

For a composite integer \(s\), write \(p(s)\) and \(q(s)\) for its smallest and second smallest divisors greater than \(1\), respectively. Here \(p(s)=P^-(s)\), and \(q(s)\) is either \(p(s)^2\) or the next distinct prime divisor. Define the two sums
\[
 A_2(y)=\sum_{\substack{P^+(s)\le y\\
               s/q(s)\le y<s/p(s)}}\frac1s,\qquad
 B_2(y)=\sum_{\substack{s\le y\\s\text{ composite}}}
              \frac{\log q(s)-\log p(s)}s ,
 \tag{13}
\]
where the first sum is over composite \(s\). We show below that
\[
 \begin{split}
 A_2(y)&=\tfrac a2(\log\log y)^2+O(\log\log y),\\
 B_2(y)&=\tfrac a2(\log y)(\log\log y)^2
                +O((\log y)\log\log y),\\
 \sum_{\substack{s\le y\\s\text{ composite}}}\frac{(\log q(s))^2}{s}
       &\ll(\log y)^2\log\log y .
 \end{split}
 \tag{14}
\]

To deduce (3) first, take \(z=y^c\), \(c\ge4\) fixed, and discard the event that any middle prime has exponent at least two. Its absolute probability is at most \(\sum_{p>y}p^{-2}\ll1/y\); dividing by \(W_z\) costs \(O_c((\log y)/y)\). In the retained model each included middle prime has normalized weight \(1/p\).

* **No middle prime.** Exactly two visible divisors means exactly two divisors greater than \(y\) among all divisors of \(s\). Indeed if \(s\le y^3\) all are visible, and if \(s>y^3\) a chain of smooth divisors supplies three visible ones: the first product of prime factors exceeding \(y\) is at most \(y^2\), and the next two products are at most \(y^3\) and \(y^4\). They exist since \(s>y^3\). The two largest divisors are \(s,s/p(s)\) and the third is \(s/q(s)\), yielding exactly \(A_2(y)\).
* **One middle prime \(P\).** If \(s>y\), it must have exactly one divisor greater than \(y\) and that divisor is already visible. Thus \(s\in\mathcal M_y\), by the same chain argument; the only visible divisor involving \(P\) must be \(P\) itself, so \(P>z/P^-(s)\). By (7) and (8) the total normalized weight in this case is \(O((\log y)/\log z)=O(1)\). If \(s=1\), it yields only one divisor, so contributes nothing. If \(s\le y\) is prime, bound the weight by \(\left(\sum_{s\le y,\ s\text{ prime}}1/s\right)\left(\sum_{y<P\le z}1/P\right)=O_c(\log\log y)\). Finally, for composite \(s\le y\), exactly the two smallest divisors of \(s\) may be multiplied by \(P\) to stay at most \(z\). Hence \(z/q(s)<P\le z/p(s)\), and the lower bound already exceeds \(y\). By (7) this prime sum is
\[
  \frac{\log q(s)-\log p(s)}{\log z}
   +O\!\left(\frac{(\log q(s))^2}{(\log z)^2}+\frac1{\log z}\right).
\]
The normalized weight is \(B_2(y)/\log z+O_c(\log\log y)\) by (14).
* **Two middle primes.** Necessarily \(s\le y\). For \(s=1\), the total weight is \(O_c(1)\) from \(\sum_{y<P\le z}1/P=O_c(1)\). For \(s\ge2\) both primes must exceed \(z/P^-(s)\) or a third visible divisor occurs. An upper bound is
\[
 \sum_{2\le s\le y}\frac1s
     \left(\sum_{z/P^-(s)<P\le z}\frac1P\right)^2=O(1)
\]
by (7) and (12). This upper bound does not need to exclude visible products of the two middle primes. Three or more middle primes are impossible.

Thus \(D_2/W_z=A_2(y)+B_2(y)/\log z+O_c(\log\log y)\), which gives (3) once (14) is proved.

**Proof of (14).** If \(q(s)=p(s)^2\), write \(s=p^2t\), with \(P^-(t)\ge p\). In \(A_2\) one has \(y/p<t\le y\); (5) bounds the reciprocal \(t\)-sum by \(O(1)\), so this case contributes \(O(1)\) after summing \(p^{-2}\). In \(B_2\) and the last sum of (14), a crude harmonic bound on \(t\le y/p^2\) gives \(O(\log y)\), since \(\sum_p(\log p)^j/p^2\) converges for \(j=1,2\).

If \(q(s)=q\) is prime, write \(s=p^e q t\), \(p<q,\ P^-(t)\ge q\). For \(e\ge2\), the qualifying interval for \(t\) in \(A_2\) is \(y/(p^{e-1}q)<t\le y/p^e\); by (5) the reciprocal sum is \(O(1)\) because the logarithmic length is \(\log(q/p)\le\log q\). Summing \(p^{-e}q^{-1}\) over these indices gives \(O(\log\log y)\), even without imposing the necessary condition \(q<p^2\) in this case. In the other two sums, use \(t\le y/(p^e q)\), \(U_q(t)\ll 1+\log y/\log q\), and \(\sum_{e\ge2}p^{-e}\ll p^{-2}\). The resulting bounds are \(O((\log y)\log\log y)\) for the first logarithmic weight and \(O((\log y)^2)\) for the squared weight, by (7). For \(e=1\), the squared-weight bound is \(O((\log y)^2\log\log y)\) by the same argument with \(\sum_{p<q}1/p=O(\log\log y)\).

It remains to give the main terms for \(e=1\), where all \(s=pqt\) with \(P^-(t)\ge q\) indeed have \(q\) as their second divisor. In \(A_2\) the index set becomes
\[
 \sum_{p<q\le y}\frac{U_q(y/p)-U_q(y/q)}{pq}.
\]
For \(q\le y^{1/3}\), (6) replaces the inner difference by \(V(q)\log(q/p)\) at total error \(O(\log\log y)\): the reciprocal mass of earlier primes \(p<q\) is \(O(\log\log y)\) and the weighted \(q\)-errors are bounded as in §1. The same error covers extension of the main term to \(q>y^{1/3}\), using (5), the \(O(1)\) reciprocal mass of these \(q\), and \(V(q)\log q\ll1\). Replacing \(V(q)\log(q/p)\) by \(a\) also costs \(O(\log\log y)\), since (7) gives \(V(q)\log q=a+O(1/\log q)\), and
\[
 \sum_{p<q\le y}\frac{\log p}{pq\log q}
 \ll\sum_{q\le y}\frac1q=O(\log\log y).
\]
Finally \(\sum_{p<q\le y}1/(pq)=\tfrac12(\log\log y)^2+O(\log\log y)\). This proves the first line of (14).

The \(e=1\) part of \(B_2\) is
\[
 \sum_{\substack{p<q\le y\\pq\le y}}
      \frac{\log(q/p)}{pq}\,U_q(y/(pq)).
\]
By (5), replacing the last factor by \(V(q)\log(y/(pq))\) costs \(O((\log y)\log\log y)\), using \(\sum_q\log q/q\ll\log y\). Replacing \(\log(y/(pq))\) by \(\log y\) has the same error because \(V(q)\log(q/p)\ll1\). Removing \(pq\le y\) also has that error: removed pairs have \(q>\sqrt y\) of bounded reciprocal mass. The remaining expression is \((\log y)\sum_{p<q\le y}V(q)\log(q/p)/(pq)\), already evaluated in the proof for \(A_2\). This completes (14).

## 4. Localization of all global maximizers

Use [Ford, Theorem 1(v), Corollary 2, and Theorem 4](https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n2-p01.pdf), replacing integer counts by densities with \(x\to\infty\) for each \(y,z\). The comparisons retain their constants uniformly in the endpoints because the finite-count bounds have uniform constants and their restrictions on \(x\) hold for all sufficiently large \(x\) for each pair. Set
\[
 B(y)=\{(\log y)^\delta(\log\log y)^{3/2}\}^{-1}.
\]
There is an absolute \(b>0\) such that \(D_1(y,2y)\ge b B(y)\) for large \(y\), using \(D_1\asymp H/x\) at ratio \(2\). We exclude both tails of the range \(z>y\).

For \(h=\log(z/y)\ge\log2\), Ford's Theorem 4 gives \(D_1(y,z)\ll (\log(2+h)/(1+h))\lim_{x\to\infty}H(x,y,z)/x\). When \(\log2\le h\le\sqrt{\log y}\), Theorem 1(v) gives \(H/x\ll h^\delta B(y)\), since \(u=h/\log y\) and \(\log(2/u)\asymp\log\log y\) uniformly. Hence for \(h\ge H_0\) in this range the normalized bound is \(O(\sup_{h\ge H_0}h^{\delta-1}\log(2+h))\), which tends to zero as \(H_0\to\infty\). When \(h>\sqrt{\log y}\), use \(H/x\le1\) and obtain \(D_1(y,z)\ll(\log\log y)/\sqrt{\log y}=o(B(y))\) uniformly, using \(\delta<1/2\). A sufficiently large constant \(H_0>\log2\) excludes the whole upper tail from maximizing.

For the other tail choose fixed \(0<h_0<\log2\). For \(h\le h_0\), monotonicity of the at-least-one count bounds \(D_1(y,z)\) by the at-least-one density at \(e^{h_0}y\). In Theorem 1(v) at this comparison point write \(L_2=\log\log y\), \(\beta=\log(1/h_0)/L_2\), and \(\xi=(\beta-\log4+1)\sqrt{L_2}\) as in Ford's (1.2). For large \(y\) with \(h_0\) fixed this lies in the \(z_0(y)\le z\le2y\) regime. The formula is \(H/x\ll \beta/(\max(1,-\xi)(\log y)^{G(\beta)})\), where \(G(0)=\delta\) and
\[
 G'(0)=\frac{\log(1/\log2)}{\log2}=\kappa>0.
\]
Consequently the limsup of this upper bound divided by \(B(y)\) is \(O(\log(1/h_0)h_0^\kappa)\), with an absolute implied constant (take \(y\to\infty\) first at each chosen \(h_0\)). Choose a small fixed \(h_0\) to make it less than \(b\). Both tails are now strictly below the comparison value at \(2y\) for all large \(y\). The remaining integer endpoint set is finite, so a global maximum is attained; on this compact ratio range the same uniform Ford estimates, or monotonicity of the at-least-one count and fixed-ratio Corollary 2, bound it above by a constant times \(B(y)\). Taking \(b_1=e^{h_0}, b_2=e^{H_0}\) proves (4).

## Scope and directly related work

[Erdős's 1979 discussion, p. 78](https://combinatorica.hu/~p_erdos/1979-21.pdf#page=6) asks where the exactly-one density assumes its maximum, in addition to the unimodality suggestion. [Tenenbaum’s retrospective, PDF pp. 17–18](https://tenenb.perso.math.cnrs.fr/PPP/Erdos-100.pdf#page=17) describes the later narrow-window results and Ford’s uniform bounds. [Cambie](https://arxiv.org/abs/2501.10333) disproved unimodality and proved that there can be superpolynomially many local maxima; (4) concerns only global maxima and is a direct consequence of Ford's uniform estimates.

[Ford, Ann. of Math. 168 (2008), §5, pp. 398–399](https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n2-p01.pdf#page=32) already uses the smooth/middle/rough decomposition and the first two weighted sums of §2 to prove order-of-magnitude bounds for the finite-\(x\) problem when \(z\ge y^{10}\) is allowed by the other restrictions. His Theorems 4 and 5 are order-of-magnitude results; the latter gives the relevant order also for \(r=2\) and fixed \(c\) in our range. The additions here are evaluation of the constants and the stated errors for the limiting natural densities, including the wide \(z\)-uniform range in (1), not a new finite-\(x\) theorem or a resolution of Ford's general higher-multiplicity question. We found no direct publication of (1) or (3) in the sources checked. Exact small CRT enumerations checked eleven one-divisor cases, including examples at \(z=y^2\) and \(z\ge y^3\), and seven two-divisor cases with \(y=2\) after excluding middle squared primes. These are checks of the decompositions, not evidence needed for the limiting proofs.
