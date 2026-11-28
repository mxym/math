# The exact value of randomization on a binary two-good valuation rectangle

A single risk-neutral additive buyer values two indivisible goods. For each good there are just two possible nonnegative values, with a strictly positive difference; the joint distribution on the rectangle may be arbitrary, including correlation and zero probabilities. Consider incentive compatibility and individual rationality in expected utility, with the ordinary weak inequalities of the direct revelation model. Let \(R_{\rm lot}\) be optimal expected revenue with arbitrary lotteries and \(R_{\rm det}\) optimal expected revenue when allocations are deterministic. No assumptions of independence, regularity, anonymity, ex-post payment restrictions, or substitutability are imposed.

**Theorem.** Over all such rectangles and distributions with \(R_{\rm det}>0\), the largest ratio is
\[
 \boxed{\frac{R_{\rm lot}}{R_{\rm det}}\ \le\
       1+\frac{\tau}{3-2\tau}
       =1.150644251426\ldots,\qquad
       \tau^3-3\tau+1=0,\quad 0<\tau<1.}
\tag{1}
\]
The root in this interval is unique. Equality is possible. On distributions giving positive probability to all four types, the same number is a supremum, not a maximum.

The four-type screening structure is classical: see [Armstrong and Rochet, *Multi-dimensional screening: A user's guide*](https://doi.org/10.1016/S0014-2921%2898%2900108-1). The menu elimination below is given to make the sharp **ratio** self-contained, not as a claim of the first solution of the binary screening model. [Daskalakis, Deckelbaum and Tzamos, §3.2](https://people.csail.mit.edu/costis/SIGECOM2.pdf) give a different binary-support example where randomization improves revenue even with independent, nonidentical marginals. [Hart and Nisan](https://www.ma.huji.ac.il/hart/papers/m-corr.pdf) demonstrate that no uniform constant comparison holds over arbitrary correlated two-good supports. Inequality (1) is for support contained in a two-by-two valuation rectangle and does not contradict that result.

The proof is analytic. The adjacent `verify_factor_binary_auction_premium.py` supplies independent exact menu arithmetic, the algebraic decimal isolator, and a rational witness with revenue ratio greater than \(1.150644251\). Run it with ordinary Python 3.

## 1. The payment vectors that need to be compared

Scale and order the two valuation gaps so they are \(0<t\le1\) and \(1\). Label the types \(0,1,2,3\) in the order
\[
 (a,b),\quad (a+t,b),\quad (a,b+1),\quad (a+t,b+1)
\]
with \(a,b\ge0\). Write \(A=a+b,\ L=a+t,\ T=a+b+t,\ H=a+b+1,\ w=1-t\) for use in the payment lists. The letter \(w\) will always denote \(1-t\).

One may allocate any good with probability one to every report that values that good at its high value. In fact, increasing that allocation and changing the payment to keep the report's own utility fixed only makes the report *less* attractive to any other buyer whose value in that coordinate is weakly lower. It weakly raises revenue and preserves feasibility. This operation also preserves determinism if the mechanism was deterministic. Next set the utility of type 0 to zero: it is weakly lower than all other types' utilities by incentive constraints against report 0, so one can subtract it from all utilities without losing participation or incentive compatibility. These reductions hold as well at zero type probabilities. A mechanism on the positive-probability types can always be extended to the other types by assigning a utility-maximizing option of its menu.

Let \(U,V\) be the allocations to type 0 expressed in gap units: the actual probabilities are \((U/t,V)\). Let \(c\) be type 2's allocation probability of item 1, \(d\) type 1's of item 2, and \(e,f,g\) the utilities of types 1, 2 and 3. After the preceding reductions the incentive constraints are precisely
\[
\begin{gathered}
 0\le e\le t,\quad 0\le f\le1,\quad
 U\le e,\quad V\le f,\quad U+V\le g,\\
             d\le g-e\le1,\qquad t c\le g-f\le t,\qquad
             U,V,c,d\ge0.
\end{gathered}
\tag{2}
\]
Here \(U\le t,V\le1,c,d\le1\) follow as well. For example, the cross-report constraints of types 1 and 2 are \(e-f\ge t c-1\) and \(f-e\ge d-t\), which follow respectively from \(tc\le g-f,\ g-e\le1\) and \(d\le g-e,\ g-f\le t\). The upward type-0 deviation to type 3 follows from \(g\le t+1\), itself implied by (2). The remaining constraints are either in (2) or immediate from the same utilities and individual rationality.

For fixed \(U,V,g\), the largest feasible payments are obtained by
\[
 e=\max(U,g-1),\qquad f=\max(V,g-t),\qquad
 c=(g-f)/t,\qquad d=g-e.
\tag{3}
\]
Indeed decreasing \(e,f\) increases both their report's payment and its maximum allowable low-good allocation. The remaining feasible region is \(0\le g\le t+1,\ 0\le U\le t,\ 0\le V\le1,\ U+V\le g\).
At fixed \(g\), it is optimal to take at least the baselines \(U_0=(g-1)_+\), \(V_0=(g-t)_+\): moving up to its baseline costs no utility, and this is feasible regardless of the other allocation, which is at most \(1\) or \(t\), respectively. The unallocated budget \(B(g)=g-U_0-V_0\) is nonnegative and does not exceed *either* of the remaining individual capacities \(t-U_0,1-V_0\). Beyond the baselines the objective is affine in \(U,V\): by (3), \(e=U,f=V\). Hence all this leftover budget may be assigned to either coordinate, or to neither, whichever has largest nonnegative marginal payoff. The three candidates as functions of \(g\) are affine between consecutive points in \(0,t,1,t+1\); thus each attains its maximum at one of those four points. Taking their payment vectors gives the following list beyond the deterministic vectors below:
\[
\begin{array}{c|rrrr}
 P &0& L+bt & H & H\\
 P'&bt&L+bt& b+w&H\\
 Q &bw&T&T&T\\
 Q'&a+bw&a+bw&T&T .
\end{array}
\tag{4}
\]
The other canonical vectors already appear in (5). In particular the allocation of the smaller-gap good may always be chosen deterministic.

For deterministic mechanisms it suffices to consider \(U/t,V,c,d\in\{0,1\}\). For these fixed allocations the minimum feasible utilities, and therefore the maximal payments for those allocations, follow from
\[
     g=\max(U+V,U+d,V+tc),\qquad
     e=\max(U,g-1),\qquad f=\max(V,g-t).
\]
This is feasible by (2), and increasing \(g\) cannot decrease either \(e\) or \(f\). Evaluating the sixteen possibilities and deleting coordinatewise dominated vectors gives
\[
\begin{array}{c|rrrr}
 D_0&0&L&b+1&A+t+1\\
 D_1&0&L&H&H\\
 D_2&0&T&T&T\\
 D_3&b&T&b&T\\
 D_4&a&a&H&H\\
 D_5&A&A&A&A .
\end{array}
\tag{5}
\]
The rows are feasible; for example their low-allocation binary tuples \((U/t,V,c,d)\) in order are \(0000,0010,0011,0101,1010,1111\). Directly, \(P'=(1-t)D_0+tD_3\) and \(Q'=tD_4+(1-t)D_5\) as payment vectors. Those two rows cannot beat the deterministic optimum. Thus only \(P\) and \(Q\) need bounds. If \(t=1\), the extra paid rows are deterministic or duplicates of a deterministic row; below assume \(0<t<1\).

## 2. The first lottery has sharp ratio \(9/8\)

For row \(P\), drop any mass on type 0 and move all mass of type 3 to type 2. Neither operation changes \(P\)'s total unnormalized payment, and neither can increase any of the deterministic totals in (5). Scaling all remaining probabilities together does not affect the ratio. If type 1 has no mass, \(P\) does not beat \(D_1\). Otherwise normalize the type 1 mass to 1, and let \(z\) be the type 2 mass. The deterministic revenue is at least
\[
               \max(L+Hz,\ T(1+z)).
\]
The two expressions meet at \(z=b/w\). Below that point the ratio with denominator \(T(1+z)\) is nondecreasing, while above it the ratio with denominator \(L+Hz\) is nonincreasing. At the junction the gain over ratio one is \(bt/(L+Hb/w)\), which decreases as \(a\) increases. For \(a=0\) the gain is
\[
                   \frac{b t w}{t w+b+b^2}.
\]
This is greatest at \(b=\sqrt{t w}\) for fixed \(t\), giving \(t w/(1+2\sqrt{t w})\le1/8\). Equality is realized at \(a=0,b=t=1/2\) with equal probabilities on types 1 and 2 and zero on the other types: evaluate all six deterministic totals to see their maximum is 1 after probabilities are normalized. Thus \(9/8\) is sharp for this row.

## 3. Reduce the second lottery to a one-variable maximum

For \(Q\), again sending all mass of type 3 to type 2 preserves its objective and weakly lowers every deterministic total. If type 0 has zero mass, \(Q=D_2\) in total payment. Normalize its mass to 1 otherwise, and call the type 1 and 2 masses \(x,y\), with \(z=x+y\). Then \(Q\) pays \(Tz+bw\). In (5) the differences of \(D_1,D_3,D_5\) from \(D_2=Tz\) are
\[
             wy-bx,\qquad b-Ly,\qquad A-tz.
\]
A convex combination of the first two with weights \(L/(T+w)\) and \((b+w)/(T+w)\) cancels \(y\) after putting \(x=z-y\). Therefore
\[
R_{\rm det}\ \ge\
 Tz+\max\left(0,\ A-tz,\
                 b\,\frac{b+w-Lz}{T+w}\right)
\tag{6}
\]
in the same unnormalized weights.

For the optimization in (6) put
\[
 r=b/T,\quad q=t/T,\quad k=T/(T+w)=t/(t+wq),\quad Z=1+z .
\]
We may assume \(r>0\); otherwise \(Q\) is not better than \(D_2\). The parameter region is \(0<q\le1-r,\ Z\ge1,\ 0<t<1\); conversely these imply \(a\ge0,b>0\). On dividing numerator and denominator by \(T\), the ratio upper bound becomes
\[
 \frac{Z-1+rw}
 {Z-1+\max(0,\ 1-qZ,\ r[1-k(1-r)Z])}.
\tag{7}
\]
For fixed \(Z,r,t\) the first nonzero offset decreases strictly in \(q\), and the second increases strictly in \(q\). There is a unique \(q_*\in(0,1-r)\) with \(q_*=k(q_*)(1-r)\), since \(q(t+wq)\) increases strictly and crosses \(t(1-r)\) before \(1-r\). Define \(Z_*=1/q_*\).

We now maximize (7) over \(q,Z\) for fixed \(r,t\). For the minimum denominator, below the first crossing in \(Z\), choose \(q=1-r\); both offsets there are compared by the sign of \(1-r-Z(q-rk(1-r))\), which is positive until the equality. On this initial interval the first offset is positive and the ratio increases with \(Z\). Between that first crossing and \(Z_*\), the minimizing choice is the unique crossing of the two offsets:
\[
              Z=\frac{1-r}{q-rk(1-r)},\qquad q_*\le q\le 1-r .
\tag{8}
\]
Indeed \(q-rk(1-r)\) strictly increases in \(q\), and at (8) both offsets are nonnegative because \(q\ge k(1-r)\). At \(q=1-r\) the crossing occurs at \(Z=1/(1-rk)>1\). For \(Z\ge Z_*\) the minimum offsets vanish, by choosing \(q=q_*\), and the resulting ratio decreases with \(Z\).

On the crossing branch (8), the ratio minus one is
\[
 \frac{r}{(1-r)(1-q)}\bigl[A_0 k-tq\bigr],
                  \qquad A_0=(1-r)(1-rw)>0 .
\]
The derivative in \(q\) has the sign of \(A_0[k+(1-q)k']-t\), a strictly increasing expression, since
\[
 \frac{d}{dq}\big[k+(1-q)k'\big]
      = \frac{2tw^2(1-q)}{(t+wq)^3}>0 .
\]
Thus this branch has no interior maximum. Its gain at \(q=1-r\) is zero, because \(k=t/(1-rw)\) there; its gain at \(q=q_*\) is positive. Equations (7)–(8) therefore give a strict maximum only at \(Z=Z_*,q=q_*\), with gain \(rwq_*/(1-q_*)\). All observations are for the relaxed denominator; they are sufficient for an upper bound, and we will verify all original deterministic rows at the maximizing example.

Write \(q=q_*\) in the resulting optimization. Solving its defining equation gives \(r=1-q-(w/t)q^2\). Its gain is at most
\[
 q\left[w-\frac{q^2}{1-q}\frac{w^2}{1-w}\right].
\]
For fixed \(q\in(0,1)\) this is strictly concave in \(w\in(0,1)\), and is maximized at
\(t=1-w=q/\sqrt{1-q+q^2}\), by differentiating. The resulting gain is
\[
              G(q)=q\,\frac{\sqrt{1-q+q^2}-q}{\sqrt{1-q+q^2}+q}.
\tag{9}
\]
Its derivative has the sign of
\(\sqrt{1-q+q^2}(1-q)-q(2-q)\). Both terms to be compared are positive, and the difference of their squares is \(1-3q+q^3\), strictly decreasing on \((0,1)\). Thus the unique maximum is at \(q=\tau\) of (1). The stationary identity \(\sqrt{1-\tau+\tau^2}(1-\tau)=\tau(2-\tau)\) simplifies \(G(\tau)\) to \(\tau/(3-2\tau)\). For example \(G(1/3)=(\sqrt7-1)/(3(\sqrt7+1))>1/8\); hence this case exceeds the first row's \(9/8\). The ratio in (1) equivalently is the unique real root larger than 1 of \(R^3+21R^2-42R+19=0\).

## 4. Attainment and strict full-support gap

Use the parameters
\[
 w=\frac1{2-\tau},\quad
 t=(1-\tau)w,\quad
 a=\tau w,\quad b=\frac{1-2\tau}{\tau}w,\qquad
 (p_0,p_1,p_2,p_3)=(\tau,\tau,1-2\tau,0).
\tag{10}
\]
They are nonnegative with positive marginals at both offered values, since \(1/3<\tau<2/5\). At these parameters \(L=w\), and in the normalization of §3 \(x=1,\ y=b/w,\ z=(1-\tau)/\tau\). The three comparison differences in (6) vanish individually before combination: \(D_1,D_3,D_5\) all tie \(D_2\). The remaining two rows obey \(D_0-D_1=-ay<0\), \(D_4-D_1=a-t<0\), the latter because \(t>1/3\). The \(Q\) row is attainable directly by \(g=1,\ U=0,\ V=1-t\) in (3). Its revenue ratio at (10) is exactly \(1+\tau/(3-2\tau)\), by either the optimizing equations or the cubic identity \(1-3\tau+\tau^3=0\). Therefore no looseness in (6) affects the extremum.

If all four probabilities are positive, moving the type 3 mass to type 2 would preserve \(Q\)'s numerator. To attain the relaxed optimum, equality in (6) would require, for the shifted distribution, equality of both \(D_1\) and \(D_3\) to \(D_2\) (each weight in their cancelling combination is strictly positive). Moving that mass *back* strictly increases \(D_3\) by \(L\) times its mass, so the original ratio is strictly lower. The other canonical rows are strictly below (1) already. Full-support distributions can nonetheless approach (10) by assigning an arbitrarily small positive probability to type 3 and renormalizing; the finite maximum formulas in §§1–3 make the revenues continuous there.
