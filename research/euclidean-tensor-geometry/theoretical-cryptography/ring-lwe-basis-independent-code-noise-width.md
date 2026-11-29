# A basis-independent code/noise factorization tradeoff for same-width Ring-LWE

The CRT diagonalizes ring multiplication. It does not necessarily give independent noise at those output coordinates. We prove a full-dimensional statement: in a typical dyadic design, **no** invertible finite-field linear basis and common coordinate tree can make both the noiseless constraint and the same-width noise have small positive tensor bonds. Nor can one use two different linear bases and a small positive tensor for the linear change of coordinates joining them. The obstruction is a quantitative transfer of complexity from code connectivity to conditional noise information. It is not a lower bound on unrestricted algorithms.

## 1. Model and result

Let \(n\) be dyadic, \(q\) an odd prime (allowed to vary), \(R=\mathbb F_q[X]/(X^n+1)\), \(1\le k<\ell\) fixed, and \(N=\ell n\). With a public matrix \(A\in R^{\ell\times k}\) of independent uniform entries, let \(C=\operatorname{im}A\le\mathbb F_q^N\) be its coefficient-space image. The fully specified forward law is \(Y=AS/q+E\bmod1\), with the stipulated uniform \(S\in R^k\). The scalar coefficients of \(E\) are independent of common wrapped heat density \(f_t(x)=\sum_{j\in\mathbb Z}e^{-t j^2}e^{2\pi i j x}\), with \(t\) in a fixed compact subinterval of \((0,\infty)\).

After conditioning on the phase vector \(\phi=qY\bmod1=qE\bmod1\), the full digit law is the convolution of the uniform law on \(C\) with independent scalar digits \(X_i\) of masses
\[
               p_{\phi_i}(a)=\frac{f_t((\phi_i+a)/q)}
                                        {q f_{q^2t}(\phi_i)} .
\]
Nothing estimates a phase or a label here; this is the exact conditional formula for the supplied model. We use the whole \(N\)-dimensional digit space, not an output marginal. All conclusions comparing digit tensors hold for **every** phase vector once the public design is good.

Let \(M\in\mathrm{GL}_N(\mathbb F_q)\) be any linear change of digit coordinates, and let \(T\) be any subcubic tree whose leaves index these coordinates. For an edge cut \(L\mid L^c\) of the leaf set, set
\[
 \lambda_{MC}(L)=\dim\operatorname{pr}_L(MC)+\dim\operatorname{pr}_{L^c}(MC)-\dim C,
 \qquad J_{M,\phi}(L)=I_\phi((MX)_L;(MX)_{L^c}).
\]
Here \(I_\phi\) is ordinary mutual information under the conditional noise law, in nats. The code information under the uniform law on \(MC\) is \(\lambda_{MC}(L)\log q\).

**Theorem.** There are \(c,\gamma>0\) depending only on \(k,\ell\) and the compact heat interval, not on \(q,n\), such that with probability \(1-O(n^{-1/2})\) over \(A\),
\[
           \max_{L\mid L^c\text{ edge of }T}
                  \big\{\lambda_{MC}(L)+J_{M,\phi}(L)/\gamma\big\}
                         \ge c n,                                         \tag{1}
\]
simultaneously for all \(M,T,\phi\). At each fixed odd prime the exception can be made exponentially small (constants in that probability rate may depend on \(q\)). At fully split primes \(q\equiv1\bmod 2n\), the lower bound holds at **every balanced cut** (both sides of size at least \(N/3\)), with right side
\[
                     \min(k,\ell-k,\ell/3)n-O_\ell(n/\log q+1),              \tag{2}
\]
outside an exponentially small event.

In particular, a shared exact positive tensor tree for the normalized code constraint and the conditional noise must have some exponential bond. This remains true if the two laws are approximated separately by positive tensor trees with a sufficiently small **constant** TV error, uniformly even as \(q\) grows. If separate linear bases are used, the same conclusion holds for the three factors consisting of the code, the noise, and the linear transfer relation, when they use a common leaf tree with paired coordinates for the transfer. These claims concern nonnegative decompositions of the input factors, not a lower bound on arbitrary tensor contractions, arbitrary encodings, signed or quantum algorithms, or even on a direct representation of the already convolved law.

## 2. An entropy charge for mixing independent coordinates

We first prove a deterministic lemma, at a fixed phase vector. Let independent \(X_1,\ldots,X_N\) on the prime field have
\[
   \Pr(X_i=a)\ge\lambda/q,\qquad \log q-H(X_i)\ge d_*
\]
for some \(\lambda,d_*>0\). Given an output block \(S\) of \(M\), select a set \(P\) of \(|S|\) input pivot coordinates such that \(M_{S,P}\) is invertible. Row reduction within that block puts its noise law in the form
\[
             (MX)_S\simeq X_P+W X_{P^c},\qquad
               W=M_{S,P}^{-1}M_{S,P^c}.
\]
If \(r=\operatorname{rank}W\), then
\[
                H((MX)_S)-H(X_P)\ \ge\ \lambda d_* r .                     \tag{3}
\]
Independently for each \(i\in P^c\), realize \(X_i\) as uniform with probability \(\lambda\), and otherwise draw from its nonnegative remainder distribution. Condition on those Bernoulli choices. The columns active in the uniform part contribute an independent uniform shift on their span \(V\), of dimension \(b\). All other shifts can only increase entropy by concavity. Now
\[
         H(X_P+U_V)=b\log q+H(X_P\bmod V)
                          \ge b\log q+\sum_{i\in P'}H(X_i),
\]
where \(P'\subseteq P\) is any complementary quotient-pivot set of size \(|P|-b\). To check the last inequality, those coordinates individually give a bijective input into the quotient, and adding the remaining independent shifts cannot decrease entropy. Thus the entropy increase from the uniform shift is at least \(b d_*\). Fix \(r\) independent columns of \(W\); the active subset of these already has expected rank \(\lambda r\), regardless of the activity of the other columns. Average the conditional entropy lower bound, which proves (3). The argument uses neither independence of output coordinates nor an entropy continuity approximation.

For the scalar wrapped heat tables, \(\lambda\) and \(d_*\) can be chosen uniformly for every \(q\ge3\) and every phase and time in the compact range. For the floor and an upper bound \(q p_{\phi_i}(a)\le B_*\), just use the uniform positive lower and upper bounds on \(f_t\). For nonuniformity at each fixed \(q\ge3\), the scalar heat is strictly decreasing in the distance from zero on \([0,1/2]\). This follows, for example, from the Jacobi product, where each factor with phase dependence is \(1+2b^{2j-1}\cos(2\pi x)+b^{4j-2}\) for \(b=e^{-t}\). At most two distinct scalar points share a given distance from zero, so no \(q\)-grid phase gives a uniform digit table if \(q\ge3\). Compactness gives the positive deficit for each such \(q\). For large \(q\), the normalized Riemann sums of \(f_t\) and \(f_t\log f_t\) show that \(D(p_\phi\|U_q)\to\int_0^1 f_t\log f_t\), uniformly in phase and heat; this integral is positive with a compact lower bound. This proves uniformity, and we take \(\gamma=\lambda d_*\).

## 3. The deterministic tradeoff and its tree form

Take any partition \(S_1,\ldots,S_m\) of the output coordinates. There exists a **partition** \(P_1,\ldots,P_m\) of the input coordinates with \(|P_j|=|S_j|\) such that each \(M_{S_j,P_j}\) is invertible. Expand the nonzero determinant of \(M\) by the row groups; at least one ordered partition has all its indicated minors nonzero. For that partition let \(r_j\) be the rank of the off-pivot matrix as in (3). For arbitrary \(C\),
\[
          \dim\operatorname{pr}_{S_j} MC
                           \ge\dim\operatorname{pr}_{P_j} C-r_j,
\]
by the rank bound for a sum of two linear maps on \(C\). Since \(M\) preserves the full entropy and \(P_j\) partition independent inputs, (3) gives
\[
 \begin{split}
 &\sum_j\dim\operatorname{pr}_{S_j} MC-\dim C
  +\frac{\sum_j H_\phi((MX)_{S_j})-H_\phi(MX)}{\gamma}\\
 &\hspace{34mm}\ge \sum_j\dim\operatorname{pr}_{P_j} C-\dim C .               \tag{4}
 \end{split}
\]
For two blocks this is already a cut inequality. The key is that reducing code coupling through a mixed basis cannot make the off-pivot rank disappear from the noise entropy.

For any integer \(s\ge2\), decompose a subcubic tree by cutting at balanced edges of its current components until each leaf piece has at most \(s\) leaves. Provided the initial tree has more than \(s\), every final piece has more than \(s/3\) original leaves and \(m\le 3N/s\). The centroid proof of a balanced edge applies to the number of original leaves in the current component. The multiway sum of marginal entropies minus the joint entropy is the sum, along these cuts, of the mutual informations between the two child pieces of each split. Each child pair sits inside the two opposite full sides of the corresponding original edge. Data processing therefore bounds its information by that of the original cut. Apply this both to the uniform \(MC\) law and to \(MX\). If every at-most-\(s\) coordinate projection of \(C\) is onto, the right side of (4) is \(N-\dim C\). Consequently
\[
       \max_{\text{edges }L}
           \{\lambda_{MC}(L)+J_{M,\phi}(L)/\gamma\}
                    \ \ge\ \frac{N-\dim C}{m-1}.                            \tag{5}
\]
Notice why a coordinate-tree width theorem alone would not suffice for this argument: the pivot partition may depend on \(M\) and on the partition of the tree. The disjoint simultaneous pivot allocation in (4) is what permits comparison with the original coordinate rank profile.

## 4. Typical full-dimensional code projections

There are two different arguments, depending on whether the cyclotomic modulus splits.

**Nonsplit odd prime.** Let \(f=\operatorname{ord}_{2n}(q)\ge2\) and \(g=n/f\). By separability every irreducible factor has this degree and the ideals correspond to subsets of the \(g\) factors. Exclude a small nonzero coefficient word in \(C^\perp\), i.e. a residue tuple \(v\ne0\) with \(A^*v=0\); here \(A^*\) is the coefficient adjoint. If its entries generate the ideal \(I\) of dimension \(b\), the collision probability is \(q^{-kb}\). This is the equal-fiber map of each of the \(k\) public columns onto \(I\).

For any ideal of dimension \(b\), every cyclic interval of \(b\) coefficient positions is a pivot set: the last \(b\) coordinates are triangular in the monic ideal generator, and multiplication by \(X\) rotates signed coordinates invertibly. Hence the number of words in \(I^\ell\) of support at most \(\alpha N\) is at most
\[
     \exp\big(\ell b[h_2(\alpha)+\alpha\log(q-1)]\big).
\]
Indeed, take the uniform distribution on the indicated word set, bound its entropy by the sum of coordinate entropies on a pivot interval in each row, and average all cyclic intervals. Each support probability contributes with fraction \(b/n\); concavity of the binary entropy and the average support bound give the displayed count. This is the balanced-code Hamming estimate (compare [Fan–Lin](https://arxiv.org/abs/1306.5377)). Choose a fixed \(\alpha>0\) small enough that \(\ell[h_2(\alpha)+\alpha\log(q-1)]\le\tfrac14\log q\) for every \(q\ge3\). Summing over nonzero ideals bounds the expected number of such nonzero dual words by
\[
                        (1+q^{-f(k-1/4)})^g-1 .                            \tag{6}
\]
For \(f\ge2\), \(2g\le q+1\) by the elementary dyadic order formula: if \(q\equiv1\bmod4\), the order at large enough \(2n\) is \(2n/2^{v_2(q-1)}\); if \(q\equiv3\bmod4\), for orders \(2^j\) with \(j\ge1\) one uses \(v_2(q^{2^j}-1)=v_2(q+1)+j\), and minimality handles \(j=1\) as well. If \(f=2\), \(g=n/2\) and \(gq^{-3f/4}=O(n^{-1/2})\). If \(f\ge4\) and \(g\ge\sqrt n\), the same factor is \(O(g^{-2})=O(n^{-1})\); if \(g<\sqrt n\), then \(f>\sqrt n\) and it is exponentially small in \(\sqrt n\). This proves the uniform \(O(n^{-1/2})\) exception; for fixed \(q\) one has \(f=\Theta_q(n)\), \(g=O_q(1)\), so it is exponential.

The absence of a nonzero dual word with support at most \(s=\lfloor\alpha N\rfloor\) says exactly that every such coordinate projection of \(C\) is onto. Since \(\dim C\le kn\), (5) proves (1), also allowing a rank-deficient public matrix.

**Fully split prime.** The following strengthening of the [one-input split-rank bound](ring-lwe-fully-split-tree-width.md), now with \(k\) input columns, is convenient. Outside probability \(e^{-\Omega(n)}\), for every set \(P\) of coefficient coordinates,
\[
       \dim\operatorname{pr}_P C\ge\min(kn,|P|)-u,\qquad
                      u=\left\lceil(\ell+k+2)n/\log q\right\rceil .             \tag{7}
\]
Write \(B\) for the matrix whose \(n\) rows are the coefficient eigenvectors of multiplication by \(X\), transposed from the inverse evaluation transform. For any set \(E\) of roots and coefficient subset \(P_i\) in row \(i\),
\(\operatorname{rank} B_{E,P_i}\ge |E||P_i|/n\). The row space indexed by \(E\) is invariant under signed cyclic shifts; average the chain-rule lower bound for the entropy of projections of its uniform vector over translates of \(P_i\). This yields the rank inequality, without any assertion that individual Fourier minors are nonzero.

In the row-space generator of \(C\), index rows by pairs \((j,\rho)\) of an input-column index and a split root. For each output row \(i\), its generator block has row \((j,\rho)\) equal to \(A_{ij}(\rho)\) times the corresponding row of \(B\). All these scalars are independent over distinct triples \((i,j,\rho)\). Allocate disjoint subsets of generator rows to the \(\ell\) output blocks, required to be independent in their corresponding \(B_{\cdot,P_i}\). This is matroid union on the \(kn\) row pairs (copies of a root are parallel in each block matroid). On a subset \(D\) of row pairs, its rank in that matroid is at least \(|D||P_i|/(kn)\) because there are at least \(|D|/k\) distinct roots. The [matroid union rank formula](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf) now gives an allocation of total size \(\min(kn,|P|)\). Select invertible minors in the allocated blocks and multiply each block by its selected inverse. Conditioning all scalars except the allocated row/block entries leaves a square submatrix equal to a fixed matrix plus an independent uniform diagonal. Pivot in a fixed order, dropping a row and column if its pivot vanishes. Each exposed pivot has conditional failure probability \(1/q\); a Schur complement updates the fixed part but not the independence of the unexposed entries. The rank loses at most the number of such failed pivots. Its tail at or above \(u\) failures is at most \(2^{\min(kn,|P|)}q^{-u}\). A union over \(2^N\) sets proves (7) with the displayed value of \(u\). 

For a balanced cut apply (4) with two blocks. Their allocated input coordinate sets have the same sizes; (7) bounds the right side of (4) below by
\(\min(kn,|L|)+\min(kn,N-|L|)-kn-O_\ell(n/\log q+1)\).
This is at least (2). Since a fully split prime is at least \(2n+1\), the error is \(o(n)\). Thus the same theorem applies both when CRT splitting is explicit and when the factors are large.

## 5. The positive representation consequence, including different bases

A positive tensor tree with bond size \(r\) at an edge represents the normalized probability law as a mixture of at most \(r\) products across that edge, by summing over the bond. In the exact case its mutual information there is at most \(\log r\). In the approximate case we use a constant-error version that does not lose a factor \(\log q\) on the noise. The [one-shot positive-rank lemma](ring-lwe-critical-product-mixtures.md) states that for a law \(P\) and an \(r\)-component positive mixture within TV \(\delta\),
\[
     P\left\{\log\frac{p}{p_Lp_R}>
                  \log(r/\varepsilon)+2\log K+\tau\right\}
                          \le \delta+\varepsilon+2/K+e^{-\tau}.             \tag{8}
\]
It applies on finite spaces, also when the competitor is singular to a marginal of \(P\). In the uniform code law the log ratio is identically \(\lambda_{MC}(L)\log q\) on its support. In the noise law, the full grid density relative to uniform is between \(\lambda^N\) and \(B_*^N\), and the marginal densities relative to uniform on each side are at least \(\lambda^N\). This remains true in any invertible basis. Thus the noise information density is bounded **above** by \(C_*N\) for a constant independent of \(q\). If its mean is at least \(c' n\), its mass above \(c'n/2\) is at least \(c'/(2C_*\ell)\). Applying (8) with sufficiently small constants on its right forces \(\log r=\Omega(n)\) at this cut even in a constant-TV approximation. This proves the robust claim from (1). No continuity term proportional to \(N\log q\) is needed for the noise.

Finally use \(M_C\) for the code and \(M_N\) for the noise, and let \(W=M_C M_N^{-1}\) be the joining linear relation \((y,Wy)\), with uniform \(y\) for the normalized graph indicator. Pair its two coordinates of the same leaf index. Across any cut, its mutual information is
\[
   \big(\operatorname{rank} W_{L,L^c}+\operatorname{rank} W_{L^c,L}\big)\log q .
\]
This is the sum of its projection dimensions minus \(N\). For every noise law of \(Y'=M_N X\),
\[
 I_\phi((WY')_L;(WY')_{L^c})
 \le I_\phi(Y'_L;Y'_{L^c})
       +\big(\operatorname{rank} W_{L,L^c}+\operatorname{rank} W_{L^c,L}\big)\log q .
\]
Indeed each output block is a function of its own input block and an off-block linear map of bounded image size, and the full entropy is preserved. Apply (1) to \(M_C\). At some shared edge either the code information, the noise information in \(M_N\), or the transfer-graph information is \(\Omega(n)\). The graph is again a uniform linear relation, with constant information density on its support, so (8) also applies to its approximation. This proves the promised two-basis result. It does not restrict representations of these factors on unrelated trees whose combined contraction is not controlled by a common coordinate cut.

## 6. Connection and remaining gap

For \(k=1\) this is the full conditional digit law of the usual dyadic dual Ring-LWE experiment with a common fixed spherical error, using \(\ell\) public rows. In the canonical trace norm the power basis is orthogonal with squared length \(n\), and the codifferent is \(R^\vee=(1/n)R\); the coefficient torus uses its basis \(\zeta^j/n\). In the convention \(D_\xi(x)\propto e^{-\pi\|x\|^2/\xi^2}\), the scalar \(t\) used here is \(\pi n\xi^2\). Fixed \(\ell,k\), compact positive \(t\), and prime \(q\) are explicit hypotheses; no claim is made for a rounded or differently scaled error family or every growing sample count. The lower bound is a positive representation bound exponential in \(n\), hence superpolynomial in bit input length when \(\log q\) is at most polynomial in \(n\), not a bit-size assertion for arbitrarily astronomic moduli.

[LPR, Theorem 5.3](https://web.eecs.umich.edu/~cpeikert/pubs/ideal-lwe.pdf) is a classical search-to-decision comparison under its cyclotomic splitting and invariant-error conditions, not an independent treatment of the CRT coordinates. [PRSD, Theorem 6.2 and Corollary 7.3](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) are worst-case-to-average-case **quantum** reductions, with a random elliptical error prior in the main theorem and a sample-dependent spherical comparison under the corollary's hypotheses. The present statement is neither such a reduction nor a converse to one. It rules out one proposed classical factorization mechanism even if its linear basis and common tree are chosen with unlimited preprocessing. It does not prove classical or quantum hardness or settle a polynomial-time search or decision algorithm.
