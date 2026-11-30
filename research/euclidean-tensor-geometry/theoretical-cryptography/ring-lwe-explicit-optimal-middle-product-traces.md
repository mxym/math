# Explicit optimal trace multipliers for one-odd-prime cyclotomic conductors

The trace reduction from Ring-LWE to Middle-Product LWE has a concrete preprocessing question: which legal trace multiplier minimizes expansion of a spherical error? General bounds give a short multiplier nonconstructively. For the supplied cyclotomic generator with conductor divisible by at most one odd prime, one can give the exact optimum, including partial trace outputs, and construct it without lattice search or advice. This note concerns a known linear map and the covariance of its stipulated Gaussian input. It does not implement an LWE oracle or infer a hidden value.

## 1. Statements and units

Let \(C=2^a p^b\), with \(p\) odd prime, \(a\ge0\), \(b\ge1\). Put
\[
 m=2^{\max(a-1,0)}p^{b-1},\quad N=pm,\quad n=(p-1)m,\quad
 \theta=\zeta_C,\quad K=\mathbb Q(\theta),\quad R=\mathbb Z[\theta].
\]
Let \(\varepsilon=1\) if \(a=0\) and \(\varepsilon=-1\) otherwise, and write \(\xi=\varepsilon\theta^m\), a primitive \(p\)-th root. Use the real canonical Euclidean norm \(\|x\|^2=\sum_\sigma|\sigma(x)|^2\), counting both complex conjugates. For \(1\le\ell\le n\) let
\[
 L_{c,\ell}(x)=\bigl(\operatorname{Tr}(c\theta^i x)\bigr)_{i=0}^{\ell-1}.
                                                               \tag{1}
\]
The multiplier space in the trace reduction is \(R^\vee I^{-1}\setminus\{0\}\), with primal \(I=R\) and dual \(I=R^\vee\). Define
\[
                    s=\lceil\ell/m\rceil,\qquad
                    u=p-s,\qquad g=\lceil p/u\rceil .
\]
Then the minimum possible operator norms, in precisely these units, are
\[
 \begin{array}{c|c|c}
 & \min \|L_{c,\ell}\|_{\rm op} & \text{one attaining multiplier}\\ \hline
 I=R & 2\cos(\pi/(2g))/\sqrt N & (1-\xi^{u})/N\\
 I=R^\vee & \sqrt n\quad(\ell\le m),\quad\sqrt N\quad(\ell>m) & 1 .
 \end{array}                                                   \tag{2}
\]
All dual minimizers are roots of unity. The primal minimizers lie on the shortest shell of \(R^\vee\): each has the form \(\theta^j\xi^v(1-\xi^\delta)/N\) with \(0\le j<m\), \(v\) arbitrary modulo \(p\), and \(0\ne \delta\bmod p\), with the sign also allowed. Among these, precisely those for which the maximum cyclic gap of
\[
     \{0,\delta^{-1},2\delta^{-1},\ldots,(u-1)\delta^{-1}\}
                \subset\mathbb Z/p                              \tag{3}
\]
is \(g\) attain the minimum. Signs and root phases do not affect the norm.

In particular, for \(\ell\le m(p-1)/2\) the primal optimum is \(\sqrt{2/N}\), and its attaining Gram is exactly \((2/N)I_\ell\): the retained path length is one. Thus at that output scale this trace itself sends a spherical input law to a spherical output law, with no compensating Gaussian needed. This need not hold for an arbitrary equally short multiplier.

For pure dyadic conductor \(2^a\) the corresponding values for all nonempty \(\ell\le n\) are \(1/\sqrt n\) and \(\sqrt n\), attained by \(1/n\) and \(1\), respectively. This special case is included for comparison.

This makes the multipliers uniformly and explicitly computable from the **public** conductor and output length. No optimization over defining generators of the same field is claimed: the consecutive powers of \(\theta\) in (1) are fixed. The values are the linear expansion of standard deviation, not a stand-alone bound on a scheme or a claim that MP-LWE can be solved.

## 2. Trace blocks and the only relevant shells

The relative degree over \(\mathbb Q(\xi)\) is \(m\), and \(\theta\) has relative minimal polynomial \(X^m-\varepsilon\xi\). Hence for integer \(r\) the relative trace of \(\theta^r\) vanishes unless \(m\mid r\); when \(r=tm\), it equals \(m\varepsilon^t\xi^t\). This follows by summing the roots of that binomial, and holds also at negative exponents. Thus
\[
 \operatorname{Tr}(\theta^{tm})
       =\varepsilon^t(N\,\mathbf1_{p\mid t}-m),\qquad
 \operatorname{Tr}(\theta^r)=0\quad(m\nmid r).                   \tag{4}
\]
The ordinary power basis gives the integral direct sum \(R=\bigoplus_{j=0}^{m-1}\theta^j R_p\) with \(R_p=\mathbb Z[\xi]\), since \(\theta^{j+tm}=\varepsilon^t\theta^j\xi^t\). It is orthogonal for the trace norm, with a factor \(m\) in squared norm from each base block. In a base block a vector is represented by \(p\) integers \(x_z\) modulo a common integer. Its unscaled trace norm squared is
\[
          p\sum_z x_z^2-(\sum_z x_z)^2
               =\sum_{z<w}(x_z-x_w)^2.
\]
The shortest nonzero classes have value \(p-1\), reached only by a single exceptional entry differing by one, i.e. a signed root. If the entries span at least two integer levels of distance, an extremal pair contributes at least four and its squared distances to each other slot contribute at least two, giving at least \(2p\). If the span is one but neither level occurs only once, the sum is at least \(2(p-2)\), which is strictly larger than \(p\) for \(p\ge5\); this branch does not occur at \(p=3\). If more than one trace block is nonzero, its norm squared is at least \(2m(p-1)>N\). Consequently
\[
      c\in R\setminus\{0\}:
       \quad c\text{ a signed root with }\|c\|^2=n
         \quad\text{or}\quad \|c\|^2>N.                         \tag{5}
\]
Every signed root just described is a root of unity, and any root of unity has squared norm \(n\).

The base codifferent is \((1-\xi)R_p/p\) by the prime cyclotomic derivative formula. Equivalently, \((1-\xi)R_p\) is represented by \(p\) integers of exact sum zero: reduction at \(\xi=1\) is modulo \(p\), and one can subtract a common integer to change a sum divisible by \(p\) to zero. Orthogonally dualizing the blocks multiplies their \(R_p^\vee\) by \(1/m\); the trace dual equals the Euclidean dual since the ring and codifferent are conjugation invariant. Thus \(R^\vee=(1-\xi)R/N\), with block squared norm \(\sum_z x_z^2/N\) for \(p\) integral entries of sum zero. On the full orthogonal sum the squared norm is an even integer divided by \(N\). The minimum is \(2/N\), attained exactly when one block is \(+1,-1\) at two different slots and zero elsewhere. These are precisely the primal shortest vectors listed above; every other nonzero vector has norm squared at least \(4/N\).

## 3. Gram matrices and minimization

The row vectors representing (1) in the real canonical geometry are the conjugates of the embeddings of \(c\theta^i\); their Gram has entries \(\operatorname{Tr}(c\bar c\,\theta^{i-j})\). It is real symmetric, without a factor of two because the norm already counts conjugates. In all cases \(\|L_{c,\ell}\|_{\rm op}^2\ge\|c\|^2\), by its first row.

For dual \(c=1\), (4) splits the Gram by output indices modulo \(m\). A block with \(v\) outputs is, up to the diagonal signs \(\varepsilon^j\), \(N I_v-m\mathbf1\mathbf1^{\mathsf T}\). Its largest eigenvalue is \(n=N-m\) at \(v=1\) and \(N\) at \(v\ge2\). There is a block of size at least two precisely when \(\ell>m\). A root phase gives the same matrix. Equation (5) excludes **every** other multiplier, proving the dual result. For the dyadic case no two distinct power exponents in the basis range have nonzero mutual trace Gram, every basis norm squared is \(n\), and \(R^\vee=R/n\). The first-row lower bound therefore gives both values there.

For primal, a shortest competitor is \(c=(1-\xi^\delta)/N\), up to root phase. All such competitors have \(c\bar c=(2-\xi^\delta-\xi^{-\delta})/N^2\). The Gram again splits by indices modulo \(m\); at size \(v\), removing the harmless signs, the block is exactly
\[
        \frac{1}{N}(2I_v-A_{\delta,v}),                          \tag{6}
\]
where \(A_{\delta,v}\) is the induced adjacency matrix of the undirected \(p\)-cycle of step \(\delta\) on the retained interval \(\{0,\ldots,v-1\}\). Indeed the constant \(-m\) terms of (4) cancel in the three translates, leaving only the delta functions at \(0,\pm\delta\) modulo \(p\). Distinct signs \(\pm\delta\) give distinct neighbors because \(p\) is odd. Since \(v\le s\le p-1\), the induced graph is a disjoint union of paths and isolated vertices; smaller blocks are principal submatrices of a largest one. For a path of \(w\) vertices the largest eigenvalue of \(2I-A\) is \(2+2\cos(\pi/(w+1))\), by the sine eigenvectors. Hence every shortest competitor has norm squared \(<4/N\), strictly better than any larger shell by the first-row bound.

It remains to minimize the longest surviving path. The number \(w+1\) for the longest path is the largest circular gap between deleted vertices in step-\(\delta\) order. The deleted interval consists of \(u=p-s\) consecutive residues, so after rotation its set in that order is exactly (3). The total gap length is \(p\) across \(u\) gaps, forcing maximum at least \(g=\lceil p/u\rceil\). To attain this choose \(\delta=u\), so \(e=\delta^{-1}\in\{1,\ldots,p-1\}\) satisfies \(ue=tp+1\) for an integer \(t\). For \(u>1\), \(t\) is coprime to \(u\). For \(0\le k<u\) the representative of \(k e\bmod p\) is
\[
             \frac{(kt\bmod u)\,p+k}{u}.
\]
As \(k\) varies, \(j=kt\bmod u\) runs over all residues; the expression is the unique integer in \([jp/u,jp/u+1)\), hence is \(\lceil jp/u\rceil\). In increasing order, the successive circular gaps are all \(\lfloor p/u\rfloor\) or \(\lceil p/u\rceil\). At \(u=1\) the sole gap is \(p\) directly. Therefore the best possible \(w+1\) is \(g\). Substitution in (6) proves the primal formula, the explicit attaining multiplier, and the complete gap criterion for equality.

## 4. Constructive cost and the precise reduction boundary

The primal multiplier in (2) generates \(R^\vee\), because \((1-\xi^u)/(1-\xi)\) is a unit: it is integral, and the numerator and denominator have equal nonzero norm by conjugacy. The dual multiplier generates \(R\). In both cases \(cI=R^\vee\). The full trace map on \(I\) in (1) is therefore an integral additive isomorphism to \(\mathbb Z^n\), by its duality with the whole power basis. Its prefix is an integral split surjection. In particular these **algebraic** assertions are valid modulo every integer \(q\) without requiring an inverse of a denominator modulo \(q\); traces on \(I\) are integers before reducing them. This is not a claim extending any source theorem beyond its stated noise or modulus assumptions.

In ordinary power coordinates the multiplier is a two-term expression with rational denominator \(N\) (or a constant); in the exceptional degree-\(n\) edge case replace \(\xi^{p-1}\) by \(-\sum_{j=0}^{p-2}\xi^j\). The elementary construction uses only integer arithmetic on the conductor data in the compact root-power representation and at most \(O(n)\) output coefficients. For supplied field coordinates with a common rational denominator, traces of the **known** vector are computed after one signed cyclic shift subtraction: use \(\theta^N=\varepsilon\) and (4), summing coefficients by residue class modulo \(m\). This needs \(O(N)\) coefficient additions and scalar multiplications, not a dense Vandermonde map; for general rational coordinates common denominators can be formed in polynomial bit time. The optimum norm also has the closed expression (2), evaluable to \(P\) bits with polynomial scalar bit cost and no lattice advice.

For stipulated input \(G\sim N(0,\alpha^2 I_n)\), the output covariance is \(\alpha^2L_{c,\ell}L_{c,\ell}^{\mathsf T}\). The smallest target standard deviation for exact spherical covariance after independent Gaussian padding is \(\alpha\|L_{c,\ell}\|_{\rm op}\). One may sample that padding, or any larger declared padding, without computing a generic covariance square root. In the primal case its independent sine coordinates in each path have variances given by (6) and the path eigenvalues \( (2-2\cos(\pi j/(w+1)))/N\), \(1\le j\le w\). Scale independent standard normals by the square roots of the prescribed nonnegative complementary variances and transform back by the sine expansion, implemented by an ordinary Fourier transform of an odd extension. The total lengths of these transforms are \(O(\ell)\); standard fast polynomial convolution computes arbitrary-length transforms up to the usual logarithmic factors. The dual case uses a mean and its orthogonal complement separately in each block, with two scalar variances. The ideal real-arithmetic identity allows a singular padding at equality. In a numerical use the covariance factors are approximated in guarded precision; they are not assumed exactly representable. In particular \(|\sqrt{x}-\sqrt{y}|\le\sqrt{|x-y|}\) on nonnegative inputs suffices at zero eigenvalues.

For a fully given forward law, these computations can also be made on a finite output mesh: if the final stipulated spherical standard deviation is \(b_0>0\) and the mesh step is \(\Delta>0\), the Gaussian mass within \(r_0\) of a mesh boundary is \(O(r_0(1/\Delta+1/b_0))\) per coordinate, uniformly in its known shift. Sum the Gaussian density at all mesh translates, using monotonicity outside the two closest terms and the real Gaussian integral to bound that periodized density. Thus coupling the real normal draws to guarded approximations, with absolute component error \(r_0\ll 2^{-P}\min(\Delta,b_0)/\ell\) apart from a \(2^{-P-O(1)}\) tail, gives \(2^{-P}\) variation after final mesh rounding, with polynomial bit guards when the positive numbers and magnitudes have binary bounds. This statement is only for a supplied forward sampling experiment. It is not a guarantee about arbitrary already quantized samples in a reduction. For the source reduction one can simply keep its stated finite-precision margin.

[Peikert–Pepin, Theorem 5.3 and §5.3/Corollary 5.5](https://web.eecs.umich.edu/~cpeikert/pubs/structured-lwe.pdf) provide the trace reduction and the standard Gaussian covariance completion, with the unweighted trace. [Cheng et al., 2026/2151, Lemma 1](https://opencryptology.org/2026/2151.pdf) specify the legal multiplier optimization (also partial outputs), their prime/index condition, and the sufficient finite margin. That paper's Appendix C treats the dual dyadic full-output bound and its Proposition 4 already gives the general dual lower bound \(\sqrt n\); we do not claim those. [Pellet-Mary–Xia, 2026/2026](https://opencryptology.org/2026/2026.pdf) give the more general paired-multiplier framework and identify the remaining advice cost. The present theorem solves the **trace-norm multiplier choice** in the given one-odd-prime family, not their general defining-polynomial case or optimization over pairs outside the trace specialization. Under the supplied reduction conditions this removes the need for a searched-for multiplier and a dense Gaussian covariance factorization here. It still requires the stipulated MP-LWE oracle and does not remove any upstream quantum step in a worst-case hardness implication. No inference, concrete parameter evaluation, attack, or deployment is involved.

The companion finite checker uses only small abstract conductors: direct cyclotomic trace sums, rational path Gram identities, and exact circular gap enumeration. It does not implement a reduction.
