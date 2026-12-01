# Polylogarithmic windows and a stronger exceptional-set bound for Erdős #681

1 December 2026. This note strengthens the quantitative almost-all theorem of the [short-window baseline](erdos681-rough-composite-exception-bound.md); it does not prove Erdős #681 for every sufficiently large integer. All logarithms are natural.

## 1. Two statements at different window lengths

There are positive absolute constants \(a,b,c\) such that, if \(X\) is sufficiently large, \(L=\log X\), and \(H=\lfloor aL^2\rfloor\), then for all but
\[
 \ll X\exp\left(-c\,\frac{\log X}{(\log\log X)^2}\right)
 \tag{1}
\]
integers \(X\le n<2X\), at least \(b H/(\log H)^2\) of the \(n+k\), \(1\le k\le H\), are composite with \(P^-(n+k)>H^2\). In particular the count of positive \(n\le X\) with no positive \(k\) having \(n+k\) composite and \(P^-(n+k)>k^2\) is bounded by (1). This is an \(X^{1-c/(\log\log X)^2}\) estimate, not a fixed power saving. The strict threshold and all-sufficiently-large quantifier in the original question appear in [Erdős 1979, §2, p. 74](https://www.renyi.hu/~p_erdos/1979-23.pdf#page=4). We also show in §6 that in the longer window \(H=\lfloor(\log X)^3\rfloor\), all but \(O(X\exp[-c'\log X/\log\log X])\) integers \(X\le n<2X\) have \(\gg H/\log H\) witnesses with the same composite and roughness conditions. This implies the stronger cumulative upper bound \(X^{1-c'/\log\log X}\), still not a fixed power saving. The two window guarantees are distinct.

The literature placement for #681, including Chojecki's rough-minus-primes approach and the 0kwas–janjarosz05 computational report, is in the baseline. Higher moments to control short-window rough-number counts were used by [Gafni and Tao, arXiv:2508.06463, §§2–4](https://arxiv.org/abs/2508.06463) for the related Erdős #682 about consecutive-prime gaps. Their estimates use singular-series moment asymptotics. Here the normalized moments grow with the interval scale and are transferred from a conditioned independent-prime model by explicitly truncated CRT counts; the extra primality subtraction serves the different question #681.

The theorem relies on [Iwaniec, Acta Arith. 19 (1971), Corollary (1.3), (1.4)](https://matwbn.icm.edu.pl/ksiazki/aa/aa19/aa1911.pdf), [Freedman 1975, Theorem (1.6)](https://doi.org/10.1214/aop/1176996452) (scalar form in [Tropp, Theorem 1.1](https://tropp.caltech.edu/papers/Tro11-Freedmans-Inequality.pdf)), the prime number theorem, and Mertens's estimates. A close antecedent for the conditional random-thinning martingale and extremal interval sieve is [Banks–Ford–Tao](https://arxiv.org/abs/1908.08613), (1.11)–(1.12), Lemma 5.3. The new transfer below does not require the full primorial through \(H^2\), which here would exceed \(X\).

## 2. Turn the small-prime stage \(p\le T\) into an exact arithmetic condition

Fix a small absolute \(\kappa>0\), say \(\kappa=1/100\), put \(T=\lfloor\kappa L\rfloor\), and choose \(a=(\kappa/10)^2\) in \(H=\lfloor aL^2\rfloor\). Let \(P_T=\prod_{p\le T}p\); then \(P_T\le e^{2T}\le X^{1/16}\) for large \(X\), by \(\vartheta(T)\le2T\).

There is an absolute constant \(A\) sufficiently large such that for \(y=e^{-A}\sqrt H\) every possible configuration \(n\bmod p\), \(p<y\), leaves a set \(J_0\) of at least \(c_0H/(\log H)^2\) offsets \(1\le k\le H\) avoiding those primes. Indeed, by CRT each configuration comes from a translate of \(H\) consecutive integers; the count divisible by \(d\) is \(H/d+O(1)\) with absolute error at most one. Iwaniec's Corollary (1.4), excluded-prime index \(1\), gives the lower bound
\[
 H\prod_{p<y}(1-1/p)
 \left(2e^\gamma\log(s-1)/s-O(1/\log H)\right),
 \qquad s=\log H/\log y.
\]
Here \(s=2+4A/(\log H-2A)\) lies between 2 and 3, and \(A\) can be made large enough that the displayed bracket is \(\gg1/\log H\), uniformly. Also \(y<T\), and the ratio \(T/y\) tends to a fixed constant.

For uniform residues modulo \(P_T\), condition on arbitrary coordinates at primes \(p<y\) and expose \(y\le p\le T\) in succession. Let \(R_0=|J_0|\), and \(R\) be the number of survivors. Its conditional mean is \(R_0\prod_{y\le p\le T}(1-1/p)\), asymptotic to \(R_0\) uniformly, since the product is independent of the configuration and \(T/y\) is bounded. For a current survivor set \(J'\), the conditional expectation after prime \(p\) is the new survivor count times the deterministic product over future primes. The Doob martingale difference is therefore minus the weighted number \(B_p\) of newly removed offsets plus its conditional expectation. That weight is at most 1, each residue hits \(\le \lceil H/p\rceil\) offsets, and \(\mathbb E(B_p\mid\text{previous})\le R_0/p\). Thus the jump bound is \(O(H/y)\) and the predictable variation is at most
\[
 \ll R_0 H\sum_{p\ge y}p^{-2}\ll R_0H/y
\]
(using \(T<H\) and bounding the reciprocal-square tail by that of all integers). Freedman's negative-martingale bound at half the mean gives
\[
 \Pr\{R<c_2H/(\log H)^2\}\le
 \exp(-c_3 R_0 y/H)\le\exp(-c_4 L/(\log L)^2)
 \tag{2}
\]
after decreasing \(c_2\), uniformly before averaging the small configurations. Consequently all but this fraction of residues \(a_0\bmod P_T\) leave fixed sets \(J\) of size \(R\ge c_2H/(\log H)^2\). Each class occurs \(X/P_T+O(1)\) times in \([X,2X)\), so the bad classes contribute at most the right hand side of (1) plus \(O(P_T)\) integers. Only these small-prime coordinates are transferred by using their full period.

## 3. Transfer high moments for the tail \(T<p\le H^2\)

Fix a good class \(a_0\bmod P_T\) and its set \(J\) of size \(R\). In an auxiliary probability model choose one independent uniform residue at each prime \(T<p\le H^2\); let \(Z_*\) be the number of \(k\in J\) avoiding all these divisibility conditions for \(n+k\). Let \(Z(n)\) be the actual count for integer \(n\) in the fixed class. Put
\[
 \mu=\mathbb E Z_*=R\prod_{T<p\le H^2}(1-1/p),\qquad
 B=\lceil H/T\rceil .
\]
By Mertens, \(\mu/R\to1/4\), so \(\mu/R\ge1/5\) for all sufficiently large \(X\); also \(\sum_{T<p\le H^2}1/p\le2\). For the model Doob martingale as in §2, each jump has absolute size at most \(B\), and the conditional variance at a prime is at most \(BR/p\). For \(0\le t\le R\) the two signs of Freedman's inequality imply
\[
 \Pr\{|Z_*-\mu|\ge t\}\le 2e^{-c_5t^2/(BR)}.
\]
For \(t>R\) the event is empty. Integration of this tail gives
\[
 \mathbb E\,|Z_*/R-\mu/R|^{2\ell}\le 2 (C_5 B/R)^\ell\ell!,
 \tag{3}
\]
since \(2\ell\int_0^\infty t^{2\ell-1}e^{-c_5t^2/(BR)}\,dt = (BR/c_5)^\ell\ell!\). Choose the integer \(\ell=\lfloor\eta L/(\log L)^2\rfloor\), with a sufficiently small positive constant \(\eta\). The lower bound for \(R\) and \(B\asymp L\) give \(R/B\gg L/(\log L)^2\). It follows that \(C_5 B\ell/R\) can be made at most \(10^{-4}\), uniformly over all good classes, so (3) is at most \(2\cdot 10^{-4\ell}\).

For the actual distribution \(n\in[X,2X)\), \(n\equiv a_0\bmod P_T\), we next compare the normalized raw moments \(\mathbb E (Z/R)^j\) to those of \(Z_*/R\) simultaneously for \(1\le j\le2\ell\). Expand as an average of survival products over the \(R^j\) ordered offset tuples, with repeats allowed. For a fixed tuple, its joint survival is the event that no prime in \((T,H^2]\) hits any entry of the tuple. At prime \(p\) this event forbids \(h_p\) distinct residues, where \(0\le h_p\le j\) and repetitions modulo \(p\) are collapsed. The probabilistic coordinate has hit probability \(h_p/p\). Therefore its sum across primes is at most \(2j\le4\ell\).

Use upper and lower inclusion–exclusion polynomials truncated at respective orders \(K=1000\ell\) (even) and \(K+1\) (odd) in these per-prime hit indicators. Both sandwich joint survival on every actual integer and in the independent model, with probabilistic expectations differing by at most
\[
 \frac{(4\ell)^{K+1}}{(K+1)!}\le (4e/1000)^{1000\ell+1}\le 2^{-30\ell}.
 \tag{4}
\]
A monomial for primes forming \(d\) is supported on exactly \(\prod_{p\mid d}h_p\) classes modulo \(d\), by CRT. Because \((d,P_T)=1\), each such class intersects the fixed \(a_0\bmod P_T\) in one class modulo \(dP_T\); its count of actual \(n\) differs from \(X/(dP_T)\) by at most 1. Upon dividing by the sample size \(X/P_T+O(1)\), the monomial expectation differs from its probabilistic mean \(\prod_{p\mid d}(h_p/p)\) by \(O((P_T/X)\prod_{p\mid d}h_p)\), uniformly. This bound follows also when \(dP_T>X\); no prime number theorem in arithmetic progressions is used. The number of monomials of size \(i\) is at most \((H^2)^i\), and every \(\prod_{p\mid d}h_p\le H^i\) since \(h_p\le |J|\le H\). Bounding the resulting geometric sum, the absolute arithmetic rounding through order \(K+1\) is
\[
 O\left(\frac{P_T}{X}\,H^{3(K+1)}\right)=X^{-15/16+o(1)},
 \tag{5}
\]
uniformly in the tuple and the good class. Here \(K\log H=O(L/\log L)=o(L)\). Equations (4) and (5) carry through the averaging over all tuples without an extra factor \(R^j\), because the moment is normalized.

The moment at \(j=0\) is exactly 1 in both distributions. Expand \((Z/R-\mu/R)^{2\ell}\) binomially; the sum of absolute values of its coefficients in powers of \(Z/R\) is at most \(2^{2\ell}\). Thus its mean differs from the mean in (3) by at most \(2^{2\ell}(2^{-30\ell}+X^{-15/16+o(1)})\). The event \(Z\le \mu/2\) causes this even power to be at least \((\mu/(2R))^{2\ell}\ge 10^{-2\ell}\). Markov's inequality, (3), and the moment-transfer error show that its conditional proportion is \(O(e^{-c_6\ell})\), uniformly over the good classes. Summing proportions times their exact sample sizes adds no factor \(P_T\). Along with (2) this proves that apart from the bound (1), the count of \(H^2\)-rough integers in the \(H\)-window is at least \(b_0H/(\log H)^2\) with absolute \(b_0>0\).

## 4. Upper bound actual primes in smaller windows

The elementary growing-dimensional upper sieve from the baseline is repeated here with the extra small-prime condition. Fix \(W=\lfloor\rho L\rfloor\) for an absolute \(\rho>0\) to be chosen small. For each \(u\) with \(X\le u\le3X\), study the interval \(u+1,\ldots,u+W\). We will bound the count of starting points \(u\) in any interval of \(X+O(1)\) consecutive integers inside \([X,3X]\) for which the window contains at least
\[
 r=\lfloor\beta L/(\log L)^2\rfloor
\]
primes, for any fixed \(\beta>0\) sufficiently small. Put \(P_W=\prod_{p\le W}p\le e^{2W}\le X^{1/16}\) after choosing \(\rho\) small.

Fix \(u\bmod P_W\). Any prime in this window is \(>W\), and hence its offset is in the class's fixed candidate set \(J_W=\{1\le k\le W:(u+k,P_W)=1\}\). We have a uniform upper bound \(|J_W|\le C_7 W/\log W\): remove only the primes below \(W^{1/3}\) and apply Iwaniec's Corollary (1.3) at \(s=3\) on the translated consecutive interval, where the upper sieve bracket is bounded and its Mertens product is \(O(1/\log W)\). If \(|J_W|<r\) the event is empty. Otherwise fix \(r\) distinct candidate offsets and sieve their primality conditions at \(W<p\le z=X^{1/(10^5r)}\). Here \(z>W\) eventually because \(\log z\asymp(\log L)^2\) and \(\log W\asymp\log L\). We also have \(z<X\) and \(W>2r\). Each \(p\) has exactly \(r\) forbidden residues, since distinct offsets differ by less than \(W\), and \(u+k>X>z\) makes avoidance necessary for primality.

The independent-model probability of avoidance is at most
\[
 V=\prod_{W<p\le z}(1-r/p)\le (C_8 r\log W/L)^r
\]
by Mertens (absorb \(10^5\) into \(C_8\)). Partition primes into the disjoint geometric blocks \((z^{2^{-i-1}},z^{2^{-i}}]\cap(W,z]\), \(i\ge0\). For sufficiently large \(W\), each block's reciprocal-prime sum is at most 2 (for a clipped block use \((W,W^2]\)). Since \(r/p\le1/2\), each block model survival probability is \(\ge e^{-4r}\). In block \(i\), even Bonferroni truncation at \(\ell_i=100r+2i\) gives a pointwise nonnegative upper polynomial. Its expected value exceeds exact block survival by a relative error at most \(e^{4r}(2er/(\ell_i+1))^{\ell_i+1}\); these errors sum over \(i\) to less than \(\log 2\). Product of the block polynomials is therefore a pointwise upper bound with expectation at most \(2V\). Each monomial has a unique squarefree modulus \(d\) and coefficient \(+1\) or \(-1\), and
\[
 \log d\le(200r+4)\log z<(\log X)/16.
\]
In the fixed \(P_W\) class no prime used in the monomial divides \(P_W\); CRT gives \(r^{\omega(d)}\) classes modulo \(P_Wd\). Each contributes \(X/(P_W d)+O(1)\). Since \(p\mid d\) implies \(p>W>r\), we have \(r^{\omega(d)}\le d\). Thus total rounding per tuple per fixed class is \(O(\sum_{d\le X^{1/16}}d)=O(X^{1/8})\). This deliberately uses \(d\), not \(\sqrt d\): here \(r\) is larger than \(\sqrt W\). In the main terms the same expected value of the monomial gives the bound
\[
 \#\{u\text{ in the class and interval: all the chosen offsets are prime}\}
 \le 2(X/P_W)(C_8 r\log W/L)^r+O(X^{1/8}).
\]
We may absorb the \(O(1)\) length deviation in the existing per-class rounding.

Use \(\binom{|J_W|}{r}\le(e C_7 W/(r\log W))^r\) for the main terms and \(\le W^r\) for rounding, then sum over all \(P_W\) classes. The total exceptional \(u\)'s are bounded by
\[
 O\bigl(X(e C_7 C_8 W/L)^r+P_W W^r X^{1/8}\bigr).
\]
Choose \(\rho\) with \(e C_7 C_8\rho<1/2\). Since \(r\log W=o(L)\), the rounding term is \(X^{3/16+o(1)}\); the first term is \(O(Xe^{-c_8 r})\). Constants for \(C_7\) and \(C_8\) in the stated inequalities are absolute and independent of the later choice of \(\rho\) or \(\beta\).

## 5. Subtract primes and sum

Cover \(n+1,\ldots,n+H\) by \(m=\lceil H/W\rceil\) consecutive full \(W\)-windows (the last can extend beyond \(n+H\)). For each index \(0\le j<m\), its starting point is \(u=n+jW\), so the estimate of §4 applies across \(X\le n<2X\) to an interval of \(u\)'s of the same length within \([X,3X]\) for large \(X\). By a union bound, outside at most \(O(mXe^{-c_8r}+mX^{3/16+o(1)})\) exceptional \(n\), every \(W\)-window has fewer than \(r\) primes. As \(m=O(L)\) and \(r\asymp L/(\log L)^2\), this is still bounded by (1), decreasing the constant in its exponent. We have \(mr\ll(\beta/\rho) H/(\log L)^2\). Fix \(\beta>0\) sufficiently small (after fixing \(\rho\) and \(b_0\)) so \(mr\le \tfrac12b_0 H/(\log H)^2\) for large \(X\) (use \(\log H\sim2\log L\)). All constants are now fixed and independent of \(X\).

After removing these primes, at least \((b_0/2)H/(\log H)^2\) of the rough integers are composite, and \(P^->H^2\ge k^2\). This proves the dyadic statement. To deduce the cumulative estimate, split \((\sqrt X,X]\) into dyadic windows, enlarging a partial end window if needed; their total lengths are \(O(X)\) and the scales have \(\log\) comparable to \(\log X\) and \(\log\log\) comparable to \(\log\log X\). The at most \(\sqrt X\) integers below the split are negligible.

Audit points: the tuple residues \(h_p\) in §3 need not be distinct for different offsets, unlike in §4; the normalized expectation avoids a dangerous factor \(R^j\); §3 intentionally keeps both Bonferroni signs, needed for a signed central moment; only the full primorial through \(T\asymp\log X\) is used, and later moduli transfer term by term. Prime removal needs the fixed-class upper bound on \(|J_W|\) to offset the factor \(\log W\), and cannot use the earlier \(H^r\) main-term union bound at widths \(W\asymp\log X\).

## 6. Stronger tail with a longer window

Put \(H=\lfloor L^3\rfloor\) with \(L=\log X\). We reuse the transfer just proved, checking the changes to the sieve parameter, moment truncation, and arithmetic rounding. This gives witness count \(\gg H/\log H\) outside \(O(Xe^{-cL/\log L})\) integers in the dyadic range, and hence the same cumulative exceptional bound as before by dyadic summation.

### 6.1. No initial probabilistic stage is necessary

Put \(T=\lfloor L/100\rfloor\) and \(P_T=\prod_{p\le T}p\le X^{1/16}\). For each arbitrary class \(n\bmod P_T\), let \(J\) be the offsets avoiding all \(p\le T\) and \(R=|J|\). Apply Iwaniec [Acta Arith. 19 (1971), Corollary (1.4)](https://matwbn.icm.edu.pl/ksiazki/aa/aa19/aa1911.pdf) with interval length \(H\), sifting cutoff \(T+1\) so precisely \(p\le T\) are removed, and excluded-prime index \(1\). Each divisibility count on the translated interval is \(H/d+O(1)\) uniformly. Now \(s=\log H/\log(T+1)\to3\) from within \((2,4)\), so the linear-sieve bracket \(2e^\gamma\log(s-1)/s-O(1/\log H)\) is bounded below by an absolute positive constant. Mertens supplies \(R\gg H/\log H\) in *every* small-prime class. Drop the previous supplement's small-prime martingale and exceptional-set estimate completely.

### 6.2. High moments from \(T\) to \(H^2\)

For each fixed class, use the independent-prime model \(Z_*\) and the true arithmetic variable \(Z\) with the same definitions as in §3. The changes are
\[
 B=\lceil H/T\rceil\asymp L^2,\qquad R/B\gg L/\log L,\qquad
 \mu/R=\prod_{T<p\le H^2}(1-1/p)\longrightarrow 1/6,
 \qquad \sum_{T<p\le H^2}p^{-1}\longrightarrow\log 6<2.
\]
In particular \(\mu/R\ge1/7\) for sufficiently large \(X\). Conditional Doob jumps and total predictable variation remain bounded by \(B\) and \(2BR\). The Freedman moment inequality
\(\mathbb E|Z_*/R-\mu/R|^{2\ell}\le 2(C B/R)^\ell\ell!\)
therefore applies as before. Choose \(\ell=\lfloor\eta L/\log L\rfloor\) with a sufficiently small absolute \(\eta>0\) so that the right-hand side is at most \(2\cdot10^{-4\ell}\).

The termwise CRT transfer of §3 applies to all \(j\le2\ell\) normalized raw moments. Cut upper and lower Bonferroni at \(K=1000\ell\) and \(K+1\). For each tuple of at most \(2\ell\) offsets, allowing repeats and collapsing residues, the sum of local hit probabilities is at most \(4\ell\); the model difference of the truncations stays at most \(2^{-30\ell}\). The arithmetic error in a fixed class for each tuple is
\[
 O((P_T/X)H^{3(K+1)}) \le X^{-13/16+o(1)}
\]
provided \(9000\eta\le1/8\), since \(\log H\sim3\log L\). The arithmetic rounding comes from one residue class modulo \(dP_T\) for each CRT choice and an average over normalized tuples, exactly as before. The signed central moment therefore differs by at most \(2^{2\ell}(2^{-30\ell}+X^{-13/16+o(1)})\). On \(Z\le\mu/2\), the even power is at least \(14^{-2\ell}\); multiplying the model and rounding bounds by \(14^{2\ell}\) still gives \(O(e^{-c_1\ell})\). This is a per-class proportion, so summing sample sizes over the classes does not multiply the bound by \(P_T\). Consequently all but the claimed number of integers have \(Z>b_0H/\log H\) for an absolute \(b_0>0\).

### 6.3. Prime removal on smaller windows

Take \(W=\lfloor\rho L\rfloor\) where \(\rho>0\) is sufficiently small and use as before the exact arithmetic classes modulo \(P_W=\prod_{p\le W}p\le X^{1/16}\). Iwaniec's (1.3) on the translated \(W\)-interval with cutoff \(W^{1/3}\) bounds the fixed candidate set \(|J_W|\le C_1W/\log W\). Use the blockwise Bonferroni upper bound of §4 for the event that
\[
 r=\lfloor\beta L/\log L\rfloor
\]
distinct candidate offsets yield primes. Choose fixed \(\beta>0\) so small that \(10^5\beta<1/2\), so \(z=X^{1/(10^5r)}>L^2>W\) eventually, and \(W>2r\). In the sieve over \(W<p\le z\) there are precisely \(r\) forbidden residues per prime, each monomial modulus in the product of the block truncations is bounded by \(X^{1/16}\), and \(r^{\omega(d)}\le d\) for the CRT rounding, yielding \(O(X^{1/8})\) per tuple per fixed small-prime class. The estimate after the tuple union and class sum remains
\[
 \#\{\text{starting points with at least }r\text{ primes}\}
 \ll X(e C_1 C_2 W/L)^r+P_W W^r X^{1/8}
 \ll X2^{-r}+X^{3/16+2\beta}.
\]
Here \(C_2\) is the absolute constant in the Mertens bound \((C_2r\log W/L)^r\), choose \(\rho\) so \(e C_1C_2\rho<1/2\), and \(W^r\le X^{2\beta}\) for large \(X\). The bound is uniform over intervals of \(X+O(1)\) potential starts inside \([X,3X]\).

Cover the whole window by \(m=\lceil H/W\rceil=O(L^2)\) consecutive full windows. A union bound over the \(m\) starting-point translates preserves \(O(Xe^{-c_2L/\log L})\). Where no small window is exceptional, at most \(m r\le (2\beta/\rho)H/\log L\) of all the \(n+k\) are prime, for large \(X\) (the factor 2 may be replaced by any fixed constant exceeding 1 by increasing \(X_0\)). Choose \(\beta\) still smaller so this is at most \((b_0/2)H/\log H\), using \(\log H\sim3\log L\). Since \(\rho,\eta\) are fixed and then \(\beta\) is fixed sufficiently small, the new exceptional exponent is positive and absolute. Subtract primes to get the claimed rough composite witnesses. Finally \(H^2\ge k^2\) with strict avoidance of each prime \(\le H^2\) ensures the original witness condition.
