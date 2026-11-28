# Exact finite-horizon carry memory for common unipotent filtrations

## 1. Model, shape, and count

Let \(A_1,\ldots,A_h\) be integer invertible matrices, and put \(N_i=A_i-I\). Assume they have a common nilpotent filtration: there is an \(s\) such that every product of \(s\) members of \(\{N_i\}\), in any order and with repetitions, is zero. This includes a freely switched family simultaneously conjugate to upper unitriangular matrices. No pairwise commutativity or inverse generators are required. Let \(D\) be a fixed finite set of integral digits containing the full integer cube about zero of radius at least \(2+2\max_i\|A_i\|_\infty\). Each letter independently chooses \(i,a\) and updates \(x\mapsto A_i x+a\), starting at zero. The final readout is full exact equality to zero, with \(n\) prefix and \(m\) suffix letters.

Let \(P_n\) consist of all carries reachable from zero in exactly \(n\) steps and \(Q_m\) of carries erasable to zero in exactly \(m\) steps. The latter is also the reachable set for the alphabet of inverse affine transitions \(x\mapsto A_i^{-1}x-A_i^{-1}a\). A fixed suffix word is invertible affine and so accepts at most one prior carry; every member of \(Q_m\) is accepted by some suffix. Thus the exact minimal number of distinct residuals at this split is
\[
    M(n,m)=|P_n\cap Q_m|+\mathbf 1_{\{P_n\not\subseteq Q_m\}}.                     \tag{1}
\]
Nonerasable reachable carries all have the all-reject residual. This is the exact minimum count at the indicated split, not the state count of one machine required to work at all stream positions.

Take the intrinsic rational filtration \(F^0=\mathbb Q^d\), \(F^{j+1}=\sum_i N_i F^j\). These are nested (equivalently \(F^j\) is the span of images of all length-\(j\) products). Take \(s\) minimal with \(F^s=0\), and fix rational coordinates in complements of \(F^{j+1}\) inside \(F^j\). Write \(V_j\) for the coordinate block of weight \(j+1\); in these coordinates \(F^j\) is the sum of the blocks with indices at least \(j\). Let \(S\) be the matrix sending these coordinates to the original ones, and use
\[
 \Lambda=S^{-1}\mathbb Z^d,\qquad
 \Delta_t|_{V_j}=t^{j+1}I,\qquad
 q=\sum_{j=0}^{s-1}(j+1)\dim V_j .
\]
Let \(L_i\) be the part of \(S^{-1}N_iS\) mapping each \(V_j\) into \(V_{j+1}\); it raises degree exactly once. Let \(E=\pi_0\operatorname{conv}(S^{-1}D)\), where \(\pi_0\) projects to \(V_0\). Define \(K_+\) to be the closure of time-one endpoints from zero for
\[
    v'=L(t)v+u(t),\qquad L(t)\in\operatorname{conv}\{L_i\},\quad u(t)\in E,           \tag{2}
\]
with bounded measurable controls and the two choices independent. Define \(K_-\) using the negatives of the same linear and translation controls. These are compact bodies; they need not be treated as convex. They each contain a ball centered at zero.

**Theorem.** There is a fixed constant \(C\) such that, for all sufficiently large \(n\), the normalized \(P_n\) lies between the lattice intersections of \(\Delta_{1-Cn^{-1/s}}K_+\) and \(\Delta_{1+Cn^{-1/s}}K_+\) with the normalized lattice \(\Delta_{1/n}\Lambda\). The analogous inclusions hold for \(Q_n,K_-\). In particular, for \(m/n\) in any fixed compact positive interval,
\[
 M(n,m)=
   \frac{n^q}{\operatorname{covol}\Lambda}\,
      \operatorname{vol}\bigl(K_+\cap\Delta_{m/n} K_-\bigr)
       +O(n^{q-1/s}),                                                             \tag{3}
\]
uniformly there. The split needs \(q\log_2 n+O(1)\) bits. If \(m\to\infty\) and \(m/n\to0\), eventually \(Q_m\subseteq P_n\) and the leading count is \(m^q\operatorname{vol}(K_-)/\operatorname{covol}\Lambda\). The reverse statement holds if \(n\to\infty\) and \(m/n\to\infty\).

The lattice inclusions make (3) strictly stronger than an estimate of a relaxed reachable set or of its convex hull. They require no asymptotic growth of the alphabet. Section 6 gives an explicit Jordan moment formula for one quasi-unipotent base, including nontrivial root-of-unity factors.

## 2. Uniform relaxed approximation

We write the proof in adapted coordinates and use an arbitrary fixed Euclidean norm there. A normalized forward step at mesh \(1/N\), for a fixed letter \(i,a\), has the form
\[
 v\longmapsto v+N^{-1}(L_i v+\pi_0 S^{-1}a)+O(N^{-2})(1+\|v\|).                   \tag{4}
\]
Indeed a block from \(V_j\) to \(V_{j+b}\) in \(N_i\) costs \(N^{-b}\) under \(\Delta_{1/N}\) conjugation, and the weight-one part of a scaled digit is precisely \(N^{-1}\pi_0 S^{-1}a\). Every original \(A_i\) is unipotent, with integer inverse, and \(A_i^{-1}-I=-N_i+N_i^2-\cdots\). Their joint filtration is the same: the inverse differences are sums of products of the \(N_i\), and conversely. Their first graded parts are \(-L_i\), and the inverse digit \(-A_i^{-1}a\) has weight-one part \(-\pi_0 S^{-1}a\). This proves the backward counterpart.

Both normalized discrete processes of at most \(2N\) steps and continuous processes of duration at most two have uniformly bounded states from zero, by Gronwall or by multiplying the factors \(1+O(1/N)\). The normalized linear parts of any such discrete product and inverse product are uniformly bounded: every individual factor or inverse is \(I+O(1/N)\). The continuous homogeneous transfers and their inverses obey the same boundedness by the integral equation.

Interpret the control in (2) as a measurable probability vector \(\alpha_e(t)\) on the finite set of paired letters \(e=(i,a)\), weighting the affine vector fields \(L_i v+\pi_0 S^{-1}a\). This is equivalent because the convex hull of a Cartesian product of finite sets is the product of their convex hulls. For example choose measurable barycentric weights in fixed triangulations of the two polytopes and take their product. With a piecewise constant pure letter each step, its exact ODE flow differs from (4) by \(O(N^{-2})\) on the bounded region. Thus every length-\(N\) word has its normalized endpoint within \(O(1/N)\) of \(K_+\), uniformly.

Conversely a relaxed trajectory can be approximated by a pure mesh-\(1/N\) word with endpoint error \(O(1/N)\). To see this, average the \(\alpha_e\) on each cell to get a probability vector there. Maintain the vector of cumulative intended counts minus chosen counts. Add the new probability vector, then choose a letter with maximal discrepancy and subtract one from its entry. The intermediate sum is one, so that entry was positive. Inductively, after each choice every entry is greater than \(-1\), and their sum is zero; thus their absolute values are bounded by the number of letters, independent of \(N\). It follows that each integrated continuous-control discrepancy
\[
     D_e(t)=\int_0^t (\mathbf 1_{\{\text{rounded letter}=e\}}-\alpha_e(u))\,du
\]
is \(O(1/N)\) uniformly in time, including partial cells. This is a finite simple form of sum-up rounding.

Along the relaxed trajectory \(v(t)\), every vector field \(F_e(v(t))=L_i v(t)+\pi_0 S^{-1}a\) is uniformly bounded and Lipschitz in \(t\). Integrating \(F_e(v(t))\,dD_e(t)\) by parts is therefore \(O(1/N)\) uniformly, without continuity of the controls. The difference of relaxed and pure trajectories satisfies this forcing bound plus a Lipschitz-in-state integral of their difference. Gronwall gives \(O(1/N)\). Finally use the step-flow approximation (4). The uniform bound persists for points in the endpoint closure. Thus the normalized discrete sets and \(K_\pm\) are within Hausdorff distance \(O(1/N)\). This argument alone would allow lattice holes; the next sections rule them out away from the boundary.

The reachable body for duration \(t>0\) is \(\Delta_t K_\pm\). In fact \(\Delta_t L_i\Delta_t^{-1}=tL_i\) and \(\Delta_t u=tu\) on \(V_0\); the path \(r\mapsto \Delta_t v(r/t)\) solves the same controlled equation with time-scaled controls. Uniform boundedness gives compactness of the endpoint closures. Duration bodies are nested because any extra time can be inserted at zero at the beginning with zero additive control.

## 3. A single reserve schedule fills a ball

Although the full switched reachable body may be nonconvex, for each sign there is one fixed finite schedule of pure linear modes over time one for which varying only small additive controls fills a convex body with an origin ball. We prove the positive case; for the negative case replace \(L_i\) by \(-L_i\).

The span of \(gV_0\) for all finite products \(g\) of positive-time exponentials \(\exp(tL_i)\), \(t\ge0\), is the whole space. It is a finite-dimensional subspace invariant under left multiplication by each such exponential; taking a one-sided derivative at zero makes it invariant under every \(L_i\). But \(V_{j+1}=\sum_i L_i V_j\) in the associated graded space, by the definition of \(F^j\). Starting from \(V_0\) therefore generates each block.

We require the spanning transfers to occur within **one** schedule. Build it from its end going backwards. Its current suffix transfer \(g\) is invertible. All additional earlier blocks extend it to transfers \(g g'\) with \(g'\) in the exponential monoid, whose images of \(V_0\) still span the whole space. If the transfers collected so far span only a proper subspace, choose and append an earlier finite chain of blocks giving a new vector outside that span. Repeat at most \(d\) times. If necessary give the word a positive duration by adding an arbitrary small interval. Normalize the total duration to one; simultaneously scaling all durations conjugates every transfer by a grading dilation, and preserves \(V_0\). Thus the spanning property still holds. Along this fixed schedule the transfer \(G(1,t)\) from time \(t\) to time one varies continuously, including at mode changes, and the spaces \(G(1,t)V_0\) span the entire space.

Project the real original-coordinate unit cube \([-1,1]^d\) to \(V_0\) via \(\pi_0 S^{-1}\), giving a polytope containing an origin ball on that block. Vary the additive control in precisely this smaller polytope, keeping the chosen linear schedule. The resulting endpoint closure is convex. Its support in direction \(\xi\) is the integral of the cubical support in the pulled-back direction \(G(1,t)^\top \xi\) projected to \(V_0\): this follows by maximizing each linear integrand, choosing a maximizing vertex with a fixed tie rule. For any nonzero \(\xi\) that pulled-back direction is nonzero at some time by spanning, and continuity makes the support integral strictly positive. Compactness of the unit sphere gives a positive origin-ball radius.

There are exact discrete versions of this fixed schedule with \(b\) steps: round its finitely many segment boundaries to multiples of \(1/b\). Over this schedule allow each step a real additive control in the original unit cube, not just its possible discrete digits. Under \(\Delta_{1/b}S^{-1}\), the convex endpoint sets converge in support to the preceding smaller body. Indeed normalized transferred digits are \(b^{-1}\) times the corresponding continuous transfer of their grade-zero projection plus \(O(b^{-2})\) per step, by (4) and the uniform product bounds. The finitely many rounded boundaries change each transfer by \(O(1/b)\); the Riemann sums of the continuous transfer supports then give uniform convergence. The support inequality for all unit directions implies that the relaxed reserve sets contain a fixed origin ball in normalized coordinates for all sufficiently large \(b\). This holds for backward linear modes as well using arbitrary real unit-cube translation controls at that stage.

A reserve endpoint in the **integer** lattice is actually attainable, provided it is in this relaxed body. Take a real reserve path realizing the endpoint, round its intermediate original coordinates, and leave the integer endpoints fixed. At a forward step the adjusted digit \(u+e'-A_i e\) is integral, with sup norm at most \(1+(1+\|A_i\|_\infty)/2\), where \(e,e'\) are rounding errors. At a backward step the additive inverse digit is \(u+e'-A_i^{-1}e\), integral; the original digit it requires is \(-A_i u-A_i e'+e\), of norm at most \(3\|A_i\|_\infty/2+1/2\). Both bounds fit the fixed cube. Thus the actual \(b\)-step forward and backward reserve sets along these known schedules contain all lattice points in the normalized origin ball. This exact repair is independent of the intended switch word used for the main portion.

## 4. Integer saturation and the boundary

First, for either sign write \(K\) for its limit shape. There is a constant \(c>0\) such that
\[
                K+\mathrm B(0,c\varepsilon^s)
                      \ \subseteq\ \Delta_{1+\varepsilon}K,
                   \qquad 0<\varepsilon\le1.                                    \tag{5}
\]
To prove it, place the small continuous reserve schedule of §3, time-scaled to length \(\varepsilon\), **before** any time-one trajectory. Its additive endpoint body contains \(\Delta_\varepsilon\) of a fixed centered ball and therefore a Euclidean ball of radius proportional to \(\varepsilon^s\). Propagation along the main trajectory is by the uniformly invertible homogeneous transfer of that trajectory. Starting from any small reserve endpoint adds its transfer to the old endpoint, without changing the main controls. This fills the claimed neighborhood at every old endpoint, with uniform radius; taking closures preserves inclusion. The duration identity of §2 gives the right side. In particular \(\Delta_{1-\eta}K\) sits in the interior of \(K\) with a uniform Euclidean margin proportional to \(\eta^s\) for \(0<\eta\le1/2\): apply (5) at duration \(1-\eta\) with remaining factor \(1/(1-\eta)\). This argument does not need convexity of the full \(K\).

For lower lattice saturation at horizon \(N\), reserve the **first**
\[
                        b=\lceil C_0 N^{1-1/s}\rceil
\]
steps, choosing \(C_0\) sufficiently large and fixed. Let \(x\in\mathbb Z^d\) have \(\Delta_{1/N}S^{-1}x\in\Delta_{(N-b)/N}K\). By the time scaling and §2, some pure \(N-b\) step main word, starting from zero, has endpoint \(y\) within \(O(1/N)\) of this target in \(N\)-normalized coordinates. The constant is uniform since \(N-b\) is eventually comparable to \(N\). Let \(A\) be its homogeneous product, using either sign. The integral correction
\[
                              z=A^{-1}(x-y)
\]
is the carry needed at the beginning of that word. The normalized inverse product is uniformly bounded, so every block of \(\Delta_{1/N} S^{-1}z\) has norm \(O(1/N)\). In the reserve normalization the weight-\(w\) block has size at most \(C_1 C_0^{-w} N^{-1+w/s}\), since \(\Delta_{1/b}=\Delta_{N/b}\Delta_{1/N}\). This lies in the ball of §3 after choosing \(C_0\) large, as \(w\le s\). If \(s=1\), this choice also makes the fixed reserve length large enough for that ball. The exact integer reserve reaches \(z\); the main word now reaches \(x\). This establishes the lower sandwich with \(1-O(N^{-1/s})\).

For the upper inclusion, §2 gives additive error \(O(1/N)\), and (5) absorbs that error into \(\Delta_{1+O(N^{-1/s})}K\). All actual scaled carries lie on \(\Delta_{1/N}\Lambda\). Both signs have the asserted two-sided lattice sandwich.

## 5. Counting the intersection

Let \(\tau=m/n\) stay in a fixed compact positive interval. After scaling both sets by \(n\), the backwards body at its own scale becomes \(\Delta_\tau K_-\); both lattice sets lie on the same \(\mathcal L_n=\Delta_{1/n}\Lambda\). Thus their intersection is squeezed by the lattice intersections of \(\Delta_{1\pm O(n^{-1/s})}\) of
\[
                             H_\tau=K_+\cap \Delta_\tau K_-.
\]
The shapes \(H_\tau\) contain origin balls uniformly and are bounded uniformly. They inherit (5) uniformly: applying the property to each body separately yields a neighborhood in the intersection of their common anisotropic dilates, which is the dilate of the intersection. Applying the same fact after scaling proves a uniform interior margin for \(\Delta_{1-\eta}H_\tau\) of order \(\eta^s\). Every fundamental lattice cell has diameter \(O(1/n)\) and volume \(n^{-q}\operatorname{covol}\Lambda\). By these boundary margins, the union of cells anchored at lattice points in \(H_\tau\) contains \(\Delta_{1-O(n^{-1/s})}H_\tau\) and lies within \(\Delta_{1+O(n^{-1/s})}H_\tau\). Use the same bounds for its nearby dilates. The anisotropic dilation changes volume by \(t^q\). This proves (3), including its uniform error, after accounting for the at-most-one extra residual in (1). It also proves every shape being counted has a measure-zero boundary, without presupposing smoothness.

When \(m/n\to0\) the outer bound for normalized \(Q_m\) on the \(n\)-scale tends to zero, and the inner \(P_n\) contains all lattice points of a fixed origin ball there. This proves eventual literal set containment and the smaller-horizon asymptotic by counting \(Q_m\) alone. The reverse case follows with the signs exchanged.

## 6. One quasi-unipotent matrix and an explicit constant

Let instead \(A\in\operatorname{GL}_d(\mathbb Z)\) be a single fixed matrix all of whose eigenvalues have modulus one. Each conjugate of each eigenvalue then also has modulus one, so by the elementary Kronecker theorem they are roots of unity. Choose \(\nu\) with \(B=A^\nu\) unipotent, and require that \(D\) contain the integer cube of radius \(2+2\|B\|_\infty\). Form macro alphabet \(C=\sum_{0\le l<\nu} A^l D\), which contains \(D\). Applying the theorem to \(B\) and \(C\) yields the full split asymptotic with forward macro length \(k=\lfloor n/\nu\rfloor\) and backward \(j=\lfloor m/\nu\rfloor\), and \(j/k\) in place of \(m/n\). To handle remainders, the forward original set at \(n=\nu k+r_0\) is the macro set plus \(B^k\sum_{0\le l<r_0}A^lD\). This last set contains zero, and has scaled diameter \(O(1/k)\), by the normalized product bound and the fact that all possible remainder digits lie in a fixed finite set. Backwards the macro step alphabet is \(-B^{-1}C\); the formula has the analogous fixed remainder transported by \(B^{-k}\). Thus the same lattice sandwiches hold for all original horizons, and the errors remain \(O(k^{q-1/s})\) at comparable macro lengths.

Choose rational Jordan coordinates for \(B\); for a block of length \(\ell\), its row \(i\) has weight \(\ell-i+1\). If \(E^\mathrm{tail}\) is the projection of \(\operatorname{conv}(S^{-1} C)\) to the last coordinate of each block, the positive body is convex with support
\[
     h_{K_+}(\xi)=\int_0^1 h_{E^\mathrm{tail}}\bigl(\Phi(t)^\top\xi\bigr)\,dt,
 \qquad (\Phi(t)u)_{\ell,i}=t^{\ell-i}u_\ell/(\ell-i)! .
\]
The negative body has the corresponding formula with \(-\Phi(-t)\). Here the fixed grade-raising matrix is the standard nilpotent block shift; exponentiating it gives the displayed columns. In this case \(q=\sum_\ell \ell(\ell+1)/2\), summing over blocks with multiplicity.

### A sharp two-dimensional illustration


For \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\) and a symmetric integer cube of radius \(R\), the forward body in coordinates \((x,y)\) is the range of \((\int_0^1 t u(t)\,dt,\int_0^1u(t)\,dt)\) for \(|u(t)|\le R\). The slice at \(y\) is
\[
                 y/2-(R^2-y^2)/(4R)\ \le x\le\ y/2+(R^2-y^2)/(4R),\qquad |y|\le R .
\]
Indeed, among functions of integral \(y\), the largest first moment takes \(u=R\) on the last interval of length \((1+y/R)/2\) and \(-R\) before it: the sign change at the switching time makes the difference of first moments from any other such function nonnegative. Reflecting time gives the minimum, and convexity fills the interval. The backward body is reflection in the \(y\)-axis. Thus at \(\tau=1\) the intersection slice length is \((R^2-y^2)/(2R)-|y|\) if \(|y|\le R(\sqrt2-1)\), and is zero otherwise. Integration gives
\[
                \operatorname{vol}(Z_+\cap Z_-)=R^2(4\sqrt2-5)/3 .
\]
This is the leading coefficient of the split state count at equal horizons, with exponent three, under the fixed cube hypothesis. It differs from the volume of either relaxed reach body alone.

For this special two-dimensional cube one can independently count exact finite slices even at smaller nonzero integer \(R\). For a fixed integer total \(y\) of \(k\) second-coordinate digits, the first-coordinate moment \(\sum_{l=0}^{k-1}l y_l\) runs through every integer between the greedily left-packed and right-packed values. Indeed whenever some positive shifted mass is to the left of a nonfull later slot, an adjacent transfer exists; one unit raises the moment exactly by one, until the right-packed maximum is reached. The first input coordinates add the interval \([-kR,kR]\). In reverse the weights are \(-1,-2,\ldots,-k\), so the corresponding moment interval is reflected and then shifted by \(-y\) before adding the same first-coordinate interval. These identities give the exact lattice intersection row formula used in the replay, separately from the general filling proof.

The scope is full integer equality with freely chosen switches under a common nilpotent filtration, or one quasi-unipotent base as above and a rich fixed alphabet. General graph constraints, moving readouts or arbitrary mixed spectra are not included in this quantitative theorem.
