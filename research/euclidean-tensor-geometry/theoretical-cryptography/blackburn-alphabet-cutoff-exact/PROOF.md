# The exact eventual Blackburn alphabet cutoff

## 1. Statements

Two length-\(n\) words overlap if a nonempty proper prefix of one is a suffix of the other. A non-overlapping code permits no such pairs, even a word with itself. For integer \(q\ge2\) let \(S_n(q)\) be the largest size of such a code over \(q\) letters, and put
\[
 f_n(p)=p(1-p)^{n-1},\qquad
 \lambda_n=f_n(1/n),\qquad
 B_n(q)=\max_{1\le r<q}r(q-r)^{n-1}.
\]
The last expression is the largest size of a Blackburn code \(I^{n-1}J\), where \((I,J)\) partitions the alphabet. Define
\[
 q_0(n)=\min\{Q\ge2:S_n(q)=B_n(q)\text{ for every integer }q\ge Q\}.
\]
Chee's Theorem I.1 proves this minimum exists. His §IV asks for its determination, noting that the proof gives no explicit threshold. We give its exact value for all sufficiently large lengths:
\[
       \boxed{q_0(n)=(n-1)(\lfloor n/2\rfloor-1)}.                   \tag{1}
\]
In particular \(q_0(n)\sim n^2/2\). The proof does not specify the onset or give a list of the small-length exceptions.

We also determine the critical-window profile. Define on the whole real line
\[
 \phi(D)=
 \begin{cases}D^2/2,&D\le1,\\ D-1/2,&D\ge1.\end{cases}                 \tag{2}
\]
If \(q=q(n)\) is integral, \(q/n^2\to C\in(0,\infty)\) and
\(\{q/n\}\to t\in[0,1]\), then
\[
 n^3\bigl(\lambda_n-S_n(q)/q^n\bigr)
 \ \longrightarrow\ \frac1e
 \min\!\left\{\frac{t^2}{2C^2},\ \phi\!\left(\frac{1-t}{C}\right)\right\}.
                                                                         \tag{3}
\]
A limit \(t=1\) is allowed even though each fractional part is \(<1\).
The corresponding limit for \(B_n(q)\) is obtained by replacing \(\phi\)
in (3) by \(D\mapsto D^2/2\). In the normalized real relaxation specified
below, the infimum of \(n^3(\lambda_n-w_n)\) over
\(p\in[1/(n-1),1/2]\) tends to \(1/(2e)\), which is the sharp moderate
gap in the scale needed for (1).

## 2. Normalized partition arrays and localization

By the partition characterization of Stanovnik–Moškon–Mraz (see
Theorems 3 and 6 and Proposition 7; Chee Proposition II.2), every
maximum code is obtained by choosing a split \(L_1\sqcup R_1\) of the
alphabet and then successively choosing a split \(L_i\sqcup R_i\) of
the disjoint union \(\bigsqcup_{j=1}^{i-1}L_jR_{i-j}\) for \(2\le i<n\).
Its code is the corresponding union at level \(n\). Conversely, these
choices give a non-overlapping code, not necessarily maximal. The
maximum is positive, so both initial parts are nonempty. Reverse
words if necessary, so that \(a_1=b=1-p\ge p=b_1>0\), where
\(a_i=|L_i|/q^i,\ b_i=|R_i|/q^i\). The reversal exchanges the two
parts at each level (and reverses their words).

We allow arbitrary real nonnegative \(a_i,b_i\) with these first
values and
\[
 a_i+b_i=\sum_{j=1}^{i-1}a_jb_{i-j}\quad(2\le i<n),\qquad
 w_n=\sum_{i=1}^{n-1}a_ib_{n-i}.                                       \tag{4}
\]
An actual code has relative size \(w_n\). Put
\(A_d=\sum_{i\le d}a_i z^i,\ B_d=\sum_{i\le d}b_i z^i\), and take \(A=A_{n-1}\),
\(B=B_{n-1}\). Equation (4) gives the exact identity
\[
 (1-A_d)(1-B_d)=1-z+P_d,\qquad
 P_d=\sum_{\substack{i,j\le d\\i+j>d}}a_i b_j z^{i+j}.                   \tag{5}
\]
In particular \(P_{n-1}=w_nz^n+E(z)\) with \(E\) supported on degrees
\(>n\) and nonnegative. At the smaller positive root \(\sigma\)
of \(1-A_d\) and \(1-B_d\), \(P_d(\sigma)=\sigma-1\), so \(\sigma\ge1\).
Both individual roots exist since both linear coefficients are positive,
and the two polynomials \(A_d,B_d\) strictly increase on the positive axis.
Consequently,
\[
 A_d(1),B_d(1)\le1,\qquad
 P_d(1)\le P_d(\sigma)/\sigma^{d+1}\le\lambda_{d+1}.                    \tag{6}
\]
The last bound maximizes \((\sigma-1)/\sigma^{d+1}\) over \(\sigma\ge1\).
In particular \(w_n\le\lambda_n\) and \(a_i+b_i\le\lambda_i\le 1/i\) for
\(2\le i<n\), since \(a_i+b_i=[z^i]P_{i-1}\).

We use Blackburn's weighted truncation with the actual smaller first
mass \(p\) in place of the lower bound \(1/q\). As formal series,
\(W=(1-pz)/(1-z)\) has nonnegative coefficients, and
\[
 W(1-A)\equiv (1-pz)/(1-B)
       =1+(B-pz)/(1-B)\pmod {z^n}.
\]
Its coefficients through degree \(n-1\) are nonnegative, as are those
of \(W(1-B)\) by exchanging the sides. For \(F=A-A_d,\ G=B-B_d\),
\[
 P_d-P_{n-1}=F(1-B)+G(1-A)+FG .
\]
Since \(F,G\) have zero constant term, the coefficient of \(z^n\)
after multiplication by \(W\) is nonnegative. We have
\([z^n]WP_{n-1}=w_n\) and \([z^n]WP_d\le
(1-p)P_d(1)+p[z^n]P_d\); the latter is an inequality because \(P_d\)
can have terms above degree \(n\). This proves
\[
 w_n\le (1-p)P_d(1)+p[z^n]P_d.                                        \tag{7}
\]

Here is the crossed-pairs bound for the second term, adapted from the
earlier leading-constant note (§4, see UPSTREAM). Fix \(k\ge1\), take
\(d=n-k-1>n/2\) and write \(g=[z^n]P_d\). Split the contributing indices
\(k+1\le i\le d\) into \(i\le n/2\) and \(i>n/2\). On the first half
put \(x_i=a_i b_{n-i}\), \(X=\sum_i x_i\), and
\(M=2/[n(k+1)]\). For two indices \(i,j\) in this half,
\(a_jb_{n-i}\le M\) by (6). Thus
\[
 \sum_i x_i^2\le MX,\qquad
 \sum_{i>j}x_i x_j\le M\sum_{i>j}a_i b_{n-j}\le MP_d(1).
\]
The crossed terms in the last sum have indices at most \(d\), total
degree \(n+i-j>n>d\), and distinct ordered index pairs. Also
\(X\le P_d(1)\). Hence \(X^2\le3M P_d(1)\); exchanging \(a,b\) gives
the same bound on the other half (the central index, if any, is
not counted twice). Since \(P_d(1)\le2/n\), this yields
\[
                        g\le\frac{4\sqrt{3}}{n\sqrt{k+1}}.             \tag{8}
\]

Fix \(k\) large enough that \(7/\sqrt{k+1}<1/(2e)\). By
\(n\lambda_{n-k}=1/e+O_k(1/n)\), equations (6)–(8) give uniformly
\(n w_n\le 1/e-p/(2e)+O_k(1/n)\). Thus along any sequence of arrays with
\[
                 n^3(\lambda_n-w_n)=O(1),                             \tag{9}
\]
we have \(p=O(1/n)\) and \(w_n=(1/e+o(1))/n\). The first conclusion
does not follow from \(w_n\le\lambda_n\) alone; (7) with a fixed
truncation removes the order-\(p\) loss before a local expansion.

## 3. The nonnegative overflow gives the exact defect at order n⁻³

For a sequence as in (9), put
\(\alpha_i=a_i/b^i,\ \beta_i=b_i/b^i\), appending
\(\alpha_n=0,\ \beta_n=w_n/b^n\). By (6),
\(\sum_{i=2}^{n-1}a_i=A(1)-b\le p\), hence
\(\sum_{i=2}^n\alpha_i\le b^{-n}p=O(1/n)\).
We have \(\alpha_1=1\), \(\beta_1=p/b\), and (4) gives
\[
 \beta_i=\beta_{i-1}-\alpha_i+
             \sum_{j=2}^{i-1}\alpha_j\beta_{i-j}\quad(2\le i\le n).
                                                                         \tag{10}
\]
The maximum of the \(\beta_j\) up to step \(i\) grows by a factor
at most \(1+O(1/n)\) per step. It follows that
\(\max_{i\le n}\beta_i=O(1/n)\), and every one-step increase
\(\beta_i-\beta_{i-1}\) is at most \(O(n^{-2})\). In particular,
\(w_n\le b\,b_{n-1}+O(n^{-2})\), so
\[
                     b_{n-1}\ \ge\ (1/e+o(1))/n.                     \tag{11}
\]

Take now the positive root \(\rho\) of \(1-A\), whether or not this
is the smaller root in (6). Here \(\rho>1\): the smaller root in
(6) for \(d=n-1\) is at least one, and it cannot equal one because
\(P_{n-1}(1)\ge w_n>0\) for large \(n\). Also \(\rho\le1/b=1+O(1/n)\).
Define the effective mass and the left tail at the root by
\[
 Q=\sum_{i=2}^{n-1}a_i\rho^{i-1},\qquad p_e=1-1/\rho=p-Q.
\]
Chee's overflow identity, equivalently (5) at \(d=n-1\) evaluated
at \(\rho\), now gives the exact formula
\[
 w_n=f_n(p_e)-E(\rho)/\rho^n,\qquad
 E(\rho)/\rho^n\ge b_{n-1}Q.                                          \tag{12}
\]
Indeed \(j=n-1,\ i\ge2\) supplies exactly the latter summand of the
nonnegative overflow. This step retains a term that is invisible
in the usual upper bound \(\lambda_n\).

Since \(f_n(p_e)\le\lambda_n\), (9), (11) and (12) imply
\(H=n^2Q=O(1)\). Also \(0<p_e\le p=O(1/n)\) and
\(nf_n(p_e)\to1/e\). The functions
\(x\mapsto x(1-x/n)^{n-1}\) converge uniformly to \(xe^{-x}\) on compact
nonnegative intervals, whose unique maximum is attained at 1.
Consequently \(np_e\to1\). At \(1/n\) the linear Taylor term
vanishes; on every segment between \(p_e\) and \(1/n\),
\[
 f_n''(p)=-(n-1)(1-p)^{n-3}(2-np)=-(1+o(1))n/e .
\]
It follows that \(U=n^2(p_e-1/n)=O(1)\) and
\(D=n^2(p-1/n)=U+H=O(1)\), and from (11)–(12),
\[
 n^3(\lambda_n-w_n)
     \ge \frac1e\left(\frac{(D-H)^2}{2}+H\right)+o(1).
                                                                         \tag{13}
\]
For fixed \(D\), the minimum over \(H\ge0\) occurs at
\(H=(D-1)_+\) and is \(\phi(D)\). This gives the lower bound on
the defect along all bounded-defect sequences.

For \(p\in[1/(n-1),1/2]\) the resulting \(D\) is at least
\(n/(n-1)\), so (13) bounds the limit inferior of the scaled
defect by \(1/(2e)\); otherwise a subsequence violating that lower
bound would automatically satisfy (9). Taking \(p=1/(n-1)\) and
\(a_i=0\) for \(i\ge2\) gives the matching upper bound on the infimum
by Taylor expansion. This proves the sharp moderate gap.

## 4. Attainment and the integer lattice

For any bounded \(D=n^2(p-1/n)\), choose
\[
       a_2=(D-1)_+n^{-2}+o(n^{-2}),\qquad a_i=0\quad(3\le i<n).         \tag{14}
\]
For real arrays take zero error; \(a_2\le bp\) for large \(n\), and
putting the remainder on the right at each level is feasible by
(4). For an actual alphabet with \(q/n^2\to C>0\) and \(p=r/q\),
assign exactly \(\lfloor (D-1)_+ q^2/n^2\rfloor\) words of
\(L_1R_1\) to \(L_2\). The supply is \((q-r)r\sim q^2/n\), and the
normalized rounding error is at most \(q^{-2}=o(n^{-2})\).
At levels \(3,\ldots,n-1\) leave \(L_i\) empty.

For (14), \(\rho>1\) for all large \(n\), since \(A(1)=b+a_2<1\).
We have \(Q=a_2\rho\) and the inequality in (12) is an equality:
the only possible positive overflow terms are \(i=2,\ j=n-1\).
Here \(b^{-n}=O(1)\) and \(\sum_{i\ge2}\alpha_i=O(n^{-2})\).
Equation (10) gives \(\sup_i\beta_i=O(n^{-1})\) and
\(\beta_{n-1}=\beta_1+O(n^{-2})\): in the sum of the successive
differences, the total subtraction is \(O(n^{-2})\) and there
are \(n-2\) upward-convolution contributions of size \(O(n^{-3})\)
each. Thus \(n b_{n-1}\to1/e\), since \(p=1/n+O(n^{-2})\).
Taylor expansion as before shows that (14) has defect
\(e^{-1}\phi(D)+o(1)\) on the scale in (13).

If \(q/n^2\to C>0\), a one-block code with \(r\) a closest
integer to \(q/n\) supplies bounded defect (9). Any optimal
partition has a first mass \(p=r/q\), and by (13) its corresponding
\(D\) is bounded. With \(t_n=\{q/n\}\) one has
\[
                 D=\frac{n^2}{q}(j-t_n),\qquad
                 j=r-\lfloor q/n\rfloor\in{\mathbb Z}.
\]
Only bounded \(j\) can occur along a near-optimal sequence, so
along a subsequence \(j\) is constant. The function \(\phi\) decreases
to 0 on the nonpositive axis and increases on the nonnegative axis.
Among integer \(j\), the least limiting defect in (13) must occur
at \(j=0\) or \(j=1\) (with an exact multiple and at limit endpoints
this statement still holds). Both are realizable by (14), proving
(3). For the one-block code the derivative of \(f_n\) has sign
\(1-np\), so the floor and ceiling suffice exactly; the same Taylor
expansion gives the stated quadratic-only profile for \(B_n(q)\).

## 5. The leading term of the least cutoff

For any fixed \(\epsilon>0\) and **all** integers
\(q\ge(1/2+\epsilon)n^2\), round \(q/n\) to a closest integer \(r\)
with \(|r/q-1/n|\le1/(2q)\). For all large \(n\) these choices are
valid, and the derivative estimate is uniform throughout their
interval. Thus
\[
 n^3\bigl(\lambda_n-B_n(q)/q^n\bigr)
      \le (1+o(1))\frac{n^4}{8e q^2}
      \le \frac{1+o(1)}{8e(1/2+\epsilon)^2}
      < \frac{1}{2e}.                                                \tag{15}
\]
The strict constant margin in (15) excludes every moderate
partition for all large \(n\). On the remaining range
\(p\le1/(n-1)\), the exact skewed bound is \(w_n\le f_n(p)\)
(Chee Theorem III.2). For clarity it follows directly from the
same generating function. Equation (5) with \(d=n-1\) gives
\(w_n=-[z^n](1-z)/(1-A(z))\), since \(B\) has degree \(<n\).
Writing \(A=bz+\mathcal H(z)\), expand the latter rational function as
\[
     \sum_{j\ge0}\mathcal H(z)^j(1-z)(1-bz)^{-j-1}.
\]
The \(j=0\) coefficient is \(-f_n(p)\). For \(j\ge1\), \(m\ge1\),
the coefficient of \(z^m\) in \((1-z)(1-bz)^{-j-1}\) is
\[
 b^{m-1}\binom{m+j-1}{j-1}\bigl(1-(m+j)p/j\bigr).
\]
Only \(m+2j\le n\) can contribute, so \((m+j)/j\le n-1\)
and this coefficient is nonnegative in the skewed range; at \(m=0\)
it is 1. Since \(\mathcal H\) has nonnegative coefficients, this
gives \(w_n\le f_n(p)\) exactly. Hence \(S_n(q)=B_n(q)\) throughout
the range (15) for all sufficiently large \(n\). In particular
\(\limsup q_0(n)/n^2\le1/2\).

For the reverse bound fix any \(0<C<1/2\) and choose \(t\) strictly
between \(1/2\) and \(1-C\), e.g. \(t=3/4-C/2\).
Let \(q=n\lfloor Cn\rfloor+\lfloor t n\rfloor\). Then \(q/n^2\to C\)
and \(t_n\to t\). The one-block quadratic profile has its unique
minimum at ceiling, where \(D_+=(1-t)/C>1\). Since
\(\phi(D_+)=D_+-1/2<D_+^2/2\), (3) proves
\(S_n(q)>B_n(q)\) for all sufficiently large \(n\) along this
sequence. Thus \(q_0(n)>q\) there, which yields
\(\liminf q_0(n)/n^2\ge C\). Letting \(C\uparrow1/2\) proves \(q_0(n)\sim n^2/2\).

One can already witness nonoptimality along each such sequence
by moving just one eligible word to \(L_2\), instead of optimizing
(14). At the upper-rounded \(p\) put \(h=q^{-2}\),
\(\mathcal H(z)=h z^2\). The \(j=1\) contribution in the same
expansion gives
\[
 w_n(h)-f_n(p)
      =h b^{n-3}\bigl((n-1)p-1\bigr)+O(n^2 h^2).
\]
For the remainder, bound the absolute coefficient of
\(z^{n-2j}\) in \((1-z)(1-bz)^{-j-1}\) by \(2n^j\) for
\(2\le j\le n/2\) using the two binomial coefficients
(with a missing term treated as zero). Then sum the geometric
tail in \(nh=o(1)\). The main term is a strictly positive constant
times \(h/n\), since \(n((n-1)p-1)\to D_+-1>0\) and
\(b^{n-3}\to1/e\). The remainder is \(o(h/n)\) by \(q\asymp n^2\).
Our chosen residue makes upper rounding strictly better than lower
for large \(n\), so this explicit partition beats both.

The critical profile alone does not determine exact transition
pairs: equality of limiting defects cannot imply an exact tie. The
next section resolves the terminal transition by a finer comparison.

## 6. The exact last failure for all sufficiently large n

Let \(r_*=\lfloor n/2\rfloor-1\) and \(q_*=(n-1)r_*-1\). We
show that \(q_*\) is the largest alphabet size with \(S_n(q)>B_n(q)\)
once \(n\) is large. We use the explicit coefficient signs from §5
and refine the rounding comparison at the neutral point \(D=1\).

**Quadratic reduction.** Fix \(p\le1/(n-2)\). In the expansion in §5,
all \(j\ge2\) contributions to \([z^n](1-z)/(1-A)\) are nonnegative
coefficient by coefficient in the \(a_i\): for \(m\ge1\) that contributes,
\((m+j)/j\le(n-j)/j\le n-2\), and for \(m=0\) the coefficient is one.
For \(j=1\), any summand involving \(a_i\) with \(i\ge3\) has
\(m=n-i\le n-3\), so its coefficient is also nonnegative.
It follows that retaining \(a_2=h\) and setting \(a_i=0\) for
\(i\ge3\) can only increase \(w_n\). This change is feasible as a
real array, and also as an actual partition if the original is one:
keep the same first and second levels, and choose the whole right
part at each later level. Write the resulting relative size as
\[
 w_n(h)=f_n(p)+b^{n-3}((n-1)p-1)h-\sum_{j=2}^{\lfloor n/2\rfloor}c_j h^j,
 \quad c_j=[z^{n-2j}](1-z)(1-bz)^{-j-1}\ge0.                          \tag{16}
\]
When \(np\to1\), the displayed coefficient formula of §5 gives
\(c_2\sim n/(2e)\). For \(2\le j\le n/2\), \(m=n-2j\ge1\),
the binomial factor \(\binom{m+j-1}{j-1}\le n^{j-1}\)
and the other factors are between zero and one on
\(p\le1/(n-2)\). For \(m=0\) the coefficient is one, so \(c_j\le
n^{j-1}\) always in that range. In particular the tail in (16)
is \(O(nh^2)\) when \(nh\to0\). These sharper signs and sizes are
needed here: the rough remainder in §5 is not sufficient for
a one-word gain one integer below the skew boundary.

**Rounding on the skew boundary.** Write \(q=(n-1)r-k\) where
\(r=\lceil q/n\rceil\), put \(u=r-n/2\), and suppose \(k\ge1\) and
\(u,k=o(n)\) along the sequence under consideration. Then \(q/n\)
is not an integer for all large \(n\), since \(0<r+k<n\)
and \(q=nr-(r+k)\). The two block sizes \(B_+\) and
\(B_-\) correspond to \(r\) and \(r-1\) respectively. With
\(a=q-r=(n-2)r-k\),
\[
 \begin{split}
 \log(B_+/B_-)&=\log(r/(r-1))-(n-1)\log(1+1/a),\\
 n^3\log(B_+/B_-)&=2/3-4(k+u)+o(1+k+|u|).                            \tag{17}
 \end{split}
\]
Here is the expansion with an error uniform along such sequences.
The first logarithm is \(r^{-1}+(2r^2)^{-1}+(3r^3)^{-1}+O(n^{-4})\).
The second, after multiplication by \(n-1\), is
\[
 r^{-1}+\frac{1}{(n-2)r}
  +\frac{(n-1)k}{(n-2)^2r^2}
  -\frac{n-1}{2(n-2)^2r^2}
  +O(n^{-5}+k n^{-5}+k^2 n^{-5}),
\]
using \(a=(n-2)r-k\asymp n^2\).
The first \(1/(2r^2)\) minus \(1/((n-2)r)\) equals
\(-(1+u)/((n-2)r^2)\). After multiplication by \(n^3\) this is
\(-4(1+u)+o(1+|u|)\). The cubic term tends to \(8/3\);
the other displayed terms contribute \(-4k+o(k)\) and \(2+o(1)\)
with the corresponding subtraction signs. All scaled remainders
are \(o(1+k+|u|)\). This gives (17).

**No failure above \(q_*\).** If there were counterexamples for
arbitrarily large \(n\), choose one \(q>q_*\) for each of a sequence
of lengths going to infinity. Equation (15) and \(q_*/n^2\to1/2\)
give \(q/n^2\to1/2\). A maximizing partition has \(p>1/(n-1)\),
since otherwise §5 bounds it by a block. Nearest-integer rounding
and (15)'s Taylor estimate give \(n^3(\lambda_n-w_n)\le1/(2e)+o(1)\).
The real lower bound (13) and \(D>n/(n-1)\) force \(D\to1\).
Since \(D=(n^2/q)(r-\lfloor q/n\rfloor-\{q/n\})\), for
\(r=qp\in\mathbb Z\) this forces \(r=\lceil q/n\rceil\) and
\(\{q/n\}\to1/2\). In addition \(p\le1/(n-2)\) eventually.
Put \(u=r-n/2=o(n)\) and \(k=(n-1)r-q\in\mathbb Z_{>0}\).
We have \(k=o(n)\), because \(n((n-1)p-1)=(1-1/n)D-1\to0\)
and \(q\asymp n^2\).

Now \(q>q_*>n(r_*-1)\) for large \(n\), so \(r\ge r_*\).
Equality \(r=r_*\) would give \(q\ge(n-1)r_*\) and \(k\le0\).
Thus \(r\ge\lfloor n/2\rfloor\), giving \(u\ge0\) for even \(n\)
and \(u\ge-1/2\) for odd \(n\). Since \(k\ge1\), the negative
leading term in (17) has magnitude bounded below by a fixed
positive multiple of \(R=1+k+|u|\). The block sizes are therefore
separated in favor of floor by
\[
 (B_- - B_+)/q^n
   = f_n(r/q)\bigl(\exp(-\log(B_+/B_-))-1\bigr)
   \ \ge\ cR/n^4
\]
for an absolute \(c>0\), using \(n f_n(r/q)\to1/e\).
On the other hand, the quadratic reduction and (16) bound the
possible improvement over ceiling by
\[
 \sup_{h\ge0}\bigl(b^{n-3}(k/q)h-c_2h^2\bigr)
       =O(k^2/(nq^2))=O(k^2/n^5)=o(R/n^4).
\]
The last comparison uses \(k^2/R\le k=o(n)\).
This contradicts a partition strictly better than both blocks.

**A failure at \(q_*\).** At \(q=q_*\), the upper-rounded first
part is \(r=r_*\), and (17) has \(k=1\), \(u=-1\) for even \(n\)
and \(u=-3/2\) for odd \(n\). In either case its leading
constant is positive, so ceiling is the best block for all
large \(n\). Take \(h=q^{-2}\), moving one word from \(R_2\) to
\(L_2\), and set \(L_i=\varnothing\) for \(i\ge3\). At this
\(p=r/q\) we have \(np\to1\), \(p\le1/(n-2)\) eventually, and
\((n-1)p-1=1/q\). The positive term \(b^{n-3}h/q\) in (16)
dominates its \(O(nh^2)\) tail, since \(nhq=n/q\to0\).
Thus \(S_n(q_*)>B_n(q_*)\). Together with the exclusion above
\(q_*\), this proves (1) with the stated exact integer.

The argument identifies the last failure. It does not classify
the remaining exceptional pairs below it, or state the least
length from which the formula holds.
