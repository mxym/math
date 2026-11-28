# Exact Hausdorff and packing measures from rotation gaps

## 1. Setting and statement

Let \(0<\rho<1\) be irrational and put \(x_j=\{j\rho\}\) for \(j\geq 1\). Let \((w_j)_{j\geq 1}\) be any strictly positive summable sequence, and let \(\tau_m=\sum_{j\geq m}w_j\). On \([0,1]\) define
\[
 F(t)=\sum_{x_j\leq t}w_j,\qquad K=\overline{F([0,1])},\qquad
 \nu=F_*\operatorname{Leb}_{[0,1]}.
\]
The convention for the gauge Hausdorff measure \(\mathcal H^h\) is to sum \(h\) of diameters, with no additional normalizing constant. Assume \(h\) is continuous, nonnegative and nondecreasing, \(h(0)=0\), and
\[
 \lim_{m\to\infty}m h(w_m)=\lim_{m\to\infty}m h(\tau_m)=\eta
 \quad\text{for some }0<\eta<\infty.                                      \tag{1}
\]
Only the values of \(h\) near zero matter. No monotonicity of the weights is assumed.

Regard the circle as having circumference one. Let \(\mathcal P_n\) be its open gaps cut by the \(n\) points \(\{j\rho\}\), \(0\leq j<n\), and write
\[
 L_n=\max_{I\in\mathcal P_n}|I|,\qquad
 D_\circ(\rho)=\limsup_{n\to\infty} nL_n .                                \tag{2}
\]
This definition uses the **full** length of a circular gap. It is not the nearest-point dispersion on an interval, and on a circle the nearest-point radius would be half our length.

**Theorem.** For every Borel set \(E\subseteq K\),
\[
 \boxed{\ \mathcal H^h(E)=\frac{\eta}{D_\circ(\rho)}\,\nu(E)\ }.             \tag{3}
\]
Here \(1/\infty=0\). In particular, the total measure is positive exactly for slopes with bounded partial quotients, and its value is \(\eta/D_\circ(\rho)\), not just comparable to that number.

The companion result uses centered Euclidean packing measure with the same diameter convention. Let \(\mathcal L(\rho)=\limsup_{j\to\infty}(j\|j\rho\|)^{-1}\) be the classical Lagrange number. For bounded partial quotients, the packing measure on every Borel \(E\subseteq K\) equals \(\eta\mathcal L(\rho)\nu(E)\). For unbounded partial quotients it is infinite whenever \(E\) has positive \(\nu\)-outer mass, and is not sigma-finite on \(K\). The two arithmetic constants also determine the typical upper and lower centered densities of \(\nu\).

The proof first replaces the geometric gauge by an exact measure on a first-separator metric. It then identifies the almost-everywhere maximal upper density of angular cells with a global limsup of their largest lengths. Both steps concern the full measure, not only an upper bound from one partition.

## 2. First separators: from any fine cover to the same angular cylinders

Absolute convergence and the density of the cut orbit imply that \(F\) is strictly increasing and right-continuous. Its left value at \(x_j\) is \(F(x_j^-)=F(x_j)-w_j\). Every point of \(K\) is a right value \(F(t)\) or its left limit \(F(t^-)\): a sequence of arguments has a convergent subsequence in \([0,1]\), and one may select a further subsequence on the same side of the limit. At a noncut the two values coincide. At the endpoints we use \(F(0)=0\) and \(F(1)=\sum_jw_j\); neither endpoint is a cut \(x_j\).

For \(u\in K\) put \(s_j(u)=1\) if \(u\geq F(x_j)\), and zero otherwise. In particular, the two endpoints of the gap at \(x_j\) have different bits. For all \(u\in K\),
\[
 u=\sum_j w_j s_j(u).
\]
Indeed the representation of a right value includes exactly the cuts at or below its argument; the representation of a left value includes precisely the strictly earlier cuts. Consequently, distinct points have a first differing bit \(m\). Write \(d(u,v)=1/m\) for such points and \(d(u,u)=0\). Common bit prefixes give the ultrametric inequality. Each bit is nondecreasing in \(u\); hence the difference of the right-hand sums for \(u<v\) is the sum of the weights at the differing bits, without cancellation.

For an arbitrary subset \(S\subseteq K\) with at least two points, let \(m\) be the least over all its pairs of their first differing indices. This least integer is attained. All points of \(S\) agree at earlier indices, so
\[
 \operatorname{diam}_d S=1/m,\qquad
 w_m\leq\operatorname{diam}_{\mathbb R} S\leq\tau_m.                       \tag{4}
\]
The two notions of a fine cover are uniformly equivalent: large \(m\) bounds Euclidean diameter by \(\tau_m\to0\), and small Euclidean diameter excludes each finite list of first separators since its weights have positive minimum. Using (1) and monotonicity of \(h\) in (4), for each \(\varepsilon>0\) the cost of every sufficiently fine cover element lies between \((\eta-\varepsilon)\operatorname{diam}_d S\) and \((\eta+\varepsilon)\operatorname{diam}_d S\). Singletons cost zero in both measures. Intersecting any cover of \(E\) with \(K\) does not increase its cost. Taking the two cover infima and passing to arbitrarily fine covers gives
\[
  \mathcal H^h_{\mathbb R}(E)=\eta\,\mathcal H^1_d(E).                     \tag{5}
\]
The same observations show the two metrics give the same compact topology. The definition by arbitrary sets is equivalent to the usual open-cover version here: a subset has open neighborhoods of diameter arbitrarily close to its own by metric enlargements and continuity of the gauge.

The level-\(n\) cylinders are the sets of equal bits at indices \(1,\dots,n-1\); they are disjoint, clopen, and subordinate to the open gaps of \(\mathcal P_n\). Explicitly, for the angular gap from \(a\) to \(b\) in the order on \([0,1]\), the associated cylinder lies between \(F(a)\) and \(F(b^-)\), inclusive, where the outer endpoints use the conventions above. The circle is cut at zero for this description. The cylinder has \(\nu\)-mass \(b-a\): the gaps' angular endpoint sets have zero Lebesgue mass. Every point of \(K\) lies in one cylinder at each level, including the two distinct endpoint values at any interior cut.

For a level-\(n\) cylinder \(C\) let \(m(C)\) be the index of the first new cut in its corresponding open angular gap, so \(m(C)\geq n\). Its two gap endpoints at that new cut are in \(C\) and differ at bit \(m(C)\). Thus \(C\) is unchanged through level \(m(C)\), and
\[
     \operatorname{diam}_d C=1/m(C),\qquad
     \nu(C)=|I_{m(C)}|.                                                  \tag{6}
\]
In particular, **any** subset of \(K\) of positive \(d\)-diameter \(1/m\) is contained in a level-\(m\) cylinder of the same diameter: its points share bits before \(m\) and some pair differs at \(m\). This justifies using cylinders for the measure of arbitrary covered sets, even where a Euclidean interval includes a cut endpoint.

## 3. Bounded partial quotients: a global maximum is a typical limsup

We use two elementary continued-fraction facts. For consecutive convergents with denominators \(q,Q\), the rational approximant with denominator \(q\) differs from \(\rho\) by less than \(1/(qQ)\); among \(0<j<Q\), the distance of \(j\rho\) to the nearest integer is at least \(|q\rho-p|>1/(q+Q)\), where \(p/q\) is that convergent. For \(q\leq n<Q\), this bounds the minimum circular spacing in \(\mathcal P_n\) below by \(1/(q+Q)\). The first \(q\) points form a perturbation of the mesh of spacing \(1/q\) by displacements of size less than \(1/Q\), so they have maximum gap at most \(1/q+2/Q\leq 3/q\). Extra cuts only decrease maximum length. If the partial quotients are bounded, \(Q/q\) is bounded and there exist positive constants \(c,C\) such that
\[
           c/n\leq |I|\leq C/n\quad (I\in\mathcal P_n).                   \tag{7}
\]
Constants can absorb finitely many initial levels; \(1\leq D_\circ\leq C\) since the lengths sum to one.

First note \(\mathcal H^1_d\ll\nu\). For a \(\nu\)-null subset take an open neighborhood \(U\subseteq K\) of arbitrarily small \(\nu\)-mass, by outer regularity. Fix any large lower depth \(n_0\) and select all inclusion-maximal cylinders contained in \(U\) from levels \(n\geq n_0\). These exist for every point of \(U\): there are arbitrarily fine cylinders around it, and there are only finitely many levels between any one of them and \(n_0\). Distinct maximal cylinders are disjoint, by prefix nesting. The diameter of a level-\(n\) cylinder is at most \(1/n\), which by (7) is at most its mass divided by \(c\). The sum of diameters is thus at most \(\nu(U)/c\). Let \(n_0\) grow and \(\nu(U)\) tend to zero.

For each angle \(t\) outside the two-sided cut orbit, let \(I_n(t)\) be its unique open gap and define
\[
              G(t)=\limsup_{n\to\infty}n|I_n(t)|.
\]
Translation by \(\rho\) changes the cuts \(0,\dots,n-1\) to indices \(1,\dots,n\); the partition \(\mathcal P_{n+1}\) adds just the cut at zero. The translated gap about \(t+\rho\) eventually avoids zero, since its length tends to zero while \(t+\rho\neq0\) on the circle. Thus \(|I_{n+1}(t+\rho)|=|I_n(t)|\) eventually. The limsup \(G\) is rotationally invariant and is constant almost everywhere by ergodicity. Its value is at most \(D_\circ\).

To obtain the reverse inequality choose a sequence of depths \(n\to\infty\) with \(nL_n\to D_\circ\), and at each take a gap \(I\) of length \(L_n\). Fix \(0<\delta<\min(1/2,c/(2C))\) and let \(v=\lfloor\delta n\rfloor\). Each of the arcs \(I-j\rho\), \(0\leq j<v\), lies in some \(\mathcal P_{n-v}\) gap. Indeed any cut of that partition in the translated open arc would translate back to an original cut of index at most \(n-v-1+j<n\). These \(v\) arcs are disjoint: their initial endpoints are a translate of \(v\) consecutive orbit points, whose minimum circular spacing by (7) is at least \(c/v>C/n\). Their union has mass \(vL_n\geq v/n\). Along the chosen subsequence the limsup of the unions has Lebesgue measure at least \(\delta\), since the union over any tail has at least the supremum of the measures over that tail. On this positive-measure set, ignoring the cut orbit, \(G(t)\geq (1-\delta)D_\circ\) by taking the levels \(n-v\). Since \(G\) is almost everywhere constant, letting \(\delta\) tend to zero yields
\[
                     G(t)=D_\circ\quad\text{almost everywhere}.           \tag{8}
\]
No independence or mixing of the translated arcs across levels is needed.

## 4. Bounded partial quotients: exact Hausdorff content in the limit

For each sufficiently deep cylinder \(C\), (2) and (6) give
\[
        \nu(C)\leq (D_\circ+\varepsilon)\operatorname{diam}_d C .
\]
The preserved-diameter cylinder substitution of Section 2 applies to every nonsingleton in a sufficiently fine cover. A countable union of singletons is \(\nu\)-null since \(F\) is injective and Lebesgue measure is nonatomic. Summing the mass inequalities over any such cover proves the lower bound \(\mathcal H^1_d(E)\geq\nu(E)/(D_\circ+\varepsilon)\).

Conversely, for \(u=F(t)\) at an angle satisfying (8), the level-\(n\) cylinders \(C_n(u)\) have
\[
   \limsup_n m(C_n(u))\nu(C_n(u))=D_\circ .
\]
The inequality from below follows from \(m(C_n(u))\geq n\) and \(\nu(C_n(u))=|I_n(t)|\). For the other inequality each \(C_n(u)\) is also a level-\(m(C_n(u))\) cylinder, so the global bound (2) applies and \(m(C_n(u))\to\infty\). This means each point of a \(\nu\)-full set has arbitrarily fine cylinders with \(\nu(C)\geq (D_\circ-\varepsilon)\operatorname{diam}_d C\). Choose \(0<\varepsilon<D_\circ\) and an open \(U\supseteq E\) with \(\nu(U)\leq \nu(E)+\varepsilon\). For any prescribed lower depth, take the inclusion-maximal eligible cylinders in \(U\) from levels at least that deep. They cover the points of \(E\) in the full set and are disjoint. Their total cost is at most \(\nu(U)/(D_\circ-\varepsilon)\); the exceptional subset of \(E\) is \(\mathcal H^1_d\)-null by Section 3. Letting depth grow and \(\varepsilon\downarrow0\) proves the matching upper bound.

## 5. Unbounded partial quotients: a two-depth cover of vanishing cost

Choose consecutive convergent denominators \(q,Q\) along a sequence with \(Q/q\to\infty\). Set \(n=\lfloor\sqrt{qQ}\rfloor\). A point \(\{j\rho\}\) with \(0\leq j<n\) is within circular distance \(n/(qQ)\) of \(\{jp/q\}\). All cuts at a given mesh location arise from the same congruence class modulo \(q\); their errors before reducing modulo one have the same sign. Thus the cluster hull, the shortest interval containing that cluster within the small mesh neighborhood, has length at most \(2n/(qQ)\). These hulls are disjoint for large \(Q/q\), every mesh point has a nonempty cluster since \(n\geq q\), and each hull has its extremes at actual cuts of level \(n\). A hull at the zero mesh location has zero as an endpoint; the other hulls lie away from zero.

Keep the \(q\) between-cluster cells at level \(n\). Within the hulls use the level-\(Q\) cells. At that level their lengths exceed \(1/(q+Q)\geq 1/(2Q)\); since the hulls' total length is at most \(2n/Q\), at most \(4n\) of those cells are needed. This is a genuine cylinder cover of all of \(K\): the hulls and the between-cluster cells are unions of angular cells, and replacing all cylinders in a hull by their descendants also retains each split endpoint in the appropriate cylinder. A singleton angular hull merely contributes no within-hull cells, not a missing branch. The diameters in the cover are all at most \(1/n\), and the total cost is at most
\[
                            q/n+4n/Q\longrightarrow0 .
\]
This proves \(\mathcal H^1_d(K)=0\), and hence the same for every subset.

To check the coefficient in (3), instead choose \(n'=\lfloor Q/8\rfloor\), which exceeds \(q\) eventually. The \(q\) clusters then lie in disjoint mesh neighborhoods of radius at most \(1/(8q)\). The gap between adjacent neighborhoods has length at least \(3/(4q)\), hence \(n'L_{n'}\) is unbounded as \(Q/q\to\infty\). Thus \(D_\circ=\infty\) in this case. This completes the proof of (3).

## 6. Evaluation and scope

Write the convergents as \(p_k/q_k\), the partial quotients as \(a_k\), and \(\varepsilon_k=|q_k\rho-p_k|\). Let \(u_k=q_{k-1}/q_k\) and \(v_k=\varepsilon_{k-1}/\varepsilon_k=[a_{k+1};a_{k+2},\dots]\). The determinant of consecutive convergents gives \(q_k\varepsilon_{k-1}+q_{k-1}\varepsilon_k=1\). For large \(k\), use the classical three-gap block formula (Lagarias, Lemma 2.1(ii), transcribing Slater's formula). In the block
\[
 n=(j+1)q_k+q_{k-1}+r+1,\quad
 0\leq j<a_{k+1},\quad 0\leq r<q_k ,
\]
the largest gap is \(\varepsilon_{k-1}-j\varepsilon_k\) unless \(r=q_k-1\), when that gap length disappears. At \(r=q_k-2\) the length occurs; the last depth has largest length at most this value. Therefore the largest product \(nL_n\) in the block differs by at most \(\varepsilon_{k-1}<1/q_k\) from
\(((j+2)q_k+q_{k-1})(\varepsilon_{k-1}-j\varepsilon_k)\). The estimate is uniform over \(j\), and the blocks partition all sufficiently large depths. Consequently
\[
 D_\circ(\rho)=\limsup_{k\to\infty}\ 
      \max_{0\leq j<a_{k+1}}\frac{(j+2+u_k)(v_k-j)}{v_k+u_k}.              \tag{9}
\]
The extra \(+1\) in \(n\) is because the cited block index uses the number of cuts minus one, whereas here we count *all* cuts including zero.

For an eventually all-one continued fraction, \(v_k=\varphi\) eventually and \(u_k\to1/\varphi\), with \(\varphi=(1+\sqrt5)/2\). Only \(j=0\) occurs in (9), which gives \(\varphi^3/\sqrt5=1+2/\sqrt5\). For all other slopes there are infinitely many \(a_{k+1}\geq2\); at these indices \(j=0\) gives \(2+u_k(v_k-2)/(v_k+u_k)\geq2\). Thus among slopes the sharp maximum in (3) for \(E=K\) and fixed \(\eta\) is \(\eta/(1+2/\sqrt5)\), attained exactly by eventual all-one continued fractions; every other slope gives total measure at most \(\eta/2\). These are evaluations of the angular factor, not a new circular dispersion spectrum.

For the irrational contracted rotation with contraction \(0<a<1\), Janson and Öberg identify its limit set with the closed range of \(F\) with \(w_j=(1-a)a^{j-1}\) and its invariant probability with \(\nu\) (see UPSTREAM.md). With \(h(r)=1/\log(e/r)\) near zero, (1) holds with \(\eta=1/\log(1/a)\). Thus for this gauge the exact total measure of that limit set is
\[
          \frac{1}{\log(1/a)\,D_\circ(\rho)} .
\]
One may replace \(\log(e/r)\) by \(\log(1/r)\) sufficiently near zero without changing the measure. The errors incurred by the two versions tend to zero relatively on fine covers.

For a further direct application of (1), suppose \(-\log w_j\sim c_0j^\beta\) with \(c_0,\beta>0\). Then \(-\log\tau_j\sim c_0j^\beta\): the lower bound on \(\tau_j\) is \(w_j\), and for \(0<2\epsilon<c_0\) and \(j\) sufficiently large,
\[
 \tau_j\leq e^{-(c_0-2\epsilon)j^\beta}\sum_{k\geq 1}e^{-\epsilon k^\beta}.
\]
The gauge \((\log(e/r))^{-1/\beta}\) then gives \(\eta=c_0^{-1/\beta}\). This Hausdorff theorem does not identify Hausdorff measures for weights that lack (1), arbitrary rearrangements of the same gaps, or the Hausdorff measure of the parameter set. In the bounded-type calculation it is crucial that the same point sees enough large cells at arbitrarily fine scales; averaging gap lengths or covering just once at a maximizing depth does not give the constant in (3).

## 7. The exact transfer for centered packing is different

We use the usual Euclidean centered packing measure with gauge \(h\) of ball diameters. Precisely, the packing premeasure of a set \(E\) is the limit, as \(\delta\downarrow0\), of the supremum of \(\sum_i h(2r_i)\) for disjoint open intervals \(B(u_i,r_i)\) centered at \(u_i\in E\) and \(2r_i\leq\delta\). The packing outer measure \(\mathcal P^h(E)\) is the infimum over countable covers \(E\subseteq\bigcup_j E_j\) of the sums of the premeasures of \(E_j\). Closed instead of open balls give the same value by shrinking radii and using continuity of \(h\), first for finite subfamilies. Countable packing sums can also be approximated by finite subfamilies. This is not the variant that allows intervals with arbitrary centers to touch the set.

Define the depth packing premeasure on \(K\) as follows. At cutoff \(N\), take the supremum of \(\sum_i 1/n_i\) over pairwise disjoint cylinders \(C_{n_i}\) at depths \(n_i\geq N\), each meeting \(E\); then let \(N\to\infty\). The depth packing outer measure, denoted \(\mathcal P_{\mathrm{dep}}\), is formed from this premeasure by countable covers. A cylinder can exist unchanged at several depths; its *chosen depth* is used in this operation. This distinction from its actual first-separator diameter is needed for packing.

**Packing-transfer lemma.** Under (1), for any subset \(E\subseteq K\),
\[
                \mathcal P^h(E)=\eta\,\mathcal P_{\mathrm{dep}}(E).        \tag{10}
\]
More generally, this transfer holds if the cuts \(x_j\) are any distinct dense sequence in \((0,1)\), without a rotation assumption.

First, (1) forces \(h\) to be slowly varying at zero: for every fixed \(c>0\),
\[
                         h(cr)/h(r)\longrightarrow1.                      \tag{11}
\]
To prove this, fix \(A>1\) and \(1<B<A\). For all sufficiently large \(m\) and all \(m\leq j\leq\lfloor Bm\rfloor\), (1) gives \(h(w_j)>h(\tau_{\lfloor Am\rfloor})\), uniformly in this range: after multiplication by \(m\) the first term is bounded below in the limit by \(\eta/B\) and the second tends to \(\eta/A\). By monotonicity \(w_j>\tau_{\lfloor Am\rfloor}\). Summing over those \(j\) proves
\[
                 \tau_{\lfloor Am\rfloor}/\tau_m=O_A(1/m).
\]
For \(r\in(\tau_{m+1},\tau_m]\) and fixed \(0<\epsilon<1\), it follows that
\(\tau_{\lfloor(1+\epsilon)m\rfloor}\leq cr\leq \tau_{\lfloor(1-\epsilon)m\rfloor}\)
for large \(m\). On the left, apply the tail ratio at \(m+1\) with any \(A<1+\epsilon\); on the right, apply it at \(\lfloor(1-\epsilon)m\rfloor\) with any \(1<A<1/(1-\epsilon)\). Meanwhile \(m h(r)\to\eta\) by squeezing between the two consecutive tails. Applying monotonicity and (1) at the displaced indices and letting \(\epsilon\downarrow0\) proves (11). The argument requires no monotonicity of the single weights.

Given a fine Euclidean packing with centers in \(E\), choose \(m\) for each radius \(r\) by \(\tau_{m+1}<r\leq\tau_m\). The level-\((m+2)\) cylinder of its center lies inside the ball: bits before \(m+2\) agree, and by (4) all distances within it are at most \(\tau_{m+2}<r\). These cylinders are pairwise disjoint and meet \(E\). The cost \(h(2r)\) is \((\eta+o(1))/(m+2)\), uniformly over the radii under a cutoff tending to zero, by (1) and (11).

Conversely, take a fine collection of disjoint depth cylinders meeting \(E\). For a cylinder at depth \(n\geq2\), choose one center in \(C_n\cap E\) and use radius
\[
                       r_n=\tfrac13\min_{1\leq j<n} w_j .
\]
If two such cylinders at depths \(n,n'\) are disjoint, their center bits must differ at some index \(j<\min(n,n')\); both radii are at most \(w_j/3\), whereas their centers have distance at least \(w_j\). Thus the ordinary Euclidean intervals are disjoint even when neighboring cylinders have very different depths. Also
\[
        n\,h\!\left(\min_{1\leq j<n}w_j\right)\longrightarrow\eta.
\]
The upper bound follows from \(j=n-1\). For the lower bound \(h(w_j)\geq(\eta-\varepsilon)/j\geq(\eta-\varepsilon)/n\) for all sufficiently large \(j<n\), and the finitely many smaller indices have strictly positive gauge values. (If \(h(w_j)=0\) at one positive weight, monotonicity would contradict (1) for all sufficiently far weights.) Then (11) gives \(h(2r_n)=(\eta+o(1))/n\). All radii tend to zero. The two constructions compare the premeasures in both directions with exact ratio \(\eta\). Infimizing over countable covers proves (10); in taking this infimum one may restrict the covering sets to subsets of \(K\) by monotonicity.

The same comparison also has a pointwise form, useful independently of outer measures. Write \(\operatorname{limext}\) for either liminf on both sides or limsup on both sides. For every \(u\in K\),
\[
 \operatorname{limext}_{r\downarrow0}
       \frac{\nu(B(u,r))}{h(2r)}
       =\frac1\eta\,\operatorname{limext}_{n\to\infty} n\,\nu(C_n(u)).
                                                                             \tag{12}
\]
For \(\tau_{m+1}<r\leq\tau_m\), the inclusion of \(C_{m+2}(u)\) was just proved. For any \(0<\epsilon<1\), the same uniform comparison of \(h(w_j)\) and \(h(\tau_m)\) shows \(w_j>\tau_m\) for all \(j<\lfloor(1-\epsilon)m\rfloor\) and sufficiently large \(m\), treating finitely many initial indices by strict positivity of their weights. Therefore \(B(u,r)\cap K\) is contained in \(C_{\lfloor(1-\epsilon)m\rfloor}(u)\). The values \(m+2\) and \(\lfloor(1-\epsilon)m\rfloor\) both run through all sufficiently large positive integers as \(m\to\infty\). For reverse inequalities one may take \(r=\tau_m\), so the comparison covers every such \(m\). Since \(m h(2r)\to\eta\), these two inclusions squeeze the respective extremal limits up to \(1/(1-\epsilon)\). Let \(\epsilon\downarrow0\). The assertion allows a limit of zero or infinity and includes both sides of every split cut.

## 8. The Lagrange constant is the packing factor

Define the lower angular constant and the classical Lagrange number by
\[
 d_\circ=\liminf_{n\to\infty} n\min_{I\in\mathcal P_n}|I|,
 \qquad \mathcal L(\rho)=\limsup_{j\to\infty}(j\|j\rho\|)^{-1},
\]
with \(\|x\|\) the distance to the nearest integer. We use the reciprocal convention for \(d_\circ\), so \(d_\circ=1/\mathcal L(\rho)\). Indeed the smallest circular gap at level \(n\geq2\) is \(\min_{1\leq j<n}\|j\rho\|\). For \(q_k<n\leq q_{k+1}\), best approximation gives the value \(\varepsilon_k\). The least normalized value \(n\varepsilon_k\) in this block is \((q_k+1)\varepsilon_k\), and \(\varepsilon_k\to0\). The same best-approximation intervals show the Lagrange limsup can be taken over the convergent denominators. Thus
\[
         d_\circ=\liminf_k q_k\varepsilon_k
             =1/\mathcal L(\rho),\qquad
         \mathcal L(\rho)=\limsup_k(v_k+u_k),                              \tag{13}
\]
using the notation and determinant identity of Section 6.

For Lebesgue almost every \(t\),
\[
                     \liminf_n n|I_n(t)|=d_\circ .                          \tag{14}
\]
To prove this, the liminf is invariant under translation by \(\rho\) by the same one-new-cut argument of Section 3; the resulting difference on the normalized values is just \(|I_n(t)|\to0\). Ergodicity makes it constant almost everywhere. Its value is at least \(d_\circ\).

If \(d_\circ>0\), take a sequence of depths with \(n\min|I|\to d_\circ\). At each such depth let \(J\) be a shortest gap of length \(l\) and take \(v=\lfloor\delta n\rfloor\) for fixed \(0<\delta<1/2\). The \(v\) translates \(J+j\rho\), \(0\leq j<v\), are disjoint open arcs, since the minimum spacing of their start points is at least the minimum spacing of the first \(n\) cuts, namely \(l\). Their endpoints are all cuts of \(\mathcal P_{n+v}\). Thus each arc, even if split by extra cuts, contains only level-\((n+v)\) gaps of length at most \(l\). The union of translates has mass \(vl\to\delta d_\circ>0\). Its limsup has positive mass and gives the upper bound \((1+\delta)d_\circ\) for the constant. Let \(\delta\downarrow0\).

If \(d_\circ=0\), take consecutive convergent denominators \(q,Q\) with \(Q/q\to\infty\). Fix \(0<\delta<1/2\), let \(n=\lfloor\delta Q\rfloor\), and \(v=\lfloor n/2\rfloor\). The pairs of cuts of indices \(j,j+q\), for \(0\leq j<v\), all occur at level \(n\) for large \(Q/q\). Their shorter intervening arcs have the smallest possible pair distance \(\varepsilon=|q\rho-p|\) at that level. Each such arc is a genuine gap and they are distinct, so their union has mass \(v\varepsilon\geq v/(q+Q)\) bounded below by a positive constant depending only on \(\delta\). At any noncut in the union the normalized length is \(n\varepsilon\leq \delta\). Again the limsup of such unions has positive mass. Invariance and \(\delta\downarrow0\) give (14) in this case.

For completeness, the upper density in Section 3 is also \(D_\circ=\infty\) almost everywhere in this case: the between-cluster cells at levels \(n'=\lfloor Q/8\rfloor\) have length at least \(3/(4q)\) and their union has mass at least \(3/4\). Along the chosen subsequence their normalized length diverges. The invariant limsup is therefore infinite on a positive-measure set, hence almost everywhere. Combining with (12) identifies the typical lower and upper **centered** densities exactly as \(d_\circ/\eta\) and \(D_\circ/\eta\), respectively, at all slopes. This pointwise statement is distinct from a direct application of a density theorem to the Hausdorff measure of arbitrary covers.

**Packing theorem.** If \(\rho\) has bounded partial quotients, for every Borel \(E\subseteq K\),
\[
                    \mathcal P^h(E)=\eta\,\mathcal L(\rho)\,\nu(E).        \tag{15}
\]
If the partial quotients are unbounded, \(\mathcal P^h(E)=\infty\) whenever \(E\) has positive \(\nu\)-outer mass. In particular \(\mathcal P^h|_K\) is then not sigma-finite. No assertion about every \(\nu\)-null set is implied.

Here is a proof at the level of premeasures and the countable-cover operation, so no exact normalization is borrowed from a general packing density theorem. For large depths \(n\) all level-\(n\) cylinders satisfy \(\nu(C)\geq (d_\circ-\epsilon)/n\). If \(d_\circ>0\), take \(0<\epsilon<d_\circ\). For any fixed cylinder \(C_0\), a sufficiently deep cylinder meeting \(C_0\) is contained in \(C_0\). Hence its depth packing premeasure is at most \(\nu(C_0)/(d_\circ-\epsilon)\), by disjointness. Given any Borel \(E\), take an open neighborhood of nearly the same \(\nu\)-mass and cover that neighborhood by its maximal contained cylinders, which are disjoint; their summed premeasure gives \(\mathcal P_{\mathrm{dep}}(E)\leq\nu(E)/(d_\circ-\epsilon)\) after outer regularity.

For the opposite inequality let \(\epsilon>0\), also allowing \(d_\circ=0\). For \(\nu\)-almost every \(u\in K\), (14) gives arbitrarily deep cylinders \(C_n(u)\) with \(n\nu(C_n(u))\leq d_\circ+\epsilon\). For any set \(A\subseteq K\), take the inclusion-maximal such cylinders at or above a fixed lower depth which contain a good point of \(A\). Distinct chosen cylinders are disjoint. Each may occur at more than one qualifying depth; select any qualifying depth for its cost. The union covers all good points of \(A\), and has mass at least \(\nu^*(A)\) because the exceptional set is \(\nu\)-null. The summed depth cost is at least \(\nu^*(A)/(d_\circ+\epsilon)\); this holds for each lower depth. Thus the depth premeasure of every set \(A\) obeys this lower bound. A countable cover of \(E\) has \(\sum_j\nu^*(A_j)\geq\nu^*(E)\), so the bound remains true after forming the outer measure. Letting \(\epsilon\downarrow0\) and using (10) proves the theorem. When \(d_\circ=0\), every set of finite packing measure must be \(\nu\)-null, which precludes a countable finite-measure cover of \(K\).

Thus the upper and lower angular density mechanisms give two different arithmetic spectra as exact geometric constants: reciprocal circular dispersion for Hausdorff measure, and the Lagrange number itself for packing measure. In particular for the contracted rotation at the inverse-logarithmic gauge, the factors are \(1/(\log(1/a)D_\circ)\) and \(\mathcal L(\rho)/\log(1/a)\). At an eventual all-one slope, these become \(1/((1+2/\sqrt5)\log(1/a))\) and \(\sqrt5/\log(1/a)\). No novelty is claimed for either arithmetic spectrum on its own.
