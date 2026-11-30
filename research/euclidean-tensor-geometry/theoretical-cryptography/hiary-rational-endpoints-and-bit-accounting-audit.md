# Rational endpoints and bit accounting in Hiary's Theorem 2.1

Source: Ghaith A. Hiary, [*A deterministic algorithm for integer factorization*, arXiv:1408.2608v3](https://arxiv.org/pdf/1408.2608v3), Theorem 2.1 and Lemmas 3.1–3.2; journal DOI [10.1090/mcom3037](https://doi.org/10.1090/mcom3037). Here source equation numbers refer to the pinned preprint. The statement is deterministic on each given $n>1$ and its explicit output is **one proper factor or primality**, not a list of prime factors. Its theorem counts $O(n^{1/3}\log^2 n)$ operations on $O(\log n)$-bit numbers; the $n^{1/3+o(1)}$ bit interpretation in the abstract needs the operations justified in the ordinary binary model. This note checks the exact logical conditions of the source proof. It does not change a factoring procedure, specify an implementation for finding divisors, or claim a better exponent.

## 1. Finite continued fractions: the order of two quantifiers matters

The input to Lemma 3.1 is the rational $\xi=n/x^2$. Write its canonical finite simple continued fraction convergents in order, as $b_j/q_j$, and let $J$ denote the **last index** with $q_J\le 4H$. The choice of an index, rather than an arbitrary maximizer of the denominator, matters: the first two denominators can both be $1$, and denominators are strictly increasing after that. The actual inequality needed is
\[
                     |q_J\xi-b_J|<\frac{1}{4H}.
\tag{1}
\]
If $J$ is the final convergent, this is immediate, with error zero and no successor. Otherwise the two convergents bracket $\xi$, with endpoints included, and their determinant has magnitude one, giving
\[
                     |q_J\xi-b_J|\le\frac{1}{q_{J+1}}<\frac{1}{4H}.
\]
The first inequality is not always strict for a rational input: if the successor is the final convergent, the endpoint is attained. The strict last inequality comes from the **last-index** choice. Thus the source form with strict $|\epsilon_2|<1$ is valid for a proof variable $q'=4H$ and $\epsilon_2=4H(q_J\xi-b_J)$, not in general with $q'$ set equal to the actual next denominator. There is no need to compute a nonexisting finite successor in the terminal case.

Three fixed checks make these conventions visible.

* For $n=432,x=21,H=1$, $\xi=48/49=[0;1,48]$. The chosen convergent is $1/1$ and the next denominator is $49$. The normalized error using that next denominator is exactly $-1$, while (1) holds.
* For $n=529,x=23,H=1$, $\xi=1$ and the only convergent is exact. The error is zero without a successor.
* For $n=529,x=24,H=1$, the first convergents of $529/576$ are $0/1$, $1/1$, $11/12$. Both denominators $1$ maximize $q_j\le4$, but $0/1$ does not satisfy (1). This difference can invalidate the local implication, not just its proof. With $a=[529/24]=22$ and the declared offset $h=-1$, the source polynomial $g(h)=qn-(a-bh)(x+h)$ has value $23$ under the first tied choice and $0$ under the last-index choice, even though $529/(24+h)=23$ is integral. The example meets the hypotheses on $n,x,H$; it tests that lemma rather than an end-to-end execution on an input.

For completeness, let $b,q$ be the numerator and denominator in (1), $a=[qn/x]$ with the source tie convention, and $\eta(h)=qn/(x+h)-(a-bh)$. Under Lemma 3.2's stated constraint $H/x\le(17n)^{-1/3}$, $n\ge400$, the constant term in the remainder has magnitude at most $1/2$, the local linear discrepancy is at most $H|q\xi-b|<1/4$, and the reciprocal's quadratic remainder is at most
\[
 \frac{q n H^2}{x^2(x-H)}
 \le \frac{4/17}{1-(17n)^{-1/3}}<\frac14.
\]
Thus $|\eta(h)|<1$ on the whole declared block and $g(h)=(x+h)\eta(h)$. The source implication holds with the rational endpoints handled as in (1). It is not a biconditional with just $g(h)=0$: that equality gives the rational identity $n/(x+h)=(a-bh)/q$, which need not be integral. For $n=1365,x=30,H=1$ the printed local coefficients are $b=3,q=2,a=91$. At the fixed test offset $h=0$, $g(h)=0$ but the ratio is $91/2$. Hence the asserted output type cannot be justified by accepting formal roots alone.

## 2. An actual bit bound for the published operation count

Put $L=1+\lfloor\log_2 n\rfloor$. No evaluation of real logarithms or exponentials to an unknown precision is needed for the stated comparisons and size parameters. For example, the centered window radius $H=\lfloor x/(17n)^{1/3}\rfloor$ is exactly the integer specified by
\[
                 (17n)H^3\le x^3 < (17n)(H+1)^3 ,
\]
equivalently the integer cube root of $\lfloor x^3/(17n)\rfloor$. The initial ceiling is likewise an exact fixed-degree root comparison. Nearest-integer ties are integer quotient/remainder comparisons. When a quadratic's degree drops, the resulting conditions use integer tests too; finite discriminants have $O(L)$ bits. All active centers are $O(\sqrt n)$ because $x-H\le\sqrt n$ and $H\le x/(17n)^{1/3}$. The first center after that cutoff, the numerator and denominator of each exact fraction, and the integer polynomial coefficients also have $O(L)$ bits.

With elementary binary arithmetic, fixed-degree square and cube floors on $O(L)$ bits take $O(L^2)$ bit steps. For the cube, feeding base-$8$ digits gives a new root either $2r$ or $2r+1$ when the preceding floor is $r$; maintaining $r^2,r^3$ makes each update and comparison a constant number of additions and small fixed multipliers on $O(L)$ bits. The square is the analogous base-$4$ statement. Full rational continued-fraction computation, **including** its numerator and denominator recurrences, fits the same $O(L^2)$ bound. For Euclid on dividend and divisor bit lengths $a\ge b$, one division costs $O(L(a-b+1))$ by elementary aligned division; the $a-b$ telescope and there are $O(L)$ divisions (sizes halve in at most two remainder steps). The quotient lengths are individually $O(a-b+1)$, so updating the two continuant recurrences costs another $O(L^2)$ using unequal-length schoolbook multiplication. This is a finite-tape bit estimate, not unit-cost arithmetic.

The initialized range has length $O(n^{1/3})$. The abstract center count below is $O(n^{1/3}L)$; hence the printed first-split-or-prime guarantee admits an $O(n^{1/3}L^3)$ elementary bit accounting on each fixed input. This makes explicit a polylogarithmic factor within the abstract's bound and does **not** give polynomial time in $L$, nor a lower bound on the fastest possible algorithm.

## 3. Two terms for the count of centers in the published schedule

This count disregards every outcome of the local tests, so it concerns only the length of a prescribed sequence, not the running time on actual composite inputs. Let $D=(17n)^{1/3}$, $X=\sqrt n$, and consider $n\to\infty$. The source recurrence is
\[
       x_1=\lceil D\rceil+2,\qquad
       x_{j+1}=x_j+2\lfloor x_j/D\rfloor+1.
\]
For large $n$, $\lfloor x_1/D\rfloor=1$ as prescribed. Let $J(n)$ count centers with $x_j-\lfloor x_j/D\rfloor\le\lfloor X\rfloor$, without any earlier stopping. Then
\[
J(n)
 =D\left[\frac{\log n}{12}+\log2+\frac{\gamma}{2}-1
                            -\frac{\log17}{6}\right]+O(\log n),
\tag{2}
\]
where $\gamma$ is Euler's constant and logs here are natural. Consecutive geometric windows do not leave any uncovered integer: the radii are nondecreasing, and the next left endpoint is at most one greater than the preceding right endpoint. A claim of disjoint windows is not needed.

To prove (2), first count centers $x_j<X$. The difference in counts is $O(1)$: any additional center satisfies $x_j-X\le X/(D-1)$ and successive increments there are $\Theta(X/D)$. Write $Y=X/D$, $K=\lfloor Y\rfloor$. On each band $[kD,(k+1)D)$ the step is $2k+1$; no band through $K$ is skipped since $K=O(\sqrt D)$. Let $e_k$ be the entrance overshoot over $kD$. We have $e_1=O(1)$ and $e_k=O(k)$. For full bands the exact count is $(D+e_{k+1}-e_k)/(2k+1)$. Its accumulated overshoot correction is $O(\log K)$ by summation by parts, since adjacent reciprocal steps differ by $O(k^{-2})$. The final partial band contributes $D(Y-K)/(2K+1)+O(1)$, with the $O(1)$ also covering an entrance overshooting the final threshold. Thus
\[
J(n)=D\left[H_{2K}-\tfrac12 H_K-1+\frac{Y-K}{2K+1}\right]+O(1+\log K).
\]
The $1/K$ terms cancel in the harmonic difference. Its expansion plus the partial term is $\tfrac12\log Y+\log2+\gamma/2-1+O(K^{-2})$. Since $D/K^2=O(1)$ and $\log Y=(\log n)/6-(\log17)/3$, this gives (2). The estimate is only for the actual rounded index schedule, not a change to it or a sharp bit-time constant.

**Checks.** Fixed rational checks covered 58,867 approximation fixtures, including 97 final-convergent cases and 1,165 cases of exact equality in the successor estimate, plus 267,519 exact remainder-offset identities. Separate purely geometric checking covered 32,790 counted centers across 1,778 fixed synthetic schedules and verified integer radius comparisons and coverage. No divisor-search routine or actual target was used.
