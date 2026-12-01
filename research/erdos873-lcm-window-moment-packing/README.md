# Long LCM windows from common binomial moments (Erdős Problem 873)

**Research note.** We give an all-scale lower construction for the long-window problem. The exponent obtained tends to zero with the window length, so this does not settle the problem. The proof has been checked internally, but is not formalized or externally peer-reviewed.

Write \(F(A,X,k)\) for the number of length-\(k\) windows of consecutive terms in a strictly increasing sequence of positive integers \(A\) whose least common multiple is **strictly less** than \(X\). Logarithms are natural.

**Theorem.** There is one infinite sequence \(A\), and there are positive \(\gamma_k\) for every integer \(k\ge2\), such that
\[
F(A,X,k)\gg_k X^{\gamma_k}\qquad(X\to\infty),
\]
where the lower bound holds for every sufficiently large real \(X\) once \(k\) is fixed, and
\[
\liminf_{k\to\infty}\gamma_k\sqrt{\log k\,\log\log k}\ \ge\ \log 2.
\]
In particular, if a choice \(k=k(\varepsilon)\) makes \(F(A,X,k(\varepsilon))<X^\varepsilon\) for this \(A\) and all sufficiently large \(X\), then
\[
\liminf_{\varepsilon\downarrow0}
  \varepsilon^2\log(1/\varepsilon)\,\log k(\varepsilon)
   \ \ge\ \frac{(\log 2)^2}{2}.
\]

This is an obstruction to short window lengths, not a fixed positive exponent as \(k\to\infty\). The same obstruction applies to a choice of \(k\) that must work for every \(A\).

## 1. Context

The original problem is in [Erdős, *Some of my forgotten problems in number theory*](https://hrj.episciences.org/125), Hardy–Ramanujan J. 15 (1992), p. 48. It asks whether for every positive \(\varepsilon\) a sufficiently long window forces an upper bound by \(X^\varepsilon\). The paper reports that Erdős and Szemerédi obtained a uniform \(O(X^{1/3}\log X)\) upper bound for \(k=3\) and a matching lower bound along an unbounded sequence of \(X\). [Kitamura's Lean development](https://github.com/KitaKen1/erdos-873-lean) concerns the separate impossibility of an all-scale \(X^{1/3}\log X\) lower bound for \(k=3\). The result below has a different scope: it gains over the simple \(X^{1/k}\) single-progression construction for large fixed \(k\), simultaneously for all such \(k\) on one sequence. It does not claim the three-term exponent or log factor.

On the upper side, [the repaired LCM-window note based on Letendre](https://althofer.de/on-erdos_873-based-on-letendre.pdf) treats exponents above \(1/4\); see also [Letendre's short-divisor bound](https://arxiv.org/abs/2503.12146) and [Cilleruelo–Jiménez-Urroz, Theorem 1.1](https://matwbn.icm.edu.pl/ksiazki/aa/aa85/aa8533.pdf). The use of equal moments to force agreement of polynomial coefficients is classical, in the [Prouhet–Tarry–Escott framework](https://link.springer.com/article/10.1007/s11139-022-00555-7). The point here is to allow overlapping offset subsets in one common support, then turn many common-moment subsets into disjoint LCM windows. These are the closest ingredients found in the literature check; no priority claim is made.

## 2. A finite moment template

Take integers \(s\ge 2\), \(1\le r\le s\), and \(1\le \ell\le r\). There is a family of at least
\[
\frac{\binom{s}{r}}{\displaystyle\prod_{j=1}^{\ell-1}(1+\binom{s+1}{j+1})}
\tag{1}
\]
distinct \(r\)-subsets \(B\) of \(\{1,\ldots,s\}\) with the same power sums \(\sum_{i\in B}i^j\) for \(0\le j<\ell\). The subsets need not be disjoint. For the proof, attach to \(B\) the integer labels \(\sum_{i\in B}\binom{i}{j}\) for \(1\le j<\ell\). For \(j\ge1\) each such label ranges from zero to at most
\[
\sum_{i=1}^s\binom{i}{j}=\binom{s+1}{j+1}.
\]
Pigeonhole among the \(\binom{s}{r}\) subsets proves (1). The polynomials \(\binom{x}{j}\) for \(0\le j<\ell\) form a basis of the rational polynomials of degree below \(\ell\), so equality of these labels and of the common cardinality implies equality of the stated powers.

Fix a template containing \(k\) distinct subsets, and write
\[
D_B(T)=\prod_{i\in B}(T+i),\qquad P(T)=\prod_{i=1}^s(T+i).
\]
The \(D_B\)'s are distinct monic polynomials: their root sets are different. They have identical coefficients of \(T^r,T^{r-1},\ldots,T^{r-\ell+1}\), by Newton's identities, so the difference of any two has degree at most \(r-\ell\). For every sufficiently large positive integer \(m\) the \(k\) values \(D_B(m)\) are pairwise distinct, since only finitely many integers can be roots of their finitely many nonzero differences. Every value divides \(P(m)\). If \(u\) and \(v\) are the minimum and maximum of these values, then
\[
m^r\le u\le v\le(m+s)^r,\qquad
v-u\le C m^{r-\ell}
\tag{2}
\]
for a template-dependent \(C\). In particular \(v/u\to1\) as \(m\to\infty\).

## 3. Turning one template into windows at every scale

For a large real shell parameter \(H=2^j\), choose an integer
\[
m=\left\lfloor M H^{1/(r+\ell)}\right\rfloor
\]
with a sufficiently large constant \(M\) depending only on the template. For each integer \(t\) in
\[
H/u\ \le\ t\ \le\ 3H/(2u)
\tag{3}
\]
put the \(k\) numbers \(\{tD_B(m):B\text{ in the template}\}\) in the shell. All lie in \([H,2H)\) for large \(H\), because \(tu\ge H\), \(tv\le(3H/2)(v/u)\) and \(v/u<4/3\). Further, using \(u\ge m^r\) and \(m\ge (M/2)H^{1/(r+\ell)}\) for large \(H\), we have
\[
\frac{t(v-u)}{u}\le
 \frac{3C H}{2m^{r+\ell}}
 \le \frac{3C}{2}(2/M)^{r+\ell}<1.
\]
Hence \(tv<(t+1)u\): the integer windows of different multipliers have disjoint numerical spans. The number of multipliers in (3) is \(\gg H/u\gg H^{\ell/(r+\ell)}\), using (2). Their LCMs are at most \(tP(m)\) since each member divides this integer. Thus there is a fixed \(C_1\), depending on the template, for which each such LCM is at most
\[
\frac{3H}{2m^r}(m+s)^s\le C_1 H^{(s+\ell)/(r+\ell)}.
\tag{4}
\]
No coprimality assumption is needed for (4).

Suppose we have chosen a template \((s_k,r_k,\ell_k)\) for each \(k\ge2\). Assign to that \(k\) all positive integer shell indices \(j\) with \(v_2(j)=k-2\), where \(v_2(j)\) is the exponent of 2 dividing \(j\). For each \(k\) this is one arithmetic progression of common difference \(2^{k-1}\). It is disjoint from the progressions for other \(k\). Use the construction above in each assigned shell where it is valid; omit all earlier shells for that template. Let \(A\) be the union of the selected shell integers, in increasing order. This produces one infinite sequence. Inside a used shell there are no other points of \(A\) than the chosen windows, and distinct windows have disjoint numerical spans. Each window therefore consists of \(k\) consecutive terms of the full sequence, not just of the selected template.

Fix \(k\). For all sufficiently large \(X\), choose the largest index \(j\) from its arithmetic progression for which \(C_1 2^{j(s+\ell)/(r+\ell)}<X\); all of these symbols now refer to that fixed template. Such \(j\) is within a fixed additive distance of the real-valued cutoff, even with strict inequality, and is past the omitted initial shells. Hence \(H=2^j\asymp_k X^{(r+\ell)/(s+\ell)}\). Equations (3)–(4) give
\[
F(A,X,k)\gg_k X^{\ell_k/(s_k+\ell_k)}.
\tag{5}
\]
In particular neither the sequence nor its shell assignment depends on \(X\).

## 4. How slowly the exponent can decrease

Choose \(r=\lfloor s/2\rfloor\) and, for all sufficiently large \(s\), set
\[
\ell=\left\lfloor\sqrt{2\log 2}\sqrt{\frac{s}{\log s}}\right\rfloor.
\]
For large \(s\), \(1\le\ell\le r\). Call the ratio in (1) \(R_s\). The denominator has logarithm at most
\[
\begin{aligned}
\sum_{i=2}^{\ell}\log(1+\tbinom{s+1}i)
&\le \sum_{i=2}^{\ell}\bigl(\log2+i\log(e(s+1)/i)\bigr)\\
&=\frac{\ell^2}{2}\log(s/\ell)
   +O(\ell^2+\ell\log s).
\end{aligned}
\]
For the last line use \(\sum_{i\le\ell}i=\ell^2/2+O(\ell)\) and
\(\sum_{i\le\ell}i\log i=(\ell^2/2)\log\ell+O(\ell^2)\), retaining the \(O(\ell\log s)\) term from the first sum. Since \(\log(s/\ell)=(1/2+o(1))\log s\), the bound is \((\tfrac12\log2+o(1))s\). Also \(\binom{s}{\lfloor s/2\rfloor}\ge 2^s/(s+1)\) because the central term is the largest. Thus
\[
\log R_s\ \ge\ (\tfrac12\log2-o(1))s.
\tag{6}
\]

For each \(k\ge2\) take \(s_k\) to be the least \(s\) in the above large-\(s\) range for which \(R_s\ge k\), and then take any \(k\) subsets supplied by the template. Such \(s_k\) exists by (6), and satisfies
\[
\log_2 k\le s_k\le (2/\log2+o(1))\log k.
\]
The lower bound follows from \(R_s\le2^s\). For the upper bound, for any fixed \(\eta>0\) take \(s=\lceil (2/\log2+\eta)\log k\rceil\) and use (6) for sufficiently large \(k\); no monotonicity of \(R_s\) is needed. Now (5) has
\[
\gamma_k = \frac{\ell_k}{s_k+\ell_k}
 = \frac{\sqrt{2\log2}+o(1)}{\sqrt{s_k\log s_k}}.
\]
Since \(\log s_k\sim\log\log k\), this gives the claimed liminf constant \(\log2\).

Finally, for the stated condition on \(k(\varepsilon)\), inequality (5) forces \(\gamma_{k(\varepsilon)}\le\varepsilon\), and \(k(\varepsilon)\to\infty\) since each fixed \(\gamma_k\) is positive. Allowing \(k=1\) does not change this, since \(F(A,X,1)\ge F(A,X,2)\). Consequently
\[
(\log k(\varepsilon))\,\log\log k(\varepsilon)
 \ge \frac{(\log2-o(1))^2}{\varepsilon^2}.
\]
The function \(u\log u\) is increasing for large \(u\). For fixed \(\lambda>0\), its value at \(u=\lambda/(\varepsilon^2\log(1/\varepsilon))\) is \((2\lambda+o(1))/\varepsilon^2\). Comparison for all \(\lambda<(\log 2)^2/2\) proves the last assertion of the theorem.

**Verification scope.** The arithmetic identities were checked symbolically. As finite checks only, we also tested 105,345 binomial label patterns, 35 concrete templates, and 315 exact scaled-window endpoint and LCM checks. The lower bound does not depend on those tests or any numerical assumption.
