# Exact TV cost of shrinking a supplied common-label interface

A known modular sum admits a simple finite factorization across a cut: given the partial sum shared by the two sides, the rest of the variables on the sides can be treated independently. What if the representation is required to use fewer positively weighted states than there are shared values, and an error in total variation is allowed? For a uniform common label there is a closed formula, computable in time polynomial in the bit length of the cardinality, not in the cardinality. For a nonuniform label the same geometric reduction gives strongly NP-hard exact comparison, already with two sides. This is a result about approximation of supplied probability laws, not secret inference or hardness of an underlying cryptosystem.

## 1. General theorem

Let \(m\ge2\) be the number of sides, \(p=(p_1,\ldots,p_q)\) a probability vector, and \(P_p=\sum_i p_i\delta_i^{\otimes m}\) its diagonal law. An admissible comparison law \(R\) is a mixture of at most \(K\) products on \([q]^m\), with arbitrary nonnegative weights summing to one. Distances use \(\mathrm{TV}(P,R)=\tfrac12\|P-R\|_1\). Let \(S_{m,K}(p)=1-\inf_R\mathrm{TV}(P_p,R)\). It is the attainable overlap, not the probability that the comparison coordinates happen to agree.

**Partition theorem.**
\[
 S_{m,K}(p)=\max\left\{\sum_i d_i:
         0\le d_i\le p_i,\quad
         \exists [q]=J_1\sqcup\cdots\sqcup J_K,\
         \sum_{j=1}^K\left(\sum_{i\in J_j}d_i^{1/m}\right)^m\le1\right\}.
\tag{1}
\]
Empty bins are allowed. There is an optimum in which at most one \(d_i\) is strictly between \(0\) and \(p_i\). The same optimum applies if each label is expanded into disjoint local fibers, with any specified independent private laws on the fibers given the label.

**Proof.** Write \(R=\sum_j w_j\prod_{\ell=1}^m \mu_{j,\ell}\), and let \(d_i=\min\{p_i,R(i,\ldots,i)\}\). Split the clipped masses into \(d_{ij}\ge0\) with \(\sum_jd_{ij}=d_i\) and \(d_{ij}\le w_j\prod_\ell\mu_{j,\ell}(i)\), for example by proportional clipping at each diagonal entry. Hölder gives
\[
 \left(\sum_i d_{ij}^{1/m}\right)^m
 \le w_j\prod_{\ell=1}^m\left(\sum_i\mu_{j,\ell}(i)\right)=w_j.
\tag{2}
\]
The function \(C(x)=(\sum_i x_i^{1/m})^m\) is concave on the nonnegative orthant. Indeed, it is homogeneous of degree one and superadditive: for nonzero \(x,y\), apply concavity of \(u^{1/m}\) coordinatewise to \(x/C(x)\) and \(y/C(y)\) with weights proportional to \(C(x)\) and \(C(y)\), then sum and raise to power \(m\). So a minimum of \(\sum_j C(d_{\cdot j})\), with each split total \(d_i\) fixed, has every row assigned to one bin. One can see this by minimizing a concave function over the product of the split simplexes; there is a minimum at a vertex. This proves necessity of the partition budget.

Conversely for a partition of cost at most 1, in bin \(j\) use the same distribution on all sides, proportional to \(d_i^{1/m}\) over the bin, with weight equal to its cost. This gives diagonal entry \(d_i\) wherever \(d_i>0\) and uses at most \(K\) products. If the total cost is in \((0,1)\), normalize the weights to sum to one, which can only improve the clipped overlap. The zero-mass case is trivial. These necessity and sufficiency arguments prove (1), including attainment by compactness. With the partition fixed at an optimum, restrict the box \(0\le d_i\le p_i\) to its level set of total mass. The cost is concave there too; a minimizing vertex has at most one partly filled coordinate, since two partial coordinates can be varied oppositely. This proves the asserted form.

For the fiber assertion, a local map sends each fiber to its label, so data processing gives the diagonal lower bound for error. Conversely apply the specified local private laws to each label in an optimum diagonal approximation; these independent local kernels preserve the product-mixture budget and do not increase TV. Both bounds therefore agree.

## 2. Uniform label: the finite formula

For \(p_i=1/q\), if \(K\ge q\) then \(S_{m,K}(p)=1\). Assume \(1\le K<q\). For a whole number \(h\) of fully covered labels put
\[
  a_h=\left\lfloor\frac hK\right\rfloor,\quad b_h=h-Ka_h,\qquad
  T(h)=(K-b_h)a_h^m+b_h(a_h+1)^m.
\tag{3}
\]
Let \(h_*\) be the largest integer \(0\le h\le q\) with \(T(h)\le q\) (then \(h_*<q\)). With \(a=a_{h_*}\), the exact optimum is
\[
 S_{m,K}(U_q)
 =\frac{h_*+\left[(a^m+q-T(h_*))^{1/m}-a\right]^m}{q}.
\tag{4}
\]
This determines the optimal overlap by integer bisection and one real radical. For fixed \(m\), both an exact radical expression and comparison with a given rational threshold are computable in polynomial bit time in \(\log q+\log K+\) the threshold length. For the comparison one can use polynomial isolation for the single fixed-degree radical, or expand its enclosing defining polynomial; no iteration over \(q\) labels is required to compute the optimum value.

To prove (4), consider overlap \((h+f)/q\), \(h\) whole and \(0\le f<1\). By (1) it suffices to consider \(h\) whole labels and a single label covered to fraction \(f\). Multiply the bin budget by \(q\). Each full label contributes 1 to the load of its bin, and the partial one contributes \(f^{1/m}\). Integer full counts differ by at most one at a minimum: if two full counts differ by at least two, the loaded larger one is more than 1 larger even after placement of the partial label. Moving one full item from it to the other bin strictly decreases the sum of \(m\)th powers, by convexity. After balancing, the partial label should go in a bin of least full count, because \(x\mapsto(x+f^{1/m})^m-x^m\) is increasing. Hence the minimum budget is
\[
 \frac{T(h)+(a_h+f^{1/m})^m-a_h^m}{q}.
\]
It is increasing in \(f\) and joins the next integer step continuously. Since \(T\) is strictly increasing on the nonnegative integers and \(T(q)>q\) when \(K<q\), solving the last feasible interval gives (4).

This is not generally \((K/q)^{1-1/m}\). For example, if \(m=2,q=7,K=3\), there are four full labels and the fraction \((\sqrt2-1)^2\) of another, so the overlap is \((4+(\sqrt2-1)^2)/7<\sqrt{3/7}\). The universal upper bound
\[
 S_{m,K}(U_q)\le (K/q)^{1-1/m}
\tag{5}
\]
follows from \(\sum_i d_i^{1/m}\le K^{1-1/m}\) via (2) or (1), since \(d_i^{1-1/m}\le q^{-(1-1/m)}\). Equality for \(K<q\) holds exactly at \(q=K a^m\) for an integer \(a\ge2\): (5) forces all selected labels full and the bin costs equal; conversely equal bins of size \(a\) attain equality. For \(q\to\infty,K/q\to\kappa\in(0,1)\), (4) gives the piecewise limit
\[
 \kappa a+\frac{1-\kappa a^m}{(a+1)^m-a^m},\qquad a=\lfloor\kappa^{-1/m}\rfloor.
\tag{6}
\]
The adjoining formulas agree when \(\kappa^{-1/m}\) is an integer. In the \(K/q\to0\) regime, (4) is asymptotic to the upper bound (5), since \(a\to\infty\) and the load rounding changes the covered label count by at most \(K+1\).

## 3. Nonuniform label: exact comparison is hard

Fix an integer \(m\ge2\). Given rational \(p\), \(K\), and target overlap \(s\), deciding \(S_{m,K}(p)\ge s\) is strongly NP-hard. This hardness does not require testing for TV zero, which for a diagonal law is just the number of positive labels. There is no membership-in-NP claim about arbitrary real mixture parameters.

Take 3-PARTITION with \(3K\) positive integers \(a_i\), \(B/4<a_i<B/2\), and \(\sum_i a_i=KB\). Use \(3K\) heavy probabilities
\[
 p_i=\frac{1}{K}\left(\frac{a_i}{B}\right)^m,\qquad s=\sum_{i=1}^{3K}p_i,
\tag{7}
\]
and \(4^m K\) equal dust probabilities \((1-s)/(4^m K)\). We have \(s<1\) since \(\sum_i a_i/B=K\) and \((a_i/B)^m<a_i/B\). Every dust probability is strictly less than every heavy one. The output consists of \(O_m(K)\) explicit rational probabilities and a rational threshold; with polynomially bounded 3-PARTITION integers the common denominators are polynomially bounded as well.

Here \(\sum_{\rm heavy}p_i^{1/m}=K^{1-1/m}\). For any \(0\le d\le p\) with \(\sum_i d_i\ge s\), strict concavity of \(x^{1/m}\) gives
\[
 \sum_i d_i^{1/m}\ge K^{1-1/m},
\tag{8}
\]
with equality only for the full heavy probabilities and no dust. To see this, first reduce any mass above \(s\) to \(s\), which strictly lowers the sum of roots if there was excess. At mass \(s\), the vector of full heavy masses and zeros majorizes any such \(d\): the sum of its \(j\) greatest coordinates is the largest possible for \(j\le3K\) by the caps, and is \(s\) thereafter. Strict concavity thus forces the same sorted nonzero masses at equality; because exactly \(3K\) caps exceed the largest dust cap, all heavy entries must be attained. Combining (8) with the partition budget and Hölder, all bin root-loads must equal \(K^{-1/m}\). This says precisely that each bin's \(a_i\)'s sum to \(B\). Conversely those bins give cost 1 and overlap \(s\). Strong NP-hardness follows from the classical 3-PARTITION result. The proof uses an exact threshold; it does not establish hardness with a fixed approximation gap.

Even with fixed \(K=2\) the exact comparison is NP-hard, though the following reduction does not show strong hardness. Take a PARTITION instance with \(n\ge2\) items \(a_i>0\) of even total \(A\), and choose \(C>A\). Replace the list by \(C+a_i\) and \(n\) copies of \(C\). With \(B=nC+A/2\) as half the new total, summing to \(B\) requires exactly \(n\) items and original increments of \(A/2\); filler copies give the converse. The new items have ratios to \(B\) strictly between \(1/(n+1)\) and 1. Apply (7) with \(K=2\) and these new heavy items, and now use \(2(n+1)^m\) equal dust probabilities. The cap, saturation, and equal-bin arguments did not use that there were three items per bin, so they give the same equivalence. Here polynomial bit length is claimed, but the integer magnitudes of PARTITION need not be polynomially bounded.

For two sides hardness continues to hold if the comparison joint probability matrix need only have ordinary real rank at most \(K\), with no restriction on the signs of a factorization. The output matrix itself is still required to be nonnegative and normalized. Here is why the above equality argument still works. Let \(R\) have row/column marginals \(r_i,c_i\), let
\(A=\operatorname{diag}(r)^{-1/2}R\operatorname{diag}(c)^{-1/2}\), and take inverse entries zero on zero marginals. Put \(h_i=\sqrt{r_i c_i}\). Weighted Cauchy–Schwarz yields \(\|A\|_{\mathrm{op}}\le1\): for unit vectors use \(\sum_{ij} R_{ij}u_i v_j/\sqrt{r_i c_j}\) and apply Cauchy–Schwarz under \(R_{ij}\). Then
\[
 \left(\sum_i\sqrt{d_i}\right)^2
  \le \left(\sum_{i:h_i>0}\frac{d_i}{h_i}\right)\sum_i h_i
  \le \operatorname{tr} A\le K.
\tag{9}
\]
Terms with \(h_i=0\) have \(d_i=0\). The last step follows by taking an orthonormal basis of \(\operatorname{im}A\) first in the trace and bounding every such diagonal term by 1. Equation (9) also proves (5) for ordinary rank in the bipartite case, though it need not prove the full formula (4) there.

At saturation in (9) we get \(r=c\), \(\operatorname{rank}A=K\), and \(A\) is an orthogonal projection: equality of the trace bound makes each of the first \(K\) basis vectors a fixed vector, and a norm-one map fixing its image pointwise is zero on the orthogonal complement (apply the contraction inequality after adding arbitrary multiples of a perpendicular vector to an image vector). A nonnegative symmetric projection is a disjoint union of rank-one positive blocks and zero rows. Indeed in each connected component of its positive-entry graph, every pair is joined by a positive path; idempotence makes the actual entry positive. A positive stochastic matrix has a one-dimensional fixed space by the maximum principle. Here on the supported indices conjugation by the diagonal of \(\sqrt{r_i}\) gives a stochastic matrix, because \(A\sqrt r=\sqrt r\). Thus each block has rank one. Undoing the marginal scaling writes \(R\) as a nonnegative product mixture of size \(K\). Since (7)-(8) for \(m=2\) force saturation, the reduction still applies. This ordinary-rank extension does not require any claim about the nonsaturated case.

## 4. Finite-group forward consequences and stability

Let \(G\) be a supplied finite abelian group and \(V_i\le G\) supplied subgroups. Consider the uniform law on the **coefficient array** of successful assignments \((x_i)_i\in\prod_i V_i\) with \(\sum_i x_i=c\), where \(c\in\sum_i V_i\) is given. Fix a cut \(L,R\) and a given decomposition \(c=c_L+c_R\) in the two sum subgroups. The successful tuples on either side map to opposite partial sums relative to the respective offsets. For \(b\in V_L^{\rm sum}\cap V_R^{\rm sum}\) the corresponding left and right fibers are nonempty and have cardinalities independent of \(b\), by the linear fiber-count identity. The common label is thus uniform with size \(q=|V_L^{\rm sum}\cap V_R^{\rm sum}|\) and the two side laws are independent conditionally on it, with disjoint local fibers. Consequently (4) with \(m=2\) gives the *exact* optimal TV cost of replacing this normalized interface tensor, for this cut, by a \(K\)-state nonnegative tensor. With subgroup generators in cyclic coordinates the shared cardinality is computable by integer normal forms without enumerating the labels, as in the earlier [exact interface theorem](https://github.com/mxym/math/blob/b6562b214144ea34c90e366d55f9e25f1deddd40/research/euclidean-tensor-geometry/theoretical-cryptography/optimal-forward-convolution-tree.md). This addresses an approximate representation under the normalized counting law. It does not approximate every possible point mass or product-table contraction; nor does it assert simultaneous optimality on a full tree.

More generally let \(H\le\prod_{\ell=1}^m G_\ell\) and set \(K_\ell=\{x_\ell:(0,\ldots,x_\ell,\ldots,0)\in H\}\). If each projection from \(H/(\bigoplus_\ell K_\ell)\) into \(G_\ell/K_\ell\) is injective, then uniform on \(H\) is private-fiber expansion of a uniform common label of size \(|H|/\prod_\ell |K_\ell|\), so the same formula works for all sides. Indeed each class is a Cartesian product of coordinate cosets, and injectivity makes these cosets disjoint side by side. It need not work for a subgroup lacking this hypothesis, such as the three-side binary parity constraint.

One can also keep a stable statement when fibers overlap. Suppose the supplied law \(P\) is a local product-kernel image of \(P_p\), possibly without disjoint supports. Suppose given local maps back to the label such that under the supplied generative law all maps recover that initial label jointly with probability at least \(1-\eta\). Then the optimum \(K\)-state approximation TV of \(P\) lies between \(1-S_{m,K}(p)-\eta\) and \(1-S_{m,K}(p)\). For the upper bound send a diagonal approximation through the local kernels. For the lower bound send a candidate approximation through the supplied local label maps, which preserve its mixture size; the decoded target is at TV at most \(\eta\) from the diagonal law by coupling. No local map has to be inferred from data.

An information-spectrum consequence of (1) for arbitrary \(p\) is useful when the label distribution is a product: for any \(\gamma>0\),
\[
 \Pr_{i\sim p}[-\log p_i>\log K+\gamma]
      -e^{-\gamma(1-1/m)}
 \le 1-S_{m,K}(p)
 \le \Pr_{i\sim p}[-\log p_i>\log K].
\tag{10}
\]
For the upper bound put point products on all labels with \(p_i\ge1/K\), of which there are at most \(K\). For the lower bound, the sum of the covered masses of labels with \(p_i<e^{-\gamma}/K\) is at most
\((e^{-\gamma}/K)^{1-1/m}\sum_i d_i^{1/m}\), and the latter sum of roots is at most \(K^{1-1/m}\). Thus for a fixed nonuniform finite positive label law \(p_0\), \(r\) independent copies as one common label, and \(\log K=rH(p_0)+b\sqrt{rV(p_0)}+o(\sqrt r)\) with \(V(p_0)=\operatorname{Var}[-\log p_0]>0\), the optimum TV tends to \(1-\Phi(b)\) by the CLT. Equation (4) instead resolves the nontrivial discrete window when every label has identical weight.

## 5. Position and limitations

[Wyner's original common-information paper](https://doi.org/10.1109/TIT.1975.1055346) and [Yu–Tan](https://arxiv.org/abs/1709.02168) study asymptotic distribution synthesis with separately generated outputs; the positive-dispersion sandwich here is consistent with that viewpoint. [Vavasis](https://arxiv.org/abs/0708.4149) proves hardness of general exact nonnegative matrix factorization; [Gillis–Vavasis](https://arxiv.org/abs/1509.09236) prove hardness of general entrywise \(\ell_1\) low-rank approximation even already at rank one. Those hardness statements are not reductions on normalized diagonal targets, for which *exact* nonnegative rank is trivial. The arithmetic reduction in §3 uses the strict 3-PARTITION promise and hardness from [Garey–Johnson, §4.2](https://perso.limos.fr/~palafour/PAPERS/PDF/Garey-Johnson79.pdf). The contribution here is the exact finite partition geometry for diagonal-label TV, its uniform/nonuniform computational split, and the application to one normalized modular forward interface.

No general global tree compression, no approximate-hardness gap, and no conclusion on an unknown quantity, security assumption, or deployed scheme is asserted.
