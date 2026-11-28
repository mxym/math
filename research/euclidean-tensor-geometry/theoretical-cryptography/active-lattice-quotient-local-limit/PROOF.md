# An active-lattice local limit theorem with an exact quotient law

For a triangular array of independent variables on a fixed finite integer alphabet, some pair directions can appear increasingly often while others appear only a bounded number of times in aggregate. The diverging directions generate an actual lattice, which need not have full rank or be saturated. The sum has a Gaussian local limit along that lattice and keeps the exact distribution of its projection to the quotient. This includes unequal diverging variances, persistent residue biases, Poisson jumps in new dimensions, and finitely many non-Poisson perturbations.

## 1. The theorem

Fix a finite \(S\subseteq\mathbb Z^D\). In panel \(n\) let \(X_{n,1},\ldots,X_{n,N_n}\) be independent, each taking values in \(S\), with respective probabilities \(p_{n,i}(x)\). They need not be identically distributed. For each unordered pair of distinct letters \(e=\{x,y\}\) fix one orientation \(v_e=x-y\), and put
\[
                   a_{n,e}=\sum_{i=1}^{N_n}p_{n,i}(x)p_{n,i}(y).
\]
Suppose a fixed set \(\mathcal E_*\) of pairs has \(a_{n,e}\to\infty\) for all its members, and all other pair activities are uniformly bounded. Define
\[
       \Lambda=\langle v_e:e\in\mathcal E_*\rangle_{\mathbb Z},
       \qquad V=\operatorname{span}_{\mathbb R}\Lambda,\qquad r=\dim V.
\]
Use the actual lattice, not its saturation. There is no common rate assumption on the diverging activities. The separation hypothesis is automatic on a subsequence of any such array, by selecting convergent subsequences in the extended nonnegative interval for the finitely many \(a_{n,e}\).

For each \(i\), select a coset \(C_{n,i}\) of \(\Lambda\) carrying maximum \(p_{n,i}\) mass, and an anchor \(c_{n,i}\in S\cap C_{n,i}\). Any tie rule and any such anchor are allowed. Let \(Y_{n,i}\) have the law of \(X_{n,i}-c_{n,i}\) conditional on that coset. This is a variable in \(\Lambda\). Put
\[
 c_n=\sum_i c_{n,i},\quad
 \mu_n=\sum_i\mathbb E Y_{n,i},\quad
 \Sigma_n=\sum_i\operatorname{Cov}(Y_{n,i})
\]
on the Euclidean space \(V\). Let \(a_n=\min_{e\in\mathcal E_*}a_{n,e}\) when \(r>0\). Define \(Q_n\) to be the exact law on \(\mathbb Z^D/\Lambda\) of
\[
                  \sum_i [X_{n,i}-c_{n,i}].
\]
Square brackets denote a quotient class. It can be evaluated as the convolution of the single-row quotient laws.

Fix, for example, the orthogonal projection \(\pi:\mathbb R^D\to V\). If \(r>0\), \(\Sigma_n\) is eventually positive definite. Uniformly over \(y\in\mathbb Z^D\) the following error is \(O(a_n^{-1/2})\):
\[
 \frac{\sqrt{\det_V\Sigma_n}}{\operatorname{covol}_V\Lambda}
       \Pr\left(\sum_i X_{n,i}=y\right)
     -
 \frac{\exp\!\left(-\frac12
      \left\|\Sigma_n^{-1/2}\big(\pi(y-c_n)-\mu_n\big)\right\|^2\right)}
      {(2\pi)^{r/2}}\,
                   Q_n([y-c_n]).                                  \tag{1}
\]
The constants depend only on the finite geometry and a uniform bound for the activities of pairs outside \(\mathcal E_*\); they do not depend on \(N_n\) or on the largest covariance eigenvalue. The notation for the error bounds its absolute value. If \(r=0\), the formula is the exact quotient identity using the rank-zero conventions of determinant and covolume one.

There is also a total-variation approximation. Sample a quotient \(g\) from \(Q_n\); on the affine lattice \([y-c_n]=g\), sample \(y\) with weights proportional to the Gaussian factor in (1). The resulting probability law is at total variation distance \(o(1)\) from the sum. The normalizations of those Gaussian weights, when multiplied by \(\operatorname{covol}\Lambda/\sqrt{\det\Sigma_n}\), converge uniformly in \(g\) to one. In particular the exact quotient need not itself converge.

The theorem is a local limit for independent finite-alphabet sums, not an assertion for dependent arrays or a growing alphabet. It does not impose rowwise ellipticity, lower bounds on positive row probabilities, or a rate of growth relative to the number of summands.

## 2. A finite-array Fourier estimate and stability under deletions

We give the needed Fourier estimate in lattice coordinates so the lattice is \(\mathbb Z^r\). Consider arbitrary independent summands whose coordinates belong to a fixed finite set in \(\mathbb Z^r\). Record their aggregate pair weights \(A_e\) and pair directions \(v_e\). It makes no difference if one direction is recorded under several pair labels or after individual fixed translations. Their sum covariance in these coordinates is
\[
                            G=\sum_e A_e v_ev_e^{\mathsf T}.         \tag{2}
\]
For the modulus of the characteristic function of the sum,
\[
 \left|\prod_i \phi_i(\theta)\right|
    \le \exp\!\left(-2\sum_e A_e\sin^2(\langle v_e,\theta\rangle/2)\right).
                                                                    \tag{3}
\]
This follows from the exact modulus-square formula in each row and \(\sqrt{1-z}\le e^{-z/2}\) for \(0\le z\le1\).

When \(G\) is nonsingular, choose a vector basis of pair directions maximizing the product of its weights, and denote those weights by \(A_1,\ldots,A_r\). Such a maximum is attained because the pair list is finite. By Cauchy–Binet the positive determinant in (2) is between fixed constant multiples of \(\prod_j A_j\). For any nonnegative \(b_j\) the integral of
\(\exp(-c\sum_j b_j\sin^2(\langle v_j,\theta\rangle/2))\) over the normalized torus is at most \(C\prod_j(1+b_j)^{-1/2}\). Indeed the map from \(\theta\) to these \(r\) phases modulo \(2\pi\) is a surjective integer torus homomorphism (the chosen columns are independent) and sends Haar measure to Haar measure. The one-variable integral has the bound by comparing \(|\sin(s/2)|\) with distance to \(2\pi\mathbb Z\). These constants are uniform over the finitely many possible direction bases.

Suppose some fixed set of pair directions generates the full lattice \(\mathbb Z^r\) and each of those activities is at least \(a\ge1\). Then \(G\succeq c_0 a\,1\) since those directions span the real space. Outside a fixed small neighborhood of zero on the torus, the sum of their sine squares has a positive minimum, because their only simultaneous zero is the trivial character. Use half the exponent in (3) for these directions and the other half for the maximum-product basis. This bounds the total contribution there by \(C e^{-c_1 a}(\det G)^{-1/2}\), not by \(e^{-c_1a}\) alone. This determinant-scale suppression is important when some variances grow arbitrarily faster than \(a\).

Near zero, write \(\mu_i\) and \(G_i\) for the mean and covariance of each summand. Uniformly for small \(\theta\),
\[
 \log\left(\mathbb E\exp(i\langle\theta,Y_i-\mu_i\rangle)\right)
        = -\tfrac12\theta^{\mathsf T}G_i\theta
                   +O\!\left(|\theta|\,\theta^{\mathsf T}G_i\theta\right).
\]
Indeed the third Taylor remainder is bounded by a constant times \(|\theta|\,\mathbb E|\langle\theta,Y_i-\mu_i\rangle|^2\), since the support is uniformly bounded. The square error from taking a logarithm is also of that order on a sufficiently small fixed ball. The centered characteristic functions there lie near one and the logarithm uses that branch. Sum and put \(u=G^{1/2}\theta\). On this ball the modulus of both the resulting exponential and the Gaussian is at most \(e^{-c_2|u|^2}\) by taking the ball small enough. The difference is bounded by \(C a^{-1/2}|u|^3 e^{-c_2|u|^2}\), using the line-segment integral for the difference of two exponentials. The Gaussian integral outside the image of the ball is exponentially small as that image contains a ball of radius \(c_3\sqrt a\). Fourier inversion now gives, uniformly on the lattice,
\[
 \sqrt{\det G}\Pr\left(\sum_iY_i=y\right)
  =(2\pi)^{-r/2}\exp\left(-\tfrac12\|G^{-1/2}(y-\sum_i\mu_i)\|^2\right)
                     +O(a^{-1/2}).                                 \tag{4}
\]
All Fourier constants may be chosen for the fixed support and generating direction set. In Euclidean coordinates multiply the right side by the lattice covolume if the left side uses \(\sqrt{\det_V G}\): a linear map given by a lattice basis multiplies \(\sqrt{\det G}\) by that covolume, and preserves the quadratic form.

A second estimate works even after many deletions, with no nondegeneracy requirement on the remaining law. After deleting any \(k\) summands, each of the original basis activities \(A_j\) decreases by at most \(k\). Use (3) with the original vector basis and the remaining activities \(A'_j\). Torus integration bounds the maximum point probability by \(C\prod_j(1+A'_j)^{-1/2}\). Since \(1+A_j\le(1+k)(1+A'_j)\),
\[
 \sup_y\Pr\left(\sum_{\text{remaining }i}Y_i=y\right)
                   \le \frac{C(1+k)^{r/2}}{\sqrt{\det G}}.           \tag{5}
\]
This is relative to the full original determinant and remains valid for an empty or singular remaining array. It is the weight in the defect-tail argument, rather than a bound that would require the fastest covariance scale to be controlled by the slowest.

## 3. Conditioning on the defects

Write \(s_i=1-p_{n,i}(C_{n,i})\) and suppress \(n\) temporarily. The number of nonempty cosets of \(\Lambda\) on \(S\) is at most \(|S|\), so the largest coset mass is at least \(1/|S|\). The sum of \(p_i(x)p_i(y)\) over unordered pairs in different cosets is at least \(p_i(C_{n,i})s_i\ge s_i/|S|\). Every cross-coset pair lies outside \(\mathcal E_*\). Consequently
\[
                             \sum_i s_i\le M                         \tag{6}
\]
for a fixed \(M\), from the hypothesis on the other pair activities. Let \(K\) count the rows where \(X_i\) lies outside its selected coset. Its indicators are independent, and for any \(z\ge0\),
\[
               \mathbb E e^{zK}\le \exp(M(e^z-1)).
\]
In particular its mean is at most \(M\), and all fixed polynomial moments of its far tail tend to zero uniformly.

For \(e\in\mathcal E_*\), the two endpoints lie in the same coset. Its activity in the conditioned array \(Y_i\) is at least \(a_{n,e}-\sum_i s_i\). Indeed in rows where both are in the selected coset their conditional probabilities can only increase, and in other rows the original product is at most \(s_i\). These pair directions therefore still generate \(\Lambda\) at activities at least \(a_n-M\). Applying (2) in a lattice basis shows that the least covariance eigenvalue of the conditioned array is at least \(c a_n\) eventually, also in fixed Euclidean coordinates on \(V\).

Reveal which rows are defects and the actual defective letters, leaving the other rows independent with their conditioned laws. If the revealed quotient sum differs from \([y-c_n]\), the resulting point probability at \(y\) is zero. Otherwise the remaining active target is the lattice point
\[
                        y-c_n-\sum_{\text{defects }i}(X_i-c_{n,i})
                                                           \in\Lambda .
\]
For \(k\le c_4 a_n\) defects, choose the positive constant \(c_4\) small enough that the remaining generating activities are at least \(c_5a_n\) and that the remaining covariance \(\Sigma'\), in the metric of \(\Sigma_n\), has eigenvalues in \([1/2,1]\). This is possible because each removed activity and each row covariance have a fixed bound, and \(\Sigma_n\succeq c a_n\,1\). In fact
\[
          \big\|\Sigma_n^{-1/2}(\Sigma_n-\Sigma')\Sigma_n^{-1/2}\big\|
                               \le C k/a_n.
\]
The target minus the remaining mean, compared with \(\pi(y-c_n)-\mu_n\), is shifted by a vector of norm at most \(Ck\), hence by at most \(Ck/\sqrt{a_n}\) in the metric of \(\Sigma_n\). Formula (4) gives a normalized error \(O(a_n^{-1/2})\) uniformly in all these conditional arrays. Replacing their covariance by \(\Sigma_n\), including the determinant normalization, costs at most \(Ck/a_n\), uniformly in \(y\). For the exponential factor use the bound on the covariance eigenvalues above and the fact that \(|u|^2 e^{-c|u|^2}\) is bounded; the shift costs \(Ck/\sqrt{a_n}\) by the global Lipschitz bound of a Gaussian. Thus the difference from the Gaussian in (1), whenever the quotient matches, is at most \(C(1+k)/\sqrt{a_n}\) on these defects.

For \(k>c_4a_n\), use (5) in the conditioned array before deletion. The full determinant-normalized conditional point mass is at most \(C(1+k)^{r/2}\), regardless of which covariance scales survive. The Gaussian is bounded as well. The exponential-moment bound on \(K\) shows that the contribution of this range, including the polynomial factor, is \(O(e^{-c_6a_n})\). Averaging the small-\(k\) bound costs only \(1+\mathbb EK\le1+M\). The surviving factor is exactly the probability of the revealed quotient matching \([y-c_n]\), namely \(Q_n([y-c_n])\). This proves (1).

If there are no diverging edges, \(\Lambda=0\). Each selected coset is one letter, so the conditioned fluctuations are zero, and the entire shifted original sum is the quotient. This verifies the stipulated rank-zero interpretation.

## 4. Total variation and limiting quotient laws

For each affine lattice \([y-c_n]=g\), the values \(\Sigma_n^{-1/2}(\pi(y-c_n)-\mu_n)\) form a translate of the lattice \(\Sigma_n^{-1/2}\Lambda\) in \(V\). The latter has fundamental cells of diameter \(O(a_n^{-1/2})\) and common cell volume \(\operatorname{covol}\Lambda/\sqrt{\det\Sigma_n}\). Gaussian Riemann sums with this cell volume converge to the full Gaussian integral uniformly over translates. One justification is to compare a Gaussian at the cell representative and at each point in its cell: the difference goes to zero uniformly on compact sets, and outside compact sets the values are dominated under cell integration by a fixed constant times \(e^{-|u|^2/4}\) once the cell diameter is at most one. The same comparison gives uniform Gaussian tails. Thus the normalization of the discrete Gaussian on each quotient fibre is asymptotic to the common multiplier in (1).

Both the actual sum and the proposed law have uniformly tight quotient. The reason is that there are finitely many possible single-row jumps \([x-c]\), and (6) bounds the count of nonzero jumps in probability. The whitened projection of the true sum is also tight. Couple each row using an independent conditioned \(Y_i\) even when a defect occurs, replacing it by its outside-coset value only at the defect. The unmodified sum has mean \(\mu_n\) and covariance \(\Sigma_n\). The difference after whitening and projection has norm at most \(CK/\sqrt{a_n}\), which tends to zero in probability. For the proposed law the projected tightness follows from the Gaussian Riemann sums. Now restrict to finitely many quotient classes and a fixed-radius ball in whitened coordinates. On each quotient fibre the number of points in that ball is \(O(\sqrt{\det\Sigma_n})\), by the fundamental cell argument. Uniform local error (1) and uniform normalization show that the sum of absolute differences there tends to zero; the omitted probability is arbitrarily small by the two tightness statements. This gives the asserted total variation.

Here is the possible residual behavior in more detail. Let \(\mathcal J\) be the finite set of nonzero quotient jumps from pairs of letters. If \(\max_i s_i\to0\), the exact quotient is within \(O(\sum_i s_i^2)=o(1)\) in total variation of the compound Poisson law with independent Poisson counts of each \(g\in\mathcal J\), with mean \(\sum_i\Pr([X_i-c_{n,i}]=g)\). To see this directly, approximate a single categorical jump row by independent Poisson counts of its respective jump probabilities; the probability of two or more jumps and the differences of the zero and one-jump probabilities are \(O(s_i^2)\). Sum the row errors and push forward by addition in the quotient. Thus over a convergent intensity sequence one obtains the Poisson quotient factor even when the quotient has torsion.

In the general bounded-activity case, every subsequential quotient limit is a convolution of a compound Poisson law with the laws of finitely or countably many independent categorical jumps whose nonzero probabilities are summable. Here the law is a probability on the fixed countable quotient, not necessarily a Poisson law. For completeness, order the rows by decreasing \(s_i\) and pad with zero rows. On any sequence take a subsequence on which all fixed ordered row probability vectors and all total jump intensities converge. Write the limiting row vectors as \(r_i(g)\), and the limiting total intensities as \(\nu(g)\). Fatou's inequality gives \(\sum_i r_i(g)\le \nu(g)\). For the tail after the first \(k\) rows, the Poisson comparison just proved applies with error at most \(CM^2/(k+1)\), uniformly before taking limits, because no tail row has mass larger than \(M/(k+1)\). For fixed \(k\) the head converges to the first \(k\) categorical rows and the approximating Poisson tail converges by its finitely many intensities. Now let \(k\to\infty\). The categorical head converges since its nonzero probabilities are summable, and the limiting compound Poisson intensities are \(\nu(g)-\sum_i r_i(g)\). This proves the asserted form of every subsequential limit, with total variation convergence on the extracted subsequence. It does not force the original array to have a unique quotient limit.

## 5. A mixed example and the source of the new range

In \(\mathbb Z^4\), use \(n^2\) independent fair rows with alphabet \(\{0,(2,0,0,0)\}\), and \(n\) independent fair rows with alphabet \(\{0,(0,2,0,0)\}\). Add \(n\) rows with probability \(\lambda/n\) of \((1,0,1,0)\) instead of zero, with fixed \(\lambda>0\), and one extra independent row with probability \(p\in(0,1/2)\) of \((0,1,0,1)\) instead of zero. Consider sufficiently large \(n\) so all probabilities are valid and the rare cosets lose the maximum. The anchors can all be zero. The active lattice is \(2\mathbb Z e_1\oplus2\mathbb Z e_2\), of rank two and not saturated, and in its span the covariance is \(\operatorname{diag}(n^2,n)\). The quotient is isomorphic to \((\mathbb Z/2)^2\oplus\mathbb Z^2\). If \(R_n\sim\operatorname{Bin}(n,\lambda/n)\) and \(B\sim\operatorname{Bernoulli}(p)\) are independent, the exact quotient law is
\[
                         (R_n\bmod2,\ B\bmod2,\ R_n,\ B).
\]
It exhibits simultaneous residue bias, a free Poisson jump and a finite non-Poisson component. A pure compound Poisson law would not have the nondegenerate two-point marginal in the last free coordinate: any nonzero jump would be repeatable arbitrarily many times. Saturating the active lattice would discard the parity restrictions. The theorem applies equally if the number of rows in the second active direction grows arbitrarily slowly relative to the first.

In one dimension, bounded independent sums and residual periodic phenomena have a classical theory, including considerably finer Edgeworth expansions. Existing general vector local limit results also cover uniformly nondegenerate summands in different geometric settings. Here the specific point is the actual lattice read off from divergent pair activities, with an exact quotient at every finite panel, possibly including free directions. The maximum-product torus envelope keeps the required estimate on arbitrary covariance aspect ratios and after deleting defect rows. The Poisson comparison itself, the central Fourier expansion, and the lattice Riemann sum are not claimed as new.

## 6. Information limits with the exact quotient

Keep the assumptions and notation of Section 1 and use natural logarithms. Write \(p_n(y)=\Pr(\sum_iX_{n,i}=y)\), \(g=[y-c_n]\),
\[
 D_n=\frac{\sqrt{\det_V\Sigma_n}}{\operatorname{covol}_V\Lambda},\qquad
 u_n(y)=\Sigma_n^{-1/2}(\pi(y-c_n)-\mu_n),\qquad
 \psi_r(u)=(2\pi)^{-r/2}\exp(-|u|^2/2).
\]
Let \(\widetilde p_n\) be the quotient-fibre Gaussian law in Section 4, with exact marginal \(Q_n\) and a Gaussian sampled and normalized separately on each affine lattice. For a discrete law \(p\) let \(H_s(p)=(1-s)^{-1}\log\sum_y p(y)^s\) when \(0<s<\infty\), \(s\ne1\), and use Shannon entropy \(H_1\) and min-entropy \(H_\infty=-\log\max p\) at the endpoints. Then for every fixed \(0<s\le\infty\),
\[
          H_s(p_n)=\log D_n+H_s(Q_n)+\gamma_r(s)+o(1),             \tag{7}
\]
where
\[
 \gamma_r(s)=\frac r2\log(2\pi)+\frac r2\frac{\log s}{s-1},
 \qquad
 \gamma_r(1)=\frac r2\log(2\pi e),\qquad
 \gamma_r(\infty)=\frac r2\log(2\pi).
\]
In addition, the forward relative entropy with this exact quotient law tends to zero:
\[
                         D_{\rm KL}(p_n\|\widetilde p_n)=o(1).     \tag{8}
\]
No convergence of \(Q_n\) is required. If \(r=0\), both statements are exact, with \(D_n=1\) and zero Gaussian entropy. No order-zero entropy statement is made.

### A tilted pointwise envelope

Let \(\mathcal J\) consist of the nonzero classes of the differences \(x-c\) with \(x,c\in S\), and let \(\ell(g)\) denote word length in this symmetric finite set in the subgroup it generates. Set \(\ell(0)=0\) and put \(\ell=\infty\) outside this subgroup. A ball of radius \(m\) has size at most \((m+1)^{|\mathcal J|}\): abelian rearrangement of a word leaves only its counts of the finitely many generators. Every realised quotient class has \(\ell(g)\le K\), where \(K\) counts the defects of Section 3. We claim that uniformly in \(y\), for constants \(c,C>0\),
\[
        D_n p_n(y)\le C\exp\big(-c B_n(|u_n(y)|)-c\ell([y-c_n])\big),
        \qquad B_n(v)=\min\{v^2,\sqrt{a_n}\,v\}.            \tag{9}
\]

Assume \(r>0\) and condition on the defect set and its letters. Use zero if the quotient does not match. Otherwise let \(w\) be the target for the sum of the remaining conditional variables, \(\mu'\) its mean, and \(\Sigma'\) its covariance before tilting. For \(k\) defects, by the same displacement estimate as in Section 3,
\[
 u'=\Sigma_n^{-1/2}(w-\mu'),\qquad
 |u'-u_n(y)|\le C k/\sqrt{a_n},\qquad 0\preceq\Sigma'\preceq\Sigma_n .
\]
For \(u'\ne0\), tilt every remaining row by the same real parameter
\[
       t=\rho\,\Sigma_n^{-1/2}u'/|u'|,\qquad
       \rho=\eta\min\{|u'|,\sqrt{a_n}\},
\]
with a small fixed \(\eta>0\); use \(t=0\) when \(u'=0\). Each row's centered tilted exponent is bounded in absolute value by \(C\eta\) before the expectation, because \(\|\Sigma_n^{-1/2}\|\le C/\sqrt{a_n}\). Choose \(\eta\) so this bound is at most one. By \(e^z\le1+z+Cz^2\) in that range, the centered log moment-generating functions add to at most \(C t^{\mathsf T}\Sigma't\le C\rho^2\). This argument does not require the residual covariance to be invertible. Every positive tilted row probability is at least a uniform constant times its original conditional probability, since \(|t|\) is bounded and the support is fixed. Hence each activity of a pair in the remaining tilted array is at least a fixed multiple of its un-tilted remaining activity.

Apply the torus integral argument of (5) with the original maximum-product basis of the full conditional array. Its pair weights can only have decreased by \(k\) before tilting, and retain a fixed positive fraction of their remaining values after tilting. Consequently the tilted point probability is at most \(C(1+k)^{r/2}/D_n\), including after arbitrary deletions. Exponential change of measure at \(w\) contributes at most
\(\exp(-\rho|u'|+C\rho^2)\le\exp(-\eta B_n(|u'|)/2)\)
after decreasing the fixed \(\eta\) if necessary. The function \(B_n\) is globally \(2\sqrt{a_n}\)-Lipschitz, and the shift bound therefore costs only \(O(k)\) in the exponent. We obtain the conditional bound \(C(1+k)^{r/2}e^{-c B_n(|u_n(y)|)+Ck}\) after multiplying by \(D_n\). Average it over matching configurations, hence over \(K\ge\ell(g)\). The exponential moment bound following (6), available for every fixed parameter, absorbs the polynomial in \(K\), the shift, and an extra \(e^{cK}\). This proves (9). The same envelope holds for \(\psi_r(u_n(y))Q_n(g)\), since \(B_n(v)\le v^2\) and \(\ell(g)\le K\). In particular (9) implies an envelope with \(c|u_n(y)|\) in place of \(cB_n(|u_n(y)|)\) after changing the constant, for \(a_n\ge1\).

### Rényi entropies

Set \(F_n(y)=D_n p_n(y)\) and \(W_n(y)=\psi_r(u_n(y))Q_n(g)\), and use counting measure scaled by \(D_n^{-1}\). By (1), \(F_n-W_n\to0\) uniformly. Imposing fixed bounds on both \(|u|\) and \(\ell\) leaves a finite-quotient, compact Euclidean region of uniformly bounded scaled counting measure. Indeed every affine fibre is a translate of the same normalized lattice with cell volume \(D_n^{-1}\) and cell diameter \(O(a_n^{-1/2})\).

For any \(b>0\), the scaled sum of \(e^{-b|u_n(y)|}\) in each coset is bounded uniformly in the translate. The portion farther than a radius \(R\) tends to zero uniformly as \(R\to\infty\): compare to the integral over cells, using that cell diameters are at most one eventually. The group ball bound similarly implies that \(\sum_g e^{-b\ell(g)}\) is finite. Thus (9) gives uniformly vanishing tails, in the scaled counting measure, for every fixed positive power of \(F_n\) and \(W_n\). It also gives such tails for \(F_n\log F_n\) and \(W_n\log W_n\) since \(|x\log x|\le C_B\sqrt{x}\) on \(0\le x\le B\), with \(0\log0=0\). On a fixed compact, finite-quotient region use continuity of the respective functions on a bounded interval, then let the two truncation radii grow. This also proves convergence of the scaled sum of the absolute difference of each pair of transformed functions.

For \(0<s<\infty,\ s\ne1\), translated Gaussian Riemann sums and the uniform bound on \(\sum_g Q_n(g)^s\) give
\[
       D_n^{s-1}\sum_y p_n(y)^s
           =\left(\int_V\psi_r(u)^s\,du\right)\sum_g Q_n(g)^s+o(1).
\]
Here \(\sum_g Q_n(g)^s\) is bounded above by the exponential word-length envelope and bounded below by a positive constant: uniform quotient tightness puts at least half the mass on some fixed finite ball, so \(\max Q_n\) is bounded below. Taking logs and integrating the Gaussian power yields (7). Shannon entropy follows by the same argument for \(-x\log x\) and by expanding \(-W_n\log W_n=-Q_n\psi_r\log\psi_r-\psi_r Q_n\log Q_n\). The two Euclidean integrals are the Gaussian differential entropy and one, and \(\sum_g |Q_n(g)\log Q_n(g)|\) is uniformly bounded by the word-length envelope. For min-entropy, (1) controls the difference of the maxima of \(F_n\) and \(W_n\). Every translated normalized lattice has a point within \(O(a_n^{-1/2})\) of zero, so \(\max W_n=\psi_r(0)\max Q_n+o(1)\). Again the maximum quotient mass is bounded away from zero, so the logarithm preserves the additive \(o(1)\).

### Relative entropy and its direction

For \(g=[y-c_n]\), write
\[
 Z_n(g)=D_n^{-1}\sum_{[z-c_n]=g}\psi_r(u_n(z)),\qquad
 \widetilde p_n(y)=D_n^{-1}Q_n(g)\psi_r(u_n(y))/Z_n(g).
\]
We know \(Z_n(g)=1+o(1)\) uniformly in \(g\). The cross entropy is exactly
\[
 -\sum_y p_n(y)\log\widetilde p_n(y)=
      H_1(Q_n)+\log D_n+\frac r2\log(2\pi)
        +\frac12\mathbb E_{p_n}|u_n|^2+\mathbb E_{Q_n}\log Z_n .
\]
To evaluate the second moment, independently sample a conditional active variable for every row, and replace it by a separately sampled defective letter only at each independently chosen defect. This couples the full conditional sum to the actual sum with projected displacement \(O(K)\). The whitened and centered full conditional sum has second moment exactly \(r\); the squared whitened displacement is \(O(K^2/a_n)\). Cauchy–Schwarz and the uniform second moment of \(K\) yield \(\mathbb E_{p_n}|u_n|^2=r+o(1)\). Subtract (7) at \(s=1\) to obtain (8).

For \(r>0\), the reverse KL divergence is infinite in every panel to which the Gaussian law applies: that law puts positive mass on an infinite affine lattice, while the actual sum has finite support. Nor does the forward KL conclusion imply forward Rényi divergence convergence at any fixed order \(s>1\). In the rank-one zero-quotient example with \(m^2\) Bernoulli\((1/m)\) rows on \(\{0,1\}\), the active variance is \(m-1\), and at the all-success value \(m^2\) the true mass is \(m^{-m^2}\). The logarithm of the sampled Gaussian there is
\[
       -\frac{(m^2-m)^2}{2(m-1)}+O(\log m)
          =-\frac{m^2(m-1)}2+O(\log m).
\]
The term \(p_n(m^2)^s\widetilde p_n(m^2)^{1-s}\) in the Rényi divergence sum has logarithm \((s-1)m^2(m-1)/2-s m^2\log m+O_s(\log m)\to+\infty\). Absolute Rényi entropies still obey (7). The distinction is exactly that (9) controls powers of the point probabilities, without promising Gaussian-relative tails for likelihood ratios.
