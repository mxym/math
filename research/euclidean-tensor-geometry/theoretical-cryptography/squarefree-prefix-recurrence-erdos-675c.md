# A square-root logarithmic upper bound for the first squarefree recurrence

Mathematical note, 2026-12-01.

**Abstract.** Let \(t_N\) be the least positive shift preserving the complete pattern of squarefree and nonsquarefree integers on \([1,N]\). We prove \(\log t_N=O(\sqrt N)\), an upper bound for Erdős Problem #675(c). For each fixed \(k\ge2\), the argument works for \(k\)-free patterns with \(\log t_N=O_k(N^{1/k})\) and gives a relative count of good translates in a prescribed class. It does not give a matching lower bound or treat the other parts of #675.

## Theorem and stronger count

Fix an integer \(k\ge2\); say free means \(k\)-free. Given \(N\) let \(z=N^{1/k}\), \(S=\{1\le a\le N:a\text{ is free}\}\), \(s=|S|\), and \(M=\prod_{p\le z}p^k\). Put \(D_N=\prod_{p>z}(1-s/p^k)>0\). For all sufficiently large \(N\) and \(T\ge\exp(C_k z)\), the number of \(1\le u\le T\) with \(\mathbf{1}_{\mathrm{free}}(Mu+a)=\mathbf{1}_{\mathrm{free}}(a)\) for every \(1\le a\le N\) is
\[
 T D_N\bigl(1+O_k(N^{-1})\bigr).
\]
Here \(C_k>0\) depends only on fixed \(k\). In particular the least positive translation \(t_N\) satisfies \(\log t_N=O_k(N^{1/k})\). For \(k=2\), this is \(\log t_N=O(\sqrt N)\).

## Local conditions and parameters

For \(p\le z\), \(p^k\mid Mu\), so every free \(a\) avoids these prime powers in its translate, and every nonfree \(a\le N\) still has a prime power \(p^k\mid Mu+a\) with \(p\le z\). It suffices, and is necessary, that all \(a\in S\) avoid every \(p^k\) with \(p>z\). For a fixed \(p>z\), \(M\) is a unit modulo \(p^k\); since \(p^k>N\), the \(s\) residue classes \(-M^{-1}a\bmod p^k\) over \(a\in S\) are distinct. Call these its bad classes, of fraction \(\rho_p=s/p^k\). These are exact cardinalities, not independence assumptions for a finite interval.

For fixed \(k\) and large \(N\), \(s\le N-\lfloor N/2^k\rfloor\le (1-2^{-k-1})N\), giving a uniform upper bound \(\rho_p\le\rho_k=1-2^{-k-1}<1\). By the elementary Chebyshev bound on \(\pi(x)\), dyadic decomposition gives \(\sum_{p>X}p^{-k}\ll_k X^{1-k}/\log X\) for \(X\ge2\). Thus \(\lambda=\sum_{p>z}\rho_p\ll_k z/\log N\). All products with factors \((1-\rho_p)\) are at least \(\exp(-\lambda/(1-\rho_k))\), by \(-\log(1-x)\le x/(1-\rho_k)\) for \(0\le x\le\rho_k\). Also \(M\le \exp(O_k(z))\). These steps do not require the full prime number theorem.

Choose \(Y=N^{3/(k-1)}\), so \(\sum_{p>Y}\rho_p=O_k(N^{-2})\), with even a spare logarithmic factor. Let \(\mathcal P=\{p:z<p\le Y\}\), and \(D_{\mathcal P}=\prod_{p\in\mathcal P}(1-\rho_p)\). Then \(D_N/D_{\mathcal P}=1+O_k(N^{-2})\). Set \(R=2\lceil B_k z/\log N\rceil\) for a sufficiently large constant \(B_k\).

## Finitely truncated Bonferroni

Let \(e_j\) be the elementary symmetric sum of the \(\rho_p\), \(p\in\mathcal P\) (\(e_0=1\)), and set \(U_R=\sum_{j=0}^{R}(-1)^j e_j\), \(L_{R-1}=\sum_{j=0}^{R-1}(-1)^j e_j\). They bracket the finite product \(D_{\mathcal P}\) by Bonferroni, and their gap is \(e_R\le\lambda^R/R!\le(e\lambda/R)^R\), taking \(e_R=0\) if the index exceeds the number of primes. By increasing \(B_k\), this gap is \(D_{\mathcal P}O_k(\exp(-c_k z/\log N))\): choose \(B_k\) so \(e\lambda/R\le 1/2\) and \(R\log2\) exceeds the bound for \(-\log D_{\mathcal P}\) by an absolute multiple of \(z/\log N\). This relative error is \(o(N^{-2})\).

For any subset \(J\subseteq\mathcal P\), the intersection of its bad conditions is exactly \(s^{|J|}\) classes modulo \(\prod_{p\in J}p^k\), by CRT. Its count of \(u\) in \([1,T]\) is \(T\prod_{p\in J}\rho_p+O(s^{|J|})\), with absolute CRT error at most one per residue class. The sum of absolute errors over \(|J|\le R\) is bounded by
\[
 E=\sum_{j\le R}{|\mathcal P|\choose j}s^j\le(1+|\mathcal P|s)^R=\exp(O_k(z)).
\]
This crude bound holds also when \(|\mathcal P|=0\). Bonferroni applied now to actual events proves that the count \(C_{\mathcal P}\) avoiding \(\mathcal P\) satisfies \(T L_{R-1}-E\le C_{\mathcal P}\le T U_R+E\).

## Large primes: the needed relative estimate

A direct union bound with main term \(T\sum_{p>Y}\rho_p\) is insufficient because the surviving fraction \(D_N\) is exponentially small. Instead fix \(p>Y\) and one specific offset \(a\in S\). Restrict the preceding CRT sieve to the single congruence \(p^k\mid Mu+a\). An intersection for \(J\subseteq\mathcal P\) still contains exactly \(s^{|J|}\) classes, now modulo \(p^k\prod_{r\in J}r^k\), since \(p\) is different from every \(r\). So its main term is multiplied by \(1/p^k\) and its total rounding error is still bounded by \(E\), not multiplied by \(p\). Consequently the number of \(u\) avoiding \(\mathcal P\) and failing this tail condition is at most \(T U_R/p^k+E\), by the even truncation. This argument uses exact CRT residue counts in the interval, including conditional counts, not an unjustified independence of survivors.

Only primes \(p\le(MT+N)^{1/k}\) can divide a positive \(Mu+a\) to the \(k\)-th power. Sum the conditional upper bound over all such \(p>Y\) and \(a\in S\). The main cost is \(T U_R\sum_{p>Y}\rho_p=O_k(TD_{\mathcal P}N^{-2})\). The accumulated absolute error is at most
\[
 s(MT+N)^{1/k} E,
\]
using the integer count instead of \(\pi\). Dividing by \(T D_{\mathcal P}\), it is \(O_k(N^{-2})\) for all \(T\ge \exp(C_k z)\) with \(C_k\) sufficiently large: for large \(N\), \(MT\ge N\) and the ratio is at most \(2^{1/k}N E M^{1/k}D_{\mathcal P}^{-1} T^{-(1-1/k)}\). The positive exponential coefficient from \(E,M,D_{\mathcal P}^{-1}\) is \(O_k(z)\) with a fixed constant, whereas the negative coefficient from \(T\) can be made arbitrarily large. The same is true for the solitary error \(E/(T D_{\mathcal P})\). Combining lower and upper counts proves the stated relative asymptotic, indeed with an \(O_k(N^{-2})\) remainder as sized here, and gives a translate not exceeding \(M\lfloor \exp(C_k z)\rfloor\) up to changing \(C_k\). Floors or real \(T\) change individual residue counts by at most one as already absorbed.

## Context and limits

Original problem [P. Erdős, *Some unconventional problems in number theory*, Math. Mag. 52 (1979), §5, p. 69](https://www.renyi.hu/~p_erdos/1979-22.pdf). [Boon Suan Ho’s April 2026 note](https://boonsuan.github.io/erdos675_squarefree_old.pdf) gave \(t_N>\exp(N^c)\) for every fixed \(0<c<25/72\) and all sufficiently large \(N\). The previously located upper bound \(\log t_N=O(N/\log N)\) appears in the [October 2026 expanded note, Proposition 1.3(ii)](https://boonsuan.github.io/erdos675_squarefree.pdf); its expansion is credited on the document to Claude Opus 5.5. [Wouter van Doorn and Terence Tao, *Growth rates of sequences governed by the squarefree properties of their translates*, Theorem 4](https://arxiv.org/abs/2512.01087) uses a CRT plus union bound to place a translating value within weaker general finite-admissible-set scales in its property-Q setting. Neither source as checked gives the square-root upper bound for the initial prefix. No claim of optimality or comprehensive priority is made.

The least unrestricted shift need not be divisible by \(M\); taking only multiples of \(M\) proves an unrestricted upper bound, not an asymptotic probability among all integers and not a lower bound. Assumptions and constants hold for fixed \(k\) only. The method reuses classical CRT, Bonferroni, and Chebyshev estimates. The quantitative tail conditional on each bad residue is the key to keeping the CRT modulus at \(p\le N^{O_k(1)}\) in the main sieve without demanding the enormous full CRT period. This is a pure existence and counting argument, not an algorithmic efficiency claim.
