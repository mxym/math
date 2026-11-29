# Wide and narrow factors in forward matrix products over chain rings

**Scope.** This is a joint-law comparison for independent uniform matrix factors with given widths. It is neither an inversion problem nor a claim about factors with nonuniform entries. The main theorem treats all Smith columns over a fixed finite chain ring, not just the rank over its residue field. An additional complete-DVR statement deals with arbitrary valuations when the internal factors are not narrower than the endpoint.

Let \(R\) be a fixed finite commutative chain ring of length \(e\) with maximal ideal \((\pi)\), residue field \(\mathbb F_q\), and \(\pi^e=0\). The case \(e=1\) means a field, with \(\pi=0\). For a uniform matrix product \(Z_n\) with endpoints \(n,n\) and internal widths \(w_{n,i}=n+a_{n,i}\ge0\), factors are independent and have iid uniform entries in \(R\). Let \(U_n\) be one uniform \(n\times n\) matrix. Use the same deterministic width measure as in the field:
\[
 h(a)=q^{-a}/(q-1),\qquad
 \nu_n=\sum_i h(a_{n,i})\delta_{q^{-a_{n,i}}},\qquad
 H_n=\sum_i h(a_{n,i}).
\]
A matrix has diagonal Smith ages \(v_i\in\{0,\ldots,e\}\), with \(v_i=e\) representing zero; the \(s\)-th Smith column is \(x_s=\#\{i:v_i\ge s\}\). Write \(x=(x_1,\ldots,x_e)\) with \(n\ge x_1\ge\cdots\ge x_e\ge0\).

**Theorem.**
1. At every finite \(n\), the matrix output law is unchanged by reordering the internal widths, and its distance to \(U_n\) is exactly the TV distance between their Smith-column vectors.
2. If \(H_n\) stays bounded and \(\nu_n\Rightarrow\nu\), the Smith vector converges in total variation to the law in (5) below. Each fixed-offset atom has an explicit finite-residue-block kernel. For the mass at zero the limit is a reflecting continuous-time chain with increments \(x\mapsto x+\mathbf e_s\) at rates
\[
   \lambda_1(x)=q^{-x_1},\qquad
   \lambda_s(x)=q^{-x_s}-q^{-x_{s-1}}\quad (2\le s\le e).             \tag{1}
\]
There is one final width-zero-offset kernel, not part of the width measure. The limit depends on \(R\) through \(q,e\) and its finite residual block law; no universality over arbitrary rings is needed. Equality of limiting Smith laws implies equality of width measures. TV to the uniform matrix has an exact limiting value from these Smith laws.
3. The matrix TV tends to zero exactly when \(H_n\to0\), and to one exactly when \(H_n\to\infty\). For positive \(H_n\to0\), it equals \((W_\infty+o(1))H_n\), where \(W_\infty=\prod_{j\ge1}(1-q^{-j})\). Nevertheless the full ring TV can be strictly greater than residue-field TV in the bounded window. For \(q=2,e=2\), with a single square internal factor, this difference is bounded away from zero.
4. For a complete DVR of residue size \(q\) (e.g. \(\mathbb Z_p\)), with Haar entries and **all internal widths at least \(n\)**, the same conclusions on widths and limiting TV hold for the *entire* sequence of Smith columns, with no fixed valuation cap. The finite-cap laws above are consistent and determine this limit. The strict example in part 3 is for the finite chain ring as stated.

We prove the finite theorem first and then pass to the DVR.

## 1. Square padded representatives and the finite law

Multiplying a fixed partial product with image \(M\subset R^n\) by a uniform factor of width \(w\) generates a submodule of \(M\) by \(w\) iid uniform elements of \(M\). This follows by the equal fibers of a surjective \(R\)-linear map onto \(M\). The induced transition \(K^{(n,e)}_a\) on Smith columns for \(w=n+a\) depends only on the module type of \(M\). Smith form over \(R\) follows by choosing a nonzero entry of minimum valuation, moving it to a pivot, clearing the rest of its row and column using divisibility, and iterating. The image module is a direct sum of ideals \(\pi^{v_i}R\), whose lengths \(e-v_i\) determine the ages once the known zero positions are padded. The same elimination shows transitivity on image submodules of the same Smith type. Over a complete DVR the diagonalization and orbit statement hold as well, with infinite ages for zero.

For a uniform \(n\times w\) matrix \(B_w\), form a square random representative \(D_w\) by retaining its diagonal ages, padding them to \(n\) positions with zeros as necessary, and independently applying uniform left and right actions of \(\operatorname{GL}_n(R)\). Conditional on those ages, the image in \(R^n\) is uniform among submodules of that type in either case. Thus multiplying any current square partial product by \(D_w\) gives the same image law as applying \(B_w\) to its domain, and hence the same Smith transition. Start with identity, apply all these padded square factors independently and finish with \(w=n\).

For independent square bi-invariant \(D_w,D_v\), the product is still bi-invariant, as is every such product. Transposition fixes each Smith orbit setwise, so the laws are invariant under transpose. Transposing \(D_wD_v\) therefore identifies its law with \(D_vD_w\). These commuting square-factor laws imply that the induced Smith kernels commute even at intermediate states: take any initial fixed type, use an independent bi-invariant representative of that type, and combine neighboring square factors. Indeed for a fixed current matrix the update depends only on its type by the image argument. Reordering the internal factors of the original rectangular product preserves its terminal Smith law. The original output itself is bi-invariant under the two endpoint general linear actions. Each Smith orbit is a single such double orbit, with the same conditional uniform distribution for the product and for the benchmark. This gives exact sufficiency (and the exact matrix law under reorderings).

## 2. A finite-offset kernel by eliminating the free part

Fix a state \(x\) and offset \(a\). The module \(M\) is isomorphic to \(R^r\oplus T\), where \(r=n-x_1\) and
\[
           T=\bigoplus_{v=1}^{e-1}(\pi^{v}R)^{\,x_v-x_{v+1}}.
\]
A sample of \(w=n+a\) generators has independent free and \(T\) parts. Let \(d_0\) be the row deficiency of the free \(r\times w\) matrix reduced modulo \(\pi\), and let \(t_0=w-r+d_0=a+x_1+d_0\). The joint transition is exactly:
- first sample \(d_0\) from the rectangular uniform finite-field rank law;
- sample \(t_0\) independent uniform elements in \((\pi R)^{d_0}\oplus T\), let \(T'\) be their generated submodule, and set the new image-module type equal to that of \(R^{r-d_0}\oplus T'\).

To verify this finite conditional law, condition on the whole free matrix modulo \(\pi\). Do fixed row/column changes lifting residue changes that reduce it to a block identity of size \(r-d_0\), with zeros elsewhere. In the lift write the free matrix as blocks \(A,B,C,D\), with \(A\) invertible and \(D\) independently uniform in \(\pi R\) entrywise conditional on the three other blocks. Eliminating pivots replaces \(D\) by \(D-CA^{-1}B\), which is still independently uniform in \(\pi R\). All column operations are determined by the free matrix, so the \(T\) coordinates stay uniform iid conditional on it. Remove the \(T\) components of the pivot columns using an \(R\)-linear map from their free pivot rows to \(T\). This is a module shear, and it changes no remaining \(T\) columns because their pivot-row entries are zero. Now the span splits as claimed.

For fixed \(a,x\) the residue deficiency \(d_0\) has the classical limit
\[
 \Pr(d_0=d)=
       q^{-d(d+a+x_1)}\frac{W_\infty}{W_dW_{d+a+x_1}},
       \qquad d\ge\max(0,-a-x_1),\quad
       W_j=\prod_{i=1}^j(1-q^{-i}).
                                                                         \tag{2}
\]
There is convergence in total variation. Indeed the finite rank count gives pointwise convergence and, when \(d\ge D\), the left kernel contains a \(D\)-plane, giving probability at most \(W_\infty^{-1}q^{-D(D+a+x_1)}\), uniformly in \(n\); compare the [field width law, §2](finite-field-product-width-measure.md). Given \(d_0\), the second sampling step uses a genuinely finite module and gives the next Smith state from \(x,d_0,T'\), independent of \(n\) for \(n\) sufficiently large (the number of free summands lost is \(d_0\); the residual summands specify the nonfree positive ages). Thus for fixed \(a\) there is row-TV convergence to a kernel \(K_a^{(e)}\) specified by (2) and the residual block above. These limiting kernels commute by the finite commutation and TV contraction under fixed finite compositions.

## 3. Wide factors and the reflecting clock

For \(a\ge1\), first look at a fresh uniform \(n\times(n+a)\) matrix in the square padding. Its chance of a residue rank loss is \(h(a)(1-q^{-n})+O_q(h(a)^2)\), by the full-row-rank product. The chance of two or more such losses is \(O_q(h(a)^2)\) by the two-plane bound. If the residue loss is exactly one, the pivot decomposition in §2 is a \(1\times(a+1)\) free residual block uniform in \(\pi R\). For \(e\ge2\), the chance it is wholly in \(\pi^2 R\) is \(q^{-(a+1)}\); for \(e=1\) the one age is already the zero age. Consequently the padded width law can be replaced, up to \(O_q(h(a)^2+h(a)q^{-n})\) in TV, by no change with probability \(1-h(a)\) and an independent square representative of \(\operatorname{diag}(\pi,1,\ldots,1)\) with probability \(h(a)\).

The image of that one-defect representative is the inverse image of a uniformly chosen residue hyperplane. Write it as \(W=\ker\ell\bmod\pi\) for a uniform nonzero residue linear form \(\ell\), and put the current map \(P\) in diagonal Smith form. If \(\ell\) is nonzero on a coordinate mapped to zero by \(P\) (of age \(e\)), its domain restriction \(W\) still maps onto the whole current image: one can adjust a lift by a kernel element to meet the hyperplane equation. Otherwise \(\ell\) descends to a nonzero form on the top \(M/\pi M\) and the image becomes its kernel in \(M\). This is a submodule of index \(q\).

The age increment is on a summand of largest age \(s-1\) touched by \(\ell\). Indeed select a short summand (largest such age) with nonzero form coefficient and normalize it on a generator. For every other summand of nonzero coefficient, its length is at least that selected length. Subtract an appropriate multiple of the selected generator from its generator to make the form zero on it. This is a legitimate invertible triangular module change: a homomorphism from a longer cyclic module into the shorter one sending generator to the chosen multiple exists. Now the kernel replaces only the selected summand by its multiple by \(\pi\). This increases \(x_s\) by one and changes no other column.

Set \(x_0=n\) in this finite computation. The probability of incrementing \(x_s\) from the one-defect representative is exactly
\[
 p_s^{(n)}(x)=
           \frac{q^{\,n-x_s}-q^{\,n-x_{s-1}}}{q^n-1},
       \qquad 1\le s\le e,                                              \tag{3}
\]
since all form coefficients of ages at least \(s\) must vanish and at least one at age \(s-1\) must not. The remaining mass is a self loop. Now let \(n\to\infty\) and use \(x_0=+\infty\) in the limit. The probabilities (3) differ from the rates (1) by \(O_e(q^{-n})\), uniformly over all valid finite states. Their sum in the limit is \(q^{-x_e}\le1\); the generator \(\mathcal L_e\) of (1) is bounded in row-sum norm. The rates vanish exactly where the proposed move with \(s>1\) would break the ordering. Write \(Q_t^{(e)}=e^{t\mathcal L_e}\). It is a probability kernel by uniformization using \(I+\mathcal L_e\).

Combining the estimates, for valid finite states \(x\) and \(a\ge1\)
\[
  d_{\rm TV}\big(K_a^{(n,e)}(x,\cdot),Q_{h(a)}^{(e)}(x,\cdot)\big)
              \le C_{q,e}\{h(a)^2+h(a)q^{-n}\}.                         \tag{4}
\]
We compare kernels on the infinite state space \(x_1\ge\cdots\ge x_e\ge0\). At invalid states \(x_1>n\), the finite kernels in this estimate may be extended by the comparator \(Q_{h(a)}^{(e)}\); this does not change any finite-chain law. To see why a nominal \(x_1\)-increment leaving the valid state at \(x_1=n\) causes no problem, its limiting rate is \(q^{-n}\), exactly within the uniform error in (3). The approximation of \(I+h(a)\mathcal L_e\) by the exponential has \(O(h(a)^2)\) row-TV error by boundedness. On fixed states (4) passes to the limit with only the quadratic term. Thus the \(Q_t^{(e)}\)'s commute with the \(K_a^{(e)}\)'s by the wide-step Euler limit, just as in the field.

## 4. Mixing the width scales and comparing full laws

When \(H_n\) is bounded, the measures are supported on a fixed compact interval. For each finite \(a\), the limit \(\nu\) has mass \(m_a h(a)\) at \(q^{-a}\) and the count of these widths is eventually the integer \(m_a\). Put \(t=\nu(\{0\})\). The limit is
\[
        \mathcal J^{(e)}_\nu\ \sim\
        \delta_{(0,\ldots,0)}
          \left(\prod_{a\in\mathbb Z}(K_a^{(e)})^{m_a}\right)
                         Q_t^{(e)}K_0^{(e)}.                          \tag{5}
\]
Indeed reorder a finite set of offsets \(a\le A\) first and pass to their kernel limits. Replace the remaining factors by their clocks using (4); the cumulative TV error is \(O_{q,e}((q^{-A}+q^{-n})H_n)\), since their times sum and the kernels contract TV. Their combined time tends to \(t+\sum_{a>A}m_a h(a)\), with a continuity boundary placed between successive atom locations. Then let \(A\to\infty\). The infinite product in (5) is well defined in row-uniform TV because \(\sup_x d_{\rm TV}(K_a^{(e)}(x,\cdot),\delta_x)\le h(a)\) for \(a>0\) (the padded matrix creates no change when the residue part is full rank) and \(\sum_a m_a h(a)<\infty\). This proves strong convergence in TV of the terminal state, including the uniform benchmark \(\mathcal J^{(e)}_0=\delta_{0}K_0^{(e)}\). Section 1 yields the full matrix TV limit.

The first column \(x_1\) is *exactly* the rank deficiency of the product reduced to the residue field. Reduction commutes with independent uniform sampling and multiplication. The [field spectral transform, §§2–3](finite-field-product-width-measure.md) identifies \(\nu\) uniquely from the law of this first column, therefore also from the complete Smith law. This uses the width-measure theorem only for identifiability, not the higher-column transition.

For completeness, a full-ring likelihood ratio is monotone in the componentwise order on Smith columns. Given preterminal image type \(M\), its placement in \(R^n\) is uniform among submodules of that type, by left invariance. The final columns are iid uniform from this random submodule \(\widetilde M\). For a final matrix with image \(N\) the ratio to the uniform matrix is
\[
          \left(|R|^n/|M|\right)^n
                \Pr\{N\subseteq\widetilde M\}.                         \tag{6}
\]
A higher Smith column vector can be realized by a smaller diagonal image, because its sorted ages are coordinatewise larger. Inclusion only raises (6) on decreasing \(N\). This monotonicity survives mixing the preterminal type; no single first-column threshold is implied in the chain ring.

For \(H_n\to0\), the probability of any nonunit padded factor is at most \(H_n\) eventually, so the matrix distance tends to zero. Conversely reduction to the residue field gives the field lower bound \(W_n(1-e^{-(1-q^{-n})H_n})\). The residue theorem also gives the saturation \(d_{\rm TV}\to1\) when \(H_n\to\infty\). If some subsequence has bounded \(H_n\), it has a further compact width limit subsequence, with TV converging as in (5). The benchmark \(\mathcal J^{(e)}_0\) assigns positive mass to every finite admissible Smith state: choose residue deficiency \(x_1\) in (2), then the \(x_1\times x_1\) residual uniform block in \(\pi R\) has positive probability of the required diagonal ages. Thus there is always a common atom with the proper alternative in (5), and the limiting distance is strictly below one.

For the first-order constant at small \(H_n>0\), the padded factor replacement in §3 costs \(O(\sum_i h(a_i)^2+H_n q^{-n})=o(H_n)\), and there is exactly one one-defect representative with probability \(H_n+O(H_n^2)\), two or more with \(O(H_n^2)\). Conditional on exactly one, invertible factors do not change the uniform index-\(q\) image. For a final matrix with residue corank \(j\), (6) now gives \(q^n(q^j-1)/(q^n-1)\), because containment is equivalent to the residue image lying in a uniform hyperplane. This is the same likelihood ratio as in the residue-field one-defect experiment, including dependence on \(n\). Its limiting TV is \(W_\infty\) as in the field; hence the \(o(H_n)\) error gives the claimed relative asymptotic even when \(H_n\) is extremely small.

## 5. A strict gap from the residue field

Use \(q=2,e=2\), one internal width \(n\), and the terminal width \(n\). Write \(w=W_\infty\). The preterminal masses of states \((0,0),(1,0),(1,1)\) tend to \(w,w,w\), respectively: residue deficiency one has mass \(2w\) by (2), and the next residual entry is uniform in \(\pi R\), with half its mass zero and half nonzero. The same three masses are the uniform benchmark masses. Also \(1/4<w\le3/8\); the lower bound follows from \(W_2=3/8\) and a remaining product at least \(1-\sum_{j\ge3}2^{-j}=3/4\).

At final residue corank one there are again the two states \((1,0),(1,1)\). A preterminal state with first column \(\ge2\) cannot contribute to either, and \((0,0)\) contributes its weight times 1. The preterminal \((1,0)\) is the index-2 hyperplane case and contributes its weight times a density ratio tending to 1 at both states. Preterminal \((1,1)\) is a free direct summand of rank \(n-1\), index \(q^2\). It cannot contain a larger image of state \((1,0)\); to contain an image of state \((1,1)\) it must equal it. The number of free direct-summand lifts is \((q^n-1)/(q-1)\) residue hyperplanes times \(q^{n-1}\) lifts of each: after fixing a splitting its lifts are graphs of maps \(R^{n-1}\to\pi R\). So (6) gives density ratio \(q^{2n}(q-1)/[(q^n-1)q^{n-1}]\to q(q-1)=2\) at \((1,1)\).

Thus the two final likelihood ratios tend to \(2w<1\) and \(4w>1\), and both benchmark masses tend to \(w\). Merging them into a single residue-corank outcome strictly reduces TV, by at least
\[
                   \min\{w(1-2w),\,w(4w-1)\}>0
\]
in the limit. This demonstrates that benchmark comparison via the residue field alone can omit a constant amount of information about the full forward law.

## 6. All Smith columns over a complete DVR in the nonnarrow regime

Let \(R_\infty\) be a complete DVR with finite residue field, with additive Haar entries. The square-padding argument carries over with Haar general linear actions (compact groups); conditional on a specified Smith orbit the bi-invariant law is unique. Since all widths here are \(w\ge n\), the padded square factor is nonsingular almost surely over the fraction field. Its determinant valuation is the valuation of the ideal of \(n\times n\) minors of the rectangular factor.

For a uniform \(r\times w\) rectangular DVR matrix with \(w\ge r\), the minimum valuation of the first row is a geometric variable \(E_w\) on \(\mathbb Z_{\ge0}\) with \(\Pr(E_w\ge j)=q^{-wj}\). It is almost surely finite. A right invertible action depending on that row puts it into the form \((\pi^{E_w},0,\ldots,0)\). The other rows are still independent Haar, independent of that row conditional on the first row; they have the same distribution for every resulting action. Every nonzero maximal minor uses the first column; expanding at the first row shows that the maximal-minor valuation is \(E_w\) plus the valuation for the lower \((r-1)\times(w-1)\) block, independently. Iterating gives a sum of independent \(E_w,\ldots,E_{w-r+1}\). In particular, expectation for width \(n+a\) is at most \(C_q h(a)\) by summing \(\sum_{j=a+1}^{n+a}q^{-j}/(1-q^{-j})\).

Determinant valuations of square products add. Hence over a sequence with bounded \(H_n\) the expected sum of all Smith ages of the output is \(O_q(1+H_n)\), also for the benchmark. The chance that a Smith age is larger than \(e\) is therefore \(O_q((1+H_n)/e)\), uniform in \(n\), by Markov's inequality. Modulo \(\pi^e\) the output law is exactly the finite chain-ring law above and retains every Smith column up to \(e\). Reconstructing the truncated ages changes the full Smith vector only on the stated small tail. The finite-cap limiting distributions are consistent by reduction, and this uniform tail makes them a proper law on finite column sequences: the probability that a positive column still occurs past \(e\) is at most \(O(1/e)\). First taking \(n\to\infty\) in the cap and then \(e\to\infty\) therefore proves full Smith TV convergence and thus the exact full matrix distance limit, by orbit sufficiency.

Injectivity again follows from the first column. The distance endpoints follow as before, or from residue lower bounds and preterminal invertible factors, since the benchmark has positive mass at every finite column sequence (choose a cap for which the last column is zero). The same small-mass relative asymptotic follows directly from the one-defect replacement: the probability that a single residue loss raises the maximal valuation by at least two is still \(q^{-(a+1)}\), tested modulo \(\pi^2\), and the index-\(q\) likelihood ratio is still purely residue-based. The restriction to nonnarrow widths here avoids full-DVR zero parts with infinite ages; no claim on their higher-valuation tightness is made.

## Prior work and replay

- [Van Peski, *Limits and fluctuations of p-adic random matrix products*](https://arxiv.org/abs/2011.09356), Thm. 1.3 and Cor. 1.4, gives the Hall–Littlewood product structure and the rectangular Haar one-factor setting. Neither Smith-state convolution nor a reflecting process is claimed to be new. [Van Peski, *What is a p-adic Dyson Brownian motion?*](https://arxiv.org/abs/2309.02865), Prop. 4.2, already computes a one-defect diagonal/Haar increment over \(\mathbb Z_p\); (3) is its age-column expression with finite cap and may also be derived by reduction when the ring lifts. [*Reflecting Poisson walks and dynamical universality*](https://arxiv.org/abs/2312.11702), Thms. 1.4–1.5, treats centered dynamical limits of products of iid square factors, including local edge and bulk processes. These sources motivate the clock; the point here is the limit with **heterogeneous**, unboundedly many rectangular widths, the mix of finite-offset layers and the wide clock, the full-matrix TV and the explicit loss under residue projection.
- The earlier [finite-field width measure](finite-field-product-width-measure.md) supplies the \(e=1\) theorem and spectral identifiability. The higher Smith columns, fixed finite residual sampler as a distribution formula, full-ring TV gap, and complete-DVR tail argument require the separate proof above.
- Run the adjacent standard-library checker to replay small Smith counts, square padding/commutation, residue pivots, and finite instances of the strict gap. These checks do not replace the proof for growing dimensions and depths.
