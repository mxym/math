# Point probabilities of regular binary forward laws: graph, cograph, and near the peak

Let \(A\) be a given binary matrix with columns indexed by \(E\), let \(B_e\) be independent Bernoulli variables of given rational parameters \(p_e\), and let
\[
\mu_A(x)=\Pr\left[\sum_{e\in E}A_e B_e=x\right]
\]
for a supplied \(x\). All inputs describe a known forward probability law; this note neither infers a latent input nor analyzes a cryptographic system.

**Theorem.** 
1. For a supplied graphic realization of the column matroid, every \(\mu_A(x)\) admits an FPRAS, for all rational \(0\le p_e\le1\). There is an exact, single-call reduction to counting perfect matchings in a simple unweighted graph, up to known positive factors.
2. For a supplied cographic realization, factor-two approximation of a specified \(\mu_A(x)\) in randomized polynomial time would imply \(\mathrm{RP}=\mathrm{NP}\), even for simple graphs, \(p_e=1/3\) throughout, and promised \(x\ne 0\). The label can alternatively always be the first standard basis vector in a supplied binary representation. For this same fixed parameter, for any fixed degree bound \(\Delta\ge5\), the class of graph realizations of maximum degree at most \(\Delta\) has no FPRAS unless \(\mathrm{RP}=\mathrm{NP}\). Conversely, on simple cographic graph realizations of any fixed maximum degree \(\Delta\ge2\) there is a deterministic FPTAS when \(0<p_e<1\) and \((\Delta-1)\max_e |1-2p_e|\le1-\eta\) for a fixed \(\eta>0\), for any label. This includes all labels for \(p_e=1/3,\Delta\le3\). The threshold case of mixed signs is not asserted here.
3. For all regular column matroids and \(0\le p_e\le1/2\), the mass \(\mu_A(0)\) is a peak and admits an FPRAS. More generally, one can estimate the normalized mass \(\rho(x)=\mu_A(x)/\mu_A(0)\) to additive accuracy \(\epsilon\) in randomized polynomial time. Given a positive rational lower bound \(L\le\rho(x)\), one can estimate \(\mu_A(x)\) to relative accuracy \(\epsilon\) in time polynomial in the input length, \(1/\epsilon\) and \(1/L\). A succinct sufficient certificate is a supplied set \(T\) with \(x\in\operatorname{span}\{A_e:e\in T\}\) and product \(\prod_{e\in T}p_e/(1-p_e)\) at least inverse polynomial. Thus tractability up to additive error in units of the peak is the same across these regular classes; tractability at every point to relative error is not.

An FPRAS here means relative error at most \(\epsilon\), with success probability at least \(3/4\), in time polynomial in the bit lengths of the explicit inputs and \(1/\epsilon\); it returns zero on a zero input. An FPTAS is deterministic. Any randomized statement can be amplified. Matrix size and graph encoding are both included in the input length.

## 1. Positive-weight graphic fibers

A graph realization is given with columns matched to its edges. In the graphic case its binary incidence matrix \(\partial\) has the same kernel as \(A\): the supports of minimally dependent binary column sets are the circuits, their indicators have sum zero, and subtracting such a circuit from any nonzero dependency strictly reduces its support. Thus the kernel is determined by the column matroid. The linear isomorphism from \(\operatorname{im} A\) to \(\operatorname{im}\partial\) sending every \(A_e\) to the corresponding incidence column can be computed on a column basis. If \(x\) is outside the image its mass is zero. Otherwise use the corresponding incidence label. In particular explicit columns of weight at most two can be handled directly by adding a common root coordinate to every weight-one column, and adding to the label the sum of its other coordinates. Weight-zero columns and graph loops can be omitted.

A deterministic Bernoulli coordinate is fixed, then deleted with its contribution subtracted from the label. Write \(w_e=p_e/(1-p_e)>0\) for the remaining edges. Now
\[
 \mu_\partial(x)=\left(\prod_e(1-p_e)\right)
       \sum_{\partial F=x}\prod_{e\in F} w_e. \tag{1}
\]
Every vertex is a parity check on incident edge bits. Reduce degree greater than three by a chain of partial XOR variables, each a new edge of weight one; the internal values are uniquely determined when the original check passes. For instance on degree \(d\ge4\), the check is \(x_1+x_2+y_2=0,\ y_{j-1}+x_j+y_j=0\) for \(3\le j\le d-1\), and \(y_{d-1}+x_d=t\). Variables on old edges still have weight \(w_e\) when selected and 1 when absent; new edges have weight 1 either way. Degree-zero checks are constants.

Replace a check with a graph having one port for each incident edge. A selected edge matches its two ports externally; the remaining vertices of each check must be matched internally, with internal edge weights one. The following gadgets have exactly one internal perfect matching for each permitted pattern, and none for the others.

| Ports | Even target | Odd target |
|:--|:--|:--|
| 1 | Port joined to a private vertex | Port alone |
| 2 | One edge between ports | One private center joined to both ports |
| 3 | Private center joined to all ports, plus one edge between the first two ports | Triangle on the ports |

In the even ternary gadget, if all ports remain, the center must match the third port. If two ports were selected externally, the remaining single port instead matches the center. For the odd ternary gadget the remaining two or zero ports have exactly one internal matching. The cases of one and two ports follow directly as well. This is a weight-preserving bijection from (1) to matchings of the constructed graph. Unique ports make it simple even for originally parallel edges.

The following elementary rational weight substitution keeps the final graph simple and unweighted and has size polynomial in the bit length. A two-terminal gadget has a signature \((b,a)\): there are \(b\) perfect matchings after deleting the two terminals and \(a\) when retaining both; retaining just one is impossible because its number of interior vertices is even. The length-three path with private interior vertices has signature \((1,1)\). Parallel composition with disjoint private interiors and common terminals gives
\[
 (b_1b_2,a_1 b_2+b_1 a_2).
\]
In a three-gadget series, the two junctions must each be matched; the only states of the gadgets are \(010\) for unused outer terminals and \(101\) for used outer terminals. Its signature is
\[
 (b_1 a_2 b_3,a_1 b_2 a_3).
\]
There is no direct terminal edge in the base gadget, and the two operations preserve simplicity, the even number of interior vertices, and the absence of a direct terminal edge. Keeping the first gadget only once, compose it in series with a unit and two units in parallel to double the integer ratio of a signature \((1,a)\); optionally take its parallel union with a unit to add one. Reading an integer in binary constructs \((1,a)\) in \(O(\log(a+1))\) size. Three-gadget series on signatures \((1,a),(1,b),(1,1)\) then gives \((b,a)\) for an edge of rational weight \(a/b\). Expansion multiplies the weighted matching total by the product of all such denominators. These factors and the one in (1) are exactly representable with polynomial bit length. Apply the general-graph unweighted perfect matching FPRAS [1] to the resulting graph, with prescribed accuracy. Zeros can also be checked by ordinary perfect matching existence.

## 2. Cographic fibers: an elementary fixed-parameter separation

For a cographic realization \(G=(V,E)\) the rows of \(A\), up to the output isomorphism just described, are a binary cycle-space basis. Its kernel is the cut space. For formal evaluation at a consistent label, let \(z\) be any fixed representative of the supplied affine fiber; one can equivalently specify the label as \(Az\). Let \(c(G)\) count components, including isolated vertices. Each distinct cut has \(2^{c(G)}\) spin representatives. Hence the exact normalized sum is
\[
 \mu_A(Az)=2^{-c(G)}\sum_{\sigma\in\{0,1\}^{V}}
       \prod_{e=uv\in E} f_e(\sigma_u,\sigma_v),\qquad
 f_e(a,b)=p_e^{z_e\oplus a\oplus b}(1-p_e)^{1-(z_e\oplus a\oplus b)}. \tag{2}
\]
A representative, if not already supplied, is only a certificate of membership in the explicit affine span; formula (2) and its estimates are independent of its choice. No hidden input is part of this model.

Take \(p_e=1/3\) and \(z=\boldsymbol 1\). Apart from a factor \(2/3\) per edge, the interaction matrix in (2) is \(M\) with diagonal \(1/2\) and off-diagonal 1. Starting with a simple MaxCut graph \(H\) on \(n\) vertices and \(m\) edges, replace each edge by \(K=16(n+4)\) internally vertex-disjoint paths of length three. The new graph \(G\) is simple, with \(c(G)=c(H)\). For fixed spins at the two ends of such a path, summing its internal spins applies \(M^3\), whose diagonal and off-diagonal are \(13/8\) and \(14/8\) respectively. Thus
\[
 \frac{\mu_A(A\boldsymbol1)}{2^{-c(H)}(2/3)^{3Km}(13/8)^{Km}}
    =\sum_{\sigma\in\{0,1\}^{V(H)}}R^{|\delta_H\sigma|},
       \qquad R=(14/13)^K>2^{n+4}. \tag{3}
\]
The inequality uses \((1+1/13)^{16}>2\). If the largest cut has size \(j\), a factor-two approximation to the right-hand side lies in \([R^j/2,2^{n+1}R^j]\). Adjacent intervals are disjoint. Their exact rational endpoints and the known factors in (3) have polynomial bit length. A randomized factor-two estimate would compute MaxCut with bounded error, hence \(\mathrm{NP}\subseteq\mathrm{BPP}\). The standard SAT search-to-decision self-reduction, with amplified decisions and final verification, implies \(\mathrm{NP}=\mathrm{RP}\).

Bipartite instances can be solved before the reduction. For a nonbipartite \(H\), an odd cycle persists in \(G\) by choosing one length-three path per edge. Consequently \(\boldsymbol1\) is not a cut and its label is nonzero. Changing the basis of the cycle row space can send this label to the first standard basis vector without changing the column matroid or the above mass. This proves the fixed-label claim, with the original coordinate-free formulation \(x=A\boldsymbol1\) doing the actual work.

For bounded degree the quoted non-uniqueness theorem of Galanis, Štefankovič and Vigoda [2, Theorem 2] applies directly to (2) with constant diagonal activity \(B=1/2\), off-diagonal 1 and no field. The condition \(B<(\Delta-2)/\Delta\) holds for every fixed \(\Delta\ge5\). This imports the no-FPRAS conclusion for classes of *maximum degree at most* \(\Delta\), not a distinct proof of their non-uniqueness theorem. The conversion between partition function and mass is an exact known scaling. Restricting to nonbipartite graphs there does not weaken this consequence: on bipartite instances the spin flip on one side yields the ferromagnetic case covered by Jerrum–Sinclair's FPRAS [3].

## 3. Cographic positive regime, including inhomogeneous mixed signs

Allow \(0<p_e<1\), use (2) on a simple graph, and fix \(\rho=\max_e|1-2p_e|\). Once some spins are fixed, still-unfixed spins have positive unary factors from incident pinned edges. A cavity computation of the exact ratio \(R_v=Z(\sigma_v=0)/Z(\sigma_v=1)\) proceeds as follows. Delete \(v\), and change its neighbors' unary factors one at a time from those corresponding to \(v=1\) to those corresponding to \(v=0\). Each ratio is
\[
      \frac{a_i R_{u_i}+b_i}{b_i R_{u_i}+a_i},
\]
where \(a_i,b_i\) are the diagonal/off-diagonal entries of edge \(vu_i\), and \(R_{u_i}\) is evaluated with the intermediate unary factors on the other neighbors, but without this edge's factor on \(u_i\). Multiply the quotients and \(v\)'s original unary ratio. This identity telescopes exact partition functions; no independence of its recursive instances is assumed. On each branch a vertex is removed at every step. The root has at most \(\Delta\) children and later vertices at most \(\Delta-1\) (their predecessor is absent).

For positive \(a,b\), the function
\[
r\mapsto \log\frac{ae^r+b}{be^r+a}
\]
has absolute derivative at most \(|a-b|/(a+b)\). Indeed its absolute derivative is \(|a^2-b^2|/(a^2+b^2+ab(e^r+e^{-r}))\). Every true intermediate log ratio has absolute value bounded by \(\Delta\max_e |\log(p_e/(1-p_e))|\): condition the remaining neighbors of its vertex; for each adjacent edge, whether already pinned or still incident, the weight ratio is between \(\min(p_e/(1-p_e),(1-p_e)/p_e)\) and its reciprocal. Summing over configurations retains these bounds. No original edge contributes twice to a given unary ratio. Under the theorem's fixed margin and \(\Delta\ge2\) this bound is constant. Degree at most one can be done exactly.

At depth \(D\) substitute ratio one at all remaining leaves. The root log error is bounded by a constant times \(\Delta\rho((\Delta-1)\rho)^{D-1}\). Depth \(O_{\Delta,\eta}(\log((|V|+1)/\epsilon))\) suffices for error \(O(\epsilon/(|V|+1))\); the number of recursion nodes is polynomial. The recurrence uses rational operations and intermediate weights that are products over at most \(\Delta\) original incident edges. Each arithmetic expression has polynomial unfolded size, so its numerator and denominator have polynomial bit length. Successively pin each spin to zero and divide the all-zero weight by the product of the resulting conditional spin-zero probabilities. The map \(r\mapsto\log(e^r/(1+e^r))\) is 1-Lipschitz, so the log errors add to \(O(\epsilon)\). Taking a suitably small absolute constant yields a relative \(\epsilon\) estimate in polynomial time. This is the customary correlation-decay argument [4], stated here with exact rational arithmetic and mixed edge signs.

## 4. All regular matroids: the span event under one common law

For \(p_e\le1/2\), independently activate \(e\) with probability \(\theta_e=2p_e\); if active use a fair bit, otherwise use zero. Given the activated set \(S\), the output is uniform on \(\operatorname{span}(A_S)\), since a linear map has equal-size nonempty fibers. In particular \(\mu_A(x)\le\mu_A(0)\) for every \(x\). Define
\[
 \pi(S)=\frac{\Pr[S]\,2^{-r(S)}}{\mu_A(0)},\qquad
 \frac{\mu_A(x)}{\mu_A(0)}
       =\Pr_{S\sim\pi}\!\left[x\in\operatorname{span}(A_S)\right]. \tag{4}
\]
This relation holds for every binary matrix. It allows absolute accuracy relative to the peak without enumerating outputs.

Writing \(U=\{e:p_e=1/2\}\), the activated set always contains \(U\). Delete coordinates with \(p_e=0\). With \(M\) the column matroid, finite activities \(\gamma_e=2p_e/(1-2p_e)\) on the remaining elements, and contraction by \(U\), one has
\[
 \mu_A(0)=2^{-r(U)}\!\!\prod_{e\notin U}(1-2p_e)
       \sum_{S\subseteq E\setminus U}2^{-r_{M/U}(S)}\prod_{e\in S}\gamma_e. \tag{5}
\]
Zero activity terms can equivalently remain in this expression. If \(M\) is regular, so are \(M/U\) and all deletion/contraction minors. The sum in (5) is the regular-matroid partition function in Goldberg–Jerrum [5, Theorem 1], for which their FPRAS applies.

To draw from \(\pi\) up to any inverse-polynomial total variation, expose the remaining elements one at a time. Conditional include/exclude weights are partition functions on the corresponding contraction/deletion minors, times explicit positive factors: for one inclusion of \(e\) the multiplier is \(\gamma_e\,2^{-r(\{e\})}\) in the current minor. This is the rank additivity of contraction. Approximate both weights multiplicatively at each decision and divide by their sum. If both have relative error at most \(\delta\le1/2\), the resulting Bernoulli parameter differs by at most \(4\delta\). Amplify failures to at most \(\delta\) per call and take \(\delta=O(\tau/(|E|+1))\) for desired TV error \(\tau\); coupling the sequential decisions gives the asserted TV accuracy. Rational approximate coin draws, if needed, can be rounded to dyadic accuracy \(O(\delta)\) with polynomially many bits. This is the same partition-function self-reducibility as in the graphic random-cluster sampler [6], using regular minors here.

The span event itself is tested by binary linear algebra on the supplied columns and label. Independent approximate samples with total variation \(O(\epsilon)\) estimate (4) additively in polynomial time, by Hoeffding's inequality. If a positive lower bound \(L\le\rho(x)\) is supplied, choose sample TV error at most \(\epsilon L/16\), so the estimated mean changes by at most \(\epsilon\rho(x)/16\). For example \(O((\epsilon L)^{-2})\) independent samples give additive accuracy \(\epsilon L/8\) relative to this perturbed mean with constant confidence. Multiply this by an independent FPRAS estimate of (5) at error \(\epsilon/8\) and amplify as needed. This yields \(\epsilon\) relative error in \(\mu_A(x)\).

Finally, under \(\pi\), for each \(0<p_e<1/2\) and a fixed allowed configuration of the other elements, the conditional inclusion probability of \(e\) is at least
\[
 \frac{\theta_e/2}{1-\theta_e+\theta_e/2}=\frac{p_e}{1-p_e},
\]
because adjoining one column increases rank by at most 1. The bound also holds at \(p_e=0,1/2\) and under partial conditioning by averaging. Hence
\[
    \rho(x)\ \ge\ \pi(T\subseteq S)\ \ge\ \prod_{e\in T}\frac{p_e}{1-p_e}
       \quad\text{whenever }x\in\operatorname{span}(A_T). \tag{6}
\]
This uses a supplied witness only to certify the running-time regime, not as an assumption that finding a short witness is efficient. At \(p_e=1/3\), \(O(\log |E|)\) witness size suffices.

## Source boundary

[1] OpenAI, [A Fully Polynomial Randomized Approximation Scheme for Perfect Matchings in General Graphs](https://github.com/openai/math/tree/main/preprints/A-Fully-Polynomial-Randomized-Approximation-Scheme-for-Perfect-Matchings-in-General-Graphs-September-23-2026), Theorem 1.1 (simple unweighted graphs). See also Liu and Meng's [shorter proof](https://arxiv.org/abs/2610.26803). The matching approximation result itself is imported.

[2] Galanis, Štefankovič and Vigoda, [Inapproximability of the Partition Function for the Antiferromagnetic Ising and Hard-Core Models](https://arxiv.org/abs/1203.2226), Theorem 2 for the zero-field antiferromagnet. [3] Jerrum and Sinclair, [Polynomial-time Approximation Algorithms for the Ising Model](https://doi.org/10.1137/0222066), for the zero-field ferromagnet and the preexisting MaxCut/antiferromagnetic complexity connection.

[4] Zhang, [Strong Spatial Mixing and Approximating Partition Functions of Two-State Spin Systems without Hard Constraints](https://arxiv.org/abs/0812.0754), for weak interaction allowing signs and fields. For the recent critical *homogeneous*-interaction result see Chen, Chen, Yin and Zhang, [Rapid Mixing at the Uniqueness Threshold](https://arxiv.org/abs/2411.03413). The fully mixed-sign equality case is not an inference made here.

[5] Goldberg and Jerrum, [A Polynomial-Time Algorithm for Estimating the Partition Function of the Ferromagnetic Ising Model on a Regular Matroid](https://arxiv.org/abs/1010.6231), Theorem 1 with nonnegative rational weights. [6] Randall and Wilson, [Sampling Spin Configurations of an Ising System](https://randall.math.gatech.edu/r-ising-soda.pdf), for the graph random-cluster algorithmic precedent.

For the graphic gate reduction, the all-odd case is already in Buys, Galanis, Patel and Regts, [Lee–Yang Zeros and the Complexity of the Ferromagnetic Ising Model on Bounded-Degree Graphs](https://arxiv.org/abs/2006.14828), Lemma 39, Theorem 40 and its proof. A general label also reduces to all-odd parity by adding a private odd leaf at each even vertex, which forces a weight-one edge. The contribution here is the explicit all-label, arbitrary rational formulation reduced to one *simple unweighted* matching count and its comparison with cographic and general regular forward laws. The underlying matchgate, spin-system, and peak approximation methods have these precedents; this is not a claim to a new general counting algorithm. No conclusion is made for unknown inputs, standard Ring-LWE, a concrete parameter set, or a deployed system.

**Replay:** run the companion `verify-graphic-cographic-forward-approximation.py` with Python 3. It checks exact identities on bounded synthetic graphs and matrices, not the imported approximation theorems.
