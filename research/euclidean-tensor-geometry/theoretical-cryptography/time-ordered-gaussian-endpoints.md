# Second-order time-dependent Markov approximation and cyclic clock inequalities

A finite stochastic matrix need not be an endpoint of a continuous-time stochastic process on the same states, even if its entries are positive. The small-noise cost of this restriction changes if the transition rates are allowed to vary arbitrarily with time. We give a local second-order criterion for any specified stochastic curve, and evaluate it sharply in two distances for wrapped discrete Gaussian noise and all fixed tensor powers. The new invariant is the family of ordered-clock probabilities for two consecutive jumps, not a logarithm of the endpoint. This is a theorem about fully supplied forward probability matrices.

## 1. Second-order endpoints for arbitrary finite rate support

Let the state space have fixed size \(m\). A time-dependent endpoint is \(M(1)\), where \(M(0)=I\), \(M'=MR(t)\) and \(R(t)\) is a Lebesgue-integrable family of rate matrices (real, nonnegative off-diagonal entries, zero row sums). Allow all rates on the specified state space; no stationarity, translation symmetry or reversibility is assumed. This is generalised embeddability as in [Baake–Sumner, Definition 6.9](https://link.springer.com/article/10.1007/s00285-024-02112-w). Working on \([0,1]\) loses no endpoints by a rescaling of time. Write \(\mathsf G_m\) for the set of endpoints.

Fix a rate matrix \(A\) and let \(E=\{(i,j): i\ne j,\ A_{ij}>0\}\). For each \(e\in E\) take an independent time \(T_e\) with a density on \([0,1]\). Let \(\mathcal P_E\) be the closure in the finite-dimensional probability cube of all vectors
\[
                    p_{e,f}=\Pr(T_e<T_f)\qquad(e,f\in E,\ e\ne f).
\]
The times just record products of integrated rates; independence here does not impose independence on the actual process. If \(i\ne k\) and \(A_{ik}=0\), set
\[
            h_{ik}(p)=\sum_{j:\,(i,j),(j,k)\in E}
                          A_{ij}A_{jk}\,p_{(i,j),(j,k)}.
\]
Define the closed tangent set \(\mathcal J_A\) to consist of all real matrices \(C\) with zero row sums such that for some **single** \(p\in\mathcal P_E\), for every \(i\ne k,A_{ik}=0\),
\[
                              C_{ik}\ge h_{ik}(p).                 \tag{1}
\]
There are no inequalities on first-order edges. The set is closed by compactness of \(\mathcal P_E\). It need not be replaced by the convex hull of independent-clock comparisons.

**Endpoint theorem.** For any stochastic curve \(P(a)=I+aA+a^2 B+O(a^3)\), as \(a\downarrow0\), in any fixed matrix norm,
\[
              \inf_{M\in\mathsf G_m}\|P(a)-M\|
                    =a^2\,\operatorname{dist}(B,\mathcal J_A)+O(a^3).       \tag{2}
\]
The implicit constant may depend on \(m,A,B\), the norm and the given remainder. In particular \(\mathcal J_A\) gives exactly the attainable second-order coefficients, also when one initially allows only an \(o(a^2)\) remainder in an approximating endpoint family. With an \(o(a^2)\) input remainder in place of \(O(a^3)\), (2) holds with an \(o(a^2)\) remainder.

**Proof of necessity and the lower distance estimate.** There always exists an \(O(a^2)\) competitor \(e^{aA}\), so restrict to candidates \(M=P(a)+O(a^2)\), with a fixed constant chosen larger than for that competitor. The determinant identity and a submultiplicative absolute row-sum norm give
\[
 \int_0^1\|R(t)\|_{\rm row}\,dt
    \le -2\int_0^1\operatorname{tr}R(t)\,dt
    =-2\log\det M=O(a).
\]
The identity follows from Liouville's formula for integrable coefficients, or from the absolutely convergent Peano–Baker expansion and approximation. In particular the bound is uniform over schedules with extremely large or narrow rate pulses, because it uses the integrated norm. The first three terms of the expansion of the endpoint are
\[
       M=I+L+\int_{s<t}R(s)R(t)\,ds\,dt+O(a^3),
        \qquad L=\int_0^1 R(t)\,dt.                                \tag{3}
\]
The sum of all remaining terms is bounded by the exponential tail at \(\int\|R\|\), since the time-simplex bound at order \(k\) is \((\int\|R\|)^k/k!\). Thus \(L=aA+O(a^2)\). For each edge \(e=(i,j)\in E\), its normalized time density \(R_{ij}(t)/L_{ij}\) is well-defined for small \(a\). Call the comparison vector \(p(a)\).

For a nonedge \(i\ne k\), \(L_{ik}=O(a^2)\). The terms with intermediate index \(j=i\) or \(j=k\) in (3) have magnitude \(O(a^3)\), since they include this nonedge rate and a diagonal with absolute integral \(O(a)\). Every other term is nonnegative, and those with one or more nonedge rates are \(O(a^3)\). The remaining terms are exactly \(L_{ij}L_{jk}p_{(i,j),(j,k)}(a)\), by product integration. Hence
\[
             M_{ik}=L_{ik}+a^2 h_{ik}(p(a))+O(a^3)
                              \qquad(i\ne k,\ A_{ik}=0).          \tag{4}
\]
Because \(L_{ik}\ge0\), the matrix \((M-I-aA)/a^2\) is within \(O(a)\) of \(\mathcal J_A\): raise each offending nonedge coefficient to \(h_{ik}(p(a))\) and adjust row diagonals. This proves the uniform lower estimate, including for arbitrarily coupled time-dependent transitions.

**Proof of sufficiency.** Fix \(C\in\mathcal J_A\) and a witnessing \(p\). Choose edge time densities \(f_e(t)\) whose comparison vector is within \(O(a)\) of \(p\); they may depend on \(a\). Let \(U_{ij}(t)=A_{ij}f_{(i,j)}(t)\) on \(E\), zero on other off-diagonals, and use row-sum diagonals. Set \(H=\int_{s<t}U(s)U(t)\,ds\,dt\). It is uniformly bounded, since \(\int\|U\|\le 2\sum_{E}A_e\). On a nonedge, \(H_{ik}=h_{ik}(p)+O(a)\).

On an edge \(e=(i,j)\), choose the actual rate
\[
                   [aA_{ij}+a^2(C_{ij}-H_{ij})] f_e(t).
\]
The coefficient is positive for small enough \(a\). On nonedges \(i\ne k\), use the constant rate \(a^2[C_{ik}-h_{ik}(p)]\ge0\); complete the diagonals to zero row sums. Then \(\int\|R-aU\|=O(a^2)\). Equation (3) gives \(M=I+aA+a^2 C+O(a^3)\) on all off-diagonals and therefore on the diagonal by row sums. Choosing a closest \(C\) to \(B\) proves the upper bound in (2); a minimizer exists by closedness and finite-dimensional compactness of bounded sets. Equations (3) and (4) also give necessity for a putative \(o(a^2)\) endpoint expansion. This establishes the theorem.

## 2. Sharp distances for wrapped integer Gaussian channels

For \(0<a<1\) and integer \(q\ge2\), let \(K_a\) on \(\mathbb Z/q\) have translation-invariant increment law
\[
 K_a(x,y)=\frac{\sum_{j\equiv y-x\bmod q}a^{j^2}}
                           {\sum_{j\in\mathbb Z}a^{j^2}} .
\]
For any fixed \(D\ge1\), write \(P_D(a)=K_a^{\otimes D}\) on \((\mathbb Z/q)^D\), and use the following distances:
\[
 \begin{aligned}
   d_{\mathrm{ent}}(P,M)&=\max_{x,y}|P(x,y)-M(x,y)|,\\
   d_{\mathrm{av}}(P,M)&=\frac1{2q^D}\sum_{x,y}|P(x,y)-M(x,y)|,\\
   d_{\mathrm{row}}(P,M)&=\max_x\frac12\sum_y|P(x,y)-M(x,y)|.
 \end{aligned}
\]
Here \(d_{\mathrm{av}}\) is exactly TV of the joint input-output laws for a uniform input. For \(q\ge3\) put \(b_q=1/(4\cos^2(\pi/(q+2)))\).

**Gaussian endpoint theorem.** For fixed \(q,D\), all infima over \(\mathsf G_{q^D}\) obey, as \(a\downarrow0\),
\[
 \begin{aligned}
  \inf_M d_{\mathrm{ent}}(P_D(a),M)
      &= \begin{cases}
            \frac12 a^2+O(a^3), &q=4,\\
            b_q a^2+O(a^3), &q\ge5 ,
          \end{cases} \\
  \inf_M d_{\mathrm{av}}(P_D(a),M)&=\frac{2D}{q}a^2+O(a^3)\quad(q\ge4),\\
  \inf_M d_{\mathrm{row}}(P_D(a),M)&=\frac D2 a^2+O(a^3)\quad(q=4).
 \end{aligned}                                                        \tag{5}
\]
For \(q=2,3\), all three infima are identically zero at every \(a\). For \(q\ge4\), the positive coefficients preclude exact endpoints at sufficiently small \(a\), even with any time-dependent rates on the product state space. The formula for \(q\ge5\) above is for entrywise error and averaged TV, not worst-row TV.

For \(q\ge4\), \(A\) consists of unit rate on each of the \(2D\) axial nearest-neighbor arcs, with diagonal \(-2D\). In one factor its second-order coefficients on the diagonal and nearest neighbors are respectively \(4\) and \(-2\), and on all other entries zero. This follows from the denominator \(1+2a+O(a^4)\). On a product, two-coordinate nearest-neighbor displacements have second-order mass \(a^2\); each axial displacement by \(+2\) or \(-2\) is a nonedge with target coefficient zero. The two displacements on a given axis coincide at \(q=4\), but have different ordered paths.

**Lower bounds.** In each axial line, the \(q\) clockwise first-order arcs give a family of independent clocks in cyclic order. For consecutive clocks their comparisons are precisely the two-step clockwise contributions in (4). At least one cyclic ascent occurs in any tie-free realization, so the sum of these \(q\) probabilities is at least one. The same holds counterclockwise. Thus for a uniformly sampled row, the sum of the unavoidable mass coefficients at axial distance two is at least \(2D/q\). Counting multiplicities when \(q=4\) is justified by adding the two nonnegative contributions to the same matrix entry. The total mass on this event is bounded by row TV, proving the lower bound for \(d_{\mathrm{av}}\), and for \(d_{\mathrm{row}}\) when \(q=4\).

For \(q\ge5\), some consecutive clockwise comparison probability is at least \(b_q\). Indeed apply the [Komisarski max-min theorem](https://www.tandfonline.com/doi/abs/10.1080/00029890.2021.1889921) to the reversed comparisons (or to negated times): among the reverse comparisons some is at most \(1-b_q\). Clocks are continuous so there are no ties. Thus some axial distance-two entry has error at least \(b_q a^2-O(a^3)\). For \(q=4\), on any fixed line the sum of the four opposite-entry coefficients is at least \(2\), giving an entry with coefficient at least \(1/2\). Equivalently these lower bounds also hold for vectors in \(\mathcal P_E\) by continuity. Arbitrary rates outside the axial lines cannot remove their nonnegative contributions.

**Clock constructions for one factor.** Write \(p_x^+\) and \(p_x^-\) for the forward and reverse comparisons rooted at row \(x\), and \(v_x=p_x^++p_x^-\). In the second-order jet choose the off-neighbor coefficients exactly as forced by this schedule, i.e. the two contributions separately or summed at the opposite site if \(q=4\). On each of the two nearest-neighbor entries in row \(x\), use the target coefficient \(-2\) minus \(v_x/2\). The diagonal then has the exact target coefficient \(4\). It is a valid jet by Section 1. Thus the row TV coefficient is \(v_x\), the nearest-neighbor absolute errors have coefficient \(v_x/2\), and there is no diagonal error to this order.

For the averaged distance, choose a deterministic strict order of clockwise arc times in descending order along the line with one break, and analogously in the other direction. Replace each time by a uniform variable in a small disjoint interval; the order remains deterministic. There is exactly one comparison of probability one in each direction and the others are zero, so the average coefficient is \(2/q\). For \(q=4\) we can simultaneously balance the error at every row: in clockwise order choose the four arc times at \(0,\ {-2,2}\) (equal weights), \(1,\ 1/2\), respectively, with affine rescaling into \((0,1)\) and distinct small intervals. There are exactly two consecutive rows with clockwise probability \(1/2\), the other two zero. By rotating the same construction along counterclockwise order, its two active rows are the complementary pair. Thus \(v_x=1/2\) for every \(x\), and the opposite-entry error is also \(1/2\). This attains all three coefficients for \(q=4,D=1\).

For \(q\ge5\), there are bounded continuous clocks with **all** clockwise comparison probabilities exactly \(b_q\); likewise for the other direction, independently. Here is an explicit weighted realization. Put \(\alpha=\pi/(q+2)\), \(s=(2\cos\alpha)^{-1}\), \(b_q=s^2\), and label the clockwise clocks \(0,\ldots,q-1\). Clock \(0\) is the anchor \(0\); for the others choose a positive or a negative time, with both lists of times strictly decreasing with the label (and all times distinct). Put
\[
                     x_i=s\frac{\sin(i\alpha)}{\sin((i+1)\alpha)}
                      \qquad(1\le i\le q-1)
\]
for the probability of a positive time. The sine recurrence gives \(x_1=b_q\), \(x_{q-1}=1-b_q\), and \(x_{i+1}=b_q/(1-x_i)\). The formula has \(0<x_i<1\) on this range: the denominator is positive, and \(1-x_i=s\sin((i+2)\alpha)/\sin((i+1)\alpha)>0\). A rising comparison away from the anchor occurs only on a negative-to-positive pair, with probability \((1-x_i)x_{i+1}=b_q\). The anchor comparisons are \(x_1\) and \(1-x_{q-1}\). Replace all atoms by small disjoint intervals after rescaling, so these are actual densities with the same probabilities. This is a continuous-clock version of the two-level cyclic-dice construction; the sharp inequality itself is classical. With \(p_x^+=p_x^-=b_q\) we get entrywise coefficient \(b_q\) both on the two distance-two entries and, after adding the free second-order nearest-neighbor corrections, on their two compensating nearest-neighbor entries.

**Tensor upper bounds.** The product of \(D\) one-factor endpoints is itself a time-dependent endpoint: use the sum of the lifted rate families, since different-coordinate operators commute across times, or run the coordinate processes in consecutive disjoint time intervals. A one-factor construction above matches its diagonal to \(O(a^3)\). For the tensor product this yields diagonal error \(O(a^3)\), and if two or more coordinates differ the cross terms through order two match the target by the common first-order coefficients. Therefore the maximum entrywise leading coefficient is unchanged, while the mean and maximum row TV leading coefficients are additive across coordinates. The mean can be attained by the strict-order construction even though its second-order error is not uniform across rows. This proves all upper bounds in (5).

For \(q=2,3\), all off-diagonal entries of \(K_a\) coincide and \(K_a=\lambda I+(1-\lambda)J\), with \(J\) the Haar stochastic projection and \(0<\lambda<1\). Positivity of the nontrivial Fourier coefficient follows by periodizing the positive Fourier transform of the integer Gaussian's continuous counterpart (Poisson summation); it is \(<1\) since every residue has positive mass. Thus \(K_a=\exp[(-\log\lambda)(J-I)]\). Products of the commuting lifted generators give exact embeddings in every dimension.

## 3. What the two distances separate

The sharp maximum-row TV is not in general the average-row TV from (5). Already for one factor and \(q\ge5\), let \(\mathcal C_q\) be the closure of cyclic ascent probability vectors for independent continuous clocks, indexed in clockwise order by row. Let \(\mathcal C_q^-\) be the same vectors indexed in counterclockwise order. By Section 1, the leading coefficient of \(d_{\mathrm{row}}\) is exactly
\[
       \gamma_q=\min_{p^+\in\mathcal C_q,\ p^-\in\mathcal C_q^-}
                       \max_x(p_x^++p_x^-) .                     \tag{6}
\]
Every such pair is realizable jointly in the limit because the two directions use disjoint groups of clocks. The lower bound is the unavoidable mass on the two nonedges; the choice of nearest-neighbor corrections just given attains it for each pair.

One has \(\gamma_q\le 1/2\): in each direction one can place the two \(1/2\) comparisons on adjacent rows with zero elsewhere, using the same single randomized clock as for \(q=4\) and adding a strictly descending deterministic string in the inactive part. Place the two pairs on disjoint rows. More generally
\[
       b_q\le\gamma_q\le b_{\lfloor q/2\rfloor},
       \qquad b_k=\frac1{4\cos^2(\pi/(k+2))}\quad(k\ge2).
\]
For the upper bound let \(k=\lfloor q/2\rfloor\). Embed the balanced \(k\)-clock construction into \(k\) consecutive comparison slots in either direction: use clock \(0\) at the first endpoint of the active block and repeat its anchor at the other endpoint, at a slightly larger time below the smallest positive atom. The remaining inactive clocks, if any, form a strictly descending chain between those endpoints in the complementary part of the cycle. This does not change the \(k\) active probabilities and makes every other one zero. The explicit trigonometric construction also works for \(k=2\), where the one variable is equally likely on each side of the anchor. Choose disjoint active blocks for the two directions. The lower bound follows from the maximum of one directional vector. In particular \(\gamma_q=1/4+\Theta(q^{-2})\) as \(q\to\infty\) for these leading coefficients, with no uniform small-\(a\) remainder in growing \(q\). Moreover \(\gamma_q>2/q\). If equality held, the compact minimum would have both cyclic sums exactly one, and \(p_x^++p_x^-=2/q\) at every row. For any independent continuous clock system the number \(N\) of cyclic ascents satisfies \(1\le N\le q\). If the sum approaches one in a sequence of such systems, the probability \(N\ge2\) tends to zero. Ascents using disjoint clock pairs are independent, so in a limiting vector with sum one, two nonadjacent positions cannot both be positive. For \(q\ge4\) the support then has size at most two, on adjacent positions. The two vectors cannot cover all \(q\ge5\) rows, yielding the contradiction. We do not evaluate \(\gamma_q\) in general, or the worst-row coefficient for its tensor powers. Nor do we decide embeddability at arbitrary widths \(a\) for \(q\ge4\).

## Sources and reproducibility

- [Baake–Sumner, Embedding of Markov matrices for \(d\le4\), §6](https://link.springer.com/article/10.1007/s00285-024-02112-w) treats the inhomogeneous Markov problem, the ordered expansion and product representations. Section 1 above extracts a second-order endpoint distance formula in any fixed dimension. It does not classify general endpoints.
- [Komisarski, Nontransitive Random Variables and Nontransitive Dice](https://doi.org/10.1080/00029890.2021.1889921) supplies the exact cyclic max-min constant, also credited to Bogdanov. [Rooney, Theorems 1.2 and 1.5](https://arxiv.org/html/2505.21950v1) gives balanced approximations by ordinary finite dice; arbitrary real pulse weights suffice here. These sources do not deal with Gaussian forward channel approximation.
- The earlier [homogeneous result](finite-gaussian-markov-embedding.md) rules out homogeneous endpoints at every width, and obtains worst-row TV coefficient \(D\) for them. Its negative infinitesimal derivative also rules out following the prescribed Gaussian curve as a whole. In this work arbitrary paths need only approximate a single endpoint and the generator need not commute with its endpoint; the tangent instead depends on ordered nonnegative jumps.
- Run **verify-time-ordered-gaussian-endpoints.py** for finite circuit-clock, expansion and correction identities. Small finite state spaces in the checks are generated fixtures, not instances of a separate system.
