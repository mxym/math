# Exact logarithmic Hausdorff gauges for contracted rotations

Fix a contraction parameter \(a\in(0,1)\). Write \(E_a\) for the set of intercepts \(b\in[0,1)\) for which the contracted rotation \(x\mapsto\{ax+b\}\) has irrational rotation number. For an irrational rotation number \(\rho\in(0,1)\), write \(K_{a,\rho}\) for the compact limiting set at its unique intercept. At discontinuities, we use the compact convention allowing both one-sided branches; the two one-sided invariant sets differ only by countably many endpoints. These are \(E_a,\Lambda_\pm\) of Janson and Öberg [JO]. Let \(h_s(r)=(\log(e/r))^{-s}\) for \(0<r\le1\), with \(h_s(0)=0\), and use diameters in the definition of Hausdorff measure.

**Theorem A (parameter fibre).** For every \(0<a<1\),
\[
 \mathcal H^{h_2}(E_a)=0,\qquad
 \mathcal H^{h_s}(E_a)=\infty\quad(0<s<2).
\]
In particular the logarithmic exponent is exactly two, with zero measure at the endpoint.

**Theorem B (limiting Cantor set).** For every \(0<a<1\) and irrational \(0<\rho<1\),
\[
 0<\mathcal H^{h_1}(K_{a,\rho})<\infty
 \ \Longleftrightarrow\
 \rho\text{ has bounded continued-fraction partial quotients}.
\]
For unbounded partial quotients the indicated measure is zero. In the bounded case, the natural measure obtained from angular Lebesgue measure is \(h_1\)-Ahlfors regular: for all \(y\in K_{a,\rho}\) and sufficiently small \(r>0\), its mass on \([y-r,y+r]\) is bounded above and below by constant multiples of \(h_1(r)\). It is also exactly the normalized restriction of \(\mathcal H^{h_1}\) to \(K_{a,\rho}\).

These give a positive instance and the complete endpoint classification for [JO, Problem 6.4], and sharpen both gauges in [JO, Theorem 6.1 and Problem 6.5] to a sharp threshold within the logarithmic power family. No claim is made about the exact finer gauge beyond that family, the full two-parameter set, or confinement of powers of rational numbers.

## 1. Source identifications and separating gaps

We use two explicit identifications from [JO], not a general theorem on the dimension of dynamically defined Cantor sets.

By [JO, Equations (54)–(55) and Theorem 5.5], the intercept at irrational rotation number \(t\in(0,1)\) is
\[
 B_a(t)=1-a+(1-a)^2\sum_{m\ge1}a^{m-1}\lfloor mt\rfloor.
\]
Thus \(E_a=B_a((0,1)\setminus\mathbb Q)\). The displayed series defines a strictly increasing, right-continuous function on \((0,1)\), with a left limit at each point, and is continuous at all irrational points. Uniform convergence follows from \(|\lfloor mt\rfloor|\le m\); strict increase follows by choosing \(m\) with \(m(t'-t)>1\). At an internal reduced rational \(u/v\), the difference between the right value and left limit is
\[
 (1-a)^2\sum_{\substack{m\ge1\\ v\mid m}}a^{m-1}
   =\frac{(1-a)^2a^{v-1}}{1-a^v}.
 \tag{1}
\]
This is precisely the width of the rational plateau, [JO, Equation (61)].

For the attractor, [JO, Equations (93)–(96) and Theorem 8.2] identifies the compact set with the closed range, including both sides of the jumps, of the angular coordinate
\[
 F_{a,\rho}(x)=(1-a)\sum_{j\ge1}a^{j-1}{\bf1}_{\{j\rho\}\le x},
 \qquad 0\le x\le1 .
 \tag{2}
\]
Indeed the cut locations and their jumps are as displayed, the source map increases from zero to one, and the jumps sum to one. These facts leave no continuous increase: subtracting the sum of the jumps leaves a nondecreasing function with zero total increase. Equivalently this follows from the floor series in [JO, Equation (37)]. There is no jump at 0 or 1 in (2). The points \(\{j\rho\}\) are dense; hence \(F_{a,\rho}\) is strictly increasing. Denote the pushforward of Lebesgue measure on \([0,1]\) by \(\nu\). It is the invariant probability measure of [JO, Section 9], carried by the compact limiting set; individual left or right jump endpoints have no mass.

We repeatedly use two elementary observations. An output interval of diameter strictly smaller than a given jump cannot meet images from both sides of that jump. Conversely the images of an open cell between cuts, with its limiting values on the inside, have a closed covering interval whose diameter is the sum of the uncut jumps in that cell in the case of (2); for \(B_a\) the tail of its floor series gives a diameter bound. Closing these covering intervals does not bridge any removed jump. Countably many extra image endpoints do not affect any gauge measure here.

## 2. Parameter upper bound: stop at imbalanced Farey cells

Let \(\mathscr F_n\) denote the Farey fractions of order \(n\) in \([0,1]\), including the endpoints \(0/1,1/1\). If \(u/v<u'/v'\) are consecutive, then \(u'v-uv'=1\), \(v,v'\le n<v+v'\), and the intervening interval \(I\) has ordinary length \(1/(vv')\). Conversely, any two reduced fractions with determinant one bound a cell at order \(\max(v,v')\). One way to see the converse and the lower bound \(v+v'\) for internal denominators is to express the numerator-denominator vector of a fraction in the open interval in the endpoint basis of determinant one. The coordinates are strictly positive integers. The intervening mediant has denominator \(v+v'\), so it is the first cut. Splitting successively at such mediants, starting from \(0/1,1/1\), produces the Farey partitions by inserting all first cuts of the prescribed denominator. In particular all the cells considered over all orders are nested or interior-disjoint.

For such \(I\) put \(n_I=v+v'\). The increase of each floor \(\lfloor mt\rfloor\) from the inside left limit to the inside right limit counts all the integer numerators \(k\) for which \(k/m\in I\) (without a coprimality requirement). In the unimodular endpoint basis those pairs \((k,m)\) are exactly the strictly positive integer combinations of the endpoints. Summing two geometric series gives the diameter, including the inside limits:
\[
 (1-a)^2\sum_{R,S\ge1}a^{Rv+Sv'-1}
   =\frac{(1-a)^2 a^{n_I-1}}{(1-a^v)(1-a^{v'})}
   \le a^{n_I-1}.
\]
This cell-size formula is also implicit in the deformed Stern–Brocot construction of Laurent and Nogueira, Section 4. In particular, uniformly for sufficiently large \(n_I\),
\[
 h_2(\operatorname{diam} B_a(I))
      \le \frac{C_a'}{(v+v')^2}
      = C_a'\frac{vv'}{(v+v')^2}|I|.
 \tag{3}
\]
Here and below the image notation in diameter estimates allows adjacent inside limits only. In particular (3) is at most \(C_a'|I|\) and, if \(\max(v,v')\ge M\min(v,v')\), it is at most \(C_a'|I|/M\).

Let \(t\) have unbounded continued-fraction partial quotients, with consecutive convergents \(p_k/q_k,p_{k+1}/q_{k+1}\). They have determinant of absolute value one and lie on opposite sides of \(t\). The ratios \(q_{k+1}/q_k\ge a_{k+1}(t)\) are unbounded, so for every fixed \(M\) and \(n_0\), this \(t\) lies in a Farey cell with denominator sum at least \(n_0\) and imbalance at least \(M\). Take the inclusion-maximal cells satisfying these two conditions. Such maximal cells exist above every eligible cell: a given cell has only finitely many strict ancestors (all arise at earlier orders). They are interior-disjoint and their ordinary lengths sum to at most one. By (3) they cover the image of all unbounded-type slopes for a total gauge cost at most \(C_a'/M\) with diameters uniformly tending to zero as \(n_0\to\infty\). Letting \(M\to\infty\) proves the desired zero measure for these slopes.

For completeness, slopes with bounded digits have ordinary Lebesgue measure zero. On a cylinder of the first \(k\) partial quotients the next-tail coordinate \(t'\in(0,1)\) parametrizes the cylinder by
\[
 t=\frac{p_k+p_{k-1}t'}{q_k+q_{k-1}t'} .
\]
The ratio of the maximum to the minimum of the absolute derivative is at most four. The next digit exceeds a fixed \(A\ge1\) on \(0<t'<1/(A+1)\), up to rational endpoints; thus it has conditional Lebesgue proportion at least \(1/[4(A+1)]\) in every cylinder. The set with all digits at most \(A\) has measure zero by iteration and so does the union over \(A\).

In fact, (3) sends every Lebesgue-null set of irrational slopes to an \(h_2\)-null image. Enclose the null set in an open set of ordinary length less than \(\epsilon\). The Farey mesh tends to zero, since \(v+v'>n\) implies \(1/(vv')\le 1/\max(v,v')<2/n\). Thus every irrational in the open set lies in some Farey cell fully contained in that open set and with arbitrarily large denominator sum. Again use inclusion-maximal eligible cells at the required minimum denominator sum. Their lengths sum to at most \(\epsilon\), and (3) bounds the total gauge cost by \(C_a'\epsilon\). This completes the proof of \(\mathcal H^{h_2}(E_a)=0\).

## 3. Parameter lower bound: restrict to a Diophantine set of positive length

Fix \(\epsilon>0\) and choose \(c>0\) small enough that the compact set
\[
 T=\{t\in[0,1]: |t-u/v|\ge c\,v^{-2-\epsilon}
             \text{ for every reduced }u/v\in[0,1]\}
\]
has positive length. Indeed the union of the deleted intervals has length at most \(2c\sum_{v\ge1}(v+1)v^{-2-\epsilon}\), and \(T\) contains no rational. Push its restricted Lebesgue measure through \(B_a\). This is a finite nonzero measure on a compact subset of \(E_a\), because \(B_a\) is continuous at every point of \(T\).

For an output interval \(J\) of sufficiently small diameter \(r\), set \(n=\lfloor (\log(1/r))/(2\log(1/a))\rfloor\). By (1), every jump in the Farey partition of order \(n\) is strictly larger than \(r\) once \(r\) is small, so \(T\cap B_a^{-1}(J)\) lies in one open Farey cell \(I\) (or is empty). Write \(v\le v'\) for its denominators. If \(T\) meets \(I\), its distance to the endpoint with denominator \(v\) is at least \(c/v^{2+\epsilon}\) and at most \(|I|=1/(vv')\); hence \(v\ge (cv')^{1/(1+\epsilon)}\). Since \(v'>n/2\),
\[
 |T\cap B_a^{-1}(J)|\le|I|\le C_{a,c,\epsilon}
       \bigl(\log(e/r)\bigr)^{-1-1/(1+\epsilon)} .
\]
The mass-distribution principle gives positive Hausdorff measure for \(h_{1+1/(1+\epsilon)}\). Explicitly, sum the last bound over any sufficiently fine interval cover of \(B_a(T)\). For any given \(s<2\), take \(\epsilon>0\) with \(s<1+1/(1+\epsilon)\); the ratio of \(h_s\) to this smaller gauge tends to infinity at zero, so the \(h_s\) measure is infinite. This proves Theorem A.

## 4. Attractor: separated angular partitions

Define \(\mathcal P_n\) to be the angular partition on the circle formed by the first \(n\) points \(0,\{\rho\},\ldots,\{(n-1)\rho\}\), written on \([0,1]\) with the cut at 0. Each cell is an open interval with the two inside limiting values allowed in its output cover. By (2), the diameter of the corresponding output interval is at most \(\sum_{j\ge n}(1-a)a^{j-1}=a^{n-1}\); every internal separating jump has length at least \((1-a)a^{n-2}\) when \(n\ge2\). The \(n\) output intervals cover \(K_{a,\rho}\). This gives finite \(\mathcal H^{h_1}\), as in [JO, Theorem 6.3].

Recall the elementary continued-fraction estimates for consecutive convergents \(p/q,p'/Q\), with \(q<Q\) away from the initial duplicate denominator:
\[
 |\rho-p/q|<1/(qQ),\qquad
 \min_{1\le d<Q}\|d\rho\|=\|q\rho\|>1/(q+Q).
 \tag{4}
\]
Here \(\|u\|\) is distance to the nearest integer. Indeed the complete quotient \(t'=[a_{k+1};a_{k+2},\ldots]\) gives \(|q\rho-p|=1/(qt'+q_{k-1})\), strictly between \(1/(Q+q)\) and \(1/Q\), for \(Q=a_{k+1}q+q_{k-1}\). For any integers \(u,d\) with \(0<d<Q\), expand \((u,d)=R(p,q)+S(p',Q)\) in the integral convergent basis. If \(S=0\) then \(R\ne0\) and the error has magnitude at least \(|q\rho-p|\). Otherwise \(R\) and \(S\) have opposite signs, so their error terms have the same sign because the consecutive convergent errors have opposite signs. Again \(|d\rho-u|\ge |q\rho-p|\). Taking \(d=q\) gives equality in the minimum. Only these standard estimates, not the three-gap theorem, are needed.

For any \(q\le n<Q\), the largest angular gap of \(\mathcal P_n\) is at most \(3/q\): the first \(q\) orbit points each lie within \(1/Q\le1/q\) of a different mesh point \(j p/q\), so every point on the circle lies within \(1/(2q)+1/Q\) of the cut set. For the smallest angular gap of \(\mathcal P_n\), every nonzero difference of the orbit indices has size less than \(Q\), so (4) gives a lower bound \(1/(q+Q)\). If the partial quotients are bounded then \(Q/q\) is uniformly bounded; thus all gaps of \(\mathcal P_n\) have lengths between positive constant multiples of \(1/n\).

For this bounded case, take an output interval of diameter \(r\) and choose \(n\asymp_a\log(e/r)\) small enough that all first \(n-1\) jumps are larger than \(r\) (for example \(n=\lfloor\log(1/r)/(2\log(1/a))\rfloor\) for small \(r\)). Its inverse image is confined to a single angular cell except for finitely many angular endpoints of zero mass. Thus its \(\nu\)-mass is \(O_\rho(1/n)=O_{a,\rho}(h_1(r))\). For the lower bound at a point \(y\in K_{a,\rho}\), take instead \(n\asymp_a\log(e/r)\) large enough that \(a^{n-1}\le r\). One of the covering intervals at depth \(n\) contains \(y\), is entirely inside \([y-r,y+r]\), and carries at least the angular length of its cell, which is \(\gg_\rho 1/n\). This also handles both values at every jump and 0 and 1. The two inequalities give the stated Ahlfors bounds and positive \(h_1\) measure.

For the normalization statement, \(h_s(ar)/h_s(r)\to1\), so affine similarities of ratio \(a\) preserve \(\mathcal H^{h_s}\) (apply the limit bound to small covers and then to inverse images). The one-sided invariant set \(\Lambda_0\) from [JO, Section 8] differs from \(K_{a,\rho}\) by a countable set, and \(f_-\) is a bijection on \(\Lambda_0\) with two disjoint affine branches. Additivity of Hausdorff measure on Borel sets therefore shows that the finite positive restriction to \(K_{a,\rho}\), after normalization, is invariant for \(f_-\). It equals \(\nu\) by [JO, Theorem 9.3] (or by transferring unique ergodicity of irrational rotation through the angular bijection).

## 5. Attractor: an adaptive two-depth cover

Assume the partial quotients are unbounded, so along a subsequence of consecutive convergents \(p/q,p'/Q\) the ratio \(Q/q\) tends to infinity. We prove a finite cover estimate for any integer \(N\) with \(q\le N<Q/4\). At depth \(N\) every orbit point is at circular distance less than \(N/(qQ)\) from the rational mesh point with the same index for rotation \(p/q\), by (4). The \(q\) circular neighbourhoods of these mesh points of radius \(N/(qQ)\) are disjoint; each contains a depth-\(N\) point because \(N\ge q\). In each neighbourhood take the closed circular arc from its first to its last depth-\(N\) point in the local circular order (a singleton is allowed). These arcs have total angular length at most \(2N/Q\). The \(q\) angular gaps between arcs are cells of \(\mathcal P_N\), since the arcs contain all depth-\(N\) orbit points and have endpoints in that orbit segment.

For each remaining part, inside the \(q\) arcs, refine to the partition \(\mathcal P_Q\). Its endpoints include those of \(\mathcal P_N\); hence the arcs are unions of whole fine cells and endpoints. Any arc at the cut at 0 is interpreted on the circle first and then split at 0, which is an endpoint of both partitions. By (4), each fine cell has angular length greater than \(1/(q+Q)>1/(2Q)\). Thus the total number of fine cells needed inside the arcs is at most \(4N\). The image of every angular endpoint is covered by the adjacent cell's inside endpoint on the appropriate side; this follows also by taking the closed output intervals of the resulting mixed-depth partition of the circle. A degenerate cluster arc does not leave any uncovered side.

We have obtained an output cover using \(q\) intervals of diameter at most \(a^{N-1}\) and at most \(4N\) intervals of diameter at most \(a^{Q-1}\). For \(h_1\) its cost is at most
\[
 C_a (q/N+N/Q).
 \tag{5}
\]
Use \(N=\lfloor\sqrt{qQ}\rfloor\) on the subsequence with \(Q/q\to\infty\). For all sufficiently large elements \(q\le N<Q/4\); the cost tends to zero, and the maximum diameter tends to zero. This proves the zero-measure half of Theorem B.

A useful optional corollary shows why the statement at \(s=1\) need not settle the exponent at every slope. Put \(\kappa=\limsup_k \log q_{k+1}/\log q_k\in[1,\infty]\). Define the logarithmic exponent as \(\inf\{s>0:\mathcal H^{h_s}(K_{a,\rho})=0\}\). Then it lies in
\[
 [1/\kappa,\;1/\sqrt{\kappa}]
 \tag{6}
\]
with \(1/\infty=0\). For finite \(\kappa\) the largest angular cell at depth \(n\) is \(O(n^{-1/(\kappa+\eta)})\) for each \(\eta>0\), by the mesh argument with \(q\le n<Q\le q^{\kappa+\eta}\) eventually. The same pushforward lower bound as in Section 4 applies for the gauge \(h_{1/(\kappa+\eta)}\). For the upper bound use the cover of this section at \(s\in(0,1)\), with cost \(O_{a,s}(q/N^s+N/Q^s)\) and \(N=\lfloor(qQ^s)^{1/(s+1)}\rfloor\). If \(s>1/\sqrt{\kappa}\) and \(s<1\), there is a subsequence with \(Q\ge q^{1/s^2+\eta}\) for some \(\eta>0\); then \(N/Q\to0\) and both costs are \(O((q/Q^{s^2})^{1/(s+1)})\to0\). Gauges \(s>1\) had zero measure already by the uniform-depth cover. This proves (6), including the infinite-\(\kappa\) case by taking arbitrarily small \(s\). In particular when \(\kappa=1\), the exponent is one even if the critical measure vanishes. We do not claim the bounds coincide at other finite \(\kappa\).

## Reference key

[JO] Svante Janson and Anders Öberg, *A piecewise contractive dynamical system and Phragmén's election method*, Bulletin de la Société Mathématique de France **147** (2019), 395–441, DOI 10.24033/bsmf.2787. The journal numbering is used throughout. See UPSTREAM.md for the source locations and closely related results.
