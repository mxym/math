# A locally gapped zero-projector problem on unweighted cubic graphs

For a finite graph with adjacency $A$, let $Z(A,v)=\langle v,\Pi_{\ker A}v\rangle$, the diagonal of the exact zero-eigenvalue projection at one marked vertex. This is not the global nullity or an exponentially narrow numerical eigenvalue window.

**Theorem.** Given a Boolean neighbor circuit for a simple connected unweighted cubic bipartite graph of order $D$ and girth at least $(\log_2 D)/16$, a marked vertex $v$, unary positive integers $S,R$, and rational thresholds separated by at least $1/R$, deciding whether $Z(A,v)$ is at least the upper threshold or at most the lower threshold is PromiseBQP-complete under deterministic polynomial-time many-one reductions. The extra promise is a **local** gap: the spectral measure at $v$ puts zero mass on nonzero eigenvalues in $(-1/S,1/S)$. The graph may have smaller nonzero eigenvalues invisible from $v$; no global spectral gap is asserted.

The new ingredient relative to the [single-time welded proof](./FactorLogGirthCubicSingleReturn.md) is a uniform inverse-polynomial local spectral gap for the clock and the exact transfer of its atom at zero, rather than selecting times for a continuous filter. The hardness gap here is of order $1/r$ for the weld-tree depth $r$, not a fixed constant. This is a restricted graph property equivalent to bounded-error circuit acceptance in the promise sense, not a general lower bound for classical algorithms or a result deciding P versus BQP.

## 1. An elementary gap bound for pendant-decorated tridiagonal clocks

Consider a real weighted path with nonzero edge magnitudes between one and two. At any designated vertices attach one or more leaves of weight $\sqrt3$. Let $A_0$ denote the adjacency of this decorated path. A path with some edges cut is handled by separate components. At a vertex with $j$ attached leaves, split the leaf space into its symmetric normalized direction, of weight $\sqrt{3j}$ to the parent, and $j-1$ decoupled zero directions. The latter cannot create nonzero small eigenvalues.

Write the remaining matrix on the undecorated parents, the decorated parents, and their symmetric leaf mates as
$
 A_0=\begin{pmatrix}
 B&E_0&0\\
 E_0^{\mathsf T}&M&W\\
 0&W&0
 \end{pmatrix},
$
where $W$ is positive diagonal with minimum entry at least $\sqrt3$. The block $F=\bigl(\begin{smallmatrix}M&W\\W&0\end{smallmatrix}\bigr)$ is invertible with
$
 F^{-1}=\begin{pmatrix}0&W^{-1}\\W^{-1}&-W^{-1}MW^{-1}\end{pmatrix}.
$
We may use $\|F^{-1}\|\leq4$ and $\|E_0\|\leq4$, because $\|M\|,\|E_0\|\leq4$ by their path origins. For $E=(E_0,0)$, $E F^{-1}E^{\mathsf T}=0$ exactly. Hence
$
 A_0=T\,{\rm diag}(B,F)\,T^{\mathsf T},\qquad
 T=\begin{pmatrix}I&E F^{-1}\\0&I\end{pmatrix},
 \qquad \|T^{-1}\|\leq17.
$
The matrix $B$ is just the disjoint union of the remaining undecorated path runs, with the original weights. By the singular-value inequalities for a product with an invertible factor (equivalently, apply the upper bounds to $T^{-1}A_0T^{-\mathsf T}$), each nonzero singular value of $A_0$ in descending order is at least $17^{-2}$ times the corresponding one of ${\rm diag}(B,F)$. The ranks agree by invertibility. For a real symmetric matrix these are absolute eigenvalues. Thus adding the leaves can shrink the nonzero gap only by an absolute factor compared with the bare remaining runs and a constant. The cases of no leaves, no undecorated parent, or no nonzero eigenvalue in a one-site run cause no exception.

Now take any contiguous run of the original scalar clock path, either signed or unsigned. In the notation of the [old clock construction](./FactorConstantGapCubicVertexReturn.md), its full path has $2k+1$ sites and $m=4+\lceil\log_4(T_{\rm gates}+1)\rceil$ barrier blocks on each side. The barrier strong edges are weight $\sqrt2$ and there are at most $4m$ of them across both sides. On either bulk half the other strong edges, weight $\sqrt2$ signed or $2$ unsigned, alternate parity, since they occur every third edge. Thus an alternating product ratio in any contiguous interval, in either parity direction, has magnitude at most
$
  2^{2m}\cdot 2^2=2^{2m+2}.
$
The two partial bulk-half intervals each contribute at most a factor two. Cut edges in the unsigned models merely restrict the available contiguous runs.

For any such run with at least two sites, group its positions by parity beginning at its left endpoint. The off-diagonal block is lower bidiagonal, rectangular only when there is one more even site. Take its first as many rows as columns to get a square lower bidiagonal with positive diagonal. Its inverse entries are alternating weight ratios along subintervals, with at most one extra inverse endpoint weight of magnitude at most one. They are bounded by $2^{2m+2}$. The Frobenius bound gives inverse norm at most $(2k+1)2^{2m+2}$. Including any remaining row can only improve the smallest singular value. Hence the nonzero gap of every bare run, and then of every relevant decorated model, is at least
$
    \delta_{\rm old}=\frac{1}{1024(2k+1)2^{2m+2}}.
$
Here $2^{2m}=4^m\leq1024(T_{\rm gates}+1)$, so this is inverse polynomial.

The spectral measure of the old marked vertex is supported in the union of spectra of these finite scalar models: the nine-character and sheet decomposition expresses each old diagonal polynomial moment as a combination of signed mirrored paths, unsigned prefixes or mirrored paths, and their cross entries. The unsigned first-cut prefix has no edges outside its source component. All the models used in that expression satisfy the just-proved gap. Equivalently the functional-calculus identity applies to the indicator of the proposed nonzero small interval, by finite-dimensional polynomial interpolation. It follows that the old marked spectral measure has the claimed gap regardless of any unobserved subspaces.

## 2. The exact old atom has affine signal

The old marked zero mass is $\alpha_0+\sigma q\beta_0$, with $q=(1+p)/2$ and $p$ the unknown input circuit acceptance. The two coefficients are obtained by computing the relevant scalar clock projections exactly. In a small matrix over $\mathbb Q(\sqrt2,\sqrt3)$, find a basis $B_0$ of its kernel and form $B_0(B_0^{\mathsf T}B_0)^{-1}B_0^{\mathsf T}$; for a trivial kernel use zero. All scalar dimensions and entries' bit lengths are polynomial. Fixed-field Gaussian elimination can be performed with polynomial bit length, for example by determinant formulas with integer clearing of denominators and the bound on minors in all embeddings. Unsigned prefix probabilities, nine-character and sheet weights have polynomial-size dyadic/rational denominators.

In the four signed sectors without an endpoint leaf, the signed zero-transfer entries have the same sign by the [clock endpoint cofactor calculation](./FactorConstantGapCubicVertexReturn.md). The two without any leaves each have absolute entry greater than $1/6$, and the two with odd-site leaves have the matching sign. In all five remaining sectors a source leaf shows that the source vector lies in the range of the scalar Hamiltonian, so its zero transfer vanishes exactly. Therefore $|\beta_0|\geq1/54$ after averaging nine character sectors and the signed share of one half. We can flip $\sigma$ to make this slope positive. Nothing in the graph construction uses the unknown $p$.

## 3. Zero mass and local gap after the physical cubic substitution

Apply the [deterministic welded-cap substitution](./FactorLogGirthCubicSingleReturn.md) with the same old cubic graph. Its physical output is cubic, simple, connected, unweighted and bipartite, with the claimed girth. The old marked vector sees only the radial subspace, whose substitution chain is $F_r$ with $r$ bonds of weight $\sqrt2$ on each side of its central weight-two bond. All these weights are internal to the compression.

Let $\mu_r=\|F_r^{-1}e_0\|^2$ at one endpoint and $W_r=1+3\mu_r$. The endpoint-to-endpoint entry of $(\lambda I-F_r)^{-1}$ is nonzero in the central gap; at zero its magnitude is either $1/2$ or $1$. The terminal diagonal is zero at zero. Consequently the inverse eigenvalue relation
$
 a(\lambda)=\frac{\lambda-3r_d(\lambda)}{r_o(\lambda)}
$
has $a(0)=0$. If an eigenvector of the compressed physical graph has eigenvalue zero, its old component is a vector in $\ker A$, and conversely every vector in that kernel lifts uniquely by the resolvent. At zero the lifted squared norm is exactly $W_r$ times the old squared norm, by the Schur derivative. This gives the identity
$
  Z(A_{\rm physical},v)=Z(A,v)/W_r .
$
In particular this is an exact projection identity, not an additive finite-time approximation. Alternating along the endpoint inverse column gives
$
 \mu_{2j}=(3j+1)/4,\qquad
 \mu_{2j+1}=3(j+1)/2 .
$
Indeed the squared odd-position entries begin at $1/2$; when crossing the exceptional even bond they change to $1/4$ at and beyond its step, and when crossing the exceptional odd bond they change to one starting after that step. Thus $W_r=\Theta(r+1)$ and is explicitly rational.

For the local physical gap put $B_r=2(r+1)$. For $|\lambda|\leq1/(4(r+1))$, the chain resolvent norm is at most $B_r$, $|r_o(\lambda)|\geq1/2$, and $|r_d(\lambda)|\leq B_r^2|\lambda|$ by derivative and $r_d(0)=0$. It follows that
$
 |a(\lambda)|\leq2(1+3B_r^2)|\lambda|.
$
Also $a(\lambda)\ne0$ if $\lambda\ne0$ in this interval: $s_0(\lambda)=\lambda-3r_d(\lambda)$ is strictly increasing there and vanishes at zero. Set
$
 \gamma=\min\left\{\frac1{4(r+1)},\frac{\delta_{\rm old}}{4(1+3B_r^2)}\right\}.
$
Every compressed nonzero eigenvalue with $|\lambda|<\gamma$ has a corresponding old eigenvalue $0<|a(\lambda)|<\delta_{\rm old}$. Its whole eigenspace is the lift of that old eigenspace, since the interior block is invertible and $r_o\ne0$; eigenvectors from this eigenspace have zero $v$ component by the old local gap. The other physical sectors are orthogonal to the starting vertex. The local spectral mass therefore vanishes exactly on the required nonzero interval, even if the global graph has nonradial small eigenvalues.

## 4. Complexity and separation

The physical marked zero mass is affine increasing in $q$, with slope at least $1/(54 W_r)$. Its separation between $q_0=2/3$ and $q_1=5/6$ is at least $1/(324 W_r)$. Rational upper/lower roundings of the corresponding physical low/high probability thresholds, each within $1/(10^4 W_r)$, give separation $>1/(400W_r)$. Take $R=\lceil400 W_r\rceil$ and $S=\lceil1/\gamma\rceil$; both may be written in unary in polynomial time. The cap is specified succinctly as in the earlier proof. This establishes hardness with no time parameter in the output.

For membership, simulate the supplied sparse adjacency and use phase estimation on the marked basis state to distinguish zero from $|\lambda|\geq1/S$ at accuracy less than $1/(4S)$, with phase-estimation failure small relative to $1/R$. This is polynomial in the input length and unary parameters, since degree is three and the operator norm is at most three. Invisible small eigenvalues have no sampling weight. The resulting success probability differs from $Z$ by less than the reserved precision, so repeated independent samples distinguish the promised thresholds. No verification of the local gap or the graph promise is needed by the algorithm.

This distinguishes the local zero projector from general [diagonal matrix powers](https://theoryofcomputing.org/articles/v003a004/) and the [matrix-function problems](https://arxiv.org/html/2410.13937v2) defined with other norm/conditioning assumptions. It is also different from the [positive inverse](./FactorHighGirthBoundedInverse.md) problem in the repository. We only claim this concrete observable and promise, not the complexity of global nullity.

Run `python3 verify_factor_log_girth_zero_projector.py` in normal mode. The finite checks verify the pendant congruence identity and rank, the alternating-product bounds for complete scalar clocks including arbitrary cuts, and the exact chain inverse-column norms and numerical separation constants.
