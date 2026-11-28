# Sharp atomic price of anarchy for two parallel links with quadratic latencies

Consider finitely many players of positive weights who may each choose either of two resources. On resource \(i\), a load \(x\) incurs latency \(\ell_i(x)\), and the contribution of that resource to total weighted latency is \(x\ell_i(x)\). The comparison is between an arbitrary **pure** Nash equilibrium and a minimum-total-latency allocation of the same players. We measure the worst ratio over players, weights and the two latency functions, excluding the vacuous zero-cost denominator. The sharp constants do not concern mixed or correlated equilibria, restricted access, or more general networks.

**Theorem.** If both latencies are arbitrary polynomials of degree at most two with nonnegative coefficients, the exact worst ratio is
\[
 \boxed{\frac{a_\star^2+(a_\star-1)^3}
              {1+a_\star^2(a_\star-1)^3}}
 \quad\in (1.853788441,\ 1.853788442),
\tag{1}
\]
where \(a_\star\) is the unique root in \((1,3/2)\) of
\[
 2a\bigl[1-(a-1)^6\bigr]+3(a-1)^2(1-a^4)=0 .
\tag{2}
\]
It is attained with pure quadratic latencies and two differently weighted players. With arbitrary nonnegative affine latencies the exact worst ratio is \(4/3\).

We use a general reduction on two resources and six small rational Bernstein covering checks for the mixed-degree cases. The bounds for the two same-degree quadratic boxes, and isolation of (1)–(2), are also exact. Run the adjacent file with ordinary Python 3:

    python3 verify_factor_two_link_quadratic_poa.py

## 1. Models already known and the fixed-resource scope

[Aland, Dumrauf, Gairing, Monien and Schoppmann](https://doi.org/10.1137/090748986) find the sharp polynomial price of anarchy in general weighted congestion games; [Bhawalkar, Gairing and Roughgarden](https://theory.stanford.edu/~tim/papers/wcg.pdf) and [Bilò and Vinci](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2017.17) study when that unrestricted extremum is retained by singleton strategies. Their bounds allow the number of resources to vary; the extremum for exactly two resources is a different optimization. [Gairing, Lücking, Mavronicolas and Monien](https://intranet.csc.liv.ac.uk/~gairing/publications/2006-tcs_polynomial.pdf) treat polynomial social cost with identical links, not the heterogeneous two-link class above. [van den Bosse, Uetz and Walter](https://arxiv.org/abs/2203.01740) focus on two players and permit general strategies, again a different restriction. [Kleer, *Price of anarchy for parallel link networks with generalized mean objective*](https://doi.org/10.1007/s00291-022-00696-7) gives general weighted atomic parallel-link bounds. The standard nonatomic polynomial constant is found in [Roughgarden](https://timroughgarden.org/papers/indep.pdf). In particular, the identical number \(4/3\) is already classical for the **nonatomic** affine model; it does not by itself bound weighted atomic two-link equilibria with unequal occupied latencies.

## 2. Compression and an exact reduction to monomial pairs

A general preliminary observation is useful for any number \(m\) of resources and any nondecreasing latencies. Fix one pure equilibrium and one social optimum. Group players by their ordered pair (resource used at equilibrium, resource used at the optimum), and replace each nonempty group by one player of its total weight. The two original load patterns are still feasible and have unchanged social costs. The prescribed equilibrium is a pure equilibrium in the reduced game: every deviation of a merged player has the same originating latency and a weakly greater destination latency than a deviation by any of its members, by monotonicity. If access is restricted, use the intersection of the original players' access sets for the merged player; both prescribed resources still belong to that set. Any assignment of the merged players lifts to a legal original assignment, so the preserved optimum is still optimal. Thus an arbitrary ratio between a pure equilibrium and optimum of a load-dependent social cost is represented with at most \(m^2\) players. This does not require that merging preserve mixed equilibria.

For two resources normalize total weight to one (replace \(\ell_i(z)\) by \(\ell_i(Wz)\), where \(W\) was total weight). Let \(x\) be the equilibrium load on the link with greater current latency, \(y=1-x\) the other load, and \(u\) any comparison load on the first link. If \(x=0\), every used link has minimum current latency, so the equilibrium is also a Wardrop flow. We handle this case with the nonatomic bound below. If the maximum current latency is zero, every equilibrium contribution is zero. Otherwise scale both resource latencies to make the first link's current latency one. Let \(w>0\) be the smallest weight of a player on the first link. The conditions relevant to this prescribed equilibrium are precisely
\[
                   \ell_1(x)=1,\qquad
                   \ell_2(y)\le1,\qquad
                   \ell_2(y+w)\ge1.
\tag{3}
\]
Indeed, high-link players have weights at least \(w\) and use the same destination; low-link players cannot improve by joining a resource whose current latency is already at least theirs.

The constraint \(\ell_1(x)=1\), \(x>0\), normalizes the nonnegative coefficients of \(\ell_1\) to a simplex, whose extreme points give \(\ell_1(z)=(z/x)^r\). For the other link put \(d_j=b_j(y+w)^j\), where \(b_j\) are its nonnegative coefficients, and \(\kappa_j=(y/(y+w))^j\) with \(\kappa_0=1\). The other conditions in (3) become
\[
             d_j\ge0,\qquad \sum_j d_j\ge1,\qquad
             \sum_j\kappa_j d_j\le1.
\]
If \(y>0\), this is a compact polytope. Two tight inequalities force nonzero coordinates to have \(\kappa_j=1\), and thus only \(j=0\) can appear. If there is just one tight inequality and two positive coordinates, one can perturb those coordinates in opposite weighted directions, so the point is not a vertex. The vertices therefore are single-coordinate points with \(d_j=1\) or \(d_j=1/\kappa_j\). These correspond respectively to \(\ell_2(z)=(z/(y+w))^s\) and \(\ell_2(z)=(z/y)^s\). At the latter endpoints the equilibrium has equal current costs, hence it is a Wardrop flow. If \(y=0\), scale the vector \(d\) down to \(\sum d_j=1\), and use a convex combination of the former endpoints. The removed nonnegative coefficients cannot worsen a lower bound on comparison cost because the second link has zero equilibrium load.

The inequality \(C_{\rm eq}\le R C_{\rm cmp}\) is linear in all the coefficients for these fixed loads. Thus it suffices to prove it for the Wardrop cases and, for each degree pair \(r,s\), at the monomial endpoints with comparison-cost function
\[
 C(u)=\frac{u^{r+1}}{x^r}+
                \frac{(1-u)^{s+1}}{(y+w)^s}.
\tag{4}
\]
For each such endpoint the comparison load belongs to
\[
 J(x,w)=[x,1]\ \cup\ [0,y]\ \cup\
 \begin{cases}
 [w,1-w],&2w\le x,\\
 \varnothing,&2w>x.
 \end{cases}
\tag{5}
\]
The three intervals cover the cases where none, all, or some but not all of the original first-link players leave. In the third case both first-link subgroups contain at least one weight \(w\); the total of the second-link players is \(y\). Conversely every \(u\) in these intervals can be realized, if one is free to choose the weight list, with at most two original players on each side. To see this in the partial case, split \(x\) into a staying group of weight in \([w,x-w]\) and the remaining leaving group, and split \(y\) as needed; the required sum of weights on the first link runs precisely over \([w,1-w]\). The no-move and all-move cases need only one original first-link player. The original minimum first-link weight need not be exactly \(w\) in these witnesses; being at least \(w\) ensures (3) for the endpoint latencies. This is an exact reduction to scalar load optimization for every degree, not only an upper bound.

For completeness, the Wardrop bound at degrees at most one and two respectively is
\[
  \frac{1}{1-\beta_d},\qquad
  \beta_1=\frac14,\quad \beta_2=\frac{2}{3\sqrt3}.
\tag{6}
\]
Indeed a Wardrop assignment minimizes the linearized cost at its current latencies; for each monomial use \(v x^j-v^{j+1}\le\beta_j x^{j+1}\), which reduces to maximizing \(t-t^{j+1}\) for \(t\ge0\). The constant term has \(\beta_0=0\), and \(\beta_2>\beta_1\). Summing over resource monomials gives (6) even when the comparison set of feasible loads is discrete. For general degree \(d\), the monomial constants are nondecreasing with degree, because the maximum of \(t-t^{j+1}\) occurs on \([0,1]\) and the expression increases there with \(j\). Conversely the two-link nonatomic bound can be witnessed by atomic instances: for \(\ell_1(z)=z^d,\ell_2(z)=1\), use two weights \(z_\star\) and \(1-z_\star\) where \(z_\star=(d+1)^{-1/d}\); the all-first assignment is a Nash equilibrium, and the optimal continuous load \(z_\star\) on the first link is feasible to the atomic optimum.

When \(r=0\) or \(s=0\), (4) costs at most (6) in the appropriate degree. For \(s=0\) the current latencies are equal. For \(r=0<s\), put \(L=y+w\le1\). In the variable-link load \(z\), the equilibrium cost is \(y(y/L)^s+1-y\le1\); the unrestricted continuous comparison minimum of \(z^{s+1}/L^s+1-z\) is \(1-\beta_s L\ge1-\beta_s\). Where both monomials are constant the ratio is one.

## 3. Same-degree affine case

By multiplying all latencies by a scalar write the two pure linear latencies as \(az,z\), \(a>0\). With the higher latency on the first link, put \(K=1+a\), \(x_0=1/K\), and \(\delta=Kx-1\ge0\). The first-link players must all have weight at least \(\delta\). An improving comparison has \(u<x\), because \(C(z)=az^2+(1-z)^2\) is nondecreasing for \(z\ge x\ge x_0\). This sends at least one first-link player to the second, so \(u\le1-\delta\). The ideal or relaxed comparison then gives the ratio bound
\[
 \frac{a+\delta^2}{a+(K\delta-a)_+^2}.
\tag{7}
\]
If \(K\delta\le a\), then \(3\delta^2\le3a^2/K^2<a\). Otherwise
\[
 a+4(K\delta-a)^2-3\delta^2
 =(4K^2-3)\left(\delta-\frac{4aK}{4K^2-3}\right)^2
       +\frac{a(2a-1)^2}{4K^2-3}\ \ge0 .
\]
Thus (7) is at most \(4/3\). The other degree pairs are covered by (6) and the constant case. For a sharp example of the homogeneous linear case, use \(\ell_1(z)=z/2\), \(\ell_2(z)=z\) and two players each of weight \(1/2\); both on link 1 is an equilibrium and a split is optimal.

## 4. Mixed positive degrees and the quadratic multi-player high link

For mixed pairs \((r,s)=(1,2),(2,1)\), it suffices to prove \(9 C(u)-5 C(x)\ge0\), since \(9/5<\) (1). Multiply by \(x^r (y+w)^s>0\). The resulting polynomial is
\[
 Q=9\{u^{r+1}(y+w)^s+(1-u)^{s+1}x^r\}
       -5\{x^{r+1}(y+w)^s+y^{s+1}x^r\}.
\tag{8}
\]
For \(x,v,t\in[0,1]\) the charts to check, in order, are
\[
 (w,u)=(xv,x+yt),\qquad (xv,yt),\qquad
          (xv/2,\ w+(1-2w)t).
\]
They cover exactly the intervals in (5), with harmless closed degenerations. All six boxes are proved using Bernstein coefficients. For an ordinary tensor monomial coefficient \(a_{\bf k}\), its contribution to Bernstein coefficient \({\bf i}\) of bidegree or multidegree \({\bf n}\) is
\(a_{\bf k}\prod_j \binom{i_j}{k_j}/\binom{n_j}{k_j}\) when \({\bf k}\le{\bf i}\). The Bernstein basis is nonnegative on the box. When a coefficient is negative, bisect a coordinate cyclically and use the exact de Casteljau half-split to transform the coefficients. For the three charts respectively, the certified terminal box counts are \(1,16,15\) for \((1,2)\), and \(1,13,14\) for \((2,1)\), with maximum depth six in each set. The checker uses fractions and covers the entire closed input boxes, not a discrete sample.

For the same-degree quadratic case, set \(\ell_1(z)=(az)^2,\ \ell_2(z)=z^2\); \(K,\delta,x_0\) are as above. Write
\[
       P_a(d)=a^2+3ad^2+(a-1)d^3 .
\]
Then \(K^2 C(u)=P_a(Ku-1)\), and \(P_a(0)=a^2\) is its minimum over admissible \(u\). Suppose that at least two players occupy the higher-latency link, or that a positive gap allows two there. In particular
\[
                 0\le\delta\le \min\{a,\,1/(2a+1)\},
\tag{9}
\]
since \(\delta\le x/2=(1+\delta)/(2K)\) and \(x\le1\). An improving comparison sends at least one player of weight \(\delta\) or larger to the second link, hence \(u\le1-\delta\).

If \(K\delta\le a\) and \(a\le1\), the ideal lower bound gives ratio at most \(1+3a/K^2\le7/4\). If \(a\ge1\), then \(\delta\le1/3\) and the ratio is at most \(1+10/(27a)<9/5\), even without imposing \(K\delta\le a\). The remaining region has \(h=K\delta-a>0\) and \(a<1/\sqrt2<71/100\); the comparison has \(Ku-1\le-h<0\). The ratio is at most \(9/5\) once
\[
    9P_a(-h)-5P_a(\delta)
       = 4a^2+27a h^2+9(1-a)h^3
                -15a\delta^2+5(1-a)\delta^3>0 .
\tag{10}
\]
To certify precisely the region allowed by (9), if \(0<a\le1/2\), use
\(\delta=a(1+at)/K\), \(h=a^2 t\) with \(0\le t\le1\), and multiply (10) by \(K^3/a^2\). If \(1/2\le a\le 1/\sqrt2\), put \(k=1+2a\), set
\[
         \delta=\frac{ak+(1-2a^2)t}{Kk},\qquad
         h=\frac{(1-2a^2)t}{k},
\]
and multiply (10) by \(K^3k^3\). The two resulting polynomials have minimum Bernstein coefficient exactly \(3/8\) and \(247801283181/2000000000000\), respectively, on the closed boxes \([0,1/2]\times[0,1]\) and \([1/2,71/100]\times[0,1]\). The second box is deliberately slightly enlarged; the original comparison only needs \(a<1/\sqrt2\). The positive coefficients prove (10) on the required region. Together with the constant/linear bounds this excludes all of these alternatives at the claimed extremum.

## 5. One player on the higher-latency quadratic link

If this link has just one player of weight \(x\), (3) for the homogeneous quadratic game gives \(ax\le1\) and \(x\ge x_0=1/(1+a)\). An improving comparison must send this player to the other link, hence it has \(u\le 1-x\). Its relaxed minimum is attained at \(u=\min(x_0,1-x)\).

If \(a\le1\), then \(x\ge x_0\ge1/2\). Also \(1-x\le x_0\); the ratio of the equilibrium cost to the relaxed comparison at \(u=1-x\) is at most one, since
\[
 \frac{a^2 x^3+(1-x)^3}{a^2(1-x)^3+x^3}\le1 .
\]
If \(a>1\), the upper ratio increases with \(x\) on the allowed \([x_0,1/a]\): while \(1-x\ge x_0\) its denominator is the ideal lower bound and its numerator increases. When \(1-x<x_0\) one has \(x>1/2\), and the displayed ratio is the strictly increasing function \((a^2 b+1)/(a^2+b)\) of \(b=(x/(1-x))^3\). This proves that the largest relaxed ratio occurs at \(x=1/a\).

Let \(\varphi=(1+\sqrt5)/2\). For \(a\ge\varphi\), the comparison at \(x=1/a\) is ideally balanced; the ratio is
\[
    (1+v)^2\{v+(1-v)^3\}=1+3v^3+v^4-v^5,\qquad v=1/a.
\]
This strictly increases with \(v\in(0,1/\varphi]\), so it is greatest at \(a=\varphi\). For \(1<a\le\varphi\), the optimum comparison at \(x=1/a\) is the swap \(u=1-x\), and the ratio equals \(\big(a^2+(a-1)^3\big)/\big(1+a^2(a-1)^3\big)\). Its derivative numerator is (2). It changes sign once: the positive ratio \(2a/(a^4-1)\) decreases strictly from infinity, and \(3(a-1)^2/(1-(a-1)^6)\) increases strictly on \((1,\varphi]\). They cross before \(3/2<\varphi\), because (2) is negative at \(3/2\). Thus the unique maximum is (1), greater than its value \(76/41>9/5\) at \(3/2\), and also greater than the best balanced-case value at \(\varphi\). Bisection and rational arithmetic in the checker isolate the constant in the interval stated.

Finally take the weights \(1/a_\star\) and \(1-1/a_\star\), with the former player alone on link 1 and latter alone on link 2. The first player's present latency is 1 and its latency after a deviation would also be 1; the second has no improving departure. Swapping the two players realizes \(u=1-1/a_\star\), which equals the lower relaxed optimum; it is therefore an actual optimum. This proves attainment, not just an asymptotic lower bound. In fact equality for degree-at-most-two latencies requires, up to relabeling and normalization, these two pure quadratic functions, the original first-link player of weight \(1/a_\star\) alone, and total weight \(1-1/a_\star\) on the other link (which may be split among any number of players). To see this, equality in the coefficient reduction forces every positive vertex contribution into the sole maximizing case of this section: other cases are at most \(9/5\). The high-link coefficient simplex must be at its degree-two extreme, and the low-link vector must be at the degree-two upper endpoint; here \(y>0\), so there is no discarded low-cost ray. The strict scalar comparisons fix \(a,x,u\). Any splitting of the lower weight gives a witness by moving all of it to the first link while moving the single heavy player to the other.
