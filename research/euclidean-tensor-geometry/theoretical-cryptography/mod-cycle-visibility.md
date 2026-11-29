# Cycle visibility in modular lattice-Gaussian laws

Reducing a centered lattice Gaussian modulo two makes every coordinate sign invisible, but does not make every **coupling** sign invisible. The surviving signs are exactly those of cycles, in a precise sense: for weak couplings the first nonzero separation of two supplied parity laws occurs at the length of the shortest cycle whose products of edge signs disagree. If magnitudes differ, the order is two. For every modulus at least three a differing coupling is already visible to first order. A second result gives an exact equality test at **arbitrary fixed interaction strengths** when the diagonal precision is sufficiently large, using only the leading shell in a few residue classes.

These are comparisons of two given forward laws. No random sample, unknown parameter, or concrete cryptosystem enters either theorem.

## 1. Weak couplings: the full first-detection order

Let \(q\ge2\) be an integer, \(n\ge1\), and fix \(a_i>0\) for \(1\le i\le n\). For an explicitly supplied array \(C=(c_{ij}:i<j)\) of real interactions, put
\[
 B_C(x)=\sum_{i<j}c_{ij}x_i x_j,\qquad
  P_{C,\varepsilon}
  =\mathcal L\!\left(x\bmod q\mathbb Z^n;\
       x\in\mathbb Z^n\text{ weighted by }
           e^{-\sum_i a_ix_i^2-\varepsilon B_C(x)}\right).
\]
This is well-defined for all real \(\varepsilon\) sufficiently close to zero. The diagonal is shared when comparing \(C,C'\). At \(\varepsilon=0\), write \(P_0=\prod_i P_{0,i}\), \(Y_i=X_i\bmod q\), and define the conditional moments of the independent input coordinates:
\[
      m_i(y_i)=\mathbb E[X_i\mid Y_i=y_i],\qquad
      v_i(y_i)=\mathbb E[X_i^2\mid Y_i=y_i].
\]
A *vertex switch* changes \(c_{ij}\) to \(s_i s_j c_{ij}\) for a choice of \(s_i\in\{+1,-1\}\).

**Theorem A.** Define \(L\), the first nonzero order of \(P_{C,\varepsilon}-P_{C',\varepsilon}\) at zero, as follows.

* If \(q\ge3\), \(L=1\) whenever \(C\ne C'\); if \(C=C'\) there is no difference.
* If \(q=2\) and some \(|c_{ij}|\ne|c'_{ij}|\), then \(L=2\).
* If \(q=2\) and all magnitudes agree, let \(G\) be the common support graph and define each relative edge sign \(r_{ij}=c'_{ij}/c_{ij}\in\{\pm1\}\) on its edges. If there is a cycle with relative sign product \(-1\), then \(L\) is the length of a shortest such simple cycle. Otherwise there is no difference: \(C'\) is a vertex switch of \(C\), and the two parity laws are exactly equal at every common admissible \(\varepsilon\).

In each finite-\(L\) case the leading signed mass and the sharp total variation coefficient are explicit. Denote the appropriate function by
\[
 F(y)=
 \begin{cases}
  -\displaystyle\sum_{i<j}(c_{ij}-c'_{ij})m_i(y_i)m_j(y_j),& L=1,\ q\ge3,\\[4pt]
  \tfrac12\displaystyle\sum_{i<j}(c_{ij}^2-c_{ij}'{}^2)v_i(y_i)v_j(y_j),&L=2,\ q=2,\\[4pt]
  (-1)^L\displaystyle\sum_{S}
      \left(\prod_{e\in S}c_e-\prod_{e\in S}c'_e\right)
                           \prod_{i\in V(S)}v_i(y_i),
                     &q=2,\ L\ge3,
 \end{cases}                                                       \tag{1}
\]
where the last sum ranges over the shortest negative-relative-sign cycles, each undirected cycle counted once. Then
\[
 P_{C,\varepsilon}(y)-P_{C',\varepsilon}(y)
     = \varepsilon^L P_0(y)\bigl(F(y)-\mathbb E_{P_0}F\bigr)
                        + O(|\varepsilon|^{L+1}).                   \tag{2}
\]
In particular the total variation is
\[
 \frac{|\varepsilon|^L}{2}\mathbb E_{P_0}|F-\mathbb E_{P_0}F|
          +o(|\varepsilon|^L)
\]
and the relative entropy in either direction is
\(\tfrac12\varepsilon^{2L}\operatorname{Var}_{P_0}(F)+o(|\varepsilon|^{2L})\).
The displayed leading constants are strictly positive.

For rational arrays the exponent \(L\) and either a gauge-switch identity or a witness at the first nonzero order can be found with a number of arithmetic and graph operations polynomial in the input bit length. This symbolic exponent test does not need to calculate the leading coefficients involving theta values.

## 2. One-coordinate observations and proof of the weak-coupling result

The residue laws have full support. At \(q=2\) each residue class is invariant under \(X_i\mapsto-X_i\), so \(m_i\) vanishes. Also
\[
                         v_i(1)>v_i(0)\quad(q=2).
      \tag{3}
\]
We give a short derivation that covers all widths. For a one-coordinate precision \(a>0\), let \(h=\exp(-\pi^2/(a q^2))\) and
\(R_a(u)=\sum_{k\in\mathbb Z}e^{-a(qk+u)^2}\).
Poisson summation followed by the Jacobi triple product writes it, up to a positive \(u\)-independent factor, as
\[
     \prod_{j\ge1}\bigl(1+2h^{2j-1}\cos(2\pi u/q)+h^{4j-2}\bigr).
      \tag{4}
\]
Termwise logarithmic differentiation is valid locally in \(a>0,u\in\mathbb R\), since each product factor is positive and the tails and their displayed derivatives converge locally uniformly. For \(q\ge3\) the derivative in \(u\) is strictly negative at \(u=1\), since \(0<1<q/2\). Hence \(m(1)=-(2a)^{-1}\partial_u\log R_a(1)>0=m(0)\). For \(q=2\),
\[
      \frac{R_a(1)}{R_a(0)}
          =\prod_{j\ge1}\left(\frac{1-h^{2j-1}}{1+h^{2j-1}}\right)^2 .
\]
As a function of \(a\), its logarithmic derivative is strictly negative (each term is decreasing, with \(d h/da>0\)). The negative of that derivative is \(v(1)-v(0)\), proving (3).

Use the base product law to write
\[
      \frac{P_{C,\varepsilon}(y)}{P_0(y)}
       =\frac{\mathbb E_0[e^{-\varepsilon B_C(X)}\mid Y=y]}
                   {\mathbb E_0[e^{-\varepsilon B_C(X)}]} .
      \tag{5}
\]
There is a complex disk about zero on which both numerator and denominator have absolutely and locally uniformly convergent Gaussian sums; this follows from \(|B_C(x)|\le M\|x\|_2^2\) and \(\min a_i>0\). The denominator equals one at zero, so its reciprocal is analytic there.

For \(q\ge3\), the first numerator difference is the first line of (1), by independence under the conditioning. Apply a two-coordinate mixed difference, changing coordinates \(i,j\) from residue \(0\) to \(1\), with all others fixed, to isolate the term for any differing edge. Both moment differences are nonzero by (4); thus this coefficient is not constant. For \(q=2\), the independent conditional symmetries make all first-order terms zero. In the second-order coefficient all distinct-edge pairs vanish, because their multigraph has an odd degree. The remaining double edges give the middle line of (1), and the same two-coordinate mixed difference, now using (3), proves nonconstancy if any magnitude differs.

When all magnitudes agree for \(q=2\), expand each degree of the numerator in (5) into multigraphs of edge multiplicities \(m_e\). A term can be nonzero only if every vertex degree is even, by independent conditional sign symmetry. The edges of odd multiplicity then form an even-degree simple subgraph, hence decompose into edge-disjoint simple cycles. The sign ratio of the term under comparison is the product of the relative signs on its odd edges. If this ratio is negative, some cycle in such a decomposition is negative, and its length is a lower bound on the total degree. At the first possible degree \(L\), the full multigraph must therefore be a single shortest negative-relative-sign cycle, each edge used once. The \(L!\) orders of such monomial cancel the factorial from the exponential. Each vertex has degree two, so conditional independence gives the last line of (1).

A shortest negative-relative-sign cycle has no chord in the support graph. A chord would split it into two strictly shorter cycles, the product of whose relative signs is the original negative sign, impossible by minimality. In particular no other cycle in the sum can have the same vertex set. For any one of them, take the mixed difference changing every residue of its vertex set from \(0\) to \(1\). This kills all terms not depending on the entire set, including the constant. The surviving term is a nonzero coefficient times \(\prod_i(v_i(1)-v_i(0))\). Thus \(F\) is not constant.

For any first differing numerator coefficient, the denominator difference of (5) at that same degree is its \(P_0\)-expectation. Expanding the quotient gives (2). The formula for total variation follows by a finite sum over residues. For relative entropy, if the difference vector is \(d_\varepsilon\) and the denominator law is \(Q_\varepsilon\to P_0\) with all entries positive, Taylor expansion of \(\log(1+d_\varepsilon/Q_\varepsilon)\) gives
\[
     D(Q_\varepsilon+d_\varepsilon\|Q_\varepsilon)
                 =\tfrac12\sum_y d_\varepsilon(y)^2/Q_\varepsilon(y)
                            +O(\|d_\varepsilon\|_1^3).
\]
The linear term sums to zero, which proves the stated leading coefficient.

If no cycle is negative, choose a root for each graph component and take \(s_i\) to be the product of the relative signs along any path from its root. Positive cycle products make this well-defined, and \(r_{ij}=s_i s_j\). Changing the sign of coordinate \(x_i\) by \(s_i\) leaves every parity label unchanged and sends one Gaussian sum onto the other. To find a shortest negative cycle, use the two-sheet graph with vertices \((i,\sigma)\), \(\sigma=\pm1\), and edges \((i,\sigma)\leftrightarrow(j,\sigma r_{ij})\). The shortest lifted path from any \((i,+)\) to \((i,-)\) projects to a shortest negative closed walk; its length is the shortest negative simple-cycle length because a negative closed walk decomposes into closed simple cycles, one of them negative. Breadth-first search from each \((i,+)\) suffices. This proves the computational assertion on the exponent.

### Product-block extension

The proof of Theorem A applies without change to independent known base blocks, with \(x_i\) replaced on all incident edges by a *single supplied scalar linear observable* \(z_i(X_i)\) for that block. For \(q=2\) it suffices that every conditional block law is sign-symmetric on each label and that its conditional \(z_i^2\)-moment is nonconstant. For \(q\ge3\) it suffices that the conditional \(z_i\)-means are nonconstant. Assume also enough exponential integrability to make (5) analytic. The mixed differences in the proof then use any two labels of the selected block with distinct relevant moments. No assertion for arbitrary full-rank matrix interactions on block edges is needed. For centered Gaussian blocks with full mod-two residue labels and a nonzero linear observable, the needed second-moment nonconstancy follows from the [strict covariance shift equality theorem, §4](https://github.com/mxym/math/blob/b07a6b91c604765deaa01446a0e5f442b746e603/research/euclidean-tensor-geometry/theoretical-cryptography/lattice-gaussian-equality-kummer.md): take a coset representative whose projection to every indecomposable component is outside the doubled lattice. For arbitrary full mod-\(q\) Gaussian block labels with \(q\ge3\), the needed mean nonconstancy also always holds. Indeed if the block's precise matrix is \(Q\succ0\), the vector of shifted coset masses \(h_\epsilon(b)=\sum_{x\equiv\epsilon\bmod q}e^{-(x+b)^{\mathsf T}Q(x+b)}\) is, up to a common scalar, the level-\(q\) theta-coordinate vector at
\[
        z=iQb/\pi,\qquad \tau=i q Q/\pi .
\]
This follows on writing \(x=q(k+\epsilon/q)\) in the defining series of \(\theta_\epsilon(z\mid \tau)\), with exponent \(\pi i q(k+\epsilon/q)^{\mathsf T}\tau(k+\epsilon/q)+2\pi i q(k+\epsilon/q)^{\mathsf T}z\). These functions are the usual basis of sections of \(q\Theta\) for the principally polarized complex torus of period matrix \(\tau\); by Lefschetz the map is an immersion for \(q\ge3\). If a nonzero linear observable \(u^{\mathsf T}x\) had constant conditional mean on every coset it would be zero (the unconditional mean is zero). Differentiating at \(b=0\) along \(Q^{-1}u\) would make every \(h_\epsilon\) derivative zero, contradicting the immersion. This argument works also for decomposable block tori.

### The local exponent at an independent cut, with an arbitrary cross tensor

Here there may be one matrix-valued coupling rather than a scalar-coupled graph. Let supplied centered Gaussian blocks \(X\in\mathbb Z^d,Z\in\mathbb Z^e\) have positive-definite within-block matrices. Read their full residues modulo \(q_X,q_Z\), respectively, with both moduli at least two. Bias their independent product by \(\exp(-X^{\mathsf T}H Z)\) with any sufficiently small real \(d\times e\) matrix \(H\). Let \(\Delta(H)\) be the total variation of the joint residue law from the product of its own marginals. There are positive local comparison constants, depending on the fixed blocks and moduli, such that
\[
         \Delta(H)\asymp
         \begin{cases}
             \|H\|_{\mathrm F}, &q_X,q_Z\ge3,\\
             \|H\|_{\mathrm F}^{\,2}, &\min(q_X,q_Z)=2
         \end{cases}                                                \tag{5a}
\]
uniformly in the direction of \(H\).

In the first case the linear signed mass over the base product \(P_0(y,z)\) is \(-m_X(y)^{\mathsf T}H m_Z(z)\), while the marginal derivatives vanish by unconditional centering. The mean vectors of each block span its entire real space by the immersion argument above. Therefore the linear map on \(H\) is injective. Compactness of the unit sphere of cross tensors and analyticity of the residue masses give the first bound.

When at least one modulus is two the linear term vanishes, and the laws are even under \(H\mapsto-H\) by the sign flip on the mod-two block. Put \(S_X(y)=\mathbb E[XX^{\mathsf T}\mid Y_X=y]\) and \(S_X=\mathbb E[XX^{\mathsf T}]\), and similarly for \(Z\). Expanding the conditional generating functions and subtracting the product of marginals shows that the quadratic signed mass over \(P_0(y,z)\) is
\[
   \tfrac12\operatorname{tr}\bigl[
       H^{\mathsf T}(S_X(y)-S_X) H (S_Z(z)-S_Z)\bigr].               \tag{5b}
\]
Conditional first moments on the mod-two side are zero, so no first-order product contributes. Choose labels \(y_*,z_*\) whose representatives meet every indecomposable factor outside its modulus-scaled lattice, as above. The covariance shift theorem gives \(S_X(y_*)-S_X(0)\succ0\) and \(S_Z(z_*)-S_Z(0)\succ0\), since the means at the zero cosets vanish, and any other conditional mean adds a positive semidefinite outer product. The mixed difference of (5b) on \(0,y_*,0,z_*\) is one half of
\(\|(S_X(y_*)-S_X(0))^{1/2}H(S_Z(z_*)-S_Z(0))^{1/2}\|_{\rm F}^{\,2}\).
It is bounded below by a fixed positive multiple of \(\|H\|_{\rm F}^{\,2}\), proving the second bound after analyticity. The statement (5a) is a local dependence estimate for given blocks; it is not a dimension-uniform inverse stability theorem.

## 3. Arbitrary interactions: diagonal-scale equality and a finite threshold

Here let \(d_i>0\) be diagonal slopes, let \(a_i\) be arbitrary real diagonal offsets, and consider the known energy
\[
                      t\sum_i d_i x_i^2 + \sum_i a_i x_i^2 + B_C(x)
                        \qquad (t\text{ large and positive}).
      \tag{6}
\]
The mod-\(q\) labels are the same fixed coordinate labels as before. For a second known triple \((d',a',C')\), distinguish changes to diagonal slopes or offsets from changes to off-diagonal interactions.

**Theorem B.** The normalized residue laws of two triples are equal for every sufficiently large \(t\) iff \(d=d'\), \(a=a'\), and either \(C=C'\) when \(q\ge3\), or \(C,C'\) have equal magnitudes and differ by a vertex switch when \(q=2\). Equality for all \(t\) in any open simultaneous positive-definiteness interval already implies this condition, by analytic continuation along the positive-definite common ray.

Moreover, for common \(d,a\) and rational \(C,C'\), there is an explicit sufficient threshold for the converse at a **single** large \(t\). Let \(b\ge1\) bound the bit length of the absolute numerators and positive denominators of both arrays of interactions, and choose a nonnegative rational \(M\) with
\[
          M\ge \max_i |a_i|+\max_i\sum_{j\ne i}(|c_{ij}|+|c'_{ij}|).
\]
Extend the couplings symmetrically for this expression. Write \(d_*=\min_i d_i\). When
\[
      3(td_*-M-1)\ge n(2M+4)+3+(n+3)M+(n+4)b,                    \tag{7}
\]
the two given laws at that single \(t\) are exactly equal iff the respective \(q\ge3\) or \(q=2\) criterion holds. For rational \(d,a\) this is a rational threshold with polynomial bit complexity. It is not a sample complexity statement; witnessing probability differences may be very small.

### The least-shell comparison

Write \(\Theta_y(t)\) for the unnormalized mass in a residue class. For a vertex set \(S\), let \(y=1_S\), with all labels either \(0\) or \(1\). The vector of smallest coordinate squares in that class has \(x_i^2=1\) for \(i\in S\) and zero elsewhere. At \(q\ge3\) its sign is uniquely positive; at \(q=2\) both signs are allowed independently. Let \(D(S)=\sum_{i\in S} d_i\) and \(a(S)=\sum_{i\in S} a_i\). Taking the leading shell at \(t\to\infty\) gives
\[
 e^{tD(S)}\,\frac{P_y(t)}{P_0(t)}
       =e^{tD(S)}\,\frac{\Theta_y(t)}{\Theta_0(t)}\ \longrightarrow\
 K_C(S)=
 \begin{cases}
  e^{-a(S)-\sum_{e\subseteq S}c_e},&q\ge3,\\
  e^{-a(S)}\displaystyle\sum_{\eta\in\{\pm1\}^{S}}
                           e^{-\sum_{i<j,\ i,j\in S}c_{ij}\eta_i\eta_j},
                         &q=2 .
 \end{cases}                                                       \tag{8}
\]
Here \(P_0(t)\) means the probability of the all-zero label; it is not the base law denoted \(P_0\) in §1. The limit follows directly by dominated summation for sufficiently large \(t\), since the non-minimal vectors have strictly larger diagonal energy and \(\Theta_0(t)\to1\). No separation assumptions on the positive real slopes \(d_i\) are needed; the class \(y\) itself fixes the least shell.

For \(S=\{i\}\) the exponential decay gives \(d_i\), and then the limit gives \(a_i\) (with the fixed multiplicity two at \(q=2\)). In the resulting common \(d,a\) case, \(S=\{i,j\}\) separates \(c_{ij}\) if \(q\ge3\). At \(q=2\) it separates \(|c_{ij}|\), because the spin sum is \(4\cosh c_{ij}\). If all magnitudes agree, take a shortest negative-relative-sign cycle if it exists. Its vertex-induced graph is the cycle with no chords by the argument in §2. On a cycle the spin sum in (8) is
\[
         2^{|S|}\prod_{e\subseteq S}\cosh c_e
                 \left(1+\prod_{e\subseteq S}(-\tanh c_e)\right).
      \tag{9}
\]
Indeed \(e^{-c\eta_i\eta_j}=\cosh c(1-\eta_i\eta_j\tanh c)\); upon expansion only even-degree subgraphs survive, and a simple cycle has only the empty and full even-degree subgraphs. Opposite cycle products here make the two values different. This proves the necessity using (8). Sufficiency is the elementary vertex switch, or equality of all inputs for \(q\ge3\). The precise common admissible set of \(t\) is an open half-line (intersection of positive-definite half-lines for the two positive diagonal slopes), so equality of analytic laws on any nonempty open part extends to large \(t\).

### Uniform finite threshold

The fixed, non-\(t\) part of either energy has absolute value at most \(M\|x\|_2^2\). In the residue class \(1_S\) write \(\Delta=\sum_i(x_i^2-1_{i\in S})\). Each summand is a nonnegative integer and \(\Delta\ge3\) off the least shell, since the smallest possible non-minimal change is \(1\) to \(4\). For \(td_*-M\ge1\), the remainder of \(e^{tD(S)}\Theta_y(t)\) after the least shell is nonnegative and at most
\[
      e^{nM} e^{-3(td_*-M-1)}
                 \sum_{x\text{ in class }y} e^{-\Delta}
          \ \le\ \exp\bigl(n(M+3)-3(td_*-M-1)\bigr) .
      \tag{10}
\]
The product sum in (10) is less than \((3e)^n<e^{3n}\), by the elementary bound \(\sum_{k\in\mathbb Z}e^{-k^2}<3\) and the factor \(e\) for each \(1_{i\in S}\). The same estimate applies to \(\Theta_0(t)-1\). Also the least-shell contribution \(K_C(S)\le2^n e^{nM}\le e^{n(M+1)}\). Since \(\Theta_0(t)\ge1\), the discrepancy between the scaled ratio and its least-shell value is at most
\[
                          2\exp\bigl(n(2M+4)-3(td_*-M-1)\bigr).
      \tag{11}
\]

If a pair of coupling arrays is inequivalent, select one of the witnesses described after (8). Write \(\Gamma=|K_C(S)-K_{C'}(S)|>0\). A nonzero coupling has magnitude at least \(2^{-b}\) and distinct signed or unsigned rationals in the input differ by at least \(2^{-2b}\). For a \(q\ge3\) edge the mean value theorem gives
\(\Gamma\ge e^{-3M}|c_{ij}-c'_{ij}|\).
For a \(q=2\) magnitude difference on an edge, \(\cosh x-\cosh y\ge (x-y)^2/2\) for \(x\ge y\ge0\), so the gap is at least \(2e^{-2M}\bigl||c_{ij}|-|c'_{ij}|\bigr|^2\).
For a negative cycle of length \(k\) use (9) and \(|\sinh x|\ge|x|\) to get
\(\Gamma\ge2^{k+1}e^{-nM}\prod_{e\text{ on the cycle}}|c_e|\).
All cases give the common lower bound \(\Gamma\ge \exp(-(n+3)M-(n+4)b)\). By (7), the sum of the two errors in (11) is then at most \(4e^{-3}\Gamma<\Gamma\). Thus their scaled ratios differ at the same \(t\), which proves non-equality. This concludes Theorem B.

## 4. Prior mechanisms and standing scope

The expansion over even-edge sets in (9) is the classical high-temperature Ising expansion; for a primary treatment of that expansion on weighted graphs see [Cimasoni–Duminil-Copin](https://arxiv.org/abs/1209.0951). The equivalence of vertex switches and positive relative cycles is the usual [Harary balance criterion](https://doi.org/10.1307/mmj/1028989917). The block moment extension uses standard theta sections and Lefschetz very ampleness; see [Mumford, *Abelian Varieties*, p. 163](https://global.oup.com/academic/product/abelian-varieties-9780195605280) for the cube and [Robert, §2.2](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/academic/hdr.pdf) for the level-\(q\) section basis and embedding. These ingredients are not novelty claims.

The [all-metric same-source linear identities](affine-gaussian-universal.md) in this repository keep the underlying source family fixed and vary SPD forms jointly across two given residue readouts. The present result instead compares two *different* normalized source laws, identifying a particular shortest-cycle Taylor order at any fixed diagonal, and proving a nonperturbative certificate when only the diagonal scale is large. The equality criteria have exactly the stated regimes: they do not exclude other coincidences at uncontrolled moderate strengths, arbitrary matrix-valued interactions, special other residue maps, or unrelated diagonal families at a single scale.

## Exact replay

Run `node verify-mod-cycle-visibility.js`. The dependency-free integer checker verifies the negative-cycle cover and chordless witness on 729 signed support graphs; it compares exact normalized Taylor coefficients on 342 residues in 13 finite symmetric-product examples, including first-detection orders 1 through 6 and exact gauge controls. It also evaluates 24192 rational spin terms in 72 cycle least-shell examples. These finite tests check the graph and normalization mechanisms, not the analytic Gaussian tails or theta-section facts.
