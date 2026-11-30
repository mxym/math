# Inverse-polynomial gaps in symmetric binary rank-one families and in partial Clifford records

Let \(A=A^T\) over \(\mathbb F_2\), let \(u_1,\ldots,u_s\) be arbitrary fixed column vectors (possibly dependent or zero), and put
\[
                    A(\xi)=A+\sum_i \xi_i u_i u_i^T .
\]
The independent bits \(\xi_i\) each have both probabilities at least a fixed \(0<\delta\le1/2\). Fix a target nullity \(d\ge1\). If **any** assignment has nullity at least \(d\), then
\[
       \Pr_\xi[\operatorname{nullity} A(\xi)\ge d]\ \ge\ \delta^{2H},
       \qquad H=(2^d-1)\lceil\log_2(s+1)\rceil .
 \tag{1}
\]
For \(d=1,s>0\) the right bound can be strengthened to \(\delta^2\). For \(d\ge2\) one can replace \(H\) by the least \(h\) satisfying \(s(1-1/(2^d-1))^h<1\). In particular the positive tail for each **fixed** nullity cannot be exponentially small in the number of independent bits. This does not assume that the off-diagonal matrix entries are random, or that the perturbation vectors are linearly independent.

As an application, for any fixed number \(k\) of retained qubits, an exactly uniform partial stabilizer record on independent pure equatorial resources is separated, in normalized collision distance, from every nonuniform record by an inverse polynomial. This includes the high-mixing exact one-retained-qubit regime in the [preceding receiver](FactorUniformOneQubit.md), but it applies to every fixed \(k\) and is not a total-variation bound.

## 1. One singular completion makes a whole rank-one fibre dense

First assume \(d=1\). Choose a basis of the span of all the \(u_i\) from the actual list, of size \(r\). By a fixed binary congruence use those selected vectors as standard active coordinate vectors, and condition on every other bit. The resulting family has the block form
\[
                   \begin{pmatrix}B+D & C\\ C^T & E\end{pmatrix},
\]
where \(D\) comprises \(r\) independent biased diagonal variables, and \(C,E\) are fixed **even before** conditioning on the other bits. This is because all the other rank-one vectors also lie in the same active span.

Split \(E\) by congruence into a nondegenerate block and its radical, and eliminate the nondegenerate block. Let \(q\) be the radical dimension and \(t\) the rank of its cross map to the active coordinates. If \(t<q\), there is a common null vector supported on that uncoupled radical and every completion is singular. If \(t=q\), select \(t\) actual active rows with invertible cross map onto the radical. Alongside all radical rows these make an invertible \(2t\)-by-\(2t\) principal block for every diagonal on those active rows: a block of the form \(\left(\begin{smallmatrix}B_0&U\\U^T&0\end{smallmatrix}\right)\) with \(U\) invertible has zero kernel. After exposing those \(t\) diagonal bits, eliminate that block as well. There remain \(r-t\) freely varying diagonal entries of a symmetric matrix, with the original independence and bounds. If \(r=t\), nonsingularity holds for **all** original assignments independent of the conditioning, so this case is excluded by the singular witness. Otherwise the resulting order is positive.

For any positive order of a symmetric binary matrix with independently varying diagonal, each with both probabilities at least \(\delta\), the probability of singularity is at least \(\delta^2\). For order one it is at least \(\delta\). An isolated vertex contributes at least \(\delta\), and otherwise use the [one-entry or edge Schur pivot](FactorTBasisCollision.md): when the diagonal on the first vertex is \(1\), eliminate it; when it is zero, choose any edge from that vertex and eliminate the invertible two-vertex block after exposing the second diagonal. The independent bits on the remainder are shifted by fixed constants only. At order two the first alternative provides the product bound \(\delta^2\); at every larger order both alternatives leave positive smaller order so induction applies. This proves the same lower bound in each conditioned rank-one fibre, and hence in the full family. It is sharp already in order two: the off-diagonal entry is one and the two diagonal bits are one independently with probability \(\delta\). Singularity occurs just when both are one.

## 2. Preserve almost all of a known kernel while exposing fresh bits

For \(d\ge2\), start from one complete assignment having a \(d\)-dimensional kernel subspace, using its bits as the **default** values on positions not yet exposed. The witness is only for the probability proof; it is not provided to the sampling algorithm below.

As long as the revealed prefix supplemented by the still-default bits has nullity at least \(d\), choose any \(d\)-space \(K\) of its kernel. For an unexposed bit \(i\), the functional \(v\mapsto u_i^Tv\) on \(K\) vanishes on at least one hyperplane of \(K\); if it vanishes on all \(K\), every hyperplane works. Consequently some hyperplane \(R\) of \(K\) is annihilated by at least a \(1/(2^d-1)\) fraction of the unexposed perturbation vectors. Choose that set of bits and expose them together. Any new values of these bits preserve \(R\) as a kernel of the full matrix with other values still defaulted. By a basis change taking \(R\) to final zero coordinates, quotient it out. The specified subfamily on the exposed variables is again symmetric with rank-one updates. It has at least one singular completion, the old/default values, since the previous kernel had dimension at least \(d\). By §1, conditional probability at least \(\delta^2\) remains successful after this exposure.

All subset choices depend only on already exposed bits and the fixed default vector, never on the actual values of any unexposed bit. Thus the next exposed bits really are independent with the given biases, even though their *positions* are chosen adaptively. On unsuccessful branches reveal all remaining bits arbitrarily (still with the given law); on successful branches repeat. The unexposed count falls by the factor \(1-1/(2^d-1)\) or faster, giving at most the stated \(H\) steps because \((1-1/t)^t<1/2\) for integers \(t\ge2\). Every execution surviving all exposures is an actual final assignment of nullity at least \(d\). Multiplying the conditional survival bounds proves (1). This argument needs neither an optimal witness nor distinct perturbation vectors.

For fixed \(d,\delta\), Gaussian elimination on polynomially many independent samples therefore detects the existence of a \(d\)-null completion with high probability, with no false positive. This is a randomized test, not a deterministic hitting set. Symmetry is essential to this proof and conclusion: for the nonsymmetric family \(I+\operatorname{diag}(\xi)P\), where \(P\) is the cyclic permutation of \(s\ge2\) coordinates, the determinant over \(\mathbb F_2\) is \(1+\prod_i\xi_i\). The updates are independent row-rank-one directions, but the singularity probability on fair bits is \(2^{-s}\).

## 3. A robust gap for uniform partial Clifford records

Let \(m\) equatorial resources as in the [earlier one-qubit note](FactorUniformOneQubit.md) have squared \(X,Y\) components in \([\delta,1-\delta]\). Measure a commuting Pauli space \(G\) of dimension \(m-k\), leaving \(k\) logical qubits. Define \(D_\xi\) as the product axis space \(z_i=\xi_i x_i\), with biases chosen to match those squared components. Its role here is a **classical auxiliary distribution**, not the Born distribution of the measurement. If \(p_y\) is the complete record law, Parseval gives
\[
                 2^{m-k}\sum_y p_y^2
                         =\mathbb E_\xi |G\cap D_\xi|.
 \tag{2}
\]
Uniformity is equivalent to every such intersection being trivial. We show that if at least one intersection is nontrivial, then
\[
 \Pr_\xi[G\cap D_\xi\ne0]\ \ge\
 \delta^{\,2(2^{k+1}-1)\lceil\log_2(m+\binom{k+1}{2}+1)\rceil}.
 \tag{3}
\]
This, in particular, lower-bounds the left side of (2) minus one, the normalized squared distance of the record from uniform.

Here is the observer augmentation that allows the tail theorem to apply, despite the partial group imposing a *rectangular* rank condition. Let \(U\) be the \(X\)-projection of \(G\), of rank \(r\), with basis matrix \(M\). Let \(K\) be its pure-\(Z\) kernel. Choose \(k\) columns \(W\) to extend \(M\) to a basis of \(K^\perp\). Then \(G\) is specified exactly by
\[
 x=Ma,\qquad M^Tz=B a,\qquad W^Tz=C a
\]
for \(B=B^T\). For \(z=\operatorname{diag}(\xi)Ma\), these last equations become \(A_\xi a=0,\ C_\xi a=0\) with
\[
    A_\xi=B+M^T\operatorname{diag}(\xi)M,\qquad
    C_\xi=C+W^T\operatorname{diag}(\xi)M .
\]
The dimension of the intersection is the dimension of this common kernel. At a nonuniform witness \(\xi_0\), let \(d_0=\dim\ker A_{\xi_0}\ge1\). If \(d_0\ge k+1\), apply (1) to \(A_\xi\) at target \(k+1\); every such kernel has a nonzero vector satisfying the \(k\) side equations. Otherwise \(d_0\le k\), and \(C_{\xi_0}\) has rank at most \(d_0-1\) on this kernel. Select \(j=k-d_0+1\) independent linear combinations \(J\) of the \(k\) observer rows that vanish on the witness kernel.

Now append the \(j\) rows \(J C_\xi\) and their transposes to make a larger **symmetric** matrix whose top block is \(A_\xi\). Append row values \(J W_i^T\) to each original rank-one update vector \(M_i^T\); this generates the desired top and cross blocks and some prescribed lower principal block. Independently allow a further *arbitrary symmetric addition* to that lower block, using at most \(j(j+1)/2\) new fair bits for the rank-one directions \(e_i e_i^T\) and \((e_i+e_l)(e_i+e_l)^T\) on its coordinates. They span the symmetric matrices there. At \(\xi_0\) choose that lower block so that the Schur complement after the nonsingular part of \(A_{\xi_0}\) is zero on the appended coordinates. All \(d_0\) kernel coordinates have zero cross with the appended ones by construction. Thus the augmented matrix has an assignment of nullity \(d_0+j=k+1\).

Conversely any augmented assignment of nullity at least \(k+1\) has a kernel subspace of dimension at least \(k+1-j=d_0\) whose appended coordinates are zero. Its top vectors satisfy \(A_\xi a=0\) and \(J C_\xi a=0\). The remaining observer constraints have rank at most \(k-j=d_0-1\) on that subspace. Hence at least one nonzero top vector satisfies **all** the original equations, giving \(G\cap D_\xi\ne0\). Applying (1) at target \(k+1\) and forgetting the fair extra bits proves (3). The observer matrix is chosen using a witness only in the proof; to test nonuniformity one simply samples the original axis assignments and solves the binary system. For fixed \(k\), bounded biases make this a one-sided randomized polynomial time test; for \(k=1\) the [exact path classification](FactorUniformOneQubit.md) also gives a deterministic test.

Clean ancillas are handled exactly as in that note. Labels flipping a clean bit vanish; within their kernel, any \(s_0>0\) independent clean-only \(Z\) labels multiply the collision factor by \(2^{s_0}\), giving an immediate gap. Otherwise the projection of the kernel to the resource labels is injective and isotropic of codimension at most \(k\), so the same bound applies. The conclusion compares exact and near uniformity in **collision norm**, not total variation, not a bound on one exceptional record, and not a deterministic simulation of arbitrary adaptive BQP. In particular it does not assert that the exponent in (3) is practical or stays small for unbounded \(k\).

Standard graph Schur pivots and the path rank law are discussed in the [previous collision note](FactorTBasisCollision.md), which also cites the original [interlace polynomial work](https://doi.org/10.1016/j.laa.2003.06.010) and [the binary path rank census](https://arxiv.org/abs/2509.10332). This is a different anti-concentration setting from [iid finite-field singularity](https://arxiv.org/abs/1012.2372): the deterministic symmetric base and every rank-one direction here may be adversarially chosen. The finite checker, \(\texttt{python3 verify_factor_symmetric_rank_tail.py}\), replays exact small rank-one fibres and adaptive exposures, observer augmentations including nonzero original observer rank on the witness kernel, and the nonsymmetric counterexample.
