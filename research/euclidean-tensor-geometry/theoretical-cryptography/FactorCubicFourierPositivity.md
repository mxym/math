# Positive gaps from a nonnegative Fourier representation of signed hypergraphs

Let \(f(x)=\bigoplus_{e\in\mathcal E}\prod_{v\in e}x_v\) be a reduced Boolean ANF in \(n\) variables, without a constant term and with every displayed monomial of degree at least three. Write \(d_v\) for variable occurrence. The ordinary signed gap is \(\sum_x(-1)^{f(x)}\).

**Consequences.**
 
1. The gap is **strictly positive** if each monomial contains a variable of occurrence one or contains at least two variables of occurrence two. Other occurrence counts can be arbitrarily high.
2. For a pure cubic ANF with maximum occurrence three, the gap is **strictly positive** whenever each monomial contains at least one variable of occurrence at most two. This includes the type \((3,3,2)\), not just the \((3,2,2)\) boundary of the preceding disk estimate.
3. Even when all three variables of some terms have occurrence three, the corresponding cubic incidence partition function stays strictly positive for the entire real box \(|z_e|\le27/125\). The physical gap is at \(z_e=-1/4\), outside that box in general. Positivity for every cubic occurrence-three ANF is **not** proved.

The proof replaces the signed sum by a nonnegative, local Fourier contraction under a criterion on how the magnitude of each signed monomial activity is distributed among its vertices. It also shows why that particular criterion cannot cover every cubic three-regular instance at the physical point. No relative approximation scheme or general result on \(\mathsf P\) versus \(\mathsf{BQP}\) is asserted here.

## 1. An exact criterion

As in the [incidence disk analysis](FactorBooleanGapZeroFree.md), set
\[
 P(\mathbf z)=\sum_{S\subseteq\mathcal E}
               \prod_{e\in S}z_e\,
               2^{\sum_{e\in S}|e|-|\bigcup_{e\in S}e|}.
\]
Then the gap equals \(2^n P(\mathbf z)\) at \(z_e=-2^{1-|e|}\). Regarding each selector as a binary bit \(s_e\), a vertex of occurrence \(d\) with \(k\) incident selected monomials contributes \(2^{\max(0,k-1)}\); an occurrence-one vertex needs no factor. Every occurrence-two vertex supplies the pair interaction
\[
 \begin{pmatrix}1&1\\1&2\end{pmatrix}_{ij}
  =(\sqrt2)^{i+j} O_{ij},\qquad
 O=\begin{pmatrix}1&1/\sqrt2\\1/\sqrt2&1\end{pmatrix}.
\]
Consequently replace the activity \(z_e\) by \(a_e=2^{b_e/2}z_e\), where \(b_e\) is the number of occurrence-two vertices in \(e\). All occurrence-two interactions are now \(O\).

Call vertices with \(d_v\ge3\) high, and let \(H_e\) be the high vertices of \(e\). For a monomial with \(H_e=\varnothing\), require \(|a_e|<1\). For every other monomial, choose a real split
\[
 a_e=\prod_{v\in H_e} \zeta_{ve}.
\tag{1}
\]
For each high vertex put \(q_{ve}=2|\zeta_{ve}|\) and require
\[
 B_v=\max_{e\ni v}\left[(q_{ve}-1)_+
               \prod_{f\ni v,\ f\ne e}(1+q_{vf})\right] <1,
 \qquad x_+=\max(0,x).
\tag{2}
\]
Under these conditions \(P(\mathbf z)>0\). If the signs \(\mathbf z\) cannot be chosen freely because of a different problem, use the actual signs in (1); only the magnitudes enter (2). Non-strict conditions give nonnegativity.

To prove this, attach each piece \(\zeta_{ve}^{s_e}\) to its high vertex. There the joint local factor on its selector occurrences is
\[
 F_v(s)=\tfrac12\left[\prod_{e\ni v}\mathbf1_{s_e=0}
                     +\prod_{e\ni v}(1,2\zeta_{ve})_{s_e}\right].
\]
If all selectors vanish the factor is one; otherwise it is \(2^{k-1}\) times the needed activities. The Hadamard (unnormalized Boolean Fourier) transform gives
\[
 \widehat F_v(t)=\tfrac12\left[1+\prod_{e\ni v}
                             (1+2(-1)^{t_e}\zeta_{ve})\right].
\tag{3}
\]
Whenever the displayed product is negative, it uses some factor of magnitude \(q_{ve}-1\) from an index \(e\) with \(q_{ve}>1\), and all other magnitudes are bounded by \(1+q_{vf}\). Thus its absolute value is at most \(B_v\). In fact \(B_v\) is exactly the largest possible absolute value of a negative product when some \(q_{ve}>1\): take just the one negative factor attaining the maximum and choose the positive larger factor everywhere else. This proves strict positivity of (3) under (2), and shows that the non-strict version is necessary and sufficient for each transformed high signature to be entrywise nonnegative.

If a selector has no high attachment, use its unary factor \((1,a_e)\); its transform is \(1+(-1)^t a_e>0\) under the strict hypothesis. The transformed \(O\) is diagonal with diagonal entries \(2+\sqrt2,2-\sqrt2>0\). The equality tensor at a selector with \(k\) attached legs transforms to \(2\mathbf1_{\rm even}\); every selector has at least one leg since an unattached unary was supplied as needed. Apply the Hadamard at both ends of every tensor contraction edge. Since \(H H^T=2I\) for this unnormalized matrix, the scalar of the transformed contraction is multiplied by \(2^{-1}\) per edge relative to the sum of transformed weights. All the transformed weights are nonnegative; the assignment in which **every Fourier edge bit is zero is strictly positive**. This proves the criterion and also gives an explicit product lower bound using that assignment. It did not require a linear (pairwise one-intersection) hypergraph.

## 2. Applying the criterion

At the physical point let \(h_e=|H_e|\) and let \(c_e\) count occurrence-one vertices. If \(h_e>0\), it is enough that \(|a_e|\le 2^{-h_e}\): split it into factors each of magnitude at most \(1/2\), with the correct overall sign. Then \(B_v=0\) at every high vertex, regardless of its degree. The magnitude condition is exactly \(c_e+b_e/2\ge1\), since \(|e|=h_e+b_e+c_e\). For \(h_e=0\), \(|a_e|\le 2^{1-|e|/2}<1\) because \(|e|\ge3\). This proves the first consequence.

For the second and third consequences use the absolute bound \(q_{ve}\le6/5\), which provides the strict uniform estimate
\[
 B_v\le (6/5-1)(1+6/5)^2=121/125<1
\]
at every high vertex of degree three. A split with this bound is possible if \(2^{h_e}|a_e|\le(6/5)^{h_e}\), simply by taking equal magnitudes with one sign chosen appropriately; zero magnitudes cause no difficulty. For cubic terms at \(z_e=-1/4\), when \(h_e=1\) the left side is at most \(1\), and when \(h_e=2\) it is at most \(\sqrt2<(6/5)^2\). The case \(h_e=0\) again has a strictly positive unary transform. Thus the physical case is covered for all types except \((3,3,3)\). For any cubic term with \(h_e=3\), its left side is \(8|z_e|\), bounded by \((6/5)^3\) throughout the stated box; the other types only decrease their magnitude from the physical point. This proves the third consequence. In the conventional parameter \(z_e=-s/4\) the box includes every real \(s\) of absolute value at most \(108/125\).

## 3. Why this local nonnegativity cannot resolve the regular case

Suppose every vertex has occurrence three and every monomial degree three. Let \(u,v,t\) be the three magnitudes \(q\) at a vertex, with \(t=\max(u,v,t)\). Let \(q_\ast>1\) be the unique solution of \((q_\ast-1)(1+q_\ast)^2=1\); this is less than \(5/4\). Even allowing \(B_v\le1\), one must have
\[
 uvt\le q_\ast^3<2 .
\]
If \(t\le q_\ast\) this is immediate. Otherwise \((t-1)(1+u)(1+v)\le1\), with \(1<t\le2\). For a fixed bound \(M\ge1\) on \((1+u)(1+v)\), AM–GM gives \(uv\le(\sqrt M-1)^2\). Hence
\[
 uvt\le t\big[(t-1)^{-1/2}-1\big]^2
      =(1+w^{-2})(1-w)^2,\qquad w=\sqrt{t-1}.
\]
The last product decreases for \(0<w\le1\), and at \(t=q_\ast\) its value is \(q_\ast^3\). This proves the bound. Meanwhile, each regular monomial has \(b_e=0\) and (1) at the physical point requires \(\prod_{v\in e}q_{ve}=8(1/4)=2\). Multiplying over monomials gives \(2^m\) for \(m\) terms, but multiplying the vertex bounds gives strictly less than \(2^n\), with \(n=m\) after deleting unused variables. Contradiction. This is an obstruction only to entrywise nonnegativity using the split and transform above. It does not exhibit a nonpositive gap.

For reference, on the uniform real line one can replace \(6/5\) by any fixed \(q<q_\ast\) sufficiently close to \(q_\ast\), yielding \(|s|\le q^3/2\) while still meeting the easier nonregular term profiles. The bound \(q_\ast^3/2\) is the exact limiting threshold of *this criterion* for a cubic three-regular hypergraph with uniform selector activity. No assertion on zero locations off the real box is implied.

## 4. Context and verification

Hadamard basis changes of local tensors are standard holographic transformations; see [Guo, Liao, Lu and Zhang](https://homepages.inf.ed.ac.uk/hguo/papers/roots.pdf), Proposition 16, for this use in a zero-location setting. The present calculation starts with a mixed-sign polynomial and proves nonnegativity of its **transformed** local signatures. It does not apply results for already nonnegative cubic Holant to the original signed tensor. Recent exact cubic bipartite Holant classifications (e.g. [arXiv:2609.33473](https://arxiv.org/abs/2609.33473)) likewise concern exact complexity, not the sign or the larger real box here.

Run [verify_factor_cubic_fourier_positivity.py](verify_factor_cubic_fourier_positivity.py) with ordinary Python 3. It compares the original signed sums, the selector model, and the nonnegative Fourier contraction in exact rational quadratic arithmetic, including terms of type \((3,3,2)\) and regularly occurring cubic variables at the shrunken real activities.
