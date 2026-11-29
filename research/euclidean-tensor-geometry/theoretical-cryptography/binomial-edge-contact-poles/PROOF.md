# Optimal faces, jet components, and local contact poles

## 1. Setup and conclusions

Fix a finite simple graph \(G=(V,E)\), \(n=|V|\), \(m\ge2\) rows, and a nonzero integer precision vector \(b\ge0\). Discard edges of precision zero and write \(B=\max_e b_e\ge1\). Fix a labelled direction pattern: some vertices are zero, in a set \(Z\), and each other vertex is marked by the projective direction of its nonzero column. An edge of positive precision must not join incompatible nonzero marks. This is the necessary compatibility of the given residue with the first edge equations. The geometric point \(z\) can be over any algebraically closed field. For finite-ring counts use a fixed residue tuple over \(\mathbb F_q\) with the same pattern, whenever that pattern is available.

At scale \(N\ge1\) impose the two-row minors on edge \(e\) to order \(Nb_e\) in length \(NB\). Let \(g_z(Nb)\) be the codimension along \(z\) of this geometric contact locus, namely the ambient dimension minus the largest dimension of an irreducible component meeting the residue fibre. Write \(C_z(N)\) for the number of components of this largest dimension **among those meeting the fibre**. Write \(A_{q,z}(N)\) for the number of actual tuples with the specified residue over any finite commutative chain ring of length \(NB\) and residue size \(q\).

For real \(a\in[0,B]^V\), put
\[
 f_b(a)=m\sum_v a_v+(m-1)\max_{F\ {\rm forest}}\sum_{uv\in F}(b_{uv}-a_u-a_v).
\tag{1}
\]
Define a finite family of polytopes \(Q_{\mathcal W}\) by assigning the zero vertices to blocks indexed by the anchor directions, with a dummy block if there are no anchors. All anchors of a given direction are in the corresponding block. Impose \(a_v=0\) at anchors and \(a_u+a_v\ge b_e\) at every edge crossing blocks, in addition to the box. Let
\[
 h=\min_{\mathcal W}\min_{a\in Q_{\mathcal W}}f_b(a),\quad
 M_{\mathcal W}=\{a\in Q_{\mathcal W}:f_b(a)=h\},\quad
 \delta=\max_{M_{\mathcal W}\ne\varnothing}\dim M_{\mathcal W},\quad
 \Gamma=mnB-h .
\tag{2}
\]
All these are finite rational polyhedral calculations; no complexity bound on computing \(\delta\) is asserted. The slope \(h\) is the support of the anchored edge polytope [A, equation (8)].

**Theorem A (geometry and arithmetic defect).** The function \(g_z(Nb)-Nh\) is eventually periodic and nonnegative. The sequence \(C_z(N)\) is eventually quasi-polynomial, of degree at most \(\delta\) in every residue class. For some positive integer \(p\), at every \(N=pt>0\) the codimension is \(Nh\), and \(C_z(pt)\) is a polynomial in \(t\) of exact degree \(\delta\). For every \(N\), the components counted by \(C_z(N)\) are in bijection with the distinct minimum-codimension integer valuation profiles satisfying the closure conditions, not actual fixed-residue profiles.

**Theorem B (exact polynomial factor and dominant pole).** For each fixed \(q\) and available residue pattern,
\[
                  A_{q,z}(N)=\Theta_{q,\mathrm{data}}\!\left(N^\delta q^{\Gamma N}\right).
\tag{3}
\]
The series \(\sum_{N\ge1}A_{q,z}(N)T^N\) is rational, with a positive real pole at \(T=q^{-\Gamma}\) of order exactly \(\delta+1\). More precisely, on each class modulo some common integer, the sequence is eventually a finite sum of polynomials in \(N\) times \(q^{\gamma N}\) with rational \(\gamma\), with leading term \(c\,N^\delta q^{\Gamma N}\) for a positive \(c\) in that class. The count and its asymptotic do not distinguish chain rings with the same \(q\) and length. Constants in (3) are not claimed uniform as \(q\) varies.

**Theorem C (arbitrary exact defect period).** For every \(k\ge2\) explicitly described connected planar subcubic graphs of treewidth at most two have, in two rows and at the origin, codimension at uniform length \(N\) of
\[
                       g_0(N\mathbf1)=(6k-3)N-\lfloor N/k\rfloor .
\tag{4}
\]
Their normalized defect has least period exactly \(k\), without a transient. This is the same family as in [L, §6], where its threshold but not its finite jet codimensions were computed.

## 2. From strata to components

We recall the needed statements from [A] to distinguish two uses of the residue. A valuation profile at length \(NB\) is an integer \(a_v\in[0,NB]\), with \(a_v=NB\) for a zero column. This fixes a locally closed irreducible geometric stratum, by normalizing primitive projective directions separately over open charts of each first-level component. At subsequent layers there are \(m-1\) free coordinates per component and one independent unit scalar per nonzero column. The same construction works with unequal edge precisions: the qualifying minimum depth for edge \(e=uv\) is
\[
             \tau_e=(Nb_e-a_u-a_v)_+.
\]
At level \(j\) use the vertices with \(NB-a_v\ge j\) and edges with \(\tau_e\ge j\). Writing \(c_j\) for the component counts, the geometric dimension is \(\sum_v(NB-a_v)+(m-1)\sum_j c_j\). A single greedy maximum forest realizes the rank at every positive threshold. Hence the codimension of this stratum is \(f_{Nb}(a)\) in the notation (1).

A stratum closure meets the residue fibre if and only if \(a_v=0\) at all anchors and the first-level component containing any anchors has a single marked direction. Necessity uses the closed two-row residue minors between anchor columns, and sufficiency chooses compatible directions then scales temporarily nonzero residue columns with prescribed residue zero down to zero. This is precisely the union of the integer points of \(NQ_{\mathcal W}\). It differs from the condition for a true tuple of fixed residue, which additionally requires \(a_v\ge1\) at each \(v\in Z\), including any entirely zero columns. Raising zero-vertex valuations cannot violate the cross inequalities of the chosen branch.

A finite locally closed irreducible stratification of a variety presents it as the finite union of the closures. Its components are the inclusion-maximal such closures. A stratum of largest dimension among the closures meeting the fibre must already be a component: a component containing it meets the fibre and cannot have larger dimension. Two such strata cannot have the same closure, since each would then be a dense relatively open subset of one irreducible closure while the two strata are disjoint. Conversely every component of maximum eligible dimension is the closure of one stratum. Thus
\[
 g_z(Nb)=\min_{a\in\mathbb Z^V\cap\bigcup_{\mathcal W}NQ_{\mathcal W}}
                   f_{Nb}(a),
\tag{5}
\]
and \(C_z(N)\) is the number of optimizing integer \(a\)'s. In particular, multiple eligible assignments for a single \(a\) must not overcount a component.

## 3. Stable defect and Ehrhart growth

For a fixed branch \(\mathcal W\), let \(h_{\mathcal W}\) be its real minimum at \(b\), and \(g_{\mathcal W}(N)\) its integer minimum at \(Nb\). This branch is nonempty: set all zero-valued residue columns' normalized valuations to \(B\), and the anchors to zero. Rounding up an optimum of the real problem preserves all crossing constraints, costs at most \(m|Z|\) in the linear part, and increases no forest weight. Therefore
\[
           Nh_{\mathcal W}\ \le g_{\mathcal W}(N)
                 \ \le Nh_{\mathcal W}+m|Z| .
\]
Since this is a rational linear epigraph problem, choose a rational minimizing \(a\), with a positive denominator \(p_{\mathcal W}\) clearing its coordinates. The integral minimum is exact at scale \(p_{\mathcal W}\): evaluation at the scaled point gives the continuous minimum. Also \(g_{\mathcal W}\) is subadditive in the positive scale, since branch feasibility is additive and the maximum of forest linear forms is subadditive. Hence the defect \(g_{\mathcal W}(N)-Nh_{\mathcal W}\) is nonincreasing under \(N\mapsto N+p_{\mathcal W}\). On each such progression it takes values from a bounded set with successive distinct values at integer gaps, because \(p_{\mathcal W}h_{\mathcal W}\) is an integer. It therefore stabilizes. Branches with \(h_{\mathcal W}>h\) are eventually not optimal, by their strict linear gap and the uniformly bounded error on the optimal branches. Taking the minimum over branches at slope \(h\) proves eventual periodicity with a period dividing a common multiple of their \(p_{\mathcal W}\)'s. This conclusion does not require subadditivity across different branches.

The optimizing profiles in (5) form a Presburger-definable set in the integer variables \((N,a)\), with the graph and \(b\) fixed. Feasibility is a finite union of systems of linear inequalities. The value is specified by finitely many forest inequalities and equality for some maximizing forest, and being a minimizer says there is no feasible \(a'\) of smaller value. The fibres are finite. Woods's counting theorem [W, Theorem 1.10] makes \(C_z(N)\) a piecewise quasi-polynomial, hence eventually quasi-polynomial in this single parameter.

For the asserted degree, a useful elementary gap bound is the following. On a fixed branch with \(M_{\mathcal W}\ne\varnothing\),
\[
       f_b(a)-h \ \ge \ c_{\mathcal W}
                        \operatorname{dist}(a,M_{\mathcal W})
                   \quad(a\in Q_{\mathcal W})
\tag{6}
\]
for some \(c_{\mathcal W}>0\). Take a finite polyhedral subdivision by maximizing forest. In any closed cell on which the function attains \(h\), write \(a\) as a convex combination of vertices. The total coefficient of its suboptimal vertices is at most the gap divided by the smallest positive gap at these finitely many vertices. Moving that total mass to the convex hull of its optimal vertices changes \(a\) by at most the diameter times this coefficient; if all mass was on suboptimal vertices any optimal vertex suffices. A cell never attaining \(h\) has a positive uniform gap, so the bound follows there by boundedness. This proves (6), including cells entirely optimal.

For large \(N\), all minimizing profiles lie in slope-\(h\) branches and, by (6) and the rounding bound, within a bounded distance of some \(NM_{\mathcal W}\). For a fixed compact polytope of dimension \(d\), its \(N\)-dilate can be covered by \(O(N^d)\) unit balls in the ambient space, by a grid in its own affine span. Thickening these balls by a fixed distance still gives \(O(N^d)\) ambient lattice points. Thus \(C_z(N)=O(N^\delta)\), giving the upper degree bound in every residue class.

Choose \(p\) clearing the vertex denominators of every nonempty \(M_{\mathcal W}\) and every nonempty intersection of such polytopes. Include intersections because they need not stay integral just because all constituent polytopes are integral. On scales \(N=pt\), an optimum is integral and all optimizing profiles belong exactly to \(\bigcup_{\mathcal W}N M_{\mathcal W}\). Inclusion-exclusion and the ordinary Ehrhart polynomial of each integral dilation \(p\bigcap_{\mathcal W\in S}M_{\mathcal W}\) give a single polynomial in \(t\) for all \(t\ge1\) [BR, Chapter 3]. Its degree is at most \(\delta\) and at least \(\delta\) because the union contains a lattice polytope of that dimension, whose lattice count has positive leading coefficient. This proves Theorem A. No claim that the exact top-component counts on every residue class have degree \(\delta\) is needed.

## 4. Finite residues and the main pole

By the exact fixed-residue formula of [A], a permitted actual profile \(a\) contributes a positive factor times \(q^{mnBN-f_{Nb}(a)}\). For fixed \(q,m,V\), the factor is drawn from a finite set of positive constants: it depends on the number of nonzero primitive columns, the number of first-level components and the number of those components carrying marks. It is independent of higher-level topology beyond the dimension already included. Thus the count can be bounded above and below by the analogous sum of \(q^{mnBN-f_{Nb}(a)}\), with an absolute-to-the-fixed-data positive factor in either direction.

For an upper bound, count a profile once per branch containing it, which can only increase the sum. A branch with \(h_{\mathcal W}>h\) has \(O(N^n)\) profiles and an exponential penalty from \(h_{\mathcal W}-h\). For a slope-\(h\) branch, stratify by the deficit \(\Delta=f_{Nb}(a)-Nh\) in intervals \([j,j+1)\), \(j\ge0\). By (6), the profiles in this interval lie within distance \(O(j+1)\) of \(NM_{\mathcal W}\). Cover that set by \(O(N^\delta)\) unit balls; the number of lattice points within distance \(O(j+1)\) of any ball is \(O((j+1)^n)\). The geometric weights \(q^{-j}\) are summable against \((j+1)^n\). This gives the upper bound of (3), also for the branches without minimizers.

For the lower bound choose a branch with \(\dim M_{\mathcal W}=\delta\). Pack \(\Omega(N^\delta)\) points into \(NM_{\mathcal W}\) with pairwise sup-norm distance greater than three; a fixed relative-dimensional ball inside the polytope or a rectangular grid inside it gives such a packing. At each zero vertex replace the coordinate by the greater of one and its ceiling. Leave the anchor coordinates at zero. This gives valid actual profiles in the same branch: no coordinate exceeds \(NB\), and each cross inequality can only improve. The forest term never increases and the cost rises at most \(m|Z|\). Distinct packed points give distinct rounded profiles since the coordinate errors are at most one. Each new profile therefore contributes at least a constant times \(q^{\Gamma N}\), proving the lower bound. This accounts even for optimal closure profiles that cannot themselves have the actual specified residue.

To prove rationality, partition the nonnegative \((N,a)\)-cone with \(0\le a_v\le NB\) by residue and active-vertex tests \((a_v=0,\ a_v>0,\ a_v=NB)\), by the signs of \(Nb_e-a_u-a_v\), and by a lexicographically chosen maximizing forest. All boundaries are homogeneous rational hyperplanes. On each relatively open polyhedral cell, feasibility of the true residues and first-level directions is constant, the prefactor in the exact count is constant, and the exponent \(mnBN-f_{Nb}(a)\) is an integral linear form on the lattice. Use the actual zero-residue constraints on integer coordinates as strict \(a_v>0\), so no translation is necessary. The cells of positive scale can be summed by dividing rational cones into simplicial cones and using the usual lattice-point geometric series in each. In a simplicial cone, its finite half-open fundamental parallelepiped supplies a numerator, and its nonzero ray generators each contribute a factor \(1-q^\alpha T^\beta\), with integer \(\alpha\) and positive integer \(\beta\). Positivity of \(\beta\) holds because \(N=0\) forces \(a=0\). Relatively open boundaries are handled by subtraction of their finitely many faces; each lattice profile was assigned to exactly one initial cell. This gives a rational function with only denominators of the stated form.

Partial fractions therefore give, on classes modulo a common multiple of the \(\beta\)'s, a finite sum of polynomials in \(N\) times \(q^{\gamma N}\) for rational \(\gamma\), apart from finitely many initial terms. The two-sided bounds (3) imply that the leading term on every class has exponent \(\Gamma\), degree \(\delta\), and a positive coefficient. On the positive real axis the same bounds give growth of the generating series comparable to \((1-q^\Gamma T)^{-\delta-1}\) as \(T\) increases to \(q^{-\Gamma}\). Since the series is rational, the pole at this positive point has order exactly \(\delta+1\). If instead one uses normalized measures of the fixed residue cylinders over a discrete valuation ring, multiply each coefficient by \(q^{-mn(NB-1)}\); the pole order is unchanged and the positive pole moves to \(q^h\). No resolution-based claim about other poles or monodromy is made.

A small example shows why the polynomial factor contains information different from the slope. In two rows take the path \(A-u-B\) with both endpoints nonzero and the middle residue zero, and both required precisions equal to one before scaling. If endpoint directions agree, the normalized middle valuation can vary over \([0,1]\) while (1) has constant value two: both edge weights are \(1-a_u\). If the endpoint directions differ, \(a_u=1\) is forced, again giving two. Thus the slopes and zero patterns agree, but the maximum dimension of the minimizing sets is one in the first case and zero in the second. For actual finite residues the exact counts at scale \(N\) are respectively
\[
        [1+(q-1)(N-1)]q^{4N-4},\qquad q^{4N-4}.
\tag{7}
\]
Indeed \(a_u=N\) contributes \(q^{4N-4}\) (the middle column is zero). For each \(1\le a_u<N\), both anchors and the middle direction agree for their first \(N-a_u\) layers and thereafter only the separate anchors are active. This gives \((q-1)q^{4N-4}\) by the fixed-residue formula, and these levels are disallowed for unlike endpoint directions. The corresponding numbers of optimizing closure profiles are \(N+1\) and one, respectively, since \(a_u=0\) is additionally allowed in the first closure problem.

## 5. Exact defects of arbitrary least period

Take \(k\ge2\). In the family from [L, §6], the core is the \(3k\)-cycle consisting of segments \(L_i-R_i-C_i-L_{i+1}\), \(1\le i\le k\), with \(L_{k+1}=L_1\). For each \(i<k\) add the path \(R_i-A_i-B_i-L_{i+1}\) and a leaf at each of \(A_i,B_i\). The graph is connected, simple, planar and subcubic, and has treewidth at most two by attaching the bags for the side paths to a width-two cycle decomposition. At two rows its origin slope is \(6k-3-1/k\) by the forest/dual certificates of [L], hence (5) gives the integer lower bound given by taking the ceiling of \(N\) times that slope.

For the matching upper bound at every integer \(N\ge1\), put \(v_i=\lfloor iN/k\rfloor\) for \(0\le i\le k\), and take
\[
 a_{L_i}=v_{i-1},\quad a_{R_i}=N-v_i,\quad
 a_{A_i}=v_i,\quad a_{B_i}=N-v_i,\quad
 a_{C_i}=a_{\rm leaves}=0 .
\]
The last pair \(A_i,B_i\) is used only when \(i<k\). All weights on the three-edge side paths are zero. The selected core edge \(L_iR_i\) has weight \(v_i-v_{i-1}\), whose minimum over \(i\) equals \(\lfloor N/k\rfloor\). Each other core edge has weight at least that minimum: before the wrap, its two possible forms are \(v_i,N-v_i\), and both wrap edges have weight \(N\). All leaf weights are nonnegative. Thus the maximum forest term is the sum of all core and leaf weights minus \(\lfloor N/k\rfloor\), valid also when that minimum is zero. In the sum of the linear term and all core and leaf weights, the core vertices calibrate with their internal degree two. The vertices \(A_i,B_i\) each contribute one remaining copy of their valuation (each has exactly one leaf edge), for \(N\) per pair. Leaves have valuation zero. This gives \((3k+2k-2)N+(k-1)N-\lfloor N/k\rfloor\), proving (4). The defect relative to \(N(6k-3-1/k)\) is the fractional part of \(N/k\), whose least positive period is \(k\).

## References

[A] [Local log canonical polytopes at marked column configurations](https://github.com/mxym/math/tree/1a77446c7cb02bbe95c924c4455aa8f7285fda61/research/euclidean-tensor-geometry/theoretical-cryptography/anchored-binomial-edge-lct), fixed dossier §§2–4: irreducible strata, exact fixed residue, and anchored support equation.

[L] [Binomial edge ideals: LaClair's equality and all reduced denominators](https://github.com/mxym/math/tree/13070e2db5f3fe11a3a81f9dd5fa856e10bd9b11/research/euclidean-tensor-geometry/theoretical-cryptography/laclair-binomial-edge-ideal-thresholds), fixed dossier §6.

[W] Kevin Woods, [Presburger arithmetic, rational generating functions, and quasi-polynomials](https://arxiv.org/pdf/1211.0020v2), Theorem 1.10.

[BR] Matthias Beck and Sinai Robins, [Computing the Continuous Discretely](https://matthbeck.github.io/ccd.html), 2nd ed., Springer (2015), Chapter 3 (Ehrhart theory) and the lattice cone generating function methods.
