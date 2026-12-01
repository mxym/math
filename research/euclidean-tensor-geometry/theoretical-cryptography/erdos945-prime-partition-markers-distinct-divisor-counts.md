# A quantitative logarithmic lower bound for runs of distinct divisor counts

Author-checked research note, 1 December 2026.

**Abstract.** Let \(F(X)\) be the maximum length of a run of positive integers up to \(X\) with distinct divisor counts. We prove, for all sufficiently large \(X\),
\[
F(X)\ge \left(\frac{2\pi^2}{3}-o(1)\right)
 \frac{\log X}{(\log\log X)^3\log\log\log X}. \tag{1}
\]
The proof replaces the single-prime markers of Erdős–Mirsky by products of primes with small additive cost. Prime-partition asymptotics give the constant, and an elementary prime-power exclusion ensures these markers survive in the divisor counts. This gives a quantitative form of the \((\log X)^{1-o(1)}\) lower bound forecast by Erdős in 1985. We also obtain the exact leading cost of a specified private-prime congruence model. This does not bound the lengths of general runs from above and does not resolve the polylogarithmic upper-bound question in Erdős Problem 945.

## 1. Markers counted by prime partitions

Fix an integer \(L\) tending to infinity. Put \(Y=\max(3,\lceil\log\log L\rceil)\) and \(s=Y-1\). For a positive integer \(d\), let \(P_Y(d)=\prod_{q\ge Y}q^{v_q(d)}\), with the product over primes. A marker is an integer \(t\) supported on primes \(q\ge Y\), including \(t=1\). Its cost is
\[
w(t)=\sum_{q\ge Y} q\,v_q(t).
\]
Let \(A_Y(W)\) count markers of cost at most \(W\). By unique factorization this is exactly the number of partitions of all integers from 0 to \(\lfloor W\rfloor\) into primes at least \(Y\), without restrictions on repetitions.

Write \(A(W)\) for the cumulative count allowing all primes. The classical logarithmic prime-partition asymptotic (Hardy–Ramanujan, with a recent elementary proof in Cohen Antonir–Shapira, Theorem 1.2) gives
\[
\log A(W)=\left(\frac{2\pi}{\sqrt 3}+o(1)\right)\sqrt{\frac{W}{\log W}}.
\]
Indeed the summand at \(\lfloor W\rfloor\) supplies the lower estimate, and the upper estimate follows by bounding the sum with \(1+\lfloor W\rfloor\) times the largest upper estimate for its summands. No monotonicity of the partition counts themselves is needed. Splitting an unrestricted partition into its parts below \(Y\) and its other parts proves
\[
A_Y(W)\le A(W)\le (1+\lfloor W\rfloor)^{\pi(Y)}A_Y(W).
\]
When \(W\asymp(\log L)^2\log\log L\) the logarithmic cost of deleting small parts is \(O((\log\log L)^2)=o(\log L)\), uniformly for the stated \(Y\). Therefore, with \(c_0=3/(2\pi^2)\), for every fixed \(0<\epsilon<1\) and
\[
W_\pm=(1\pm\epsilon)c_0(\log L)^2\log\log L,
\]
one has
\[
\log A_Y(W_\pm)=(\sqrt{1\pm\epsilon}+o(1))\log L. \tag{2}
\]
To check the constant, \(\log W_\pm\sim2\log\log L\), so \( (2\pi/\sqrt3)\sqrt{c_0/2}=1\). Thus \(A_Y(W_+)>L\) and \(A_Y(W_-)=o(L)\).

## 2. The lower bound

Define \(b_i=P_Y(\tau(i))\) for \(1\le i\le L\). Choose markers \(t_i\) of cost at most \(W_+\) with the products \(b_it_i\) pairwise distinct. This is possible greedily: at the \(i\)-th choice each previous product forbids at most one value of \(t_i\), and (2) supplies more than \(L\) candidates. The \(t_i\) need not themselves all be distinct.

Set
\[
M_0=\prod_{p\le L}p^{\lfloor\log L/\log p\rfloor+1},
\]
where \(p\) is prime. For any \(n\equiv0\pmod {M_0}\) and all \(1\le i\le L\), the exact exponent of every prime \(p\le L\) in \(n+i\) equals \(v_p(i)\). The strict extra power in \(M_0\) handles even an endpoint \(i=p^e=L\). In particular these primes contribute \(b_i\) to the projected divisor count. We have \(\log M_0=O(L)\) and \(\log M_0\gg L\), by the prime number theorem.

For each occurrence of a prime \(q\) in the factorization of \(t_i\), assign a different auxiliary prime \(r\) in \((L,L(\log L)^4]\). Require
\[
n+i\equiv r^{q-1}\pmod {r^q}. \tag{3}
\]
There are enough \(r\)'s by the prime number theorem: at most \(LW_+/Y=O(L(\log L)^2)\) occurrences are needed, whereas the interval contains \(\asymp L(\log L)^3\) primes. The congruences (3) enforce \(v_r(n+i)=q-1\) and \(v_r(n+j)=0\) for \(j\ne i\), since \(r>L>|j-i|\). Also all these primes exceed \(L\) and are distinct, so CRT with \(n\equiv0\pmod {M_0}\) defines a single residue class modulo
\[
M=M_0\prod_{(i,q)\,\mathrm{occurrence}}r^q,
\qquad
\log M\le (1+o(1))L W_+\log L. \tag{4}
\]
In (4) the small-prime base costs \(O(L)\), and \(\log r\le\log L+4\log\log L\).

It remains to exclude uncontrolled contributions to \(P_Y(\tau(n+i))\). Consider starts \(1\le n\le X_0-L\) in the CRT class, for \(X_0=\lceil M^{1+2/(s-1)}\rceil\). There are \((1+o(1))X_0/M\) such starts, since \(\log M\gg L\) and \(s\asymp\log\log L\). If an unassigned prime \(r>L\) has \(v_r(n+i)\ge s\), then \(r^s\le X_0\). Here \(r\nmid M\), so for any such fixed \(i,r\), the extra congruence \(n+i\equiv0\pmod {r^s}\) occurs on at most \(X_0/(Mr^s)+1\) starts. After summing, the proportion of starts to discard is at most
\[
O\left(L\sum_{r>L}r^{-s} + LM X_0^{-(s-1)/s}\right)
=O\left(\frac{L^{2-s}}{s-1}+L M^{-1/s}\right)=o(1). \tag{5}
\]
Summing over all integers in the first term only enlarges it; the second uses at most \(X_0^{1/s}\) possible \(r\), including the integer-rounding term for each \(i,r\). This proof applies even if \(X_0\) is not a full period modulo \(Mr^s\).

For every remaining start, unassigned primes have exponent at most \(s-1\), so their factors in \(\tau(n+i)\) are at most \(s<Y\) and are removed by \(P_Y\). Combining the exact contributions from \(p\le L\) and from (3) gives
\[
P_Y(\tau(n+i))=b_it_i,\qquad 1\le i\le L. \tag{6}
\]
The right sides are distinct by construction, proving that the full divisor counts are distinct. Hence each sufficiently large \(L\) has a witness ending by
\[
X_0\le \exp\left((1+\epsilon+o(1))c_0 L(\log L)^3\log\log L\right);
\]
the factor \(1+2/(s-1)\) in the exponent for \(X_0\) tends to 1. For any fixed \(C<1/c_0\), take \(L=\lfloor C\log X/[(\log\log X)^3\log\log\log X]\rfloor\) and choose \(\epsilon>0\) so that \((1+\epsilon)c_0 C<1\). Then \(\log L\sim\log\log X\), \(\log\log L\sim\log\log\log X\), and \(X_0\le X\) for all sufficiently large \(X\). This proves (1). The upper-bound problem is untouched.

## 3. Matching leading cost in the private-prime congruence model

For precision, constrain a model as follows. The small-prime contribution at position \(i\) is the same \(b_i=P_Y(\tau(i))\) as above. At position \(i\) one may assign any number of private primes \(r>L\), distinct across all positions, with exact prescribed positive exponents \(e\); an exact residue condition is written modulo \(r^{e+1}\). The assigned signature is
\[
b_i\,t_i,\qquad t_i=\prod_{r\ \mathrm{assigned\ to}\ i}P_Y(e_r+1).
\]
We require the assigned signatures themselves to be pairwise distinct, independently of any other prime factors. The cost is the logarithm of the product of the private-prime moduli (including \(M_0\) makes a lower-order change).

**Proposition.** For the \(Y\) of §1, the minimum such logarithmic cost is
\[
(c_0+o(1))L(\log L)^3\log\log L. \tag{7}
\]

The upper bound is (2)–(4), for arbitrarily small fixed \(\epsilon\). For the lower bound, first, \(b_i=1\) except at \(o(L)\) positions. In fact a prime \(q\ge Y\) dividing \(\tau(i)\) implies \(p^s\mid i\) for some prime \(p\), giving at most \(L\sum_{p\ge2}p^{-s}=o(L)\) exceptions. Hence at least \(L-o(L)\) of the \(t_i\) must themselves be distinct. For any integer \(a\ge2\), the sum of its prime factors with multiplicity is at most \(a\), by induction using \(xy\ge x+y\) for \(x,y\ge2\). Thus
\[
w(t_i)=\sum_{r\ \mathrm{assigned\ to}\ i}\sum_{q\ge Y} q\,v_q(e_r+1)
       \le\sum_{r\ \mathrm{assigned\ to}\ i}(e_r+1).
\]
By (2), at most \(o(L)\) of the distinct \(t_i\) have \(w(t_i)\le W_-\). Since each \(\log r>\log L\), all remaining indices cost at least \(W_-\log L\) apiece. As \(\epsilon\downarrow0\) this proves the lower bound in (7).

The model lower bound concerns the specified **modulus cost**, not the least positive representative of a residue class, the actual height of a witness, or other ways of forcing distinct divisor counts. It permits composite \(e+1\); prime splitting is a justified lower bound on their potential cost savings within this model. It does not rule out designs that share smaller primes, choose different small-prime backgrounds, or exploit accidental rather than prescribed factors.

## 4. Checks and prior work

Finite checks compared explicit partitions with a coefficient recurrence for each \(2\le Y\le20\), \(0\le W\le42\) (817 cases). For \(2\le L\le32\), \(3\le Y\le15\), a separate exact-integer CRT enumeration checked 403 parameter pairs: 6,851 assigned signatures, 54,717 small-prime valuation checks and 261,037 private-prime/position checks. These are sanity checks, not premises of the proof. For example \(n=152872272648\), \(L=4\), \(Y=3\) gives divisor counts \((4,48,40,18)\), whose projected parts are \((1,3,5,9)\). The four factorizations, in order, are
\[
13759\cdot11110711,\quad 2\cdot5^2\cdot23\cdot1193\cdot111427,\quad
3\cdot7^4\cdot157\cdot135181,\quad 2^2\cdot11^2\cdot315851803,
\]
with the displayed bases prime.

- P. Erdős and L. Mirsky, [*The distribution of values of the divisor function \(d(n)\)*](https://users.renyi.hu/~p_erdos/1952-12.pdf), *Proc. London Math. Soc.* (3) 2 (1952), 257–271, Theorem V and §11, pp. 269–270. Their CRT construction gives \(\gg(\log X)^{1/2}/\log\log X\) using a separate marker prime for each position and an unwanted-power exclusion. We retain their basic CRT and exclusion mechanism but change the marker capacity to prime partitions.
- P. Erdős, [*Some problems and results in number theory*](https://www.renyi.hu/~p_erdos/1985-32.pdf#page=2), in *Number Theory and Combinatorics*, 65–87, 1985, p. 66. Erdős explicitly anticipated \(\gg_\varepsilon(\log X)^{1-\varepsilon}\) by additional work, without giving the proof there. Formula (1) supplies a definite logarithmic loss and constant, not a priority claim for the exponent-one forecast. His text also distinguishes the stronger scale \(\log X/\log\log X\), which (1) does not reach. See [Erdős Problem 945](https://www.erdosproblems.com/945) for the current formulation and separate upper bounds.
- G. H. Hardy and S. Ramanujan, [*Asymptotic formulae for the distribution of integers of various types*](https://doi.org/10.1112/plms/s2-16.1.112), *Proc. London Math. Soc.* (2) 16 (1917), 112–132; A. Cohen Antonir and A. Shapira, [*An Elementary Analysis of the Prime Partition Function*](https://arxiv.org/html/2606.06068v1), Theorem 1.2, for the logarithmic asymptotic used in §1. The unrestricted prime-partition estimate is not new here.
