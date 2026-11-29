# Constructive quadratic slicing of cubic quantum path pairs

This gives a deterministic positive simulation criterion for the ordinary bounded-error circuit decision task, including the fixed dyadic noise version in [the cubic fault-mask bridge](FactorCubicFaultMasks.md). The new parameter is the codimension of a large **quadratic slice in the doubled, output-matched path space**. It need not come from coordinate variables or a supplied planted distribution.

**Theorem.** Consider an explicit circuit with all-zero input, gates \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\), a single final \(Z\), and possibly independent phase flips after Hadamards with dyadic probabilities of a fixed maximum binary denominator. Construct the output-matched path space \(M\) and its alternating cubic tensor \(T\) as in §1. Then:

* A supplied subspace \(W\le M\) of codimension \(s\), with \(T|_{W^3}=0\), yields deterministic additive simulation in \(2^{O(s)}\operatorname{poly}(N,1/\varepsilon)\) bit time, where \(N\) is the explicit circuit description length. The noiseless expectation is exact in \(2^{O(s)}\operatorname{poly}(N)\).
* Given only a promise that such a subspace exists of codimension at most \(r\), a deterministic \(2^{O(r)}\operatorname{poly}(N)\) algorithm finds a certified one of codimension at most \(r(r+1)\). This gives exact noiseless and deterministic additive noisy simulation with \(2^{O(r^2)}\) parameter overhead, without a supplied subspace.

The unrestricted estimation problem is not solved: there is no logarithmic bound on the relevant hidden codimension for arbitrary BQP known here. In particular, supplied \(s=O(\log N)\) or hidden \(r=O(\sqrt{\log N})\) are sufficient, not inferred from bounded error, physical gate locality, or the mere polynomial circuit size. The result concerns a specified decision observable, not full output sampling.

## 1. Keep the doubled difference before taking its cubic tensor

Let \(h\) be the number of Hadamards. For \(x\in\mathbb F_2^h\) label each path by its chosen bits at those gates. As in the path-polynomial encoding, the final label is \(b+Lx\), the sign is \((-1)^{F(x)}\) with \(\deg F\le3\), and the diagonal readout on this path is \((-1)^{\ell(x)}\). An inserted \(Z\) mask \(z\in\mathbb F_2^h\) contributes \((-1)^{z\cdot x}\). The observable matrix element is therefore
\[
    g(z)=2^{-h}\sum_{(x,y)\in M}
       (-1)^{P(x,y)+z\cdot(x+y)},\qquad
    M=\{(x,y):Lx=Ly\},\quad P(x,y)=F(x)+F(y)+\ell(x).
\]
Restrict the actual Boolean polynomial \(P\) to coordinates of the linear space \(M\). Define \(T(u,v,w)=D_uD_vD_wP(0)\) there, using binary additive differences. It is trilinear and alternating: for a cubic monomial on three distinct variables the top derivative is its six multilinear permutations, and all lower-degree terms vanish. This tensor characterizes the top cubic part under any affine coordinate system. For any linear \(W\le M\), its vanishing on \(W^3\) is equivalent to degree at most two on **every** affine translate of \(W\). Indeed, evaluate third differences on each triple of basis vectors of \(W\); those are exactly the coefficients of the cubic multilinear monomials on each translate.

One can remove all cubic pieces of \(F\) depending only on the final label \(b+Lx\) with no change to \(P\), even if the separate single-path tensor has large rank. Thus it matters to form the matched pair space **before** measuring this parameter. A null subspace for the single-path tensor also gives a joint one by intersecting the two copies with \(M\), at at most twice the codimension, but is not necessary.

## 2. A normalization bound for arbitrary joint slices

Suppose \(W=\ker B\) inside \(M\), with \(B:M\to\mathbb F_2^s\) surjective. Extend each row to \(\mathbb F_2^{2h}\) by binary linear algebra so that \(B(x,y)=B_xx+B_yy\) on \(M\). The contribution of \(B(x,y)=a\) to \(g(z)\) uses the same normalization \(2^{-h}\), and need **not** factor as a constraint on each history separately.

Nevertheless the magnitude of this contribution is at most one for every \(a,z\). Expand its indicator as
\[
        2^{-s}\sum_{\lambda\in\mathbb F_2^s}
                     (-1)^{\lambda\cdot(B_xx+B_yy+a)}.
\]
For fixed \(\lambda\), the unnormalized sum over \(M\) with the original \(2^{-h}\) factor is a matrix element of the same single \(Z\) between two true unit vectors from the original circuit. Their inserted masks are \(z+B_x^{\mathsf T}\lambda\) and \(z+B_y^{\mathsf T}\lambda\), respectively. The extra constant sign for \(a\) does not affect magnitude. Therefore the average has magnitude at most one. This argument is an exact identity on the full circuit, not an assumption that arbitrary input cubic polynomials have normalized output states.

## 3. Exact quadratic evaluation inside a slice

On an affine slice \(B=a\), the part \(P\) has degree at most two in the free coordinates; the fault contribution is affine in those coordinates with linear coefficients in \(z\). Summing over the free coordinates by fixed quadratic elimination yields
\[
             \kappa\,{\bf1}_{Ez=e}\,(-1)^{q(z)}
\]
where \(\kappa\ge0\) is a dyadic scalar, \(Ez=e\) is an affine binary condition, and \(q\) is a Boolean quadratic. All are obtained in deterministic polynomial time. To see why the elimination order need not depend on \(z\), select a cross term \(u_i u_j\). Average that pair in \(u_i u_j+u_iA+u_jB+C\), producing \(2^{-1}(-1)^{AB+C}\); \(A,B\) are affine in remaining free variables and \(z\). The coefficients of quadratic terms involving two free variables stay independent of \(z\). Repeat, and the remaining linear coefficients in free variables must vanish, producing \(Ez=e\); the constant phase is quadratic in \(z\). The normalization is this computed Gaussian factor times \(2^{\dim W-h}\). If the feasible set in \(z\) is empty, the slice is identically zero. Otherwise §2 shows the computed \(\kappa\) is at most one. All powers involved have polynomial bit lengths.

In the noiseless circuit take \(z=0\) and add the \(2^s\) exact values. For noisy circuits, each fault bit \(z_i\) is a truth function of at most \(b_0\) independent fair bits, where \(b_0\) is the fixed dyadic denominator bound. Expand the affine indicator as an average of linear signs. After composing all \(z_i\)'s with their truth functions, its product with the phase is a convex combination of polynomial signs of degree at most \(2b_0\), multiplied by \(\kappa\le1\). By [Viola's low-degree generator](https://www.cs.columbia.edu/~viola/papers/d.pdf), enumerating all seeds of length \(O_{b_0}(\log N+\log(2^s/\varepsilon))\) estimates this expectation with additive error \(\varepsilon/2^s\). The averaging over affine-indicator signs is only an analysis device, not an additional exponential computation: for each seed evaluate the indicator and phase directly. Adding the \(2^s\) slices proves the first claim. The fixed denominator hypothesis is used here; it is not an approximation assertion for arbitrary input-specified noise rates.

## 4. Constructing a slice without the hidden subspace

This step is purely algebraic for an alternating trilinear form on \(\mathbb F_2^m\). Let \(W_0\) be an unknown subspace of codimension at most \(r\) with \(T|_{W_0^3}=0\). Maintain a subspace \(V\), initially the full space. For analysis only, write
\[
   R=\{x\in V:T(x,V,V)=0\},\qquad C=(W_0\cap V)+R,\qquad
   c=\dim V-\dim C.
\]
One has \(T|_{C^3}=0\), \(R\subseteq C\), and initially \(c\le r\).

If \(T|_{V^3}\ne0\), a nonzero alternating contraction \(Q_v=T(v,\cdot,\cdot)|_V\) of rank at most \(2c\) can be found without knowing \(C\). If \(C\ne R\), its nonradical points contain an affine flat of codimension \(c+1\) in \(V\) (fix a linear functional on \(C\) vanishing on \(R\) to one). For each point there, \(Q_v\) vanishes on \(C\times C\), so its rank is at most \(2c\) by the block form with the \(C\times C\) block zero. An explicit \(2^{-r-2}\)-bias sample space in binary coordinates of \(V\) hits every such affine flat: the indicator is an average of characters, so discrepancy is at most the bias, less than the flat's uniform density. Use, for instance, the finite-field two-parameter construction from [the stabilizer frontier note](FactorRandomStabilizerFrontier.md), which enumerates \(2^{O(r)}\operatorname{poly}(m)\) points. If \(C=R\), all contractions factor through \(V/R\) of dimension \(c\); a basis direction with nonzero contraction suffices. Thus evaluate ranks on the explicit sample points and basis and select any nonzero contraction of rank at most \(2(r-j)\) after \(j\) previous cuts.

Replace \(V\) by \(V'=\operatorname{rad}Q_v\), losing \(\operatorname{rank}Q_v\) dimensions. This strictly decreases \(c\) even when the chosen \(v\) was not in the hidden null space:

* Old \(R\) lies in \(V'\) and in the new tensor radical \(R'\). The new \(C'\) therefore contains \(C\cap V'\).
* If \(v\notin C\), alternation puts \(v\in V'\), and \(Q_v\) vanishes on \(V'\times V'\), so \(v\in R'\). Its nonzero class modulo \(C\cap V'\) is newly killed. The quotient dimension drops by at least one.
* If \(v\in C\), the nonzero row space of \(Q_v\) meets \(C^\perp\subset V^*\): if any row of a vector in \(C\) is nonzero it annihilates \(C\); otherwise every row annihilates \(C\). The radical cut imposes that nonzero functional within \(C^\perp\), so the image of \(V'\) in \(V/C\) has strictly smaller dimension.

If \(c=0\), the restriction vanishes. Hence the process stops in at most \(r\) cuts with total dimension loss at most \(2(r+(r-1)+\cdots+1)=r(r+1)\). All testing of the zero tensor, construction of the sample set and multiplication of the bases are polynomial beyond \(2^{O(r)}\). Off promise one can report failure if it finds no direction within the stated rank budget or does not reach a zero tensor within \(r\) cuts; whenever it finishes a null space is explicitly verified. This proves the second claim.

For context, an ordinary trilinear partition-rank upper bound \(r\) gives a hidden null space of codimension at most \(r\): each term has a linear factor in one of the three modes, and one intersects the kernels of all those factors in the common ambient space. Thus the linear comparison of trilinear analytic and partition rank also supplies a sufficient hidden rank parameter. It does not establish that the relevant circuit tensor is low rank.

## Sources and scope

[Montanaro](https://arxiv.org/abs/1607.08473) is the path-polynomial starting point. [Verifiable quantum advantage based on polynomials with planted structures](https://arxiv.org/abs/2609.39918) treats exact maximum independent-space complexity, planted recovery for a random distribution, and the use of a supplied independent space for amplitude evaluation. The deterministic search above is a worst-case **codimension approximation** on an explicit tensor, not exact maximization and not use of a planted assumption. Its algorithmic simulator uses arbitrary joint slices of the **output-matched** histories and bounds their noisy pointwise cross terms by the unitary character expansion. [Lampert](https://arxiv.org/abs/2404.19704) proves the linear trilinear rank comparison; see also [Chen–Ye](https://arxiv.org/abs/2611.30721) for the general tensor statement. No rank equivalence is used as a search oracle.

[Exact finite replay](verify_factor_joint_cubic_slices.py) independently checks radical progress, including contractions from outside the hidden projected slice, and compares signed path enumeration against symbolic joint-slice Gauss evaluation. It is not a numerical test of the general simulation claim.

The direct next step toward P=BQP is to prove a sufficiently small **constructible matched-path cubic parameter after permitted rewriting** for arbitrary bounded-error computations, or to sum the slices without enumerating them. Neither step is supplied here.
