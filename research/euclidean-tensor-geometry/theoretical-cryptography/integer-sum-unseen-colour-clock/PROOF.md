# The unseen-colour clock for sparse integer-sum fibres

When the mean number of minority entries per row is of order \(\log n\log\log n\), a coupon-collector effect can survive above the strict entropy threshold. In that window the *entire* planted fibre reduces to reorderings of isolated columns within each visible quotient class. This gives a marked Poisson process for the fibre and an exact limiting hitting time for uniqueness. The result concerns abstract finite-alphabet integer sums, not a design or reconstruction algorithm.

## 1. Model and result

Let \(S\subset\mathbb Z^d\) be a fixed nonempty finite alphabet, with difference-flat lattice \(\mathcal L=\{\operatorname{span}_{\mathbb R}E:E\subseteq(S-S)\setminus\{0\}\}\), including \(0\). Let \(U\in\mathcal L\) and \(\pi_U a=a+U\). Fix a planted word \(x=x^{(n)}\in S^n\) of type \(p_n\to p\). The conclusions are uniform in the ordering of a fixed type, so they also hold for a uniformly random word of that type independent of the matrix.

For each \(n\), reveal infinitely many rows of independent Bernoulli entries of mean \(\theta_n\in(0,1)\). Write \(\tau_n=\min(\theta_n,1-\theta_n)\). If \(\theta_n>1/2\), complement every row; this preserves every collision between words of the same type, since their total sums agree. From now on write \(A_m\) for the first \(m\) rows of the resulting Bernoulli-\(\tau_n\) matrix. Denote the planted fibre by
\[
 {\cal F}_U(m)=\{y\in S^n:\operatorname{type}(y)=p_n,\ A_my=A_mx,\quad
                          \pi_U y_i=\pi_U x_i\ \forall i\},\qquad Z_U(m)=|{\cal F}_U(m)|.
\]
Let \(J(m)\subseteq[n]\) be the columns unseen up to row \(m\), meaning columns which had no one there. Let \(N_a(m)\) be the number of such columns with planted symbol \(a\). Define
\[
 h_p(V)=H_p(X_0\mid\pi_V X_0),\qquad
 c_{\rm ent}(U)=\max_{\substack{V\in\mathcal L,\ 0\ne V\subseteq U}}
                            \frac{2h_p(V)}{\dim V},
\]
with the empty maximum set to zero for this threshold.

Put \(R_n=n\tau_n\), and assume
\[
 R_n\longrightarrow\infty,\qquad
 c_0:=\lim_n\frac{\log n\,\log R_n}{R_n}\in(0,\infty),\qquad
 m_n(t)=\left\lfloor\frac{\log n+t}{\tau_n}\right\rfloor .
                                                                    \tag{1}
\]
For each fixed real \(t\), the last value is eventually nonnegative. These two scales are not adjustable independently: (1) implies \(R_n=(c_0^{-1}+o(1))\log n\log\log n\), and hence
\(m_n(t)\log R_n/n\to c_0\) for bounded \(t\). Indeed logarithms of \(R_n/\log R_n=(c_0^{-1}+o(1))\log n\) first give \(\log R_n\sim\log\log n\), then the displayed asymptotic.

**Theorem (sparse quotient clock).** Assume \(c_0>c_{\rm ent}(U)\). For each fixed \(T>0\), with probability tending to one, simultaneously over all integer row counts \(m\in[m_n(-T),m_n(T)]\), the fibre \({\cal F}_U(m)\) consists exactly of the words obtained by permuting the planted symbols on \(J(m)\) separately within each \(U\)-coset class \(C\). In particular, on this event
\[
                  Z_U(m)=\prod_C\frac{(\sum_{a\in C}N_a(m))!}
                                          {\prod_{a\in C}N_a(m)!}.    \tag{2}
\]
Empty counts are interpreted using \(0!=1\).

The vector process \((N_a(m_n(t)):a\in S)\) converges on each bounded window to independent marked Poisson death processes \(N_a(t)\). Equivalently, \(N_a(t)\) counts points beyond \(t\) of a Poisson process on \(\mathbb R\) of intensity \(p_a e^{-s}\,ds\). The fibre process has the limit given by applying (2) to those counts, in the usual right-continuous path topology with increasing time changes on each compact window. In particular for any fixed real \(t\) its probability of being a singleton converges to
\[
       G_U(t)=\prod_C e^{-\Lambda_C(t)}
           \left[1+\sum_{a\in C}\bigl(e^{\Lambda_a(t)}-1\bigr)\right],
       \quad \Lambda_a(t)=p_a e^{-t},\quad \Lambda_C=\sum_{a\in C}\Lambda_a .
                                                                    \tag{3}
\]

If there is at least one \(U\)-coset class with two distinct positive-mass symbols under \(p\), let
\[
 M_{\rm fibre}=\min\{m:Z_U(m)=1\},\qquad
 M_{\rm colour}=\min\{m:\ \forall C,\ |\{a\in C:N_a(m)>0\}|\le1\}.
\]
Then \(\Pr(M_{\rm fibre}=M_{\rm colour})\to1\), and the rescaled variable \(\tau_n M_{\rm fibre}-\log n\) has CDF limit \(G_U\). With no such class, (2)–(3) still hold in each bounded window and \(G_U\equiv1\); no finite centered hitting-time limit is asserted in that degenerate case.

If \(c_0<c_{\rm ent}(U)\), instead \(n^{-1}\log Z_U(m_n(t))\) has a positive deterministic limit for every fixed \(t\), so the fibre remains exponentially large throughout each fixed coupon window in probability. There is no assertion at \(c_0=c_{\rm ent}(U)\).

## 2. Entropy comparison on any diverging minority scale

For clarity we give the first-order comparison needed here, without assuming the minority count grows like a positive power of \(n\). This also proves the final assertion of the theorem below the threshold. Whenever \(R_n=n\tau_n\to\infty\) and \(m\log R_n/n\to c\in(0,\infty)\),
\[
  \frac{\log Z_U(m)}{n}\ \longrightarrow\
        \max_{V\in\mathcal L,\ V\subseteq U}
              \{h_p(V)-(c/2)\dim V\}                                  \tag{4}
\]
in probability. The upper estimate below is uniform in the planted word. The lower estimate may be proved for a uniform planted word of that type; permutation symmetry of the matrix then gives it for every fixed ordering.

Take \(b_n=\max(1,\lfloor n/(\log R_n)^2\rfloor)\) for large \(n\). For \(x,y\), define the frequent span \(V\) from the nonzero differences \(y_i-x_i\) that occur at least \(b_n\) times. At most \(|S-S|b_n=o(n)\) differences are outside \(V\), and \(V\subseteq U\) for a candidate. Counting by the joint empirical table, the number of \(y\)'s with a given frequent span is at most \(\exp(n[h_p(V)+o(1)])\), uniformly in \(x\) and over the finitely many \(V\). Indeed the quotient \(\pi_V y_i\) agrees with \(\pi_V x_i\) except on \(o(n)\) sites, so its conditional entropy given the planted letter is \(o(1)\) (first supply the disagreement flag). Dropping this label conditioning from the other coordinates gives the conditional entropy bound \(H(Y\mid X)\le h_{p_n}(V)+o(1)\). The type-class count is a product of multinomials per planted symbol, with polynomially many joint tables.

Choose \(\dim V\) independent frequent differences and \(b_n\) disjoint positions per difference. In one row the selected independent binomial counts must match at most one tuple after exposing the other entries. Each atom is at most \(C/\sqrt{b_n\tau_n}\) by Fourier inversion of a binomial, since \(1-\tau_n\ge1/2\). Now \(b_n\tau_n\to\infty\) and
\(\log(b_n\tau_n)=\log R_n-O(\log\log R_n)\). Thus a collision has probability at most \(\exp(-n c\dim V/2+o(n))\); for \(V=0\) use the trivial bound one. Markov gives the upper part of (4). If all nonzero \(V\subseteq U\) have a strictly negative objective, the same bound gives no competitors with \(V\ne0\) with probability tending to one.

For the lower part of (4), we use a global output budget (rather than widening each separate row by a factor comparable to \(\log n\), which would lose a critical constant here). For any fixed word \(x\) of the type, the centered sum in one row is \(Z=\sum_i (A_{Ri}-\tau_n)x_i\). The exponential moment of \(\|Z\|_1/\sqrt{R_n}\) is bounded uniformly. For each sign vector in \(\{\pm1\}^d\), the standardized summands of its signed linear form are centered, uniformly bounded, and have sum of variances bounded, so \(e^z\le1+z+Cz^2\) on their common range yields the bound by independence; sum over the finite set of signs. Therefore independent rows satisfy
\[
       \sum_{R=1}^m\|Z_R\|_1\le \sqrt{R_n}\,n g_n,\qquad
                            g_n=\log(e+\log R_n)
\]
except on an event of probability at most \(\exp[O(m)-ng_n]\), uniformly over \(x\). All centers are common to the given type.

Fix \(V\subseteq U\), and condition on the coordinatewise \(V\)-quotient word of a uniform planted input. Its stratum has \(T_V=\exp(n h_{p_n}(V)+O(\log n))\) words, by multinomial counts within fixed quotient classes. For any matrix and stratum, each complete row output has an affine \(V\)-coset fixed by that stratum, so \(r=\dim V\) suitable coordinate projections keep all distinctions. Among the good outputs in the preceding budget, the resulting \(k=rm\) integer coordinates lie in an \(\ell^1\)-ball of radius \(\sqrt{R_n}\,n g_n\) around a real center. Its lattice point count \(B\) is bounded by
\[
      2^k\binom{\lfloor\sqrt{R_n}\,n g_n+k\rfloor+k}{k}
\]
for \(k>0\), by moving the center to its coordinatewise floor and counting nonnegative absolute coordinate sums and signs. For \(k=0\) set \(B=1\). Thus
\[
       \log B\le \frac{rm}{2}\log R_n+o(n);
\]
the extra terms are \(O(k[1+\log(n/k)+\log g_n])=o(n)\) since \(k=O(n/\log R_n)\). For any \(\epsilon>0\), at most \(T_V e^{-n\epsilon}\) words in any fixed stratum map to good outputs with fibre size less than \(T_V e^{-n\epsilon}/B\). Average this count over the matrix and strata and add the probability of a bad output. Since the \(U\)-fibre contains the \(V\)-fibre, this proves the lower rate after maximizing over \(V\) and letting \(\epsilon\downarrow0\). This establishes (4). In particular at \(c=c_0\) below \(c_{\rm ent}\), at time \(-T\) and at time \(+T\) the log-rate is the same strictly positive value, so monotonicity gives the stated uniform conclusion within the window.

## 3. No small collision support except unseen columns

Now assume \(c_0>c_{\rm ent}(U)\) and fix \(t\). Write \(m=m_n(t)\). By Section 2 there are no colliding competitors with nonzero frequent span with probability tending to one. A rank-zero candidate changes at most \(j\le |S-S|b_n\) positions, whose total possible supports and symbol assignments number \(\exp(o(m))\): the usual binomial count has exponent \(O(n\log\log R_n/(\log R_n)^2)\).

Fix \(a_0\in(0,1/8]\). For a rank-zero candidate with \(j\tau_n\ge a_0\), some nonzero difference occurs at least \(j/|S-S|\) times. Expose the row entries at all other positions. The remaining binomial has maximum atom at most \(1-\eta\) for some fixed \(\eta>0\), uniformly in \(n\) and the pair. One elementary bound for \(\operatorname{Bin}(k,\tau)\) is \(1-\eta_0\min(1,k\tau)\) with absolute \(\eta_0>0\): for \(k\tau\le1\) use the positive probabilities at 0 and 1 (both at least a fixed constant times \(k\tau\)); for \(k\tau>1\) keep the first \(\lceil(2\tau)^{-1}\rceil\le k\) trials and expose the others. Thus the survival probability is at most \((1-\eta)^m\), defeating the entire \(\exp(o(m))\) count. If \(S-S\) has no nonzero difference all collision conclusions are immediate.

It remains to exclude small supports \(j\tau_n<a_0\) that contain a seen column. Here count supports, **not symbol assignments**. A support of a nonzero collision may not meet any row in exactly one selected position, because that row's sum of differences would be nonzero. We show that with high probability every set of \(j\) columns, \(1\le j\le a_0/\tau_n\), with this no-singleton property is made wholly of unseen columns.

For a particular \(j\)-set the singleton probability of a row is \(p_j=j\tau_n(1-\tau_n)^{j-1}\). With \(m\tau_n=\log n+O(1)\), a union bound ignoring whether any row hits twice gives
\[
 \binom nj(1-p_j)^m
 \le \exp\left(j\,[1+\log n-\log j]
              -j(\log n-O(1))(1-j\tau_n)\right).                      \tag{5}
\]
Here \(1-j\tau_n\) is the elementary lower bound on \((1-\tau_n)^{j-1}\). For \(j\le\sqrt n\), the term \(j\tau_n\log n=o(1)\) uniformly by (1), and (5) is at most \((C/j)^j\) for a fixed constant. For \(\sqrt n<j\le a_0/\tau_n\), the \(-\log j\) term has magnitude at least \(\tfrac12\log n\), while \(j\tau_n\log n\le a_0\log n\). The sum of those large-\(j\) bounds is \(o(1)\). The sum over \(J<j\le\sqrt n\) can be made arbitrarily small by taking \(J\) large.

For each fixed \(j\le J\), a no-singleton set containing a seen column must meet some row in at least two selected positions. Impose that condition as well. Independence and a union bound over that row give the sharpened bound
\[
        \binom nj\,m\binom j2\tau_n^2(1-p_j)^{m-1}=o(1).               \tag{6}
\]
Indeed \(\binom nj(1-p_j)^{m-1}=O_j(1)\) by the same calculation at fixed \(j\), and \(m\tau_n^2=O(\tau_n\log n)\to0\). For \(j=1\) the event is impossible. Take \(n\to\infty\) and then \(J\to\infty\). This proves the claim at all small support sizes. No independence among different sets of columns is presumed.

Combining these exclusions, with probability tending to one every colliding competitor equals the planted input outside \(J(m)\). Conversely, permuting the unseen letters within a quotient class is always allowed: it preserves the type, the coordinatewise quotient and every observed sum (all those columns vanish). Once the outside letters are fixed, the type requires exactly the planted symbol counts on the unseen part; this gives all competitors, proving (2) at a fixed time. The estimates are uniform at fixed \(p_n\) over the ordering of the planted word.

## 4. The whole window and the uniqueness clock

At time \(m_n(-T)\) the fixed-time representation holds with probability tending to one. A column is unseen there with probability \(q_n=(1-\tau_n)^{m_n(-T)}\), independently across columns. By (1), \(nq_n\to e^T\) because \(m_n(-T)\tau_n=\log n-T+O(\tau_n)\) and \(m_n(-T)\tau_n^2=o(1)\). Thus the size \(J\) of the initial unseen set is tight. Conditional on the first rows, the next \(m_n(T)-m_n(-T)=O_T(1/\tau_n)\) independent rows have probability at most \(O_T(\tau_n J^2)\) of any double hit among the initial unseen positions. By tightness this probability tends to zero. On the event of no double hit, every next row that meets the initial unseen set forces equality of \(y\) and \(x\) at its single hit: all previously seen positions were already equal and no second unseen position can compensate. Induction over rows shows that the representation is exact at all intermediate times, while the always-valid rearrangements of the currently unseen set remain. This is the simultaneous window claim, without a union bound over a growing number of fixed-time comparisons.

At \(-T\), the initial counts by symbol are independent \(\operatorname{Bin}(np_n(a),q_n)\), hence converge jointly to independent Poisson counts of means \(p_a e^T\). Conditional on this initial set and its symbols, the remaining first-hit times are independent geometric variables of parameter \(\tau_n\), counted from the first new row; after multiplication by \(\tau_n\), they tend to independent exponential variables of mean one. This proves convergence to a marked Poisson death process on the window. More explicitly, couple each independent initial count with its limiting Poisson count using a uniform quantile, so the \(O(1)\) counts eventually agree almost surely (outside a countable set of quantile endpoints). Couple the remaining geometric lifetimes to the exponential ones by inverse CDF on independent uniforms. The finitely many jump times then converge, and the limit has almost surely no tied death times or death exactly at an endpoint, allowing increasing time changes close to the identity that match the jumps. This proves the claimed compact-window path convergence for counts and, by the same time changes and (2), for the fibre. Thinning the initial independent Poisson counts by the lifetimes gives the description of \(N_a(t)\), consistent as \(T\) varies.

For each class \(C\), its factor in (2) is one exactly when at most one of the \(N_a\) within it is positive. At fixed \(t\), independence of the Poisson counts gives probability \(e^{-\Lambda_C}(1+\sum_{a\in C}(e^{\Lambda_a}-1))\): the zero-count event and the mutually disjoint events of each single positive colour. Multiply over classes. The representation and convergence give (3), since these are integer-valued counts and their laws converge on the discrete space. When an ambiguous class has two positive limiting masses, \(G_U(t)\to0\) as \(t\to-\infty\) and \(G_U(t)\to1\) as \(t\to+\infty\). The latter holds for all classes; the former follows because in that class both colours have positive counts with probability tending to one. Thus \(\tau_n M_{\rm colour}-\log n\) is tight and has CDF limit \(G_U\) directly from the count law. As unseen rearrangements always exist, \(M_{\rm fibre}\) is never smaller than \(M_{\rm colour}\). Inside any fixed window of simultaneous equality they coincide whenever the colour hitting time lies there. Taking \(T\to\infty\) after the limit in \(n\) gives equality with probability tending to one. This also proves the CDF limit for the exact fibre hitting time.

## 5. Scope

The difference-span and typical output count extend the pinned first-order comparison to \(R_n\to\infty\); the additional structural step is the no-singleton support analysis in the window where merely discarding all sparse competitors would be false. The isolated columns considered here are derived after the minority-row complement, which is legitimate precisely because the comparison is within a fixed type. The theorem does not concern ordinary invertibility of the rectangular matrix, multi-column linear independence without the finite-letter restriction, regular-degree ensembles, unconditioned different-type competitors, or the equality case of the entropy threshold. No efficient procedure or consequence for any actual observation target is claimed.
