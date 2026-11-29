# Two-layer rigidity for large-alphabet non-overlapping codes

## 1. Exact formula at linear alphabet scale

For a length \(n\) and alphabet size \(q\), write \(S_n(q)\) for the maximum
cardinality of a code with no nonempty proper prefix equal to a suffix
of any codeword, including itself. There are absolute constants
\(C_0,N_0\) such that for all integers \(n\ge N_0,\ q\ge C_0 n\) the
following gives \(S_n(q)\) exactly. Put \(r_-=\lfloor q/n\rfloor\),
\(r_+=\lceil q/n\rceil\). For \(a=q-r_+\), \(M\in\mathbb Z\), define
\[
 T_0=1,\qquad T_1=a,\qquad T_j=aT_{j-1}+M T_{j-2}\quad(2\le j<n),
 \qquad {\cal F}(M)=r_+T_{n-1}-M T_{n-2}.
\]
Then
\[
 S_n(q)=
 \max\left\{r_-(q-r_-)^{n-1},\
       \max_{0\le M\le r_+(q-r_+),\ M\in\mathbb Z}{\cal F}(M)\right\}. \tag{1}
\]
Moreover, in any maximizing nested partition, after reversal if needed
the smaller first part has size \(r_-\) or \(r_+\), and all left levels
\(i\ge3\) are empty. The integer sequence \({\cal F}\) is strictly concave
(strictly decreasing forward differences), permitting binary search;
the calculation has bit complexity polynomial in \(n+\log q\).
This is a formula for the cardinality and partition parameters, not a
claim to print an exponentially large code. The constants are existential;
in particular no specific onset or claim for a prescribed smaller
\(q/n\) is made.

It suffices to prove that every sequence \(n\to\infty,\ q/n\to\infty\)
obeys all conclusions eventually: if no pair of absolute constants
worked, for each successively increasing \(n\)-threshold one could
select a failing pair with \(q/n\) at least that threshold. Below
all asymptotic estimates refer to such sequences.

## 2. Known partition identities and localization

By Stanovnik–Moškon–Mraz, a maximum code arises from a nested partition
\(L_i,R_i\), and any valid nested partition gives a non-overlapping
code. In normalized masses \(a_i=|L_i|/q^i,\ b_i=|R_i|/q^i\),
we can reverse words so that \(a_1=b=1-p\ge p=b_1>0\).
Write \(A(z)=bz+\sum_{i=2}^{n-1}a_i z^i,\ B(z)=\sum_{i=1}^{n-1}b_i z^i\).
The recursion \(a_i+b_i=\sum_{j<i}a_j b_{i-j}\) below degree \(n\) gives
\[
 (1-A)(1-B)=1-z+w_n z^n+E(z),\qquad
 E(z)=\sum_{\substack{1\le i,j<n\\i+j>n}}a_i b_j z^{i+j}.              \tag{2}
\]
Here \(w_n\) is the relative cardinality. The exact coefficient
functional, a polynomial in the \(a_i\) even off the feasible region, is
\[
             {\cal W}(A)=-[z^n](1-z)/(1-A)=w_n.                       \tag{3}
\]
In particular the first-only partition has relative size
\(f_n(p)=p(1-p)^{n-1}\), with global maximum
\(\lambda_n=f_n(1/n)\). At a positive root \(\rho\) of \(1-A\)
when \(w_n>0\), (2) gives \(\rho>1\), \(\rho\le1/b\), and
\[
 p_e=1-1/\rho=p-Q,\quad Q=\sum_{i\ge2}a_i\rho^{i-1},\qquad
 w_n=f_n(p_e)-E(\rho)/\rho^n,\quad E(\rho)/\rho^n\ge b_{n-1}Q.         \tag{4}
\]
The root exists because \(A\) strictly increases from zero to infinity.
For \(z\in[0,1]\) the right side of (2) is positive if \(w_n>0\), so
neither factor has a root there. The inequality in (4) is the slice
\(j=n-1\) of the overflow. It also implies \(w_n\le\lambda_n\).
Chee's exact skewed bound is \(w_n\le f_n(p)\) when
\(p\le1/(n-1)\).

We use one earlier uniform estimate from the pinned cutoff paper
([C], §2, equations (5)–(8)): for a fixed sufficiently large truncation
parameter, for every feasible real array
\[
                       n w_n\le e^{-1}-p/(2e)+O(n^{-1}).              \tag{5}
\]
This is the weighted Blackburn truncation with multiplier
\((1-pz)/(1-z)\), followed by the crossed-pairs square bound for the
degree-\(n\) coefficient of the truncated product. The constant is
absolute after fixing the truncation. No sharper part of [C]'s
critical profile is used in the proof below when \(q\le n^2\).

First construct a near-peak code for the larger rounded size.
At \(p=r_+/q\), we have \(0\le p-1/n\le1/q=o(1/n)\).
Take \(\lfloor (p-1/n)q^2\rfloor\) eligible second-level words in
\(L_2\) and set every later \(L_i\) empty. Its normalized second mass
\(h\) is \(p-1/n+O(q^{-2})\) and is less than \(bp\) eventually.
That supply condition uses the full \(L_1R_1\) of size \(q^2 bp\).
For \(A=bz+h z^2\), we have \(A(1)<1\), \(\rho=1+O(1/n)\),
\(Q=h\rho\), and equality in the overflow inequality (4);
these identities also follow by substituting into (2).
Here \(p_e=1/n+O(1/(nq))\). For this construction
\(b_{n-1}=O(1/n)\). Indeed, more generally whenever \(p=O(1/n)\),
(2) at the first positive root of either factor implies \(A(1)\le1\),
hence \(\sum_{i\ge2}a_i\le p\).
Set \(\alpha_i=a_i/b^i\), \(\beta_i=b_i/b^i\), with
\(\alpha_n=0,\ \beta_n=w_n/b^n\). Then
\[
 \beta_i=\beta_{i-1}-\alpha_i+\sum_{j=2}^{i-1}\alpha_j\beta_{i-j},
 \qquad \beta_1=p/b,\qquad \sum_{i\ge2}\alpha_i=O(1/n).
\]
The running maximum grows by at most \(1+O(1/n)\) each step, so
\(\max_i\beta_i=O(1/n)\) and \(\beta_i-\beta_{i-1}\le O(n^{-2})\).
These last estimates apply also to the construction. Using the
curvature of \(f_n\) near \(1/n\) and (4) yields
\[
                S_n(q)/q^n \ge \lambda_n-O(1/(nq)).                 \tag{6}
\]
Specifically, the loss from the effective mass is \(O(1/(nq^2))\)
and that from overflow is \(O(h/n)=O(1/(nq))\).

For any maximizing partition (5)–(6) now give \(p=O(1/n)\).
The \(\beta\) upward-drift bound just proved shows
\(w_n\le b\,b_{n-1}+O(n^{-2})\), hence
\(b_{n-1}\ge(e^{-1}+o(1))/n\). Equations (4) and (6) imply
\(Q=O(1/q)\). Also \(nf_n(p_e)\to1/e\) and \(p_e\le p=O(1/n)\).
Uniform convergence of \(x(1-x/n)^{n-1}\) to \(xe^{-x}\) on compact
intervals implies \(np_e\to1\). Since \(q/n\to\infty\),
\[
                    np\to1,\qquad s:=\sum_{i\ge2}a_i=o(1/n).          \tag{7}
\]
The latter follows from \(s\le Q\). These two simple conditions
are all we need to control the derivatives; no assumption on the
number of initially nonzero left levels was made.

## 3. A strict ordering of coefficient derivatives

Consider any \(A=bz+\mathcal H\) with nonnegative
\(\mathcal H=\sum_{i\ge2}a_i z^i\) and (7). Set
\[
           M_m(A)=[z^m](1-z)(1-A)^{-2}, \qquad 0\le m\le n.
\]
Then there is an absolute \(c>0\) for which, uniformly in \(0\le m<n\)
along any such sequence,
\[
                 M_m(A)-M_{m+1}(A)\ge c/n.                           \tag{8}
\]
For the part with \(\mathcal H=0\), at \(m=0\) the difference is \(2p\);
at \(m\ge1\) it is \(p b^{m-1}(2-(m+2)p)\).
Both are bounded below by a fixed positive multiple of \(1/n\) by
\(np\to1\). For the other terms use
\[
 M_{m+1}-M_m=[z^{m+1}](1-z)^2(1-A)^{-2},\qquad
 (1-A)^{-2}=\sum_{j\ge0}(j+1)\mathcal H^j(1-bz)^{-j-2}.
\]
For \(j\ge1\), expand \(1-z=(1-bz)-p z\). The remaining scalar
coefficients are those of
\((1-bz)^{-j}-2p z(1-bz)^{-j-1}+p^2 z^2(1-bz)^{-j-2}\).
At a contributing degree \(0\le k\le n-2j\) their absolute values
are \(O(n^{j-1})\), with an absolute constant independent of \(j\):
the three binomial coefficients are each at most
\(n^{j-1}, n^j, n^{j+1}\), respectively, and \(p=O(1/n)\).
This uses \(b\le1\) and treats missing terms as zero. The sum after
multiplication by the \(\mathcal H^j\) is
\(O(\sum_{j\ge1}(j+1)n^{j-1}s^j)=O(s)=o(1/n)\), proving (8).

In the same range every second partial derivative of \({\cal W}\)
with respect to \(a_i,a_\ell,\ i,\ell\ge2\), is \(O(n)\),
uniformly in the two indices. It is
\(-2[z^{n-i-\ell}](1-z)(1-A)^{-3}\), zero for a negative index.
Expand \((1-A)^{-3}\) with coefficient \(\binom{j+2}{2}\mathcal H^j\)
and split the remaining \((1-z)(1-bz)^{-j-3}\) into
\((1-bz)^{-j-2}-p z(1-bz)^{-j-3}\). The scalar coefficients
at contributing degrees are at most \(O(n^{j+1})\), by the same
binomial bound and \(p=O(1/n)\). Summing
\(O(n\sum_{j\ge0}\binom{j+2}{2}(ns)^j)=O(n)\) proves the claim.

The first derivatives are
\(\partial_{a_i}{\cal W}=-M_{n-i}(A)\) for \(i\ge2\),
and \(\partial_p{\cal W}=M_{n-1}(A)\) at fixed higher coefficients
because \(b=1-p\). In particular (8) gives
\[
 \partial_{a_2}{\cal W}-\partial_{a_i}{\cal W}\ge c(i-2)/n
       \quad(i\ge3),\qquad
 \partial_p{\cal W}+\partial_{a_2}{\cal W}\le -c/n.                    \tag{9}
\]
The estimates remain valid on any segments below on which \(np\to1\)
and the sum of the nonnegative higher coefficients is \(o(1/n)\)
uniformly.

## 4. From derivative signs to exact integer rigidity

At fixed \(p\) satisfying \(np\to1\), let
\(V_p(h)={\cal W}((1-p)z+h z^2)\) on \(0\le h\le bp\).
The coefficient formula gives
\[
 V_p(h)=f_n(p)+b^{n-3}((n-1)p-1)h
        -\sum_{j=2}^{\lfloor n/2\rfloor} c_j h^j,\qquad
 c_j=[z^{n-2j}](1-z)(1-bz)^{-j-1}.
\]
All \(c_j\ge0\) for large \(n\): when \(m=n-2j\ge1\), the
coefficient is
\(b^{m-1}\binom{m+j-1}{j-1}(1-(m+j)p/j)\),
and \((m+j)/j\le n/2\) for \(j\ge2\); at \(m=0\) it is 1.
Also \(c_2\sim n/(2e)\). Thus \(V_p''\le-c'n\) throughout the interval
for some absolute \(c'>0\).
Its unique real maximizer \(\xi\) is either 0 or an interior
stationary point with \(\xi=o(1/n)\): the linear coefficient is
\(o(1)\), while any positive maximizing \(\xi\) is at most its
positive part divided by \(2c_2\), which is smaller than \(bp\).
For \(p=r/q\), both endpoints of the interval are on the mass
lattice \(\eta\mathbb Z,\ \eta=q^{-2}\), and each lattice point
\(h\) is realized by assigning exactly \(h q^2\) words of \(L_1R_1\)
to \(L_2\), with all later words on the right. Rounding \(\xi\) to a nearest
lattice point costs at most \(O(n\eta^2)\), by the Hessian bound
from §3 on the segment \(h=\xi+O(\eta)=o(1/n)\) and
\(V'_p(\xi)=0\) for an interior optimum; at \(\xi=0\) it costs zero.

Return to a maximizing partition and keep its first part fixed.
Put \(h_0=a_2,\ u=\sum_{i\ge3}a_i,\ s=h_0+u\).
Compare by moving all \(u\) continuously to \(a_2\) at fixed \(s\);
(9) gives
\[
              {\cal W}(A)\le V_p(s)-cu/n\le V_p(\xi)-cu/n .
\]
The path is used only to compare polynomials; it need not itself be
a feasible real or integer partition. Its final quadratic has
\(s=o(1/n)<bp\), so it is a feasible real array.
Since the true optimum is at least the rounded-grid value for
the same \(p\), the displayed bound gives \(u=O(n^2\eta^2)=o(n^{-2})\).
Strong concavity gives \(V_p(s)\le V_p(\xi)-c'n(s-\xi)^2/2\),
also when \(\xi=0\) by the one-sided derivative sign.
The same comparison then gives \(|s-\xi|=O(\eta)=o(n^{-2})\).

Finally remove all higher layers along a segment keeping \(a_2=h_0\)
fixed, instead of transferring their mass. The coefficient \(\ell^1\)
distance of each point of this segment from \((1-p)z+\xi z^2\) is at
most \(|h_0-\xi|+u=o(n^{-2})\). By the uniform Hessian bound, its
\(\partial_{a_2}{\cal W}\) is at most \(V'_p(\xi)+o(1/n)\le o(1/n)\).
Thus by (9) every \(\partial_{a_i}{\cal W}\), \(i\ge3\), is strictly
negative on the whole segment for large \(n\). If \(u>0\),
the removal strictly increases the score. The endpoint is now an
actual partition: keep its original first and second levels and
choose all later available words on the right. This contradicts
maximum cardinality. Hence all \(a_i\), \(i\ge3\), are exactly zero.
In particular the true statement is an integer rigidity result,
not an approximation to a real relaxation.

## 5. The only possible first sizes

First take \(q\le n^2\). If \(r=qp<r_-\), then \(p<r_-/q\le1/n\).
The skewed bound and strict increase of \(f_n\) below \(1/n\) rule
out such \(r\). Suppose \(r>r_+\), put \(p_+=r_+/q\), and
\(d=p-p_+\ge1/q\). By (7), \(np\to1\), and also \(np_+\to1\).
At this \(p\), start from the real quadratic maximizer \(\xi\),
which is \(o(1/n)\) and gives an upper bound on the true score.
Decrease \(p\) to \(p_+\), simultaneously decreasing \(h\) by the
same amount until either \(p_+\) is reached or \(h=0\).
On this first part, of length \(\ell=\min(d,\xi)\), the second
inequality in (9) yields a gain at least \(c\ell/n\).
If \(h=0\) is hit first, traverse the remaining interval on the
axis \(h=0\), where the function is \(f_n\).
If \(\ell\ge d/2\), the gain is already at least \(cd/(2n)\).
Otherwise the axis contributes a gain at least
\[
 c''n\int_{p_+}^{p_++d-\ell}(p'-1/n)\,dp'
                \ge c''n(d-\ell)^2/2\ge c''nd^2/8 ,
\]
using \(f'_n(p')=(1-p')^{n-2}(1-np')\) and \(np'\to1\) uniformly
in the interval. Either bound is a positive constant times at least
\(1/(nq)\), because \(q\le n^2\).
Every quadratic point on this path has \(h=o(1/n)<p'(1-p')\);
again it is a real comparison, not a path of integer partitions.
The endpoint score is at most the real optimum at \(p_+\),
whose rounding cost is \(O(n/q^4)=o(1/(nq))\).
Thus an actual quadratic partition at \(p_+\) beats the putative
maximum. This rules out \(r>r_+\).

If \(q>n^2\), the pinned cutoff paper's sharp moderate gap and
uniform large-alphabet bound (15) already imply that all maximizing
partitions are skewed and \(S_n(q)=B_n(q)\) for large \(n\).
The skewed inequality implies \(f_n(p)=B_n(q)/q^n\), hence \(r\)
is one of the rounded sizes, which have \(p<1/(n-1)\).
In the skewed generating-function expansion, if any \(a_i>0\)
for \(i\ge2\), its \(j=1,\ m=n-i\) contribution has strictly
positive coefficient for this strict range, and all other terms
are nonnegative. Thus no such left level occurs. This proves
the stated structural result also on that branch.

At \(r=r_-\), the skewed bound gives the first term of (1).
At \(r=r_+\), every admissible \(M=q^2 h\) gives an actual code.
Undoing the normalization in (3) gives the recurrence and
\({\cal F}\) of (1). Strict concavity has been proved in §4,
and its \(p\)-condition also holds above \(q=n^2\). The maximum is
located by binary search on the first forward difference which
is nonpositive (or the right endpoint if none is). Every recurrence
evaluation performs \(O(n)\) integer operations and has bit lengths
\(O(n\log q)\), since \(a<q,\ M\le q^2\) and \(T_j\le(2q)^j\)
by induction. At most \(O(\log q)\) evaluations are needed.
All assertions were proved along arbitrary sequences
\(q/n\to\infty\), giving the absolute linear-range statement
as explained in §1.
