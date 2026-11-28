# Subgroup-order rigidity for compressing a full modular sum law

A fully specified uniform modular relation can be hard to approximate with few product factors even when its law has no unknown parameter. For \(m\ge3\), consider the uniform law on all \(m\)-tuples with sum zero in a supplied finite abelian group. This is the full sum relation, not the different model where all \(m\) coordinates reveal one common label. We identify the arithmetic condition for attaining, or asymptotically approaching, the sharp Hölder envelope for approximation by \(K\) product laws. The quantitative answer separates one product from mixtures, and its differing exponents are sharp. No attack, inverse inference, or scheme claim is involved.

## 1. Statement and constructions

Write \(G\) for the group, \(q=|G|\), \(a=q^{-(m-1)}\), and
\[
 \mathcal H=\{x\in G^m:\textstyle\sum_i x_i=0\}.
\]
The target probability of each \(x\in\mathcal H\) is \(a\) and it is zero off \(\mathcal H\). Let \(S_K\) be maximum overlap \(\sum_{x\in\mathcal H}\min(a,R(x))\) over all probability laws \(R\) that are mixtures of at most \(K\) products. Thus \(1-S_K\) is the optimal total variation. All maxima are attained by compactness. For \(1\le K\le q^{m-1}\) put
\[
 h=(q^{m-1}/K)^{1/m},\qquad
 \Delta=\min_{H\le G}\left|\frac{|H|}{h}-1\right|.
\]
For \(K\ge q^{m-1}\) point masses can represent the target exactly.

**Theorem.** For every fixed \(m\ge3\) there are positive constants \(c_m,C_m\), independent of \(G,K\), such that
\[
 S_K\le \frac1h,\qquad
 c_m\Delta^2\le 1-h S_K\le C_m\Delta.                               \tag{1}
\]
For \(K=1\) the lower bound strengthens to \(c_m\Delta\). Consequently equality \(S_K=1/h\) holds if and only if \(G\) has a subgroup of order \(h\). In any sequence, allowing the group and \(K\) to vary together, the normalized overlap \(hS_K\) tends to one if and only if such subgroup orders approach \(h\) relatively. The exponent two is necessary in the general mixture lower bound: §5 gives examples with \(\Delta\asymp_m n^{-1}\) and \(1-hS_K\asymp_m n^{-2}\). For prime-order groups and \(K=o(q^{m-1})\), the gap from this envelope stays at least a positive \(m\)-dependent constant.

For the upper bound and the structure of extremizers, fix a product law with coordinate probability functions \(p_i\), and set \(Y(x)=\prod_i p_i(x_i)\) on \(\mathcal H\). Let
\[
 \beta=(m-1)/m,\quad R_i(x)=\prod_{j\ne i}p_j(x_j),\quad
 g(x)=\big(\prod_i R_i(x)\big)^{1/m}=Y(x)^\beta .
\]
Each \(R_i\) is a probability law on \(\mathcal H\), because the missing coordinate is uniquely determined. Hence \(\sum g\le1\) by Hölder. For any real \(b>0\), define the clipped product overlap \(F_b=\sum_{\mathcal H}\min(b,Y(x))\). Then
\[
 F_b\le b^{1/m}\sum_{\mathcal H}g(x)\le b^{1/m}.                    \tag{2}
\]
Apply (2) with \(b=a/w_j\) to component \(j\) of weight \(w_j>0\). Since the clip at \(a\) is subadditive on the nonnegative reals,
\[
 S(R)\le \sum_j w_j F_{a/w_j}\le a^{1/m}\sum_j w_j^\beta\le 1/h,    \tag{3}
\]
the last step being concavity using at most \(K\) weights.

In the other direction, let \(H\) be a subgroup of order \(s\). A product of uniform laws on \(m\) cosets of \(H\) whose coset sum is zero has \(s^{m-1}\) entries on \(\mathcal H\), each of product mass \(s^{-m}\). There are \((q/s)^{m-1}\) such product cells, mutually disjoint. If \(K\le(q/s)^{m-1}\), choose \(K\) cells with weight \(1/K\), obtaining exactly the normalized overlap
\[
 h\, S(R)=\min\{(s/h)^{m-1},\,h/s\}.                               \tag{4}
\]
This takes the value one when \(s=h\). It differs from one by \(O_m(\Delta)\) for a nearest \(s\) when \(\Delta\) is sufficiently small: the cell requirement is automatic for \(s=1\); if \(s\ge2\), use \(h\ge s/(1+\Delta)\) and \((1+\Delta)^m\le2\le s\) to get \(h^m\ge s^{m-1}\). For larger \(\Delta\), bound the gap by one. This proves the upper bound on the gap in (1).

In an abelian group there is a subgroup of every order dividing \(q\). For example, in given cyclic coordinates of orders \(q_i\), allocate a desired divisor \(s\) greedily by \(s_i=\gcd(s_{\rm remaining},q_i)\), reducing the remaining factor each time, and use the product of the subgroups of orders \(s_i\). The greed works on each prime valuation and does not require factoring. Exact attainment can thus be tested from the integers \(q,K,m\) by an exact integer power and divisibility check, and the witness subgroup and cell rule have a short cyclic-coordinate description. There is no claim of efficiently finding the nearest divisor for the approximate problem.

## 2. Near equality for a single clipped product

We prove the following stronger structural estimate, allowing the cap \(b\) to vary. Fix \(m\ge3\), put \(r=b^{-1/m}\), and suppose \(F_b\ge(1-\varepsilon)/r\) with \(\varepsilon>0\) sufficiently small depending only on \(m\). There exist a subgroup \(H\le G\), of order \(s\), and cosets \(C_i\) of \(H\) with sum zero, such that
\[
 \left|\frac{s}{r}-1\right|=O_m(\varepsilon),\qquad
 p_i(G\setminus C_i)=O_m(\varepsilon),\qquad
 \sum_x(\sqrt{p_i(x)}-\sqrt{u_i(x)})^2=O_m(\varepsilon),              \tag{5}
\]
where \(u_i\) is uniform on \(C_i\). No constants depend on the group order or the cap.

To see the first analytic consequences, write \(\overline R=m^{-1}\sum_i R_i\) and \(g\) as above. From (2), \(1-\sum g\le\varepsilon\), and \(g\le\overline R\) pointwise. The weighted arithmetic-geometric mean, grouping a pair \(R_i,R_j\), yields
\[
 g\le (2/m)\sqrt{R_iR_j}+m^{-1}\!\sum_{\ell\ne i,j} R_\ell,\quad
 \sum_x (\sqrt{R_i(x)}-\sqrt{R_j(x)})^2\le m\varepsilon.             \tag{6}
\]
Use the function \(\chi(u)=\min(1,|u|)\), taking value one at infinite arguments. If \(v(x)=\log(Y(x)/b)\), dividing the clip by \(b^{1/m}g(x)\) on \(Y>0\) shows that one minus that ratio is at least \((1-e^{-1/m})\chi(v)\), on either side of the cap. The loss in (2) is at most \(\varepsilon\) after normalization, so \(\sum g\chi(v)=O_m(\varepsilon)\). Since \(\sum(\overline R-g)\le\varepsilon\) and \(R_j\le m\overline R\), also
\[
 E_{R_j}\chi(v)=O_m(\varepsilon)\quad\text{for each }j.              \tag{7}
\]
At \(Y=0\) the weighted term under \(g\) is zero. On the support of \(R_j\), the inequality \(\chi(\log u)\le 4|\sqrt u-1|\) for \(u\ge0\), together with (6) and Cauchy–Schwarz, gives
\[
 E_{R_j}\chi\big(\log(R_i/R_j)\big)=O_m(\sqrt\varepsilon).
\tag{8}
\]
For \(Y>0\), \(\log p_i/p_\ell=\log R_\ell/R_i\) and the average of the \(\log(rp_\ell)\)'s is \(v/m\). Apply the triangle inequality for the capped absolute value, using \(R_j\) as common reference in log ratios. At \(Y=0\) the bound by \(\chi(v)=1\) suffices. Because for \(j\ne i\) the \(i\)-th marginal of \(R_j\) is exactly \(p_i\), (7)–(8) imply
\[
 E_{p_i}\chi\big(\log(rp_i)\big)=O_m(\sqrt\varepsilon).
\tag{9}
\]
In particular the sets \(A_i=\{x:1/2\le r p_i(x)\le2\}\) have
\[
 |A_i|=r(1+O_m(\sqrt\varepsilon)),\qquad
 \|p_i-U_{A_i}\|_{\rm TV}=O_m(\sqrt\varepsilon).
\tag{10}
\]
Indeed the complement has \(p_i\)-mass \(O_m(\sqrt\varepsilon)\), and on \(A_i\) the absolute difference from \(1/r\) is bounded by a constant times \(p_i\chi(\log(rp_i))\). Summing first controls the cardinality and then the change from \(1/r\) to \(1/|A_i|\).

## 3. Recovering and sharpening the common cosets

Let \(\delta=O_m(\sqrt\varepsilon)\) stand for a sufficiently large fixed-\(m\) multiple of \(\sqrt\varepsilon\). Under \(R_m\) all coordinates lie in their \(A_i\)'s with probability at least \(1-O_m(\sqrt\varepsilon)\): for the missing coordinate use (6) and the other \(R_j\), whose \(m\)-th marginal is \(p_m\). Replacing the independent inputs \(p_1,\ldots,p_{m-1}\) by their uniforms from (10) changes this probability by at most \(O_m(\sqrt\varepsilon)\). Thus
\[
 \Pr_{x_i\sim U_{A_i}\ \mathrm{independently}\ (i<m)}
        [-\textstyle\sum_{i<m}x_i\in A_m]\ge1-\delta.              \tag{11}
\]
The inputs here are independent but not asserted identically distributed. Fix all but the first two inputs at values witnessing at least this average. We obtain sets \(A=A_1,B=A_2,C\) (a negative translate of \(A_m\)), all of size \(r(1+O_m(\delta))\), with \(\Pr[U_A+U_B\in C]\ge1-\delta\).

We include an elementary inverse for this nearly full sum condition. For \(a_0\in A\), let \(e_{a_0}=1-| (a_0+B)\cap C|/|B|\), with average at most \(\delta\). Put \(A'=\{a_0\in A:e_{a_0}\le1/20\}\). Then \(|A'|\ge(1-20\delta)|A|\). For any \(d=a_0-a_1\in A'-A'\),
\[
 \frac{|B\cap(B+d)|}{|B|}
 \ \ge\ 1-e_{a_0}-e_{a_1}-(|C|/|B|-1)_+ .
\tag{12}
\]
The right side is at least \(4/5\) for small \(\delta\). Since the sum over \(G\) of the intersection counts is \(|B|^2\), \(|A'-A'|\le (5/4)|B|<(3/2)|A'|\). The elementary \(3/2\) difference-set argument gives a subgroup \(H=A'-A'\). Specifically, for \(d=a_0-a_1\in A'-A'\), the sets \(A'-a_0,A'-a_1\) lie in \(A'-A'\), so their intersection has size \(>|A'|/2\). It equals the representation count for \(d\). For any \(u,v\) in the difference set, \(A'\cap(A'+u)\) and \(A'\cap(A'-v)\) are each larger than half of \(A'\), hence meet and give \(u+v\in A'-A'\).

For \(d\in H\), the representation count from \(A'\) is at least \(2|A'|-|H|\), which is bounded below by a constant times \(r\) for small \(\delta\). Sum (12) in deficit form over all ordered pairs in \(A'\times A'\), using \(\sum_{A'} e_{a_0}\le\delta |A|\). Thus
\[
 \sum_{d\in H}\left(1-\frac{|B\cap(B+d)|}{|B|}\right)=O_m(\delta r).
\tag{13}
\]
The sum of the intersection counts over \(H\) is at most \(|B|^2\) and equals the sum of the squared cardinalities of the intersections of \(B\) with the cosets of \(H\). In particular (13) and \(|H|\ge|A'|\) give \(s=|H|=r(1+O_m(\delta))\) and force all but an \(O_m(\delta)\) fraction of \(B\) into one coset. The set \(A\) is similarly concentrated by \(A'\); then choosing \(a_0\in A'\) with \(e_{a_0}=O_m(\delta)\) gives concentration of \(C\) on the corresponding translated coset. This gives cosets for \(A_1,A_2,A_m\).

For any remaining \(A_i\), retain inputs \(A_1,A_i\) in (11) and fix the other inputs at a choice witnessing the same lower bound. The resulting sum distribution has every atom at most \(1/|A_1|\); in particular hitting the exceptional part of \(A_m\) outside its coset has probability \(O_m(\delta)\). Apart from this exception and the exception of \(A_1\), the event in (11) forces the \(i\)-th input to lie in one determined \(H\)-coset. Hence \(A_i\) is also concentrated in that coset. The obtained cosets must sum to zero, since (11) has positive probability of success with all inputs and the resulting output in their respective cosets. For the output exception this follows again by the maximum-atom bound under the full independent convolution. By (10), every \(p_i\) is within \(O_m(\delta)\) TV of \(u_i\), the uniform law on its coset: the cardinalities of \(A_i,C_i\) are both \(r(1+O_m(\delta))\) and their difference is \(O_m(\delta r)\).

This establishes crude \(O_m(\sqrt\varepsilon)\) versions of the desired estimates. For the first sharpening write \(\eta_k=p_k(G\setminus C_k)\). Pick distinct \(i,j,k\), and let \(E\) be the event in \(\mathcal H\) that exactly positions \(i,k\) are outside their cosets. Under \(R_i\), this has probability \(\eta_k\prod_{\ell\ne i,k}(1-\eta_\ell)\): one outside independent input forces the missing input outside, because the cosets sum to zero. Under \(R_j\) the two outside coordinates are independent, and the probability is at most \(\eta_i\eta_k\). By Cauchy–Schwarz the Hellinger square in (6) is at least \((\sqrt{R_i(E)}-\sqrt{R_j(E)})^2\), which is at least a positive constant times \(\eta_k\) when all the crude \(\eta_i\) are small. Therefore \(\eta_k=O_m(\varepsilon)\) for every \(k\).

Write \(w_i\) for the \(i\)-th marginal under \(R_i\), that is, the law of the forced coordinate. It is \(O_m(\varepsilon)\) from \(u_i\) in TV. To prove this, restrict and normalize each other \(p_j\) to its coset, at a total TV cost \(O_m(\varepsilon)\). Its deviation in \(L^1\) from the corresponding \(u_j\) is \(O_m(\sqrt\varepsilon)\). In the convolution of any two such coset laws the linear deviation terms vanish exactly: convolving a distribution supported on one coset with uniform measure on a second coset is uniform on the sum coset. The remaining convolution deviation is \(O_m(\varepsilon)\) in \(L^1\) by the product of the two \(L^1\) norms. Further coset-supported distributions preserve the uniform comparison and cannot increase TV. This uses \(m-1\ge2\), and the final negation yields \(u_i\). Equation (6), contraction under taking marginals, and the triangle inequality for the \(L^2\) distance between square roots now give the last estimate in (5). We use here that the squared Hellinger distance is bounded by twice TV.

Finally sharpen the order estimate itself. Let \(z_i(x)\) be \(\log(r p_i(x))\) clipped to \([-2,2]\), with the value \(-2\) at a zero. Put \(\rho=\log(r/s)=O_m(\sqrt\varepsilon)\) from the crude order estimate. On \(C_i\) put \(t=s p_i(x)\). Its moderate region has \(t\in[1/2,2]\). The nonmoderate region has \(O_m(\varepsilon)\) combined \(p_i+u_i\) mass, by (5)'s Hellinger estimate because \((\sqrt t-1)^2\) there controls \(t+1\) up to a constant. The \(p_i\)-mass off \(C_i\) is also \(O_m(\varepsilon)\). On the moderate region \(z_i=\rho+\log t\), and both \(\log t\) and \(t\log t\) equal \(t-1+O((t-1)^2)\). Under \(u_i\) the quadratic remainder is \(O_m(\varepsilon)\), and the full linear term sums to \(-\eta_i=O_m(\varepsilon)\), with omitted tails costing another \(O_m(\varepsilon)\). Hence
\[
 E_{p_i}z_i=E_{u_i}z_i+O_m(\varepsilon)=\rho+O_m(\varepsilon),
 \qquad E_{w_i}z_i=\rho+O_m(\varepsilon).
\]
The last equality follows from \(\|w_i-u_i\|_{\rm TV}=O_m(\varepsilon)\). Under \(R_j\), all individual coordinates are moderate in their cosets except on an event of probability \(O_m(\varepsilon)\), since their marginal is \(p_i\) or \(w_i\). On the good event \(\sum_i z_i=v(x)\) and \(|v|\le2m\); the bad event costs at most \(2m\) pointwise. Equation (7) therefore implies \(|E_{R_j}\sum_i z_i|=O_m(\varepsilon)\). But this expectation is \(m\rho+O_m(\varepsilon)\), giving \(\rho=O_m(\varepsilon)\) and proving (5) in full. Exact equality follows by letting \(\varepsilon\downarrow0\) for the fixed instance.

## 4. Passing from one product to \(K\)

For a candidate mixture whose normalized overlap is at least \(1-\varepsilon\), pad to \(K\) weights and put \(u_j=K w_j\). For each positive weight let \(e_j=F_{a/w_j}/(a/w_j)^{1/m}\), in \([0,1]\), and set \(e_j=0\) for zero weight. By (3),
\[
 \frac1K\sum_j \left[1+\beta(u_j-1)-u_j^\beta
                        +u_j^\beta(1-e_j)\right]\le\varepsilon .
\]
Both terms are nonnegative separately. The first term has a unique zero at one and has strictly positive second derivative there. Thus at least one index satisfies \(u_j=1+O_m(\sqrt\varepsilon)\) and \(e_j\ge1-O_m(\varepsilon)\). Its single-product scale in §2 is \(r=(w_j/a)^{1/m}=h u_j^{1/m}\); (5) yields some subgroup order \(s=r(1+O_m(\varepsilon))\). Therefore \(\Delta=O_m(\sqrt\varepsilon)\). For \(K=1\) the factor \(u_j\) is exactly one, giving \(\Delta=O_m(\varepsilon)\). These inverse observations prove the left sides of (1) for small \(\varepsilon\); for larger gaps decrease the constant, using \(\Delta\le1\) from the trivial subgroup. They also prove the prime-group assertion: when \(K=o(q^{m-1})\), \(h\to\infty\) and \(h=o(q)\), while the possible subgroup sizes are \(1,q\).

## 5. Why the mixture exponent is different

For fixed \(m\ge3\), let \(G=\mathbb Z/2\times\mathbb Z/(n(n+1))\), with \(q=2n(n+1)\). Take \(K\) to be the nearest integer to \(K_0=q^{m-1}/(n+1/2)^m\), so \(K\asymp_m n^{m-2}\). For large \(n\), \(h=(q^{m-1}/K)^{1/m}\) lies in \([n+3/8,n+5/8]\): Taylor expansion of \((K_0/K)^{1/m}\) bounds the error from \(n+1/2\) above by \((1/(2m2^{m-1})+o(1))n^{3-m}\). All subgroup sizes are integral, and the group contains subgroups of orders \(n,n+1\) inside the kernel of the first projection, so \(\Delta\asymp_m n^{-1}\).

Set raw per-cell weights \(v_-=a n^m,\ v_+=a(n+1)^m\). Choose the count \(K_+\) of larger cells to make \(W=(K-K_+)v_-+K_+v_+\) closest to one; since one is between the endpoint sums, \(W=1+O_m(1/(Kn))\). Use distinct valid cells at each subgroup size as in §1, prescribing first coordinate's exterior bit zero for the \(n\)-cells and one for the \((n+1)\)-cells. This makes different types disjoint too. There are \(\tfrac12(q/s)^{m-1}\) available cells at either size \(s\) with the prescribed exterior bit, more than \(K\) for large \(n\). Normalize the raw weights by \(W\). Each selected cell then has probability \(a/W\) on every one of its valid tuples. Therefore its resulting total normalized overlap is
\[
 \left(\frac1K\sum_{\rm cells}(K v_{\rm cell})^\beta\right)\min(1,1/W).
\]
Each \(K v_{\rm cell}=1+O_m(1/n)\), and their average is \(W=1+O_m(1/n^2)\) since \(K\gtrsim_m n\). Taylor expansion gives \(h S_K\ge1-O_m(n^{-2})\), and (1) gives the matching gap. Thus changing weights by a relative \(O(1/n)\) to use nearby subgroup sizes can cost only a second-order loss; this is impossible for the single product, whose gap is linear.

## Source boundary and scope

Ordinary near-equality structure in Young's inequality is classical. See [Fournier as used by Eisner–Tao](https://arxiv.org/abs/1012.3509), [Charalambides–Christ](https://arxiv.org/abs/1112.3716) for torsion-free discrete groups, and [Additive energies of subsets of discrete cubes, §4.2](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/additive-energies-of-subsets-of-discrete-cubes/73E621A12263923059E06FC5330B0D59) for related additive-set inverse statements. The small-difference-set step is elementary Freiman \(3/2\) structure; it is included rather than claimed new. The extra clipping condition here fixes a numerical support scale, allowing the linear single-component order rigidity and the sharp quadratic-vs-linear distinction for mixtures. The [earlier common-label result](https://github.com/mxym/math/blob/b0525e7fa735297b7e18be09c8ec1ed673b6faa1/research/euclidean-tensor-geometry/theoretical-cryptography/common-label-interface-tv.md) concerns diagonal laws, not this \(m\)-input relation. We do not claim an explicit best constant for prime groups, exact overlap away from the envelope, or arbitrary separate-edge tree rank. The companion standard-library checker exercises finite difference sets, exact rational clips, coset constructions, divisor allocation and the quadratic family; the stability estimates are proved above. 
