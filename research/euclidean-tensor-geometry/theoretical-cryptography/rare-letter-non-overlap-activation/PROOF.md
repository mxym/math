# Exact activation of optimal non-overlapping binary codes under rare-letter bias

Let \(M_n(p)\) denote the greatest Bernoulli mass of a non-overlapping set of binary words of length \(n\), the probability of a \(1\) being \(p\). In a strongly biased source the maximizing code can consist of just one word. We prove the exact finite-length first transition for every sufficiently large \(n\), and identify the limiting optimum on both sides of the transition, including an explicit right window. In the complementary regime where the rare-letter probability vanishes but its expected count diverges, we prove the sharp limit \(1/e\) by explicit marker codes. A gap antichain gives the first-transition calculation. For every finite intensity the limiting optimum is described by a continuum gap-family problem, with a uniform quantitative grid approximation that preserves exact suffix comparisons.

## 1. The statements

A code \(\mathcal C\subseteq\{0,1\}^n\) is **non-overlapping** if no nonempty proper suffix of a member equals a prefix of any member, including itself. Define
\[
 M_n(p)=\max_{\mathcal C\text{ non-overlapping}}
        \sum_{w\in\mathcal C}p^{\#1(w)}(1-p)^{n-\#1(w)},
 \qquad 0<p<1.
\]
The first transition is at small \(p\), where \(1\) is the rare letter. Put \(\tau=p/(1-p)\) and \(h=\lfloor(n-1)/2\rfloor\).

**Theorem 1 (finite exact transition).** For \(h\ge 10^4\), the singleton code \(\{10^{n-1}\}\) is optimal exactly when \(\tau\le 1/h\), equivalently \(p\le1/(h+1)\). Below this threshold its reversal is the only other maximizing code. At the threshold there is also a code with \(h\) words each having exactly two \(1\)'s. Above the threshold that code has strictly greater mass than the singleton. These claims concern this first activation, not a classification of all later maximizing codes.

**Theorem 2 (first sparse-bias window).** Suppose \(p_n>0\) and \(n p_n\to c\in[0,2+10^{-4}]\). Then
\[
 \lim_{n\to\infty}\frac{M_n(p_n)}{p_n(1-p_n)^{n-1}}
 =
 \begin{cases}
   1,&0\le c\le 2,\\
   e^{c/2-1},&2<c\le 2+10^{-4}.
 \end{cases}
 \tag{1}
\]
Consequently \(nM_n(p_n)\) has limits \(c e^{-c}\) and \(c e^{-c/2-1}\) in the two respective regimes. More generally, the proof gives an explicit continuum upper envelope and a constructive lower bound for every finite \(c\ge0\); it does not equate them outside the stated window.

**Theorem 3 (diverging sparse bias).** If \(p_n\to0\) and \(np_n\to\infty\), then
\[
             \lim_{n\to\infty}nM_n(p_n)=1/e .
 \tag{1a}
\]
No lower rate of divergence of \(np_n\) is imposed. Theorem 3 is a separate double limit, not a full fixed-\(c\) extension of (1).

**Theorem 4 (all finite intensities).** There is a real gap-family variational function \(R(c)\), continuous on \(c\ge0\), such that for every finite \(c\ge0\) and all \(p_n>0\) with \(np_n\to c\),
\[
        \lim_{n\to\infty} nM_n(p_n)=c e^{-c}R(c).
\]
At odds \(c/n\), the normalized finite optimum differs from \(R(c)\) by at most \(e^c(c^3+3c^2+2c)/n\). The normalized continuum mass tends to \(1/e\) as \(c\to\infty\), with error \(O(1/c)\). This gives a full limiting profile as a variational problem, not an explicit formula for all \(c\).

The unweighted maximum and its limit are separate problems. In particular this is not a claim about the uniform binary optimum \(M_n(1/2)\) as \(n\to\infty\), or about fixed \(n\) and growing alphabet.

## 2. A necessary weighted gap antichain, and its attainable part

For any nonempty code the sets of first and last letters are nonempty disjoint subsets of a binary alphabet. Thus one is \(\{1\}\) and the other \(\{0\}\), after reversing all words if necessary. Reversal preserves mass and non-overlap. Work in this orientation from now on.

Describe a word by its internal \(1\)-gaps \(g=(g_1,\ldots,g_j)\), positive distances between consecutive \(1\)'s, starting with the first \(1\) at position 1. The remaining cyclic gap back to the start is
\[
 t=n-\sum_{i=1}^j g_i,
\]
so the word ends in \(t-1\ge1\) zeros. The empty gap sequence gives \(10^{n-1}\). The weight of \(g\), after dividing by \(p(1-p)^{n-1}\), is \(\tau^j\).

If \(g'\) is a proper suffix of an internal gap sequence \(g\), then the two corresponding words overlap. Indeed start the suffix of the longer gap sequence's word at the \(1\) just before that last copy of \(g'\). It reproduces the complete \(1\)-list of the other word, then fits into that word's longer terminal string of zeros: \(\sum g' <\sum g\). The same reasoning includes \(g'\) empty. Therefore the singleton word cannot occur with any other word and the reversed gap sequences of any code are a prefix antichain.

Now consider a code containing only nonempty gap sequences, and let \(H\) be its largest first internal gap. A word attaining \(H\) starts with a \(1\) and then \(H-1\) zeros. If any codeword's terminal cyclic gap \(t\) were at most \(H\), its suffix of length \(t\), starting at its last \(1\), would match that prefix. The suffix is proper since the word has at least two \(1\)'s. We must have \(t\ge H+1\) throughout the code. In reverse gap order we have proved the following necessary conditions:
- the sum of labels is at most \(B=n-H-1\);
- a terminal label allowing selection of a nonempty gap sequence is at most \(H\);
- the selected sequences form a prefix antichain.

Write \(V_{\tau,H}(k)\) for the greatest weight of such an antichain of **nonempty** gap sequences when the budget is \(k\). All positive integer labels are allowed along a branch until the budget is exhausted; only eligibility to stop depends on the last label. The empty antichain is allowed. Splitting by first branch label, with weight \(\tau\) per new gap, gives the exact recursion
\[
 V_{\tau,H}(0)=0,\qquad
 V_{\tau,H}(k)
 =\tau\sum_{g=1}^{\min(H,k)}\max\{1,V_{\tau,H}(k-g)\}
 +\tau\sum_{g=H+1}^k V_{\tau,H}(k-g).
 \tag{2}
\]
In a branch with \(g\le H\) either select that node and nothing below it, or use an optimal descendant antichain. In a branch with \(g>H\) only descendants can be selected. These choices on different branches do not constrain each other. Thus the comparison with the true optimum is
\[
 \frac{M_n(p)}{p(1-p)^{n-1}}
 \le\max\!\left(1,\ \max_{1\le H\le n-2}
              V_{\tau,H}(n-H-1)\right).
 \tag{3}
\]

If all internal gaps in the selected words are at most \(H\) and all terminal cyclic gaps are at least \(H+1\), the antichain condition is also sufficient. In particular the budget \(B=n-H-1\) ensures these restrictions when \(H\ge B\). If a nonempty proper suffix beginning at a later \(1\) matches a prefix of another such word, the prefix must have seen all its \(1\)'s. Otherwise the suffix's \(t-1\ge H\) trailing zeros before the next hypothetical \(1\) would force an internal gap at least \(H+1\) in the prefix's word. Once all its \(1\)'s have been seen, the proposed equality makes its gap sequence a proper suffix of the other gap sequence, already forbidden. Suffixes beginning with \(0\) never match. This proves sufficiency, including self-overlaps and the singleton case. Thus
\[
 \frac{M_n(p)}{p(1-p)^{n-1}}
 \ge \max(1,V_{\tau,H}(B))\qquad(H\ge B).
 \tag{4}
\]
No assertion of sufficiency is made for arbitrary \(H<B\).

As a useful exact lower-bound formula, when \(H\ge B\) all branches up to budget \(B\) permit stopping. Put \(a=\lfloor1/\tau\rfloor+1\). Then
\[
 \max(1,V_{\tau,H}(B))
 =
 \begin{cases}
   1,&B<a,\\
   \tau a(1+\tau)^{B-a},&B\ge a .
 \end{cases}
 \tag{5}
\]
Indeed \(V(k+1)-V(k)=\tau\max(1,V(k))\) in this range. Before first exceeding 1, \(V(k)=\tau k\); afterwards it is multiplied by \(1+\tau\) each step. This bound is achieved by the explicit branchwise antichain, not just a fractional solution.

## 3. The limiting antichain profile

For \(l\ge0\), let \(F_l:[0,\infty)\to[0,\infty)\) be the unique solution
\[
 F_l(x)=\int_0^{(x-l)_+}F_l(y)\,dy
             +\int_{(x-l)_+}^x\max\{1,F_l(y)\}\,dy.
 \tag{6}
\]
Here \(u_+=\max(u,0)\). Equivalently \(F_l=\int_0^x F_l+\int_{(x-l)_+}^x(1-F_l)_+\). The Volterra operator in the first form is positive, and the difference of its values for two inputs at \(x\) is bounded by the integral of their absolute difference on \([0,x]\). Iterating from zero converges uniformly on each compact interval, since successive errors are bounded by terms of an exponential series; the integral inequality also gives uniqueness. Continuity in \(l\) follows from the equivalent second form: a change of \(l\) changes the integration window with error at most the parameter change (the correction integrand is in \([0,1]\)); Gronwall gives a bound \(e^{x}|l-l'|\).

We have \(0\le F_l(x)\le e^x-1\) by comparison to \(\int_0^x(1+F_l)\). The derivative for almost all \(x\) is
\[
 F_l'(x)=\max(1,F_l(x))-\mathbf 1_{\{x>l\}}(1-F_l(x-l))_+,
 \tag{7}
\]
with the two terms also correct for \(l=0\). Hence \(F_l\) is nondecreasing and, on \(0\le x\le C\), uniformly Lipschitz with constant \(e^C\).

Let \(l=\tau H\), \(x=\tau k\). Both summands of (2), reindexing by \(j=k-g\), are left Riemann sums over the two intervals in (6). By monotonicity of both integrands of (6), induction gives
\[
 V_{\tau,H}(k)\le F_{\tau H}(\tau k).
 \tag{8}
\]
For \(\tau k\le C\), the Riemann error per equation is \(O_C(\tau)\), uniformly in \(H\), since the two intervals end exactly on the grid and each integrand is Lipschitz with constant \(e^C\). The error at grid point \(k\) is therefore bounded by \(O_C(\tau)+\tau\sum_{j<k}\) of the previous errors, by the 1-Lipschitz functions \(u\) and \(\max(1,u)\). Induction summing the geometric series yields
\[
 \sup_{\tau k\le C,\ H\ge1}
   |V_{\tau,H}(k)-F_{\tau H}(\tau k)|=O_C(\tau).
 \tag{9}
\]
On \(0\le x\le l\), (7) reduces to the elementary profile
\[
 F_l(x)=\Phi(x):=
 \begin{cases}x,&0\le x\le1,\\ e^{x-1},&x\ge1.\end{cases}
 \tag{10}
\]
In particular when \(np_n\to c<\infty\), \(\tau_n(n-1)\to c\). Equations (3), (4), (9) and joint continuity give
\[
 \max(1,\Phi(c/2))
 \ \le\ \liminf_n \frac{M_n(p_n)}{p_n(1-p_n)^{n-1}}
 \ \le\ \limsup_n \frac{M_n(p_n)}{p_n(1-p_n)^{n-1}}
 \ \le\ \max\left(1,\max_{0\le l\le c}F_l(c-l)\right).
 \tag{11}
\]
For the lower bound take \(H=\lceil(n-1)/2\rceil\) and \(B=\lfloor(n-1)/2\rfloor\). For the upper bound use a maximizing \(H\) along a convergent subsequence of \(\tau_n H\); there is no pointwise-only optimization step.

## 4. Evaluate the continuum envelope

We first show
\[
 F_l(2-l)\le1\quad(0\le l\le2),\qquad
 F_l(2-l)<1\quad(l\ne 1).
 \tag{12}
\]
For \(l\ge1\) use (10) since \(2-l\le l\) and \(2-l\le1\). For \(0\le l<1\) consider the linear equation obtained by replacing \(\max(1,F_l)\) in (6) by 1:
\[
 W_l(x)=\min(l,x)+\int_0^{(x-l)_+}W_l(y)\,dy .
\]
This solution is nonnegative, nondecreasing and equals \(x\) for \(x\le l\). If \(W_l(2-l)\le1\), it is at most 1 throughout \([0,2-l]\), so by uniqueness it equals \(F_l\) on this interval.

For \(2/3\le l<1\), the integration upper endpoint \(2-2l\) is at most \(l\), giving the exact value \(W_l(2-l)=l+2(1-l)^2<1\). For \(0<l\le2/3\), use \(W_l'(x)=W_l(x-l)\le W_l(x)\) for \(x>l\). Hence \(W_l(x)\le l e^{x-l}\) for \(x\ge l\), and splitting the integral at \(l\) gives
\[
 W_l(2-l)\le b(l):=\frac{l^2}{2}+l e^{2-3l}.
 \tag{13}
\]
At \(l=0\) the solution is zero. On \([0,2/5]\), \(b(l)\le2/25+e/3<299/300\), since \(l e^{2-3l}\) attains its global maximum \(e/3\) at \(1/3\), and \(e<11/4\). On \([2/5,1/2]\), \(b'(2/5)<0\) (use \(e^{4/5}>2\)) and \(b''(l)=1-3(2-3l)e^{2-3l}<0\), so the same upper bound holds. On \([1/2,2/3]\), \(b'(l)=l+(1-3l)e^{2-3l}\le l+1-3l=1-2l\le0\), since \(1-3l<0\) and \(e^{2-3l}\ge1\). Thus (13) is \(<299/300\) throughout \([0,2/3]\). This proves (12). For \(c\le2\), monotonicity then gives \(F_l(c-l)\le1\) for all \(0\le l\le c\).

For the first right window, put \(c=2+\varepsilon\), \(0<\varepsilon\le10^{-4}\). If \(0\le l\le2\) and \(|l-1|\ge1/16\), the preceding estimates give \(F_l(2-l)\le299/300\): on \([2/3,15/16]\) use the maximum at an endpoint of the quadratic \(l+2(1-l)^2\), and on \([17/16,2]\) use (10). The uniform Lipschitz constant on \([0,3]\) is \(e^3<21\); therefore \(F_l(c-l)<1\) for all these \(l\). For \(2<l\le c\), (10) likewise gives a value below 1.

It remains to consider \(|l-1|<1/16\) and \(x=c-l\). If \(x\le l\), (10) gives \(F_l(x)\le \Phi(c/2)=e^{\varepsilon/2}\), with equality at \(x=l=c/2\). Otherwise set \(d=x-l>0\). Here \(d\le\varepsilon+1/8<\min(1,l)\), so for \(0\le u\le d\) equation (7) reads
\[
 \frac{d}{du}F_l(l+u)=\max(1,F_l(l+u))-1+u.
 \tag{14}
\]
If \(l\ge1\), \(F_l(l)=e^{l-1}\ge1\) and the solution is \(F_l(l+d)=e^{x-1}-d\). On the resulting range \(c/2\le x\le1+\varepsilon\) the function \(e^{x-1}-(2x-c)\) decreases, since its derivative is \(e^{x-1}-2<0\). The optimum is again at \(x=l=c/2\).

If \(l<1\), put \(\delta=1-l\), so \(d=\varepsilon+2\delta\). To exceed 1, the solution of (14) must first hit it after \(u=\sqrt{2\delta}\), as until that hit it is \(l+u^2/2\). This forces
\(\delta\le d^2/2\le\varepsilon^2+4\delta^2\), hence \(\delta\le(4/3)\varepsilon^2\) because \(\delta<1/16\). Then \(d\le7\varepsilon/6\). The solution starting at 1 instead of \(l\) is \(e^u-u\), and bounds the actual solution from above. Since \(e^d-1-d\le d^2\) for this range, \(F_l(x)\le1+(49/36)\varepsilon^2<e^{\varepsilon/2}\). If there is no hit, the value is already at most 1. Therefore the upper extremum in (11) on this right window is exactly \(e^{\varepsilon/2}\), proving (1).

## 5. The exact finite threshold

Fix \(h\ge10^4\). The relative weight of every nonroot antichain is a polynomial in \(\tau\) with nonnegative coefficients and no constant term. It suffices to prove \(V_{\tau,H}(B)\le1\) at \(\tau=1/h\), all \(H\), \(B=n-H-1\). Strict inequality for smaller \(\tau\) then follows since each nonroot monomial shrinks by at least a factor \(\tau h<1\).

If \(H\ge B\), \(B\le h\) and (5) suffices. Otherwise \(H<B\) gives \(H\le h\). Write \(l=H/h\), \(x=B/h\); then \(x+l=(n-1)/h\le2+1/h\).
- For \(H\le15h/16\), combine (8), the away-from-one bound \(F_l(2-l)\le299/300\) in §4, and its Lipschitz bound \(e^3<21\) to obtain \(V_{\tau,H}(B)\le299/300+21/h<1\).
- For \(H>15h/16\), put \(r=h-H\ge0\), so \(B-H\le2r+1\), and \(B-H-1\le2r<H\). Let \(U(k)\) be the solution of the discrete linear recursion replacing \(\max(1,V)\) by 1:
\[
 U(k)=\tau\min(H,k)+\tau\sum_{j=0}^{k-H-1}U(j).
\]
The sum is empty when \(k\le H\). This is nondecreasing and equals \(k/h\) for \(k\le H\). Thus
\[
 U(B)\le 1-\frac rh+\frac{(2r+1)(2r)}{2h^2}
       \le1
\]
because \(2r+1\le h\). So \(U(k)\le1\) for all \(k\le B\), and it actually satisfies the nonlinear recursion (2) there; uniqueness of that recursion gives the desired bound.

At \(\tau=1/h\) take the \(h\) words with precisely two \(1\)'s at the first position and a gap \(g\in\{1,\ldots,h\}\). Each terminal gap is \(n-g\ge h+1\), and every internal gap is at most \(h\); the singleton gap lists are pairwise incomparable. The sufficiency argument of §2 (or direct suffix checking) makes this a non-overlapping code. Its relative weight is \(h\tau\), proving both equality at threshold and strict improvement beyond it. This completes Theorem 1.

## 6. Sharp saturation when the mean number of rare letters diverges

We first record the weighted Levenshtein upper bound directly. Let a non-overlapping length-\(n\) code have probability \(\mu>0\) under an iid letter law, and \(A_j\) be the probability that \(j\) letters contain no codeword, with \(A_j=1\) for \(0\le j<n\). On appending the last letter, newly disallowed words have a codeword in the final \(n\) places and no codeword ending earlier. Non-overlap makes an earlier occurrence that crosses the final block impossible. Thus the previously allowed prefixes that newly fail are precisely a length-\((j-n)\) avoiding sequence followed by a codeword. Independence gives \(A_j=A_{j-1}-\mu A_{j-n}\) for \(j\ge n\), so
\[
 \sum_{j\ge0}A_jz^j=\frac1{1-z+\mu z^n}.
\]
The series has a finite radius of convergence (its numerator is 1). Its coefficients are nonnegative probabilities, so Pringsheim's theorem gives a positive real pole \(R\) there. Hence \(R>1\) and
\[
 \mu=(R-1)/R^n\le \frac1n\left(1-\frac1n\right)^{n-1}.
 \tag{15}
\]
This is the usual avoidance proof of Levenshtein's bound [L70, B15] with probabilities in place of normalized cardinalities.

Here is a sufficient construction criterion. Suppose a dictionary \(\mathcal D\) of length-\(m\) words is itself non-overlapping; every dictionary word begins with 1 and ends with 0. Let \(a=\Pr_p(\mathcal D)\), \(b=1-p\), and for \(1\le r<m\) let \(\mathcal D_r\) be its length-\(r\) prefix set, of probability \(a_r\) under \(r\) independent letters. Accept the length-\(n\) words that start with a dictionary word, end in 0, have no other full dictionary occurrence, and have no proper length-\(r\) suffix in \(\mathcal D_r\) for \(1\le r<m\). These words are non-overlapping: a shorter match is ruled out by the suffix guards, and a match of length at least \(m\) would start another full dictionary word. The same argument excludes self-overlap.

Assume \(n>2m\) and condition on the leading dictionary word and the final 0, an event of probability \(ab\). Starts in positions \(2,\ldots,m\) are ruled out by dictionary non-overlap. There are \(N=n-2m\) positions \(m+1,\ldots,n-m\) whose windows use only free letters. Let \(U\) be the probability of no dictionary start there. Overlapping windows at distinct starts cannot both occur, and disjoint windows of length \(m\) are independent. Inclusion–exclusion gives the \(j\)-th intersection sum as
\(a^j\binom{N-(m-1)(j-1)}{j}\) for \(j\ge1\), where an upper argument less than \(j\) gives zero. Among \(N^j\) ordered tuples of starts, repetition or a pair closer than \(m\) excludes at most \(\binom j2(2m-1)N^{j-1}\). Hence
\[
 |U-e^{-Na}|\le\frac{2m-1}{2N}(Na)^2 e^{Na}.
 \tag{16}
\]
The very last possible start \(n-m+1\) includes the conditioned 0, and its conditional failure probability is \(a/b\). Each suffix guard has conditional failure probability at most \(a_r/b\). These windows are disjoint from the fixed initial block, since \(n>2m\); they need not be mutually independent or independent of middle avoidance. Consequently the mass accepted is between
\[
 ab\left(U-\frac{a+\sum_{r<m}a_r}{b}\right)
 \quad\text{and}\quad abU.
 \tag{17}
\]
In particular, for \(p\to0\), if \(m=o(n)\), \(na\to1\), and \(\sum_{r<m}a_r=o(1)\), the accepted mass times \(n\) tends to \(1/e\).

Write \(u=np\), and assume throughout the following two cases that \(p\to0\) and \(u\to\infty\). Choices are made for the actual \(n,p\); neither case is required to hold eventually along the whole sequence.

**Case A: \(np^2\ge1\).** Take the largest \(k\ge2\) with \(np^k\ge1\), and use just the marker \(1^k0^z\), where
\[
 z=\max\left(1,\left\lceil\frac{\log(np^k)}{-\log(1-p)}\right\rceil\right),
 \qquad m=k+z.
\]
A proper suffix of length at most \(k\) ends in 0 and so differs from the prefix; a longer proper suffix cannot begin with all \(k\) initial \(1\)'s. Thus the marker is unbordered. With \(a=p^k b^z\), \(b\le na\le1\). For \(r\le k\), a prefix of length \(r\) consists entirely of \(1\)'s and cannot match a suffix once the terminal 0 is imposed. These guards need not be counted in (17); the same proof omits them. For \(r>k\), \(a_r\le p^k\), and
\[
 m p^k\le \frac{k}{np}+p^2+p\log(1/p)=o(1).
\]
Indeed \(np^k<1/p\) by maximality, \(p^k\le p^2\), and \(z\le1+\log(1/p)/p\). Also \(k\le\log_2 n\) for \(p\le1/2\) and \(np\ge\sqrt n\). Because \(np^k\ge1\), this bound gives \(m/n\le m p^k=o(1)\) too. Equations (16)–(17), with the automatic guards omitted, apply.

**Case B: \(np^2<1\).** Set \(s=\lceil (np^2)^{-1}\rceil\), \(v=nsp^2\), and
\[
 d=\max\left(2s,\left\lceil\frac{\log v}{-\log(1-p)}\right\rceil\right),
 \qquad m=d+2 .
\]
Take the \(s\) dictionary words of length \(m\) that have exactly two \(1\)'s, at the first position and at gap \(j\) for \(1\le j\le s\). A proper suffix that begins with 1 starts at the second \(1\), has length \(m-j\ge s+2\), and has no second \(1\). Every dictionary prefix of that length has the second \(1\). Therefore the dictionary is non-overlapping. Each word has probability \(p^2b^d\), so \(na=v b^d\le1\). If the logarithmic ceiling governs \(d\), \(na\ge b\); otherwise \(na\ge b^{2s}\). Since \(sp\le u^{-1}+p=o(1)\), the density satisfies \(na\to1\) in both subcases. We have \(1\le v<2\) and \(m=O(s+p^{-1}+1)\), so \(m/n=O(u^{-2}+u^{-1}+n^{-1})=o(1)\). For \(r\le s\), use \(a_r\le p\) since every prefix begins with 1. For \(s+1\le r<m\), all prefixes contain two \(1\)'s within the first \(s+1\) positions, giving \(a_r\le sp^2\) by a union bound on the second position. Thus \(\sum_{r<m}a_r\le sp+msp^2=o(1)\), using \(nsp^2<2\).

Both cases give codes whose mass times \(n\) tends to \(1/e\) under the stated two hypotheses. Equation (15) gives the matching upper asymptotic. This establishes Theorem 3 without extrapolating the fixed-\(c\) variational bound (11). The family of two-\(1\) markers removes the coarse rounding that would occur if one used only consecutive-\(1\) runs when \(np^2<1\).

## 7. The full finite-intensity profile and a uniform lattice approximation

The explicit formula (1) is local, but an exact continuum variational description is available for all finite \(c\). We first identify the full conflict relation, rather than the necessary antichain test alone.

For a length-\(n\) oriented binary word with gap list \(g=(g_1,\ldots,g_j)\), write \(s(g)=\sum_i g_i\). Consider the suffix starting at a later \(1\), which deletes the first \(i\) gaps for some \(1\le i\le j\). The remaining list \(\underline g=(g_{i+1},\ldots,g_j)\) has length \(k=j-i\). This suffix can match a prefix of the word with gap list \(v\) exactly in the following cases:
1. \(v\) begins with the list \(\underline g\); and
2. either \(v=\underline g\) as full lists, or \(v\) has a next gap \(v_{k+1}\) with \(s(g)+v_{k+1}\ge n\).

Indeed all \(k+1\) ones in the suffix must first match the prefix. If there is no further \(1\) in \(v\), the longer terminal run of that word already supplies the requisite zeros. If there is a next \(1\), it must be beyond the end of the suffix, whose terminal block contains \(n-s(g)-1\) zeros, equivalent to \(v_{k+1}\ge n-s(g)\). Any suffix beginning with 0 cannot match. This characterizes the directed conflict even when \(k=0\), and applies to self-pairs.

Let \(\Delta_j=\{x\in(0,\infty)^j:s(x)<1\}\), and set \(\Delta_0=\{()\}\) with unit zero-dimensional volume. A real gap family is a sequence of Lebesgue measurable sets \(\mathcal A_j\subseteq\Delta_j\). It is admissible if there is no directed conflict, using the same exact list-and-next-gap test with \(n\) replaced by 1, between any pair of its tuples, including two tuples of the same dimension or the same tuple twice. In particular, no null-set convention is imposed on forbidden conflicts: coordinate equalities are tested literally.

For \(c\ge0\) define
\[
 R(c)=\sup_{\mathcal A\ \mathrm{admissible}}
                 \sum_{j\ge0} c^j\operatorname{vol}_j(\mathcal A_j),
 \qquad
 R_n(c)=\max_{\mathcal C\ \mathrm{non\!-\!overlapping}}
                 \sum_{w\in\mathcal C}(c/n)^{\#1(w)-1}.
 \tag{18}
\]
In \(R_n\), we may restrict to words starting with 1 and ending with 0 by reversing all words, without changing their numbers of \(1\)'s. Use \(0^0=1\). For \(c>0\), \(R_n(c)\) is \(M_n(p)/(p(1-p)^{n-1})\) with \(p=c/(n+c)\).

For any integer code, replace each integer gap \(g_i\) independently by the interval \(((g_i-1)/n,g_i/n]\). The union of boxes so obtained is an admissible real family: equal lifted gaps lie in the same integer bins; if a forbidden lifted next gap plus a lifted total span is at least 1, their integer upper endpoints sum to at least \(n\). Any conflict with no next gap also preserves the matching lists. Both would contradict the exact integer test. The total span in each lifted tuple is at most \((n-2)/n<1\); boxes corresponding to distinct integer tuples are disjoint. Consequently the volume of each box of dimension \(j\) is \(n^{-j}\) without boundary loss, and \(R_n(c)\le R(c)\).

The reverse approximation uses a **common representative** in each gap bin: independently for all \(a\in\{1,\ldots,n-1\}\), choose \(X_a\) uniformly in \((a/n,(a+1)/n)\). For each integer gap list \(g\) with pairwise distinct positive gap labels and sum at most \(n-2\), keep its word if \((X_{g_1},\ldots,X_{g_j})\in\mathcal A_j\); keep the singleton if \(()\in\mathcal A_0\). This is always a code. If two kept words conflict, every equal integer gap in their matching lists uses the very same representative. A further integer gap plus total span at least \(n\) implies its sampled real counterpart is at least 1, because each representative is at least its integer label divided by \(n\). A conflict without a next gap likewise passes to the sampled words. Both contradict admissibility of \(\mathcal A\).

Within each *one* tuple all labels are distinct, so its representatives are independent and uniform on the corresponding \(j\)-box. The expected contribution of the tuple to the grid objective is \(c^j\) times the volume of that box's intersection with \(\mathcal A_j\). Distinct tuples need not be independent. Thus the expected code objective is the volume objective restricted to cells with positive, pairwise distinct integer labels and sum at most \(n-2\).

The measure omitted from \(\Delta_j\) is at most \((j^3+j)/(n j!)\) for \(j\ge1\). Up to measure-zero grid boundaries, only three defects are possible:
- A zero label implies that some coordinate is below \(1/n\); its union volume is at most \(j/(n(j-1)!)\), integrating over the other \(j-1\) positive coordinates with sum \(<1\).
- A repeated label implies that two coordinates are within \(1/n\); using either as one of the \(j-1\) free coordinates and the other in an interval of length at most \(2/n\), its union volume is at most \(2\binom j2/(n(j-1)!)\).
- Label sum at least \(n-1\) implies \(s(x)\ge1-1/n\); the terminal simplex shell has volume \((1-(1-1/n)^j)/j!\le j/(n j!)\).

These bounds also cover dimensions in which no list is kept. There is no defect at \(j=0\). Therefore some sampled code achieves the real objective up to \(n^{-1}\sum_j (j^3+j)c^j/j!\). Taking the supremum over all admissible families yields the quantitative variational theorem
\[
 0\le R(c)-R_n(c)\le
       \frac{e^c(c^3+3c^2+2c)}{n}\qquad(c\ge0,\ n\ge2).
 \tag{19}
\]
The supremum need not be attained for this argument. This proof gives an explicit grid approximation, not a polynomial-time algorithm for the finite optimization in (18).

Each \(R_n\) is continuous, convex and nondecreasing as the maximum of polynomials with nonnegative coefficients on \([0,\infty)\). By (19), \(R\) shares these properties, and \(R(c)=\sup_n R_n(c)\), with uniform convergence on compact intervals. In the full finite-intensity regime \(n p_n\to c\in[0,\infty)\) we have \(c_n=np_n/(1-p_n)\to c\), and (19) implies that the relative optimum tends to \(R(c)\). In particular
\[
                 \lim_{n\to\infty} n M_n(p_n)=c e^{-c}R(c).
 \tag{20}
\]
This holds for every finite \(c\) although no closed form is asserted in the interval beyond Theorem 2.

Finally (15) gives \(c e^{-c}R(c)\le1/e\). As \(c\to\infty\), choose \(n=\lceil c^4\rceil\), \(p=c/(n+c)\). Then \(np^2<1\) for large \(c\). In Case B above, \(sp=O(1/c)\), \(m/n=O(1/c)\), and \(na=1+O(1/c)\). Equations (16)–(17) then give \(nM_n(p)\ge1/e-O(1/c)\). Since \(R(c)\ge R_n(c)\) and \(e^{-c}(1+c/n)^n=1+O(c^2/n)\), it follows that
\[
             0\le 1/e-c e^{-c}R(c)=O(1/c)\qquad(c\to\infty).
 \tag{21}
\]
Equations (19)–(21) do not replace the joint limit of Theorem 3, which covers arbitrary rates of \(np\to\infty\) at \(p\to0\), without a finite-grid approximation requirement.

## 8. Scope and provenance

The classical alphabet-partition and generating-function methods give useful prior tools and, after reweighting, already settle a smaller biased interval: Chee [C26, Theorem III.2] applies to the nonnegative real partition coefficients when the larger first-letter mass is at least \((n-2)/(n-1)\), i.e. \(p\le1/(n-1)\) here. The singleton is the binary instance of the classical one-block construction. The improvement to the exact \(p=1/(h+1)\) boundary, and the description just above it, use the nonnegative but distinctly discrete gap structure, rather than the unconstrained real coefficient relaxation. See UPSTREAM.md for the difference from sharp unweighted asymptotics. Above the proved explicit continuum window, §7 gives the full variational profile and its approximation but not its closed form. Theorem 3 remains a separate sharp diverging-\(np\) result at vanishing \(p\).
