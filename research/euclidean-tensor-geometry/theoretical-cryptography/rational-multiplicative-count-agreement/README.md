# Exact agreement of rational functions with multiplicative counts on product sets

This note studies a limited representation question. Two finite sets of distinct positive real numbers carry arbitrary positive weights, and the desired value at the product of one element from each set is the product of their weights. How often can a bounded-degree rational function of the product agree exactly? Applications here are to pure point-count identities on products of primes. The results do not rule out other ways to evaluate a count from the full input integer.

**Theorem.** Let \(P,Q\subset(0,\infty)\), with sizes \(m,n\). Give them positive weights \(a_p,b_q\), respectively, not required to agree when a number belongs to both sets. Let \(R=A/B\) be a nonzero real rational function in reduced form with numerator and denominator degrees at most \(D\), where \(D\ge1\). Count only pairs for which \(R(pq)\) is defined. If \(R\) is not a Laurent monomial, then
\[
\#\{(p,q)\in P\times Q:R(pq)=a_p b_q\}
\ \ll\ D^{2/3}(mn)^{2/3}+(D+1)(m+n),
\tag{1}
\]
with an absolute constant independent of all coefficients and of the sets. Thus for \(m,n\asymp K\), the match fraction tends to zero if \(D=o(K)\). This is valid for functions chosen separately for each finite input set.

If \(R(z)=c z^j\) for \(c\ne0\) and integral \(j\), then the number of matches is instead exactly
\[
\sum_{u>0} \#\{p:a_p/p^j=u\}\#\{q:b_q/q^j=c/u\}.
\tag{2}
\]
Only the finitely many \(u\) occurring among the left-hand normalized weights are used; for \(c<0\) the answer is zero. Thus concentration at an atom is the precise remaining exception. For example, the relative match frequency is bounded by the largest atom frequency on either side.

The power \(K^{4/3}\) in (1) cannot be improved for unrestricted real labels, already for \(R(z)=z+1\) and disjoint positive sets \(P,Q\) of comparable sizes. This sharpness statement does **not** concern sets of primes.

## Proof of the nonmonomial estimate

For unequal positive \(s,t\), the rational functions \(R(sx)\) and \(R(tx)\) cannot be proportional. If they were, the finite set of nonzero finite zeros and poles of \(R\) would be invariant under multiplication by \(s/t\), which has infinite orbits on nonzero complex numbers. Thus there would be no such zeros or poles, and factoring over \(\mathbb C\) would give \(R(z)=cz^j\). As a result, for fixed nonzero \(d\), the equation \(R(sx)=dR(tx)\), away from both sets of poles, has at most \(2D\) solutions: clearing denominators gives a nonzero polynomial of that degree or less.

Use as points \((q,b_q)\) in the real plane and as curves the graphs
\[
\mathcal C_p:\qquad y=R(px)/a_p
\]
on the positive axis away from poles. The desired matches are incidences. Two distinct curves meet at at most \(2D\) points, by the preceding argument with \(s,t\) the two left labels. Two distinct points also lie on at most \(2D\) curves: if both are on \(\mathcal C_p\), then \(R(pq)=b_qR(pq')/b_{q'}\), and apply the same ratio argument to the two right labels. All divisions are justified by positive weights. Thus the usual two-degrees-of-freedom incidence method applies. For completeness the degree-dependence in (1) is obtained as follows.

Cut each curve at its at most \(D\) positive poles. On each remaining component, join consecutive incident points by arcs along the graph. These arcs make a drawn multigraph on \(n\) vertices with at least \(I-(D+1)m\) edges, where \(I\) is the number of incidences. Its edge multiplicity is at most \(2D\) by the two-point bound. Separate any tangencies or multiple crossings by arbitrarily local perturbations. Points in the vertex set that lie on a curve are already endpoints of its incident arcs. Along a curve the arc interiors are disjoint since \(x\) is strictly ordered across its incident points. Two curves can contribute at most a constant times the number of their intersection points to crossings in the perturbed drawing: use disjoint disks around their finitely many intersection points, routing through a coincidence disk with at most one crossing per pair of incoming regular branches when the intersection is not a graph vertex, and routing the incident arcs at a shared vertex without interior crossings there. In particular the drawing has \(O(Dm^2)\) crossings, counted by intersecting edge pairs.

Apply the bounded-multiplicity crossing inequality (Székely, Theorem 7): a multigraph with \(v\) vertices, \(e\) edges and maximum multiplicity \(\mu\) has crossing number \(\gg e^3/(\mu v^2)\) when \(e\ge 5\mu v\). In the small-edge case the error contributes \(O(Dn)\); otherwise \(e\ll (D n^2\cdot Dm^2)^{1/3}\). This proves (1). Formula (2) follows simply by division by \((pq)^j\); it is an equality, not an upper estimate.

## Sharpness for real labels

Take an integer \(k\), the \(2k^3\) grid points \((x,y)\) with \(1\le x\le k\), \(1\le y\le2k^2\), and the \(k^3\) lines \(y=ax+b\) for \(1\le a\le k\), \(1\le b\le k^2\). This gives \(k^4\) incidences. Apply \(x'=x+\varepsilon y,\ y'=y+T\) with a positive irrational \(\varepsilon\); distinct grid points now have different positive \(x'\)-coordinates. The transformed lines have positive slopes \(m_a=a/(1+a\varepsilon)\) and intercepts \(d_{a,b}=T+b/(1+a\varepsilon)\) for \(T>0\). Choose \(T\) so that all quotients \(m_a/d_{a,b}\) are distinct. Lines with equal slope and distinct intercept already have distinct quotients; each other pair excludes at most one \(T\).

For \(R(z)=z+1\), each transformed line matches the curve \(y=R(px)/a_p\) on taking \(p=m_a/d_{a,b}\) and \(a_p=1/d_{a,b}\). Each transformed point provides \(q=x'\) and \(b_q=y'\). If needed, scale all horizontal coordinates by a positive real number outside a finite exceptional set: this multiplies the \(q\)'s by that number while dividing all \(p\)'s by it, ensuring \(P\cap Q=\varnothing\). The incidence count is preserved. This proves sharpness at the two comparable cardinalities; adding arbitrary positive labels if needed makes sizes equal.

## A stronger conclusion for polynomial local counts

Suppose now the two sides carry the same local counting rule \(a_p=F(p), b_q=F(q)\), where \(F\in \mathbb R[z]\) is a fixed nonmonomial polynomial positive on the two sets, of degree \(d\). Then for **every** rational function \(R\) as above, including a Laurent monomial, a stronger upper bound is
\[
\#\{(p,q):R(pq)=F(p)F(q)\}\ \le\ (D+d)\min(m,n)+\max(m,n).
\tag{3}
\]
Indeed, for fixed \(p\) the cleared equation is a polynomial in \(q\) of degree at most \(D+d\). It can vanish identically only if \(R(z)=F(p)F(z/p)\) as rational functions. This identity can hold for at most one \(p\): any two such identities would give proportional positive dilates of \(F\), and the dilation argument above would make \(F\) a monomial. Thus there are at most \((D+d)m+n\) matches. Reversing roles gives the other bound, and using the smaller side for the slice gives (3). If \(F(z)=c z^j\) instead, the exact rule \(F(p)F(q)=c^2(pq)^j\) is possible on every pair.

These estimates also apply to a finite list of possible rational expressions by summing the match counts. This permits different expressions for different fixed residue classes of the product, or any other selection among the list, without asserting how a correct branch would be found. For example if \(P,Q\) are disjoint boxes of \(K\) primes and \(F\) is fixed nonmonomial, a list of \(J\) functions with degree \(\le D\) has match density \(O(J(D+d+1)/K)\). This follows even if the expressions or their coefficients are chosen differently on each box. For a fixed number of additional independent factors the same statement follows by freezing those labels and applying the two-factor result to the scaled expression and weights; no growing-factor uniformity is claimed.

As a counting example, a fixed scheme with finite-field counts \(F(p)\) at the allowed primes has \(\#X(\mathbb Z/(pq))=F(p)F(q)\) for distinct primes by the scheme-valued Chinese remainder rule. When \(F\) is nonmonomial, (3) separates ordinary polynomial count on prime fields from exact low-degree rational count on most products in the box. All the arithmetic statements concern the number of exact agreements of expressions. They do not concern discovering the labeling, recovering local data, approximate evaluation, general machine complexity, or nonrational representations.

## Related results

This is a research note. External review is not claimed.

- J. Pach and M. Sharir, [*On the Number of Incidences Between Points and Curves*](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/on-the-number-of-incidences-between-points-and-curves/D82C6E430EE5402A3FE18C724A0C14B1), for the two-degrees-of-freedom incidence theorem. For the explicit degree-dependence we use L. A. Székely, [*Crossing Numbers and Hard Erdős Problems in Discrete Geometry*](https://www.cs.tau.ac.il/~michas/szekely.pdf), Theorems 7 and 8. The method of drawing consecutive incidence edges and the grid construction are classical.
- N. Katz and F. Rodriguez-Villegas, [*Remarks on polynomial count varieties*](https://arxiv.org/abs/2603.07062), and Katz's appendix to [Hausel and Rodriguez-Villegas, *Mixed Hodge polynomials of character varieties*](https://arxiv.org/abs/math/0612668), for polynomial-count terminology and its geometric meaning over finite fields. Those results do not by themselves give one polynomial or rational function for the integer-residue-ring count.
