# Dimension-free stability of independent finite-group linear mixing

A small total correlation between the outputs of a known linear mixing does not generally imply that a product input is close to an exactly independence-preserving input. We identify the input coordinates where a graph condition does force such a conclusion. On those coordinates the entire product, not just its marginals, is close to the product of uniform laws on compatible cosets. The sharp universal leading constant in total variation is \(1/\sqrt 2\) for entropy in nats.

## 1. Setup and result

Let \(G_i\) be finite abelian groups, not necessarily the same, let the \(X_i\) be independent \(G_i\)-valued random variables, and write
\[
 Y_i=X_i+\sum_{j\ne i} B_{ij}X_j,\qquad
 B_{ij}:G_j\longrightarrow G_i .
\]
All groups, maps and laws are specified. Assume the full map \(T:X\mapsto Y\) is an automorphism of \(\prod_iG_i\). An isomorphism on every diagonal entry, instead of the identity, is equivalent by separately normalizing the output coordinates. A model with an isomorphism transversal can be put in this form by relabeling outputs. A zero off-diagonal block can be omitted.

Use nats and \(d_{\rm TV}=\tfrac12\|\cdot\|_1\). Put
\[
 E_i=H(Y_i)-H(X_i)\ge0,\qquad
 \Delta=\sum_iE_i=D\!\left(P_Y\middle\|\bigotimes_iP_{Y_i}\right).
 \tag{1}
\]
The last identity uses invertibility and input independence; the inequality uses monotonicity of entropy under addition of independent noise. Form the directed graph \(j\to i\) for off-diagonal isomorphisms \(B_{ij}\). Let \(C\) be the indices in directed cycles, equivalently in strongly connected components of size at least two. Trivial-group coordinates, which are deterministic, can be omitted.

**Theorem.** There is an absolute \(\Delta_0>0\) with the following properties for \(\Delta\le\Delta_0\). Define \(r=\sqrt{12\Delta}+24\Delta\).
1. For every \(i\in C\) there is a unique uniform coset law \(U_{c_i+H_i}\) within distance \(r\) of \(P_{X_i}\).
2. For every \(i,j\in C\) with \(i\ne j\), \(B_{ij}H_j\subseteq H_i\), including nonisomorphism blocks. Equality holds for the isomorphism edges internal to any strongly connected component.
3. The joint bound is
\[
 d_{\rm TV}\left(P_{X_C},\bigotimes_{i\in C}U_{c_i+H_i}\right)
 \le 4\Delta+\sqrt{\frac{\Delta}{2(1-r)(1-3r)}} .
 \tag{2}
\]
The constants are independent of the number, degrees and sizes of the groups. In particular, no cycle cover or disjoint alternate transversal is required.

If \(C\) consists of all coordinates, replacing the input by the displayed product makes the outputs exactly independent. Indeed \(T\) preserves \(\prod_i H_i\), hence acts bijectively on it by finiteness, and sends the input product coset onto a product coset. Since \(T\) is bijective, the distance between the original and corrected output laws equals their input distance. As \(\Delta\downarrow0\) the right side of (2) is \(\sqrt{\Delta/2}+O(\Delta)\) uniformly. Section 6 shows that its leading constant cannot be reduced, even with two inputs. It also shows why a bound to an exactly independence-preserving input cannot be asserted for a general matrix outside \(C\).

In the bipartite graph of isomorphism blocks, where the normalized diagonal is one perfect matching, \(C\) is precisely the input vertices that change partner in at least one perfect matching. This follows by taking the symmetric difference of two perfect matchings, a disjoint union of alternating cycles, and conversely switching any alternating cycle. Thus the selection of input vertices is independent of the initial transversal. This is standard alternating-cycle structure in the sense of [Dulmage–Mendelsohn](https://doi.org/10.4153/CJM-1958-052-0).

## 2. Local rigidity obtained from an entropy return path

For an isomorphism edge \(j\to i\), let \(e_{ij}=H(X_i+B_{ij}X_j)-H(X_i)\). Monotonicity gives \(0\le e_{ij}\le E_i\) and \(H(X_j)-H(X_i)\le E_i\). If the edge lies inside a strongly connected component of size at least two, there is a simple return path from \(i\) to \(j\), whose set \(P\) of destination vertices does not include \(i\). Summing along the path yields \(H(X_i)-H(X_j)\le\sum_{\ell\in P}E_\ell\). For the entropic Ruzsa distance (independent copies in its definition), it follows that
\[
 d_{\rm ent}(X_i,-B_{ij}X_j)
 =e_{ij}+\tfrac12(H(X_i)-H(X_j))
 \le E_i+\tfrac12\sum_{\ell\in P}E_\ell \le \Delta .
 \tag{3}
\]
Apply [Green–Manners–Tao, Proposition 1.3](https://arxiv.org/pdf/2306.13403) to this pair. Its conclusion in the small-distance range is that each is at entropic Ruzsa distance at most \(12\Delta\) from the uniform law of the same subgroup \(H\le G_i\).

To convert such a conclusion, write \(\bar X=X\bmod H\). Uniformizing independent \(H\)-translations gives
\[
 2d_{\rm ent}(X,U_H)
 =H(\bar X)+\bigl(\log|H|-H(X\mid \bar X)\bigr).
 \tag{4}
\]
Both terms are nonnegative. Thus the heaviest \(H\)-coset has mass at least \(e^{-24\Delta}\); and the law of \(X\) differs from the law with the same quotient masses but uniform conditional distributions by at most \(\sqrt{12\Delta}\), by conditional Pinsker and Jensen. Replacing the quotient law by its largest atom changes this new law by at most \(24\Delta\), giving \(r\).

Two different uniform coset laws on the same group have distance at least \(1/2\). When the cosets intersect, their relative overlap is the size of the intersection divided by the larger size, and a proper subgroup has index at least two. Choose \(\Delta_0\) within the range of the cited proposition, with \(r\le1/16\) and \(\Delta_0<1/32\). The coset obtained at a coordinate is then unique, independently of the chosen incident internal edge. Each vertex of \(C\) has such an edge. Transporting the approximation of \(-B_{ij}X_j\) back to \(G_j\) shows \(B_{ij}H_j=H_i\) on all internal isomorphism edges.

## 3. Detecting and bounding quotient leakage jointly

We use two elementary facts. First, for independent \(V,W\), and iid \(W,W'\),
\[
 H(V+W)-H(V)
 =I(W;V+W)
 \ \ge\ \tfrac12\mathbb E_{W,W'}
       d_{\rm TV}(\tau_WP_V,\tau_{W'}P_V)^2 .
 \tag{5}
\]
The information is the mean divergence of the translated laws from their mixture. Pinsker lower bounds it by twice the mean squared distance to that mixture, and the squared triangle inequality bounds the pair average by four times the latter mean. If \(V\) has a modal atom of mass \(1-t\), distinct \(w,w'\) give translate distance at least \(1-2t\), by testing a singleton.

Second, suppose independent increments have mass \(1-t_j\) at zero with \(t_j\le1/16\), and let \(s=\sum_j t_j\). Their sum \(W\) obeys
\[
 1-\max_w\Pr(W=w)\ \ge\ \tfrac34\min(s,1/8).
 \tag{6}
\]
If \(s\le1/4\), zero is a heaviest atom because the all-zero event has probability at least \(1-s\); events with exactly one nonzero increment are disjoint, force a nonzero sum and have total probability at least \((1-s)s\). If \(s>1/4\), use a prefix with sum of the \(t_j\)'s in \([1/8,3/16]\) and the preceding bound. Adding the remaining independent increments cannot increase the maximal atom.

For each \(i\in C\), let \(N_i\) collect only internal isomorphism neighbors in its strongly connected component. Define the internal output \(\widetilde Y_i=X_i+\sum_{j\in N_i}B_{ij}X_j\); its entropy increment is at most \(E_i\). Translate the inputs, without changing any entropy, so their selected cosets in \(C\) have representatives zero. Set \(Q_i=X_i\bmod H_i\) and \(t_i=\Pr(Q_i\ne0)\le r\). By equality of transported subgroups on internal edges, the quotient internal output is
\[
 \widetilde Q_i=Q_i+\sum_{j\in N_i}\bar B_{ij}Q_j,
\]
where the quotient maps are isomorphisms. Let \(L_i=H(\widetilde Q_i)-H(Q_i)\). Conditioning the row convolution on the other input quotient coordinates cannot reduce its within-\(H_i\) entropy below \(H(X_i\mid Q_i)\): conditioning on **all** these quotient coordinates is a sum of independent conditional input laws on cosets; if conditioning only on \(\widetilde Q_i\), entropy can only grow. Hence \(E_i\ge L_i\). Apply (5) to \(V=Q_i\), \(W=\sum_{j\in N_i}\bar B_{ij}Q_j\). Distinct independent draws from \(W\) occur with probability at least \(1-\max_wP_W(w)\). By (6), with \(s_i=\sum_{j\in N_i}t_j\),
\[
 L_i\ge \tfrac12(1-2r)^2\tfrac34\min(s_i,1/8)
      \ge \tfrac14\min(s_i,1/8).
 \tag{7}
\]
Since \(\Delta<1/32\), every \(s_i<1/8\) and \(\sum_{i\in C}s_i\le4\Delta\). Each \(j\in C\) has at least one outbound neighbor inside its own component; its leakage is counted at least once in that sum. This proves \(\sum_{i\in C}t_i\le4\Delta\), without a cycle cover.

## 4. Contraction inside the selected subgroups

Put \(a_i=\log|H_i|-H(X_i\mid Q_i)\), the conditional average divergence from uniform on the corresponding coset. Condition on every quotient coordinate entering the internal row, including \(Q_i\). All its summands are independent conditional on these values. Fix one neighbor \(j\in N_i\). If \(Q_j=0\), the law of the conditional \(X_j\) is within distance \(r\) of uniform on \(H_j\). Indeed on the selected coset, for any subset \(A\), the deficit \(U_{H_j}(A)-P(X_j\in A\mid Q_j=0)\) is bounded by the same deficit for the unconditional law. Maximizing such deficits gives the conditional TV bound.

An additive channel on \(H_i\) with an increment within \(r\) of uniform has Dobrushin coefficient at most \(2r\), by the triangle inequality on its translated rows. The KL contraction coefficient is at most the Dobrushin coefficient (for example [Polyanskiy–Wu, Theorem 1](https://arxiv.org/pdf/1508.06025), with the original result of Cohen et al. cited in that paper). The uniform law is preserved by the additive channel. Thus, conditional on the input quotients, convolving the conditional \(X_i\) law with this conditional neighbor contracts its divergence from uniform on the proper translated coset by a factor at most \(2r\) when \(Q_j=0\), and at most one otherwise. The remaining independent sums cannot increase the divergence. Conditioning on just the output quotient can only increase entropy within its cosets. Averaging and using independence of \(Q_i,Q_j\), we obtain
\[
 \log|H_i|-H(\widetilde Y_i\mid\widetilde Q_i)
 \le (2r+t_j)a_i\le3r a_i,\qquad
 E_i\ge L_i+(1-3r)a_i .
 \tag{8}
\]
Now \(\sum_{i\in C} a_i\le\Delta/(1-3r)\). If conditioned on all \(Q_i=0\) for \(i\in C\), the input on \(C\) remains a product, and its divergence from the selected uniform-coset product is at most \(\sum_{i\in C}a_i/(1-r)\). Pinsker gives the square-root term of (2). The conditioning changes the original input product by at most the probability of some nonzero quotient, at most \(4\Delta\) by (7). This proves (2).

For completeness, the contraction used in (8) also follows directly from the positive-part divergence \(F_\gamma(P,Q)=\sum_x(P(x)-\gamma Q(x))_+\), \(\gamma\ge1\). The positive and negative parts of \(P-\gamma Q\) have masses \(a\le b\). After a channel, its positive-part mass is at most \(a\) times the distance between the channel images of these two parts normalized to probabilities, hence at most \(a\) times the Dobrushin coefficient. Integrating this inequality for \(F_\gamma(P,Q)/\gamma\) and \(F_\gamma(Q,P)/\gamma^2\) over \(\gamma\ge1\) gives the KL inequality, by twice integrating the second derivative \(1/x\) of \(x\log x-x+1\). The zero-mass cases are immediate.

## 5. All arrows, exact conditions, and reading a certificate

Take any block \(B_{ij}\) with \(i,j\in C\), not assumed an isomorphism. If its transported subgroup is not contained in \(H_i\), the quotient modulo \(H_i\) of the transported uniform coset is uniform on a nontrivial coset, so two independent draws have different quotient values with probability at least \(1/2\). For actual draws \(W,W'\) from \(B_{ij}X_j\), the probability is at least \(1/2-2r\) by data processing and the TV bound for products. Whenever the quotients differ, the translates of \(X_i\) have mass at least \(1-t_i\) on distinct \(H_i\)-cosets, and thus TV at least \(1-2r\). Therefore (5) would imply
\[
 E_i\ge \tfrac12(1-2r)^2(1/2-2r)>1/32,
\]
a contradiction. This proves every asserted inclusion.

At \(\Delta=0\), one can describe the exact condition on **every** index even for arbitrary off-diagonal homomorphisms. Let \(S_j\) be the subgroup generated by all support differences of \(X_j\), and let \(K_i\) be the translation stabilizer of its law \(P_{X_i}\). Then independence is equivalent to
\[
  B_{ij}S_j\subseteq K_i\quad\hbox{for all }j\ne i .
 \tag{9}
\]
Indeed if \(E_i=0\), every one-neighbor increment is zero, and \(I(B_{ij}X_j;X_i+B_{ij}X_j)=0\) says all translates by points of the image support are identical. Conversely, (9) makes the \(i\)-th output marginal a translate of \(X_i\), giving \(\Delta=0\) by (1). In particular \(K_i\le S_i\); along isomorphism cycles the cardinalities force equality and each law is uniform on a coset. The exact all-automorphism case belongs to the finite-group Skitovich–Darmois theory, particularly [Mazur, Theorem 1.2](https://arxiv.org/pdf/1106.4134), which has a different and not necessarily a priori bijective setup. Our quantitative claim is for the bijective case (1), with even sparse isomorphism cycles sufficient.

For rational input laws given as explicit sparse support lists, the cosets in the small-\(\Delta\) promise are computable deterministically in time polynomial in the input bit length, for groups presented by invariant factors. In fact
\[
 H_i=\{h\in G_i:\ d_{\rm TV}(P_{X_i},\tau_hP_{X_i})<1/2\}.
\]
The distance is at most \(2r\) for \(h\in H_i\) and at least \(1-2r\) otherwise, from the uniform-coset approximation. It is enough to enumerate differences of support points, since disjoint translated supports have distance one. Rational comparisons are exact, and the selected coset is the heaviest modulo this subgroup. This does not compute the potentially high-dimensional entropy of the whole forward law, estimate a law from samples, or learn any unknown map.

## 6. Sharp constant and limitations

For sharpness take the additive group of \(\mathbb F_4\) in both coordinates and the invertible transform \((x,y)\mapsto(x+y,x+ay)\), where \(a\notin\{0,1\}\). Let \(X_2\) be uniform and let \(X_1\) have mass \(1/2+\epsilon\) spread uniformly on two elements and mass \(1/2-\epsilon\) spread uniformly on the others. Both output marginals are uniform. The increment \(\Delta=\log 4-H(X_1)=2\epsilon^2+O(\epsilon^4)\), while the input TV from the uniform product is exactly \(|\epsilon|\). The other uniform coset products have distance bounded away from zero by the coset separation. Under (9), or the theorem at zero deficit, no other types of exactly independence-preserving product input exist for this two-way matrix.

The graph condition really requires only cycles **through each covered vertex**, not disjoint cycles covering all those vertices at once. For example over \(\mathbb F_3\), take the \(3\times3\) matrix with diagonal ones and off-diagonal ones exactly at the edges of a bidirected star. Its determinant is \(1-2\ne0\), all vertices are covered, and no alternate transversal moves all three.

For the outside-\(C\) obstruction take a prime \(p>2L\) and the triangular transform \((x,y)\mapsto(x,x+y)\) over \(\mathbb Z/p\). Let the inputs be independent, \(X_1\) uniform on \(\{0,1\}\) and \(X_2\) uniform on \(\{0,\ldots,L-1\}\). The increment is \(\log 2/L\), since only the two endpoints of the convolution split the mass of one interior position. In any exactly independence-preserving product either the first input is a point mass or the second is uniform on the whole prime group: a nonzero support difference in the first law generates the group, and (9) applies. Their product distance from the given law is at least \(1/2\), by the relevant marginal. Thus there is no universal repair to full independence for arbitrary sparse mixing matrices.

The scope is known forward laws on finite additive groups, including finite-ring modules with a supplied transform and supplied weights. This theorem is a statistical structure and approximation statement, not a solver for unknown inputs or maps and not a conclusion about any cryptographic scheme, implementation, or attack.
