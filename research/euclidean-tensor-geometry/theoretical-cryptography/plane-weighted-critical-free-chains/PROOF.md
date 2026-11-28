# Critical free chains for weighted finite ideals on the plane

## 1. Classification and inverse statement

Let \(I_1,\ldots,I_s\subset\mathbb Q[x,y]\) be nonzero ideals given by finite polynomial lists, each with no common nonconstant divisor. Assume some \(I_i\) is proper. The union \(Z\) of their supports is a finite, nonempty set of closed points on \(\mathbb A^2_{\mathbb Q}\). At \(P\in Z\) write
\[
 K_P=\kappa(P),\qquad
 \mathbf v_P=(\operatorname{ord}_P I_1,\ldots,\operatorname{ord}_P I_s).
\]
Zero entries are allowed, but \(\mathbf v_P\ne0\). For a divisorial valuation \(E\) over the plane, write \(a_E\) for its discrepancy (the coefficient of the relative canonical divisor, not its log discrepancy), and \(\mathbf N_E=(\operatorname{ord}_E I_i)_i\).

There is a positive integer \(r_P\) intrinsic to the local collection at \(P\). Over every geometric point above \(P\), the points occurring in a principalization, including the original point, at which the entire weak-transform multiplicity vector remains \(\mathbf v_P\) form a single free chain of length \(r_P\). In particular each succeeding point is proximate only to its immediate predecessor. The successive exceptional divisors have
\[
                    (a_E,\mathbf N_E)=(h,h\mathbf v_P)
                    \qquad(1\le h\le r_P).                      \tag{1}
\]
For each \(h\), the conjugate divisors over \(P\) form one orbit and their field of constants is \(K_P\). Other valuations over \(P\) cannot compute the local canonical threshold at any strictly positive weight vector.

For every \(\mathbf w\in\mathbb R_{>0}^s\), define the canonical threshold of the formal weighted tuple using exceptional valuations and weighted orders \(\langle\mathbf w,\mathbf N_E\rangle\); for integer \(\mathbf w\) this is the threshold of the actual ideal \(\prod_i I_i^{w_i}\). The exact formula and equality set are
\[
 M(\mathbf w)=\max_{P\in Z}\langle\mathbf w,\mathbf v_P\rangle,\qquad
 \alpha(\mathbf w)=M(\mathbf w)^{-1},\qquad
 J_*(\mathbf w)=\{(P,h):\langle\mathbf w,\mathbf v_P\rangle=M(\mathbf w),\ 
                                        1\le h\le r_P\}.        \tag{2}
\]
Thus the entire positive-weight fan is determined by the finite support function of the proper-point multiplicity vectors. The orbit count is the sum of \(r_P\) at the maximizing points, with duplicate vectors retaining all their points. The restriction to strictly positive weights is important to the assertion that the equality chain preserves *every* coordinate.

**Inverse.** Every finite nonempty list of triples \((K_P,\mathbf v_P,r_P)\), where \(K_P\) is a number field, \(\mathbf v_P\in\mathbb Z_{\ge0}^s\setminus\{0\}\) and \(r_P\ge1\), is realized by ideals in the plane with exactly two nonzero integer-polynomial entries per list and no common nonconstant factor. The given points are their entire support over \(\mathbb Q\). This assertion concerns only the fields, multiplicities and chains; imposing a bound on the degrees is a different problem.

**Degree bound.** If every chosen generator of \(I_i\) has total degree at most \(D_i\), then all these local interfaces, including the ones which never maximize on the positive-weight fan, obey
\[
              \sum_{P\in Z}[K_P:\mathbb Q]\,
                    r_P\,v_{P,i}v_{P,j}\ \le\ D_iD_j
                    \qquad(1\le i,j\le s).                      \tag{3}
\]
There are two-generator examples attaining equality simultaneously in every entry of (3), even with one rational point and its chain length tending to infinity.

For the integer-weight polynomial-gcd setting of the preceding notes, (2) specifies the scalar tail exponent, the logarithmic power, and the critical labels without computing any smaller-multiplicity parts of a principalization. The block-mass law uses the columns \(\mathbf v_P/M(\mathbf w)\) repeated \(r_P\) times. Thus the limiting gcd-log vector is the pushforward of a Dirichlet law indexed by **maximal proper points** with parameters \(r_P\), even though the underlying prime labels are indexed by all the separate exceptional divisors in their chains. This is a geometric corollary, not a new probabilistic proof.

## 2. Proximity and the equality case

Work first over \(\overline{\mathbb Q}\) and choose a simultaneous principalization by point blow-ups above the supports. The same construction may be made over \(\mathbb Q\) by blowing up closed points, or their disjoint collections. Blowing up a rational closed point means blowing up its entire geometric orbit. Each list becomes invertible because the product does. Let \(Q\) run through the points blown up, and let \(b_i(Q)\ge0\) be the order of the weak transform of \(I_i\) at \(Q\), after discarding all already acquired exceptional factors. Let \(E_Q^*\) be the full pullback of its exceptional curve to the final smooth surface. Then
\[
             D_i=\sum_Qb_i(Q)E_Q^*,\qquad
             K_{Y/\mathbb A^2}=\sum_Q E_Q^*,\qquad
             I_i\mathcal O_Y=\mathcal O_Y(-D_i).
\]
These follow directly by factoring the exceptional equation at each blow-up. In particular \(\mathbf b(Q)=(b_i(Q))_i\) agrees with \(\mathbf v_P\) at a geometric proper point of \(P\). The symbols \(D_i\) for divisors in this paragraph are independent of the degree bounds in (3).

Say \(Q\succ Q'\) if the center \(Q\) lies on the then strict exceptional curve of \(Q'\) (proximity). The strict transform of \(E_{Q'}\) on the final model is \(E_{Q'}^*-\sum_{Q\succ Q'}E_Q^*\). Total exceptional transforms intersect by \(E_Q^*\cdot E_{Q'}^*=-1\) for \(Q=Q'\) and zero otherwise, by the projection formula at every blow-up. Since the generators of \(I_i\) generate its invertible pullback, the restriction of this bundle to each proper exceptional curve is generated by sections and has nonnegative degree. Thus
\[
                     b_i(Q')\ \ge\ \sum_{Q\succ Q'} b_i(Q).      \tag{4}
\]
This is the classical proximity inequality. Working geometrically avoids having to carry residue field degree factors in (4).

Every immediate predecessor in the infinitely-near chain for \(Q\) is one of its proximity parents. Consequently all \(\mathbf b(Q)\) are componentwise bounded by the multiplicity vector at their original geometric point. If \(\mathbf b(Q)\) is equal to that original vector \(\mathbf v\), every point of that predecessor chain has the same vector. At a point with vector \(\mathbf v\ne0\), choose any coordinate \(i\) with \(v_i>0\). Inequality (4) forbids two distinct proximate successors of that point both with vector \(\mathbf v\), since in this coordinate the sum would be at least \(2v_i\). Therefore all points in the plateau are initially in one predecessor chain. If a noninitial plateau point were also proximate to a nonimmediate ancestor \(Q'\), then both it and the next point on the chain after \(Q'\) would be distinct plateau points proximate to \(Q'\), a contradiction. This proves the chain is free. Once a point has lower vector in any coordinate it can never rejoin its original plateau.

The discrepancy and orders of the new exceptional valuation at \(Q\) satisfy the exact recursions
\[
 a_Q=1+\sum_{Q\succ Q'}a_{Q'},\qquad
 \mathbf N_Q=\mathbf b(Q)+\sum_{Q\succ Q'}\mathbf N_{Q'}.
\]
For fixed positive weights and a local bound \(M_P=\langle\mathbf w,\mathbf v_P\rangle>0\), define the defect \(c_Q=a_Q-\langle\mathbf w,\mathbf N_Q\rangle/M_P\). It is
\[
                 c_Q=1-\langle\mathbf w,\mathbf b(Q)\rangle/M_P
                           +\sum_{Q\succ Q'}c_{Q'}.             \tag{5}
\]
All summands are nonnegative. Strict positivity of the weights implies a zero first term precisely on the full-vector plateau. On the entire free plateau the defect is zero (from the initial zero defect and the single predecessor), giving (1). Off the plateau the first term is positive. On any further sequence over the smooth log model the ideal is already invertible, and blowing up any point adds strictly positive discrepancy beyond the pullback of the effective defect divisor. Thus no extra exceptional valuation with positive weighted order can attain equality. This proves the local threshold and makes the list of equality valuations intrinsic; the number \(r_P\) can equivalently be read from that list at a single positive weight (and in fact works at every such weight). Taking the largest \(M_P\) proves (2).

For the arithmetic descent, fix a geometric point over \(P\). The stabilizer of that point fixes each position along its unique plateau chain. Conversely a Galois automorphism stabilizing one of these valuations stabilizes its image point on the original plane. The stabilizers are therefore equal. Equivalently, each new geometric center over that point descends to a \(K_P\)-rational point, since it is the unique point at that step of the chain; its exceptional fiber is a projective line over \(K_P\). Subsequent strict transforms retain its function field. Each orbit at position \(h\) has constant field \(K_P\) as asserted.

## 3. Explicit realization by two polynomials

Index the requested points by \(P\). Choose monic irreducible \(f_P(y)\in\mathbb Q[y]\) with \(\mathbb Q[y]/(f_P)\simeq K_P\), pairwise different even if some fields coincide. The primitive element theorem provides such polynomials and integer translates of a primitive generator give infinitely many distinct choices (the trace changes with the translate). Put \(P=(x,f_P(y))\).

For a fixed \(i\) only use those \(P\) with \(v_{P,i}>0\), and set
\[
 F_i(y)=\prod_{P:v_{P,i}>0}f_P(y)^{r_Pv_{P,i}}.
\]
For each such \(P\) choose \(c_{i,P}(y)\in\mathbb Q[y]\) with residue 1 modulo \(f_P^{r_Pv_{P,i}}\) and residue 0 modulo each other factor power of \(F_i\); these exist by the polynomial Chinese remainder theorem. Define
\[
                    H_i(x,y)=\sum_{P:v_{P,i}>0}c_{i,P}(y)\,x^{v_{P,i}}.
\]
If the product is empty, use the two constants \(1,2\) for this list. Otherwise \(F_i,H_i\) are nonzero and have no common irreducible factor: any candidate factor is \(f_P\), but \(H_i\bmod f_P=x^{v_{P,i}}\ne0\). Clearing the two denominators makes them integer polynomials without altering the ideal over \(\mathbb Q\).

The supports are exactly as prescribed. On \(F_i=0\), equation \(H_i=0\) forces \(x=0\); for \(v_{P,i}=0\) the ideal is the unit ideal near that \(P\). At an active \(P\) the local ideal is precisely
\[
              (x^{v_{P,i}},\, f_P(y)^{r_Pv_{P,i}}).
\]
Indeed the remaining factors of \(F_i\) are units there, and the chosen congruence for \(H_i\) holds modulo that power. Over a geometric point \((0,\theta)\), \(t=f_P(y)\) is a regular parameter along with \(x\) because \(f'_P(\theta)\ne0\). Simultaneously for all \(i\) the local models have the form \((x^m,t^{rm})\) in these two parameters, with \(r=r_P\), \(m=v_{P,i}\).

For \(m>0\), one blow-up gives in the \(t\)-chart \(x=t u\) the weak ideal \((u^m,t^{(r-1)m})\); in the other chart it is a unit. For \(r>1\) the only remaining base point is \(u=t=0\). It is a free point: the strict transform of any previous exceptional curve is outside the chosen chart at this center, since the continued center follows the \(x=0\) direction transverse to the old \(t=0\) divisor. Repeat with \(u\) in place of \(x\). At \(r=1\) the next blow-up resolves the remaining \((u^m,t^m)\) and has no further base point. This gives exactly \(r_P\) centers including the original point, at each with weak-transform order \(m\) for the \(i\)-th ideal; groups of order zero stay units. The pointwise classification is thus realized for every listed point with no extras.

## 4. Mixed Bézout bound and simultaneous sharpness

Use the chosen polynomial lists and a fixed finite simultaneous principalization. For each \(i\) we may choose a general rational linear combination of its generators whose strict transform has multiplicity \(b_i(Q)\) at every \(Q\) in that model. Indeed before taking a linear combination, every pulled-back generator is divisible by its ideal's prescribed exceptional factors. Along each exceptional component the condition that the combination has larger order than the ideal is a proper linear condition on the coefficients, since at least one generator realizes the ideal order there. Avoid all these finitely many conditions. The strict-transform multiplicities at all centers are recovered by subtracting, from a divisor's order of the general member, the orders at its already introduced proximity parents, as in the exceptional coefficient recursion used in (5). This remains true for centers where the order is zero. One may make two such choices from the same list when \(i=j\).

In comparing \(i,j\), choose a good member \(f\) for the first list (if it is a constant all relevant products are zero). Then choose a good member \(g\) for the second list also avoiding all the irreducible factors of \(f\) over \(\overline{\mathbb Q}\). There are only finitely many, and each avoidance condition is a proper linear condition since the second list has no common nonconstant divisor. The rational coefficient space is not covered by finitely many such proper subspaces, even when the subspaces are written over \(\overline{\mathbb Q}\). There are no common components of the projective closures: their homogenizations at their respective actual degrees do not acquire the line at infinity, and any other common projective component would restrict nontrivially to the affine chart.

For a blow-up of a smooth point \(Q\), the local intersection number of these two curves is at least the product of their multiplicities there plus the contributions of their strict transforms at any selected points on the exceptional curve. This is the elementary intersection form of Noether's formula: the total transforms are strict transforms plus the respective multiplicities times the exceptional curve, and \(E_Q^2=-1\); equivalently the full equality sums over all strict-transform intersections over \(Q\). Iterating and discarding nonnegative terms shows that the global Bézout intersection number bounds \(\sum_Q b_i(Q)b_j(Q)\). Retain only the plateau centers. For a rational closed point \(P\), there are exactly \([K_P:\mathbb Q]\) geometric roots, each with \(r_P\) centers of multiplicities \(v_{P,i},v_{P,j}\). This proves (3). In particular, multiplying by \(w_iw_j\) and summing gives
\[
 \sum_{\langle\mathbf w,\mathbf v_P\rangle=M(\mathbf w)}
          [K_P:\mathbb Q]r_P
       \ \le\ \frac{(\sum_iw_iD_i)^2}{M(\mathbf w)^2}.
\]
The count on the left is geometric, whereas the tail logarithmic exponent uses the number of rational orbits minus one.

For equality at arbitrary chain lengths along a square sequence, take \(d\ge1\) and
\[
                       f=y-x^d,\qquad g=y-x^d+y^d.
\]
Their only affine meeting is at the origin, and they have no meeting at infinity: the leading homogeneous equations there force \(x=y=0\). At the origin let \(s=f\); then \(x,s\) are regular parameters and \(g\equiv x^{d^2}\pmod s\). The two-generator ideals \(I_i=(f^{v_i},g^{v_i})\) have precisely the same exceptional orders as \((s^{v_i},x^{d^2v_i})\). To see this directly for any divisorial valuation, \(\min(v_E(f),v_E(g))=\min(v_E(s),d^2v_E(x))\), since the difference \(g-x^{d^2}\) belongs to \((s)\) and the minimum on two lists generating the same ideal is equal. Orders of the powers multiply by \(v_i\). Alternatively their weak transforms have the same multiplicity chain as in §3, determined by the two smooth curves' order-\(d^2\) contact. There is a single chain of length \(d^2\), and \(D_i=dv_i\), so the left and right of (3) both equal \(d^2v_iv_j\). Coordinates with \(v_i=0\) may use unit lists, retaining equality.

The geometry here relies on the surface proximity inequalities. In higher dimension, an exceptional blow-up center has variable codimension and no identical point-cluster recursion is asserted. The statement also does not identify log canonical thresholds with reciprocal ordinary multiplicity.
