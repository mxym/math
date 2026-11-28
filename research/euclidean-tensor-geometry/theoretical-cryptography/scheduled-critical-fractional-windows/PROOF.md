# Critical fractional-part windows along rational multiplier schedules

Fix an integer \(n\ge1\), reduced positive rationals \(p_i/q_i\) for \(0\le i<n\), and put \(R_0=1\) and \(R_i=\prod_{j<i}p_j/q_j\) for \(1\le i\le n\). The \(i\)-th window is the non-wrapping interval \(I_i=[s_i,s_i+w_i)\subset[0,1)\), where \(w_i>0\). Write
\[
 \mathcal S=\{\xi\in\mathbb R:\{R_i\xi\}\in I_i \text{ for all }0\le i\le n\},
 \qquad T=\operatorname{lcm}_{0\le i\le n}\operatorname{denom}(R_i).
\]
Here the denominator is in lowest terms and \(T\) is a period, not necessarily the least positive period of \(\mathcal S\). Set \(q_{-1}=1\).

**Theorem 1 (critical finite geometry).** Suppose
\[
  w_i\le \min(1/p_i,1/q_{i-1})\quad(0\le i<n),\qquad
  w_n\le1/q_{n-1}.
 \tag{1}
\]
Then \(\mathcal S\cap[0,T)\) is the union of at most \(n+1\) half-open intervals. For rational \(s_i,w_i\), its intervals and their sum of lengths are computable exactly in deterministic polynomial bit time from the schedule and windows, without enumerating the \(T\) unit intervals. The bound \(n+1\) is attainable for every \(n\) by rational phases with one fixed multiplier \(3/2\).

**Theorem 2 (no-cancellation volume).** Write \(P_i=\prod_{j<i}p_j\) and \(Q_i=\prod_{j<i}q_j\) (not necessarily coprime). The following are equivalent:
\[
 T=Q_n,\qquad \gcd(P_{i+1},q_i)=1\text{ for all }0\le i<n.
 \tag{2}
\]
With these conditions, and with \(p_i\ge q_{i-1}\) and full widths \(w_i=1/p_i\) for \(i<n\), \(w_n=1/q_{n-1}\), every geometrically admissible local word has an integer lift, for any phases. Moreover
\[
                         \frac{|\mathcal S\cap[0,T)|}{T}
                            =\prod_{i=0}^n w_i .
 \tag{3}
\]
Without (2), full admissible widths can have a different normalized volume or an empty finite intersection.

**Theorem 3 (strict threshold at a fixed base).** For every fixed coprime \(p>q\ge2\) and every sufficiently small rational \(\epsilon>0\), take the same multiplier \(p/q\) and the same zero-phase window \([0,(1+\epsilon)/p)\) at every time, including time \(n\). There is an integer \(d=d(p/q,\epsilon)\) such that, for horizons \(n=kd\), the finite survivor set in \([0,q^n)\) has at least \(2^k\) nonempty interval components. Thus an arbitrarily small multiplicative relaxation of the outgoing critical width can cause exponential growth even for \(3/2\); the incoming width bound need not also be relaxed.

**Stationary finite census.** As an additional exact specialization, take coprime \(p>q\ge2\) and use the same critical window \([s,s+1/p)\) and multiplier \(p/q\) for all times. Fix \(a\in\{0,\ldots,p-q-1\}\) and vary \(s\) subject to \(\lfloor(p-q)s\rfloor=a\) and \(0\le s\le1-1/p\). The union of initial integer residues modulo \(q^n\) which have a nonempty survivor interval for at least one such \(s\) consists of exactly
\[
                 1+\sum_{j=1}^{n}(n+1-j)\varphi(j)
 \tag{4}
\]
residues. It is enough to vary \(s\) over rational values. Formula (4) is Mignosi's enumeration of binary balanced length-\(n\) words; the assertion here is the exact finite residue realization with fixed phase floor. For one fixed \(s\) there remain at most \(n+1\) intervals by Theorem 1. None of these are claims about the existence of any positive real orbit surviving at all times.

## 1. Separating the real cuts from the integer lifts

For a true survivor write \(R_i\xi=g_i+s_i+\theta_i\), with \(g_i\in\mathbb Z\) and \(0\le\theta_i<w_i\). Put \(y_i=q_{i-1}\theta_i\), let \(a_i=\lfloor p_i s_i-q_i s_{i+1}\rfloor\), \(\alpha_i=\{p_i s_i-q_i s_{i+1}\}\), and set \(\gamma_i=q_{i-1}/p_i\). Rearrangement of \(q_i R_{i+1}\xi=p_iR_i\xi\) gives
\[
 q_i g_{i+1}
    =p_i g_i+a_i+\alpha_i+\gamma_i^{-1}y_i-y_{i+1}.
\]
The quantities \(y_i\) lie in \([0,1)\) by (1), and \(\gamma_i^{-1}y_i=p_i\theta_i<1\). Hence
\[
 b_i:=\lfloor\gamma_i^{-1}y_i+\alpha_i\rfloor\in\{0,1\},\qquad
 y_{i+1}=\{\gamma_i^{-1}y_i+\alpha_i\},\qquad
 q_i g_{i+1}=p_i g_i+a_i+b_i .
 \tag{5}
\]
In reverse, the real equation at step \(i\) gives exactly one possible state
\[
 y_i=\gamma_i\{y_{i+1}-\alpha_i\},\qquad
 b_i={\bf1}_{y_{i+1}<\alpha_i},
 \tag{6}
\]
and that state is retained only if \(y_i<q_{i-1}w_i\). This is equivalent to (5) on the stated angular intervals, including equality \(y_{i+1}=\alpha_i\) on the right branch. Even if \(\gamma_i>1\), the formula before trimming is injective on \(y_{i+1}\in[0,1)\); the surviving states after trimming again lie in \([0,1)\).

Start with the single terminal interval \(y_n\in[0,q_{n-1}w_n)\). At each backward stage retain disjoint half-open intervals in the original \(y_n\) coordinate, the assigned suffix of local bits on each, and its affine increasing map to \(y_{i+1}\). The map from the retained set to the current states is injective at every stage by (6). Its image intervals are therefore disjoint. The one cut at \(\alpha_i\) can split at most one such interval into two nonempty pieces. On every piece (6) is an affine increasing map; trimming its image by the allowed width can delete a piece or shorten it but not split it. Induction gives at most \(n+1\) pieces. Each word is realized on at most one of the final pieces: letters become fixed when split, and trimming and no-split stages cannot produce two copies with the same word.

For a particular word \(b=(b_0,\ldots,b_{n-1})\), set \(C_0=0\) and \(C_{i+1}=p_i C_i+(a_i+b_i)Q_i\). The recurrence for the integer parts in (5) forces
\[
                   g_i=(P_i g_0+C_i)/Q_i.
\]
Thus the word lifts exactly for the integers \(g_0\) satisfying \(P_i g_0\equiv-C_i\bmod Q_i\) for every \(i\). The \(i\)-th congruence has no solutions unless \(\gcd(P_i,Q_i)\mid C_i\); otherwise it reduces to one class modulo \(\operatorname{denom}(R_i)=Q_i/\gcd(P_i,Q_i)\). By generalized CRT their intersection is empty or one class modulo \(T\). Keep the representative in \([0,T)\); because \(\xi=g_0+s_0+y_0\) with \(s_0+y_0\in[0,1)\), its affine image of the corresponding retained interval is in \([0,T)\). Conversely, for any such representative and any terminal angular value in that piece, equations (5) reconstruct the actual fractional-part orbit: define \(\xi=g_0+s_0+y_0\) and use the defining equality \(q_i(g_{i+1}+s_{i+1}+\theta_{i+1})=p_i(g_i+s_i+\theta_i)\) inductively. All \(g_i\) are integers and all shifted fractions lie in the prescribed windows. This proves the equivalence and the interval bound.

All operations are rational or integer. In each backward step at most \(n+1\) current pieces are handled, and each terminal piece needs at most \(n\) gcds and congruence merges. There are \(O(n^2)\) arithmetic operations for these tasks. More explicitly, the state map on each piece has slope \(\prod_{j=i}^{n-1}\gamma_j\) and intercept a sum of at most \(n\) products of factors \(\gamma_j\) and \(b_j-\alpha_j\); the latter denominators divide the product of the corresponding phase denominators. Thus their bits, and those of the pulled-back cut/trim endpoints, are polynomially bounded by the total binary input length. The products \(P_i,Q_i\), the recursion for \(C_i\), and the moduli which divide \(Q_n\) likewise have polynomial bit length. Euclidean algorithms for the congruence merging and rational comparisons, sorting and summing interval lengths therefore give deterministic polynomial bit complexity. These bounds concern the output intervals, not the numerical size of \(T\), which can be exponential in \(n\) even when every multiplier is fixed.

## 2. Full widths, exact no-cancellation volume, and sharpness

Suppose first that some prime \(\ell\) divides both \(q_i\) and \(P_{i+1}\). Every prefix at or before \(i\) misses the contribution of this \(q_i\) to \(v_\ell(Q_n)\), and every later reduced denominator loses at least one \(\ell\) from the numerator. Thus \(v_\ell(T)<v_\ell(Q_n)\). Conversely, if the gcd conditions in (2) hold, take for each prime dividing \(Q_n\) the last index \(i\) with \(\ell\mid q_i\). Then \(v_\ell(Q_{i+1})=v_\ell(Q_n)\) and \(\ell\nmid P_{i+1}\), so the full exponent occurs in a prefix reduced denominator. This proves (2).

To see that all geometrically valid words lift under (2), start at modulus \(Q_0=1\). Any lift of the preceding bits is in one residue class for \(g_0\) modulo \(Q_i\). Changing \(g_0\) by \(Q_i t\) changes \(g_i\) by \(P_i t\). The next integrality constraint \(q_i\mid p_i g_i+a_i+b_i\) is then one linear congruence in \(t\) with unit coefficient \(P_{i+1}\bmod q_i\), so it selects exactly one class modulo \(q_i\). Induction yields one class for \(g_0\) modulo \(Q_n=T\), with no additional geometric restrictions.

At full widths the entire terminal interval is \([0,1)\). In (6) the output already belongs to \([0,\gamma_i)=[0,q_{i-1}w_i)\), so no trimming takes place. Across all retained words, the summed length of their initial angular pieces is \(\prod_{i<n}\gamma_i\), since each branch has exactly that common slope from \(y_n\). Each word has one lift per period; the lifted intervals are disjoint except that they can abut at endpoints, because \(\xi\) uniquely determines the full fractional orbit and its word. The absolute length is therefore \(\prod_{i<n}\gamma_i=Q_n/(q_{n-1}P_n)\), and division by \(T=Q_n\) proves (3).

For a cancellation example, take the steps \(3/2,5/3\), full widths \(1/3,1/5,1/3\), and all phases zero. The only angular word is \(00\), and the set in \([0,T)=[0,2)\) is \([0,2/15)\), with relative length \(1/15\) instead of \(1/45\). In fact the relative length is \(1/15\) because \(g_0=0\bmod 2\) is the only valid initial integer class and \(g_1=3g_0/2\), \(g_2=5g_1/3\). Changing just \(s_2\) to \(1/3\) leaves the angular word \(00\) unchanged but changes \(a_1\) to \(-1\); then \(g_1\) is divisible by 3 while \(5g_1-1\) is not, so the finite set is empty.

For the upper bound sharpness, use the fixed steps \(p_i/q_i=3/2\), \(w_i=1/3\) and \(w_n=1/2\). Choose \(s_n=0\). Working backward, the current images in \(y_{i+1}\) consist of nonempty intervals; select any rational \(\alpha_i\) in the interior of one of them. Because \(3s_i\) ranges over \([0,2]\) for \(s_i\in[0,2/3]\), it is possible to prescribe \(\alpha_i=\{3s_i-2s_{i+1}\}\) with an admissible rational \(s_i\). There is one new split at each step and no trimming. Condition (2) holds. For a given initial integer residue modulo \(2^n\) each successive bit in (5) is forced by reduction modulo 2 once the preceding bits are known. Therefore all \(n+1\) lifted pieces are in distinct unit cells, and since the initial window has width less than one there is an actual gap between them. They give exactly \(n+1\) components.

## 3. Arbitrarily small supercritical width gives exponential growth

Fix \(p>q\ge2\) coprime, put \(\gamma=q/p\), and choose \(0<\epsilon<\min(1,1/\gamma-1)\). Then \(w=(1+\epsilon)/p\), and the common angular width \(W=qw=\gamma(1+\epsilon)<1\). For this section use \(y_i=q\theta_i\) even at \(i=0\). With zero phases the real relation becomes
\[
                     y_i=\gamma(y_{i+1}+b_i),\quad b_i\in\{0,1\},
 \tag{7}
\]
whenever both sides are in \([0,W)\). Indeed \(y_{i+1}<1\) makes \(b_i\) precisely the floor of \(y_i/\gamma\), and \(W/\gamma=1+\epsilon<2\). The integer recurrence is \(qg_{i+1}=pg_i+b_i\), independent of the width.

Take \(0<\tau<\min(\epsilon,W)\) and \(J=[0,\tau)\). Choose \(d\ge1\) with \(\gamma^d(1+\tau)<\tau\). There are two length-\(d\) inverse blocks, legally defined on all of \(J\) and mapping it back into \(J\): all zero bits, or a one bit on the first backward step followed by \(d-1\) zero bits. In the latter case the first image belongs to \([\gamma,\gamma(1+\tau))\subset[0,W)\); later zeros multiply by \(\gamma\), and the last image lies in \(J\). The two blocks can be composed arbitrarily, giving at least \(2^k\) different words at horizon \(kd\), each with a nondegenerate real interval. All words lift by the same induction in Section 2 (it uses only the integer recurrence, not the critical width). Distinct words give distinct residues modulo \(q^n\), since \(q\ge2\) and the two possible bits are distinct modulo \(q\). Each can therefore contribute a separate component in its unit cell; the fixed initial width \(w<1\) separates cells. This also shows an analogous sharpness of the incoming threshold after reversing the time order and rescaling the initial variable by \(R_n\); for this fixed-base example the reversed multiplier is \(q/p\), and the periods \(q^n,p^n\) correspond under that rescaling.

## 4. Sharp stationary residue census

For the fixed critical window, put \(\beta=p/q\), \(\gamma=1/\beta\), \(y_i=q\theta_i\) for all \(i\), and \(\alpha=\{(p-q)s\}\). The steering bits now come from the map \(y_{i+1}=\{\beta y_i+\alpha\}\) restricted to \([0,\gamma)\). This stationary real/integer separation is the one in [FLP, Proposition 2.1] and [B, Proposition 3]. We identify the *union of finite* admissible words over phases before using the integer lift and Mignosi's count.

For any such orbit segment, the monotone degree-one real lift
\[
 G(v)=\lfloor v-\alpha\rfloor+\gamma\{v-\alpha\}
\]
satisfies \(G(y_{i+1})=y_i-b_i\), and thus \(G^\ell(y_{i+\ell})=y_i-\sum_{j=i}^{i+\ell-1}b_j\). If two blocks of the same length \(\ell\) end at \(y_{i+\ell},y_{i'+\ell}\), these endpoints differ by less than one; their images under \(G^\ell\) also differ by less than one since the lift is strictly increasing and commutes with integer translates. The two starting states differ by less than one as well. Hence their block sums, being integers, differ by at most one. This is the definition of a finite binary balanced word.

Conversely, finite binary balanced words are precisely the finite factors of irrational mechanical (Sturmian) words; this classical result is recorded in [DF]. Put \(z_i=y_i/\gamma\). The backward real map is
\[
                  z_i=\{\gamma z_{i+1}-\alpha\}.
\]
Fix an irrational rotation number \(\rho\in(0,1)\) for the contracted rotation of ratio \(\gamma\) with its unique intercept \(b\) from [JO, Theorem 5.5]. Then \(1-\gamma<b<1\); choose \(\alpha=1-b\in(0,\gamma)\). The increasing coordinate of [JO, Lemma 5.2(i) and Equation (38)] sends the rotation lift \(t\mapsto t+\rho\) to the contracted-rotation lift. Thus for \(z=z_{i+1}\) represented by the angular \(t\in[0,1)\), its forward carry in \(z\mapsto\{\gamma z+b\}\) is \(\lfloor t+\rho\rfloor\). This carry is \(1-b_i\), since \(\gamma z+b=\gamma z-\alpha+1\). In chronological order of the backward steps the sequence of \(b_i\)'s is the complement of the mechanical sequence; when read in increasing time of the original segment it is its reversal as well. Both operations preserve finite balance. Given any balanced word, choose the irrational slope and angular intercept realizing its reversal-complement.

The angular intercept may be chosen off the finitely many boundary points of its word cylinder: for an irrational slope these finite cut points are distinct, and either endpoint coding agrees with one side of a nonempty open cell. Also avoid the finitely many translates at which a represented state is the zero endpoint or hits the branch boundary. A returned state is always \(<1\); this ensures a finite interior \(z_i\)-orbit. The strict finite inequalities persist when \(\alpha\) is replaced by a sufficiently close rational value, keeping the same terminal \(z_n\) and following the same branches. Since \(0<\alpha<\gamma\), each allowed choice of phase floor \(a\) has admissible \(s=(a+\alpha)/(p-q)\); in particular for \(a=p-q-1\) one uses \((p-q)(1-1/p)=p-q-1+\gamma\). This realizes every balanced length-\(n\) word on a nonempty interval for a rational \(s\) in the specified range.

Finally the fixed phase floor determines the common integer recurrence \(qg_{i+1}=pg_i+a+b_i\). Every word has exactly one class modulo \(q^n\) by the lift in Section 2; a residue can lift at most one binary word by reading the initial bit modulo \(q\), then iterating. The union of residues therefore has exactly the cardinality of finite balanced words. Equation (4) is [Mignosi, main enumeration formula], with \(\varphi(1)=1\). No exponential-time enumeration of phase values or proof about the infinite survival set is implied.

## References

See UPSTREAM.md for fixed source links and precise scope. [FLP] is Flatto–Lagarias–Pollington (1995), [B] is Bugeaud (2004), [JO] is Janson–Öberg (2019), [DF] is De Luca–Fici (2024), and [Mignosi] is Mignosi (1991).
