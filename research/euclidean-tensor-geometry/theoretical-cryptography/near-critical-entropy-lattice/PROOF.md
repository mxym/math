# Stability of near-critical entropy subspaces

Maximizers of entropy per hidden dimension over finite real difference flats form a genuine distributive lattice. We prove a quantitative version which applies to an entire near-maximizing family and the lattice it generates, not just to one square. The proof first bounds every potential element by a rank-pruned sum of intersections, then uses a quantitative obstruction to a three-middle-element diamond. There is also a nearby law that has every conditional independence of the resulting lattice. In a smaller regime this law uses exactly the original alphabet. The two thresholds have genuinely different dependencies on the minimum mass.

## 1. Statement

Let \(p(x)>0\) be a law on a finite \(S\subset\mathbb R^n\), let \(X\) have this law, and let \(\delta=\min_{x\in S}p(x)\). A *difference flat* is the span of a subset of \(S-S\), with zero allowed. Fix a nonzero difference flat \(U\) of dimension \(d\), write \(\pi_L X\) for the affine class modulo \(L\), and use natural logarithms in
\[
 h(L)=H(X\mid\pi_L X),\qquad
 \lambda=\max_{\substack{0\ne L\subseteq U\\L\ {\rm a\ difference\ flat}}}
                        \frac{h(L)}{\dim L},\qquad
 e(L)=\lambda\dim L-h(L).
\]
Assume \(\lambda>0\) and \(\varepsilon\ge0\). A seed family \(\mathcal A\) can be any collection of difference flats \(L\subseteq U\) with \(e(L)\le\varepsilon\), including the collection of all such flats. Adjoin zero to it. Let \(\mathcal L\) be its lattice generated in the ambient vector space under actual intersection and sum, and put \(b=d(d+1)\varepsilon\).

**Theorem.** If \(20b<\lambda\) and \(640b<\delta\), every element of \(\mathcal L\) is an actual difference flat, \(e(L)\le b\) on all of \(\mathcal L\), and \(\mathcal L\) is finite and distributive. There is a finite law \(q\) on the same coarse classes, using compatible block coordinates on the greatest flat, with all lattice conditional independences and
\[
       D(p\Vert q)\le 2db,\qquad
       \|p-q\|_{\mathrm{TV}}\le\sqrt{db},\qquad
       q(S^{\mathrm c})\le 2db.                                  \tag{1}
\]
Here \(q\) can add letters, and the divergence is taken on a common finite domain. If additionally \(2b<\delta^2\), it can be chosen with exactly the original support \(S\). For rational inputs and a supplied list of seeds, compatible block coordinates and the factor tables of \(q\) can be produced in polynomial bit time; there is no requirement to list the ideals or all letters of the enlarged support.

We do not assert that the repaired law makes the generated flats optimal for entropy per rank. At \(\varepsilon=0\) these conclusions are consistent with the exact characteristic-zero theorem. The quantitative statement is about real characteristic-zero geometry, not finite-field diamonds. The small-rank examples below distinguish the orders \(\delta\) for the diamond obstruction and \(\delta^2\) for exact support preserving repair, without a sharp claim on the \(d\) dependence.

## 2. Entropy deficits and honest intersections

For two difference flats \(V,W\subseteq U\), let \(J=V+W\), let \(F=V\cap W\) be their geometric intersection, and put \(F_0=\operatorname{span}((S-S)\cap F)\). Both \(J,F_0\) are actual difference flats. The partitions on \(S\) induced by \(F,F_0\) agree: any difference of two letters in \(F\) is one of the generators of \(F_0\). The joint observed label of \(\pi_V X,\pi_W X\) is thus exactly the \(\pi_{F_0}X\) label, and \(\pi_J X\) is a common function. The entropy chain rule and the dimension identity for genuine subspaces give
\[
 \begin{split}
 e(V)+e(W)-e(J)-e(F_0)
   ={}&\lambda(\dim F-\dim F_0)\\
      &+I_p(\pi_V X;\pi_W X\mid\pi_J X).                         \tag{2}
 \end{split}
\]
The terms on the right are both nonnegative. Therefore a sum, and an honest intersection when it is a flat, cost at most the sum of the two input deficits. If the input deficits sum to less than \(\lambda\), the intersection must indeed be honest, since any dimension loss on the right would cost at least \(\lambda\). We will always apply this check before using a newly constructed space as a difference flat.

Conditional mutual information in (2) also detects missing entries in the label rectangle. If two labels \(a,b\) from the marginal supports in a joint coarse class \(c\) fail to occur together there, their two conditional marginal probabilities are at least \(\delta/p(c)\) each. Under the product of the conditional marginals the missing cell has probability at least \((\delta/p(c))^2\). A law supported off a set of product-law mass \(t\) has relative entropy at least \(-\log(1-t)\ge t\), by restricting and renormalizing the reference law. Multiplying by \(p(c)\), a single missing cell therefore gives conditional mutual information at least \(\delta^2\). This is an order-\(\delta^2\) bound, not the stronger obstruction for a diamond.

## 3. Entropic rigidity of a real diamond

Suppose \(A,B,D\) are distinct actual difference flats with common pairwise geometric intersection \(T\) and common pairwise sum \(J\), where \(T\) is also a difference flat. The three complementary spaces in \(J/T\) are nonzero, and after linear identification of the two coordinate spaces one may represent their quotient labels within each \(J\)-class by \(X_0,Y_0,Y_0-X_0\). Indeed, use two complementary middles as coordinate axes; the third is the graph of a linear isomorphism. The covariance or arithmetic of the original alphabet is not needed for this reduction. Write \(C=\pi_JX\). At least one class must have two distinct values of the vector pair, since the within-\(J\) differences span \(J\). Choose such a class \(c\) and apply the same real linear functional to both vector coordinates so that at least one of their scalar support diameters there is positive. The functional can be chosen because some projected coordinate difference is nonzero. Denote the resulting scalar labels by \(X_1,Y_1,Z_1=Y_1-X_1\).

Suppose first that the support diameter of \(X_1\) in this class is at least that of \(Y_1\). Let \(\mu,\nu\) denote the conditional marginals of \(Y_1,Z_1\) in the class, and let \(\mu_x\) denote the conditional \(Y_1\) law in a row \(X_1=x\). Write
\[
 I_1=I(X_1;Y_1\mid C),\qquad I_2=I(X_1;Z_1\mid C).
\]
These are bounded by the corresponding full quotient conditional mutual informations, by data processing (the affine systems can be chosen separately in each class). Every nonempty row has unconditional weight at least \(\delta\). Its contribution to conditional relative entropy and Pinsker's inequality therefore give
\[
 \|\tau_{-x}\mu-\nu\|_{\mathrm{TV}}
 \le \|\mu-\mu_x\|_{\mathrm{TV}}
       +\|\tau_{-x}\mu_x-\nu\|_{\mathrm{TV}}
 \le \sqrt{I_1/(2\delta)}+\sqrt{I_2/(2\delta)} ,
\]
where \(\tau_a\) translates the scalar variable by \(a\). Choose the two extreme \(x\)'s. The total variation distance between their two translates of \(\mu\) is at least \(1/2\): their support intervals are disjoint, except possibly at a single shared endpoint. In the latter case the two masses there come from different endpoints of \(\mu\), so their minimum is at most \(1/2\). The triangle inequality gives \(1/2\le 2\sqrt{(I_1+I_2)/\delta}\). If instead the \(Y_1\) diameter is larger, interchange the roles of \(X_1,Y_1\), and use \(X_1-Y_1=-Z_1\) in the same argument. It follows that at least one of the three full quotient conditional mutual informations of the diamond is at least \(\delta/32\).

## 4. Bounded generation and the distributive conclusion

Consider the class \(\mathcal B\) of all subspaces expressible as sums of nonempty intersections of seed spaces, with zero also included. This definition is initially geometric. Any finite intersection of seeds equals an intersection of at most \(d+1\) of them: start at \(U\), and whenever the current intersection is larger than the target, add a seed that strictly decreases its dimension. If no strict step is needed, use one chosen seed, which must be \(U\). Compute that short expression with (2); since the total seed deficit is at most \((d+1)\varepsilon\le b<\lambda\), each new intersection is an honest difference flat **before** its deficit is used at the next step. Any sum of such spaces needs at most \(d\) summands by successively increasing rank. Sums of difference flats are always difference flats. A second application of (2) therefore gives \(e(L)\le b\) for every \(L\in\mathcal B\). This construction also shows \(\mathcal B\) is finite, containing all the seeds and closed under sums, even if it is not yet known to be closed under intersection.

We show that on any three members \(V_1,V_2,V_3\) of \(\mathcal B\) the distributive law of intersection over sum cannot fail. Use the following geometric certificate for a failure. For each cyclic order \(i,j,k\), put
\[
 T=(V_1\cap V_2)+(V_1\cap V_3)+(V_2\cap V_3),\qquad
 a_i=V_i\cap(V_j+V_k),\qquad A_i=T+a_i .
\]
For \(x\in a_i\) write \(x=y+z\) with \(y\in V_j,z\in V_k\); then \(y\in a_j,z\in a_k\). Thus \(a_i\subseteq a_j+a_k\), and the pairwise sums of the \(A_i\) agree. Their pairwise intersections are \(T\). Indeed, for \(x\in a_i,y\in a_j\) with \(x-y\in T\), write \(x-y=t_{ij}+t_{ik}+t_{jk}\) in the pairwise intersections. Then \(x-t_{ij}-t_{ik}=y+t_{jk}\) lies in \(V_i\cap V_j\), so \(x\in T\). Also \(V_i\cap T=(V_i\cap V_j)+(V_i\cap V_k)\), since every additional summand in \(V_j\cap V_k\) must itself lie in \(V_i\). Consequently a strict distributive failure for any of the \(V_i\) forces some \(A_i/T\ne0\). All three are then nonzero, because they have pairwise zero intersection and the same pairwise sum. They are a real diamond on that quotient.

Every operation used in this certificate stays within the budget of (2). The three pairwise meets of \(V_i\) are honest with deficit at most \(2b\); \(e(T)\le6b\); the \(a_i\) are honest with \(e(a_i)\le3b\); and \(e(A_i)\le9b\). The pairwise sum and meet of the \(A_i\) are honest by the same argument, and their mutual informations in (2) are each at most \(18b\). The assumptions \(20b<\lambda\), \(640b<\delta\) guarantee the stated honesty checks and \(18b<\delta/32\), contrary to Section 3. Therefore the three-variable distributive law holds for all triples in \(\mathcal B\).

Finally, to intersect two sums of seed intersections, repeatedly distribute the intersection through the first sum and then through the second. Every use of the three-variable law is on members of \(\mathcal B\), namely full sums, their partial sums, and individual intersections. The resulting pairwise intersections of basic terms are themselves intersections of seeds. Hence the result belongs to \(\mathcal B\). The lattice generated by the seeds is exactly \(\mathcal B\), and is distributive with the asserted deficit bound.

## 5. Nearby factorized laws and sparse coordinate extraction

Let \(L_*\) be the greatest flat of the resulting lattice and let \(C=\pi_{L_*}X\). Use the finite distributive lattice ideal representation with one block for each join irreducible. To recall why the representation is by an actual direct sum, choose in each join-irreducible subspace a linear complement of its unique lower cover. Adding that subspace in any lower-ideal increment has geometric intersection with the earlier partial sum equal to that lower cover. Thus the complements give a direct sum simultaneously for all ideals. Let \(P\) be the poset of the blocks, with \(m=|P|\le d\). Translate each coarse class by one of its letters and write \(Y_i\) for the original block coordinates. The quotient modulo the flat for a lower ideal reveals exactly \(C\) and the coordinates in the complementary upper set. If there are no nonzero seed directions, use the zero-block representation and \(q=p\).

Choose an order with upper elements before lower ones. For block \(i\), write \(U_i=\{j:j>i\}\) and \(A_i\) for the set of all earlier blocks in this order. Define a factorized law
\[
                       q(c,y)=p(c)\prod_i p(y_i\mid c,y_{U_i}).      \tag{3}
\]
Use the original finite per-block coordinate domains, and choose an arbitrary probability row at any ancestor configuration that does not occur under \(p\). This specifies a valid joint law by sequential sampling. The factors are positive at every original letter. On the joint rational-coordinate domain the law may produce new letters. If the original coordinates and basis are rational, all the enlarged letters are rational with a common denominator (one common dilation would make them integral, if desired).

For any upper set, its marginal under \(q\) is the product of just its own factors and \(p(C)\), by summing out other blocks in reverse order. For two upper sets \(A,B\), their intersection and union are upper. The product marginal for their union factors conditionally over the extra coordinates of the two sets, given \(C,Y_{A\cap B}\). In particular \(q\) has all the lattice conditional independences. Formula (3) uses the \(p\)-conditionals, so the relative entropy chain rule gives
\[
                D(p\Vert q)=\sum_i I_p(Y_i;Y_{A_i\setminus U_i}\mid
                                                    C,Y_{U_i}).    \tag{4}
\]
It also shows that (3) attains the least \(D(p\Vert r)\) among laws \(r\) factorizing over these ancestor sets: every changed conditional row adds its relative entropy weighted by its \(p\)-frequency, and similarly for \(C\). No uniqueness is claimed on ancestor rows unobserved under \(p\).

Each term in (4) is a conditional mutual information from (2), using the flats whose revealed upper sets are \(A_i\) and \(\uparrow i=U_i\cup\{i\}\). Their common coarser revelation is \(U_i\), because \(A_i\) is upper and excludes \(i\) but contains \(U_i\). Both deficits are at most \(b\), so each term is at most \(2b\). This gives \(D(p\Vert q)\le2db\). Pinsker gives the total variation bound. Restricting \(q\) to the original support gives \(D(p\Vert q)\ge-\log q(S)\ge q(S^{\rm c})\), proving the stronger probability bound for new letters.

If \(2b<\delta^2\), Section 2 shows every pair of flats already has rectangular joint label support under \(p\). Under (3), inductively a \(q\)-positive prefix must then be \(p\)-supported. For the next block, the old prefix is \(p\)-supported, and a positive local row entry means the specified \(C,Y_{U_i},Y_i\) is \(p\)-supported. The rectangle for the two upper observations \(A_i,\uparrow i\) combines these two labels exactly when they agree on the coarse part \(C,Y_{U_i}\), which they do. The longer prefix is therefore \(p\)-supported. This induction makes arbitrary rows outside the original support irrelevant; thus \(q\) has precisely the same support.

For explicit rational seed subspaces \(L_1,\dots,L_s\), it is unnecessary to enumerate the lattice to compute a compatible block representation. Abstractly, in the direct sum just proved, each join irreducible block has a membership signature \(\sigma=\{j:E_i\subseteq L_j\}\). Distinct blocks have distinct signatures: equality for all generators is preserved by actual meet and join in this representation, so would mean the two blocks occur in all the same ideals. The order on signatures is reverse inclusion, since the implication “every ideal containing \(i'\) contains \(i\)” can be checked on the generators and is then preserved by both operations.

Here is a rank-only construction of such a representation. Start with \(W=0\) for the recovered span, and in each round set \(G=L_*\). Scan the original generators, replacing \(G\) by \(G\cap L_j\) if this intersection is not contained in \(W\). A generator rejected during the scan stays rejected if tested on a smaller \(G\). In the abstract direct sum, \(W\) consists inductively of full already recovered signature spaces and \(G\) is an intersection of generators. Its components outside \(W\) have exactly the common signature of the accepted indices: all accepted indices contain these components, and all rejected intersections with the current \(G\) are in \(W\). Take any rational complement of \(G\cap W\) in \(G\) and output it as the block for this signature, then replace \(W\) by \(W+G\). This adds precisely the one full new signature space to the recovered span. Any new block is contained in every generator declared by its signature. At completion, their direct sum spans the top, and the sum of those declared for any particular generator has the correct dimension by the abstract representation; hence it equals that generator. The new blocks are thus genuinely compatible with all the ideals.

There are at most \(d\) rounds and \(sd\) intersection tests. Recompute each \(G\) from a stack of equations for the original accepted subspaces to control bit length; select independent columns of that basis modulo \(W\), which can itself be stored as the previously selected columns. Ranks, bases and membership signatures then use polynomial-bit rational linear algebra. The factorization needs only grouping the explicit \(S\) by coarse and ancestor labels to form the nonempty conditional rows, with a default rule for other rows. This is a polynomial-size description even when the full product domain is large. This algorithm uses a supplied seed list; it does not find the entire near-critical family from the alphabet alone.

## 6. The two minimum-mass scales differ

For a geometric example, in \(\mathbb R^3\) let \(U\) be the coordinate plane of the last two coordinates and use the first coordinate as a coarse tag. Take a deterministic tag of mass \(1-3\delta\) at its one letter, and a second tag with three letters of probabilities \(\delta,\delta,\delta\) at planar coordinates \((0,0),(1,0),(0,1)\). For \(0<\delta<1/4\) the minimum mass is \(\delta\). Exactly three nonzero proper difference flats occur in \(U\), the pairwise side directions, and they form a diamond. Each has hidden entropy \(2\delta\log2\), whereas \(h(U)=3\delta\log3\). Thus \(\lambda=(3\log3/2)\delta\), and all three side flats have deficit
\[
                \left(\tfrac32\log3-2\log2\right)\delta>0 .
\]
In particular the three diamond mutual informations are \((3\log3-4\log2)\delta\). This shows the \(\delta\) order for the real diamond obstruction can be attained. It does not separate the dependence on \(\lambda\) from that on \(\delta\) in growing rank.

For the different support-preserving question, use just the same planar triangle in a single coarse class, now with probabilities \(1-2\delta,\delta,\delta\), for small positive \(\delta\). The two coordinate axes have equal hidden entropy \(h_{\rm ax}\). The third line has entropy \(2\delta\log2\), strictly below \(h_{\rm ax}=\delta\log(1/\delta)+O(\delta)\) for small \(\delta\). If \(X_1,Y_1\) are the two scalar coordinates, then \(h(U)-2h_{\rm ax}=I(X_1;Y_1)>0\), so \(\lambda=h(U)/2\). The two axes generate a Boolean lattice and each has deficit \(I(X_1;Y_1)/2\). Direct calculation gives
\[
 I(X_1;Y_1)
 = (1-2\delta)\log\frac{1-2\delta}{(1-\delta)^2}
          +2\delta\log\frac1{1-\delta}
 =\delta^2+O(\delta^3).
\]
But a full-support law on the three letters cannot make these two coordinate labels independent: their product necessarily puts positive mass at \((1,1)\). Its designated upper observations are fixed by the two axes, so no compatible change of coordinates removes this impossibility. The factorized law constructed above adds this fourth letter with mass exactly \(\delta^2\). This gives an independent order-\(\delta^2\) limitation on same-support repair even when the near-critical generated lattice is already distributive.
