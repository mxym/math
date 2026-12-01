# A quantitative lower bound for cofactor sets (Erdős Problem 539)

**Research note.** The argument below proves an explicit logarithmic improvement over the square-root scale. It does not determine the asymptotic order of the extremal function. The new proof has been checked internally, but is not formalized or externally peer-reviewed.

For a nonempty finite set \(A\) of positive integers, let
\[
Q(A)=\{a/\gcd(a,b):a,b\in A\},\qquad
h(n)=\min_{|A|=n}|Q(A)|.
\]
All logs below are natural except \(\log_2\).

**Theorem.** As \(n\) tends to infinity,
\[
h(n)\gg \sqrt n
 \left(\frac{\log n}{\log\log n}\right)^{1/(80\log_2 3)}.
\]
In particular \(h(n)\gg\sqrt n(\log n)^{1/160}\). Without using polynomial Freiman–Ruzsa, the same finite-dimensional argument and the classical difference dimension lemma give \(h(n)\gg\sqrt{n\log\log n}\). All implied constants are absolute.

The qualitative theorem \(h(n)/\sqrt n\to\infty\) is already due to [Kenta Kitamura](https://github.com/KitaKen1/erdos-539-sqrt-disproof/tree/f4b14f9ef32c111162d3fd587e1c65b27a1524d5), whose Lean work combines dependent random choice and weak integer polynomial Freiman–Ruzsa. The [fixed-dimensional induction there](https://github.com/KitaKen1/erdos-539-sqrt-disproof/blob/f4b14f9ef32c111162d3fd587e1c65b27a1524d5/lean/Erdos539FixedDimension.lean#L93-L152) uses a shared exponent valid up to dimension \(d-1\) for both sign blocks. We retain the two actual dimensions, whose sum is \(d\); this yields a singly exponential dependence of the exponent gap on \(d\), with a controlled multiplicative constant. Kitamura's [status note](https://github.com/KitaKen1/erdos-539-sqrt-disproof#status-boundary) explicitly distinguishes the qualitative theorem from proposed quantitative bounds.

The originally posed order-of-growth question remains open here. The [ProofCouncil paper, Appendix A.1](https://arxiv.org/html/2607.09474#A1), shows \(h(n)\le \sqrt n\exp(O(\sqrt{\log n}))\) in its written proof; its Lean development establishes the power exponent \(1/2\) and fixed-depth bounds, not that explicit subexponential factor. That paper also discusses the earlier announcement of Bollobás and Leader. The note below makes no priority claim.

## 1. Positive parts and the mixed recurrence

For a nonempty finite \(F\subset\mathbb R^d\), define
\[
D(F)=\{(x-y)_+:x,y\in F\},\qquad q(F)=|D(F)|,
\]
where \((v_+)_i=\max(v_i,0)\). By unique factorization, the map from positive integers to their vectors of prime exponents identifies \(Q(A)\) with \(D(F)\) in the relevant finite list of prime coordinates. This is the reformulation of [Granville and Roesler, *The Set of Differences of a Given Set*](https://dms.umontreal.ca/~andrew/PDF/Roesler.pdf), §1. Two elementary facts we will use are
\[
|F|\le |F-F|\le q(F)^2,\qquad D(\pi F)=\pi(D(F))
\tag{1}
\]
for any coordinate projection \(\pi\). The second inequality in the first relation follows because \(x-y\) is the difference of \((x-y)_+\) and \((y-x)_+\). The first inequality follows by fixing \(y\).

Here is the mixed recurrence. Suppose in dimensions \(d_1\) and \(d_2\) we have bounds \(q(U)\ge c_1|U|^a\) and \(q(W)\ge c_2|W|^b\), respectively, for all nonempty finite sets. Translate a nonempty \(F\subset\mathbb R^{d_1+d_2}\) to contain zero. Suppose an orthant contains \(m>0\) points of \(F\), with the two sign blocks having dimensions \(d_1,d_2>0\) in either order. For an integer \(k\ge2\), put
\[
T_k=1+(2k-1)a+(1+1/k)b,\qquad
\alpha=\frac{ka+b}{T_k}.
\]
Then
\[
q(F)\ge (c_1c_2\,2^{-a-b})^{1/T_k}\,m^\alpha .
\tag{2}
\]
Either sign block may be called the left block; take its own exponent as \(a\).

**Proof of (2).** Write \(q=q(F)\). Make a bipartite graph whose \(m\) edges are the orthant points, with the two coordinate blocks as endpoints. There are at most \(q\) vertices in each part: comparing with zero in the appropriate order exposes the first block (or its negative) in the appropriate coordinates of an element of \(D(F)\). This is only a cardinality argument; retain the original signed coordinates as the vertex labels. Pad each side to size \(q\) with isolated vertices.

Draw \(k\) uniform right vertices with replacement, and denote their common left neighborhood by \(U_0\). Convexity of \(t^k\) gives
\[
\mathbb E|U_0|=\sum_{u\ {\rm left}}(\deg u/q)^k\ge m^k/q^{2k-1}.
\]
Call a pair of distinct left vertices bad if it has fewer than
\[
M=\frac{m}{2q^{1+1/k}}
\]
common right neighbors. The expected number of bad pairs inside \(U_0\) is at most \(q^2(M/q)^k=2^{-k}m^k/q^{2k-1}\). There is therefore a draw after which deleting one endpoint of each surviving bad pair leaves a set \(U\) of size at least \(L=m^k/(2q^{2k-1})>0\). Each distinct pair from \(U\) has at least \(M\) common right neighbors. This is the standard dependent-random-choice calculation; see [Fox–Sudakov, Lemma 2.1](https://people.math.ethz.ch/~sudakovb/dependent-random-choice.pdf).

For each \(\zeta\in D(U)\) other than zero, fix a pair \(u,u'\in U\) witnessing it and let \(W\) be the common right neighborhood. The endpoints are distinct because \(\zeta\ne0\). For \(\zeta=0\), use the same vertex twice, choosing a left vertex of maximum degree in the original graph. It need not be in \(U\): it suffices that its neighborhood has size at least \(m/q\ge M\). In both cases the selected \(W\) is nonempty. The two edges \((u,w)\) and \((u',w')\) for \(w,w'\in W\) show that
\[
\{\zeta\}\times D(W)\subset D(F)
\]
in the original block coordinates. These contributions are disjoint for different first blocks. Hence \(q\ge c_1c_2 L^a M^b\). Substituting \(L,M\) and collecting powers of \(q\) gives (2). This proof also covers \(L<1\) or \(M<1\): the sets have integer sizes and the displayed positive real lower bounds remain valid. \(\square\)

## 2. A dimension-uniform exponent gap

**Proposition.** For some absolute \(C>0\), for every integer \(d\ge1\) and every nonempty finite \(F\subset\mathbb R^d\),
\[
q(F)\ge e^{-Cd}|F|^{1/2+\delta_d},\qquad
\delta_d=\frac32\,3^{-d}.
\tag{3}
\]
In particular the coefficient is uniform when \(d\) grows. No assertion of optimality for fixed \(d\) is made.

In dimension one, compare with the minimum to obtain \(q(F)\ge|F|\). In dimension two use the exponent \(2/3\) from Granville–Roesler, as recorded in [Holzman–Lev–Pinchasi, Theorem 1.1](https://holzman.technion.ac.il/files/2012/09/project.pdf#page=2). Their Theorems 1.2 and 1.3 give \(q(F)\gg |F|^{3/5}\) in dimension three and \(q(F)\gg |F|^{6/11}/(\log |F|)^{2/11}\) in dimension four for \(|F|\ge2\). These imply (3) there, since \(1/2+\delta_3=5/9<3/5\) and \(1/2+\delta_4=14/27<6/11\), after enlarging \(C\) by a fixed amount. Singletons have \(q=1\).

Now suppose \(d\ge5\). Translate to contain zero and select a largest sign class, assigning each zero coordinate the nonnegative sign. Its size \(m\) is at least \(2^{-d}|F|\). If the class has only one sign block, the \(m\) comparisons with zero give \(q(F)\ge m\), which suffices for \(C\ge\log 2\). Otherwise use (2) with \(a=1/2+\delta_{d_1}\), \(b=1/2+\delta_{d_2}\) and \(c_i=e^{-Cd_i}\), from the inductive bounds. Set \(s=a+b-1>0\). Its new exponent satisfies
\[
\alpha-\tfrac12=\frac{s-b/k}{2T_k}.
\tag{4}
\]

* If one block has dimension one, put it on the right, so \(b=1\), and take \(k=4\). Then \(a\in[1/2,2/3]\), \(s-b/k=a-1/4\ge1/4\), and \(T_k\le83/12\). The gap is at least \(3/166>\delta_5\ge\delta_d\).
* Otherwise choose \(k=\lceil 2b/s\rceil\ge2\). The numerator in (4) is at least \(s/2\), and the bounds \(k\le2b/s+1\), \(b/k\le s/2\) give
  \[
  T_k s\le4ab+(1+a+b)s+\tfrac12s^2,\qquad
  \alpha-\tfrac12\ge \frac{s^2}{4T_k s}.
  \]
  If the dimensions differ then, in either order, \(a,b\le2/3\) and one of them is at most \(5/9\), so \(s\le2/9\) and the right-hand side of the first inequality is at most \(2\). The ratio between the larger and smaller \(\delta_{d_i}\) is at least 3, so
  \[
  s^2=(\delta_{d_1}+\delta_{d_2})^2\ge (16/3)\delta_{d_1}\delta_{d_2}.
  \]
  Thus the gap is at least \((2/3)\delta_{d_1}\delta_{d_2}=\delta_d\).
  If the dimensions are equal then both are at least three; \(a=b\le5/9\), \(s\le1/9\), and \(T_k s\le239/162<3/2\). The gap is at least \(s^2/6=(2/3)\delta_{d_1}\delta_{d_2}=\delta_d\).

Finally \(T_k\ge3\) and \(0<\alpha<1\), the latter because \(T_k-(ka+b)=1+(k-1)a+b/k>0\). The logarithmic loss in the coefficient of \(|F|^\alpha\) in (2) is at most
\[
\frac{Cd+(a+b)\log 2}{T_k}+d\alpha\log 2
 \le Cd/3+(d+2/3)\log 2\le Cd
\]
when \(C\ge3\log 2\). One single \(C\), also chosen for the four bases, therefore proves (3) by strong induction.

## 3. From the rank bound to a global logarithmic gain

Let \(F\) be the finite integer exponent set of \(A\), let \(n=|F|\ge2\), \(q=q(F)\), and put \(K=q^2/n\). By (1), \(|F-F|\le Kn\); \(K>1\) since a nonzero difference and its negative are distinct and the classical inequality \(|F-F|\ge2n-1\) follows by ordering \(F\) with a linear functional injective on \(F\) (use the \(n-1\) positive differences from a minimum, their negatives, and zero).

Use the following precise form of the weak polynomial Freiman–Ruzsa theorem over the integers: if nonempty finite \(B\subset\mathbb Z^D\) has \(|B-B|\le K|B|\), it has a subset \(B'\) of size at least \(K^{-17}|B|\) of affine dimension at most \((40/\log 2)\log K\). This is [the difference-set theorem \(\texttt{weak\_PFR\_int}\) in the official formalization](https://teorth.github.io/pfr/docs/PFR/WeakPFR.html), following the result in [Gowers–Green–Manners–Tao, *On a conjecture of Marton*, Theorem 1.3 and its footnote](https://escholarship.org/content/qt0f281831/qt0f281831_noSplash_ff62c20602828ef697e005144ff13c2a.pdf). The stated logarithmic exponent uses the dimension coefficient for the difference-set version itself; replacing 17 by any other fixed size-loss exponent, while retaining that dimension coefficient, does not change the conclusion.

For finite sets of integer points the affine rank over \(\mathbb Z\) used there equals the real affine dimension, by the rank of the integer matrix of differences. Apply this to \(F\), obtaining \(F'\subset F\). If \(F'\) is a singleton then \(K\ge n^{1/17}\), already stronger than the claimed bound for sufficiently large \(n\). Otherwise write \(d\ge1\) for its affine dimension. Choose \(d\) of the original coordinates giving an injective projection on the affine span of \(F'\). Such a choice exists by taking \(d\) independent rows of a matrix of basis vectors of the direction space. This step does not use a general linear change of coordinates, which would not commute with positive part. By (1), \(q(\pi F')\le q\) while \(|\pi F'|=|F'|\). Applying (3) gives
\[
(nK)^{1/2}=q\ge e^{-Cd}(nK^{-17})^{1/2+\delta_d}.
\]
Since \(d\le (40/\log 2)\log K\) and \(1/2+\delta_d\le1\), taking logs yields
\[
\delta_d\log n\ll\log K,\qquad
\delta_d\ge\tfrac32K^{-\beta},\quad \beta=40\log_2 3.
\]
Consequently \(K^\beta\log K\gg\log n\). If \(K\ge(\log n)^{1/\beta}\) the assertion follows at once. Otherwise \(\log K\le \beta^{-1}\log\log n\), and so \(K\gg(\log n/\log\log n)^{1/\beta}\). Taking square roots in \(q=\sqrt{nK}\) proves the theorem. The simpler stated exponent \(1/160\) follows from \(1/(80\log_2 3)>1/160\).

## 4. A proof without PFR for the log-log gain

For this weaker conclusion, use the [classical Freiman–Heppes–Uhrin difference dimension bound, recorded in Conlon–Lim, §1](https://www.its.caltech.edu/~dconlon/diffsets.pdf#page=2). If \(d\) is the affine dimension of the full \(n\)-point set \(F\), it gives
\[
q^2\ge |F-F|\ge (d+1)n-d(d+1)/2\ge(d+1)n/2
\]
as \(d\le n-1\). Thus \(d\le2K\); no set is discarded. Project the full \(F\) on \(d\) original coordinates, and use (3) to get
\[
\tfrac32\,3^{-2K}\log n\le\delta_d\log n
 \le Cd+\tfrac12\log K\ll K+\log K.
\]
For example, if \(K\le (4\log 3)^{-1}\log\log n\), the left side is at least \((3/2)(\log n)^{1/2}\) whereas the right side is \(O(\log\log n)\), a contradiction for large \(n\). This proves the stated log-log improvement without weak PFR.

The definition in some formal treatments allows zero. In that convention restrict any set containing zero to its \(n-1\) positive members; all the bounds stated here survive, with the same asymptotic rates. The theorem concerns cardinalities only and does not address finding any minimizing family.

**Verification scope.** Besides checking the estimates symbolically, we checked the chosen mixed exponents exactly on all 11,020 ordered positive splits of dimensions \(5\) through \(149\), and checked the DRC cardinality and zero-row degree constraints for all nonempty bipartite graphs on two labelled \(N\)-vertex parts with \(1\le N\le 3\) and \(k\in\{2,3,4\}\) (1,581 cases). These are finite sanity checks, not substitutes for the uniform proof above.
