# Deterministic transition probabilities for arbitrary four-mode block products under Gaussian evolution

**Theorem.** For every fixed additive tolerance \(\eta>0\), there is a uniform deterministic polynomial-bit-time estimator of
\[
    P=\left|\left\langle D\middle|U\middle|C\right\rangle\right|^2,\qquad
    |C\rangle=\bigotimes_{j=1}^k|\psi_j\rangle,\quad
    |D\rangle=\bigotimes_{j=1}^k|\phi_j\rangle ,
\]
where each local state is an arbitrary normalized **even** four-mode pure state and \(U\) is any even fermionic Gaussian unitary, including active pairing. The number of blocks is arbitrary, and local magic strengths on **both** endpoints may depend on the input, vanish, or be arbitrarily small. The input can be an exact rational orthogonal Majorana action, or an effectively approximable polynomial-size Gaussian rotation list, with efficiently computable local amplitudes. Only the probability or overlap magnitude is claimed, not the complex amplitude with a specified global circuit phase. The polynomial exponent and constants may depend on the required fixed accuracy.

The proof removes the connected-pair regularity premise of [the midpoint Wick estimate](FactorMidpointWickRegularTransitions.md) in this four-mode setting. A distinguished 12-dimensional quartet-response subspace supplies an occupation-**weighted** inverse, even for active evolution. The distant part of the relative passive motion is then evaluated with weighted moment bounds rather than an unweighted Frobenius estimate. This is one specified rank-one projector probability, not a simulator for number correlators, sampling, adaptive magic injection, or general BQP.

## 1. Canonical blocks and the overlap discrepancy

The local canonical form is
\[
    |\psi\rangle=\alpha|0000\rangle+\beta|1111\rangle,\qquad
    p=|\beta|^2\le 1/2,\quad
    g=2|\alpha\beta|,\quad z=1-2p .
\]
Indeed rotate a nonzero maximizing even Gaussian-overlap state to vacuum (even Fock words already give a nonzero maximum). Stationarity against all complex two-particle Gaussian tangent directions forces all weight-two coefficients to vanish. The remaining two components can be ordered by an even four-mode particle-hole transformation and their relative phase adjusted by a local Gaussian number rotation. This existence argument yields an effective constant-dimensional reduction without finding a maximizing state by iterative optimization. Enumerate rational Gaussian Givens/angle nets and normalized rational two-word coefficients at inverse-polynomial mesh in the fixed dimension. Test local spinor fidelities against the supplied amplitudes and select a fit to norm error \(O(\eta/k)\) up to phase. A point of this accuracy exists by the canonical form. The fits can have \(p\le1/2\) exactly. Their errors telescope across the endpoints, and the fitted local Gaussian factors are absorbed in \(U\) as rational Majorana rotations. Thus it suffices to treat the exact rational Majorana action \(R\) and exact rational-complex canonical factors, with spare error. Finite Gaussian gates may first be rationally rounded; the usual small relative spin logarithm bound loses only a polynomial factor in the one-particle error, as in the [long-cat algorithm](FactorLongCatDeterministicTransitions.md).

Let \(\Gamma\) be the Majorana two-form and \(T\) the connected quartet (raw quartets minus the Pfaffians of \(\Gamma\)) in the conventions of the midpoint proof. In canonical coordinates \(\Gamma_C=\bigoplus_j z_j J_j\) and \(\Gamma_D=\bigoplus_i z'_i J_i\), with \(J_j\) the vacuum complex structure. The quartet \(T\) is supported within the local blocks. The midpoint witnesses already give, for every fixed positive acceptance scale \(\epsilon\), bounds depending only on \(\epsilon\) for the two discrepancies
\[
       \Delta_2=\|R\Gamma_C R^T-\Gamma_D\|_F,\qquad
       \Delta_4=\|(\wedge^4 R)T_C-T_D\|_2
\tag{1}
\]
whenever \(P\ge\epsilon\). Use this as a deterministic cutoff: return zero if either exceeds a fixed rational threshold chosen with slack. The two tensors can be computed by degree-two and degree-four minors of rational matrices, hence polynomially in the input size. The remainder of the proof works with \(\Delta_2,\Delta_4\) bounded constants, regardless of whether the actual overlap is large.

## 2. Weak-magic pair response and weighted block matching

For an eight-Majorana block with complex structure \(J\), let
\[
   P_-=\tfrac12(I-\wedge^2 J)
\]
on its 28-dimensional real pair space. This projector has rank 12. Its complexification is \(\Lambda^{2,0}\oplus\Lambda^{0,2}\), the \(-1\) eigenspace of multiplication of the two complex-structure eigenvalues. For a four-form \(T\) write \(Q_T(I,L)=T_{I,L}\) in increasing pair bases, extended alternately. Thus \(\|Q_T\|_F^2=6\|T\|_2^2\), and pair matrices transport by conjugation under \(\wedge^2 R\).

For a canonical cat with \(g=2|\alpha\beta|\),
\[
      Q_T^2\succeq g^2 P_- .
\tag{2}
\]
Here the spectral power is \(g^2\), not \(g^4\). To verify it, first make the cat coefficients real and nonnegative by a number rotation, which commutes with \(J\). The connected quartet decomposes as \(g\,T_{\rm vol}+g^2 T_{\rm diag}\). The term \(T_{\rm vol}\) is the real component of the degree-four holomorphic volume (off-diagonal matrix elements between vacant and full); its pair matrix kills the \((1,1)\) space and maps \(P_-\) to itself, because the volume has only \((4,0)\) and \((0,4)\) types. The diagonal term is the complete-mode-pair four-form, a multiple of \(J\wedge J\) and invariant under unitary changes of modes. Its pair action preserves \(P_-\), for instance by the central phase under which the real anti-complex forms and invariant \((1,1)\) forms have distinct characters.

More explicitly, use the seven signed four-vertex pair classes of the equal cat derived in [the paired-magic proof](FactorFourModePairedMagicTransitions.md). All signs can be switched to uniform edge signs in each class. One class is the four complete-mode pairs and belongs to the \((1,1)\) space. In each of the other six classes the diagonal term is the signed perfect matching of the two same-mode-set pair choices, so has norm 1 there; the volume term is the remaining signed complete bipartite \(K_{2,2}\), singular values \(2,2,0,0\). Thus the volume term has 12 nonzero singular values 2, all on \(P_-\), and the diagonal term has norm at most 1 on \(P_-\). This gives minimum singular value at least \(2g-g^2\ge g\) on \(P_-\) and proves (2) by the invariant split. The result also holds for the original phases, because changing them by a number rotation conjugates the matrix and leaves \(P_-\) unchanged.

We next show that splitting an eight-dimensional real block among many coordinate blocks loses an amount proportional to the split mass even when only this smaller anti-complex pair space is observed. Fix a source block. Pull each target coordinate projector back under its isometric \(R\) image and restrict to the source to get \(B_i=R_j^T P_i R_j\), so \(0\preceq B_i\preceq I\) and \(\sum_i B_i=I\). Write \(w_i=\operatorname{Tr}B_i/8\). The pair mass recovered in target block \(i\) is \(\operatorname{Tr}(P_-\wedge^2 B_i)\). There are two useful bounds:
\[
 \operatorname{Tr}(P_-\wedge^2 B_i)\le16 w_i^2,\qquad
 12-\operatorname{Tr}(P_-\wedge^2 B_i)\ge12(1-w_i).
\tag{3}
\]
For the first, \(\operatorname{Tr}\wedge^2(JB_i)\ge0\) follows from \(\operatorname{Tr}JB_i=0\) and \(\operatorname{Tr}((JB_i)^2)\le0\) by cyclically using the skew matrix \(B_i^{1/2}JB_i^{1/2}\). Therefore \(\operatorname{Tr}(P_-\wedge^2 B_i)\le\frac12\operatorname{Tr}(\wedge^2 B_i)\le(\operatorname{Tr}B_i)^2/4\). For the second, \(I-\wedge^2 B_i\succeq\frac12(I-B_i)^{[2]}\), by comparing their eigenvalues in a \(B_i\) eigenbasis. Here \(C^{[2]}\) is the restriction of \(C\otimes I+I\otimes C\) to the exterior pair space. The marginal functional \(\operatorname{Tr}(P_- C^{[2]})=3\operatorname{Tr}C\): the unitary group preserving \(J\) is transitive on the real unit sphere, so its invariant functional takes the same value on all real rank-one unit projectors, and one evaluates the factor on \(C=I\). This proves (3).

Let \(M=\max_i w_i\). If \(M\le1/2\), total recovered mass is at most \(16\sum_i w_i^2\le8\), giving loss at least 4. Otherwise put \(t=1-M<1/2\). The maximal block loses at least \(12t\) and the other blocks recover at most \(16t^2\), giving loss at least \(4t\). In both cases
\[
 12-\sum_i\operatorname{Tr}(P_-\wedge^2 B_i)\ \ge\ 4(1-M).
\tag{4}
\]
The weight matrices for all blocks are \(w_{ij}=\|P_i R P_j\|_F^2/8\), doubly stochastic. The output quartet pair matrix is supported within target-block pairs. Applying the projection away from all such pairs to the transported source matrix, and summing (2), (4) over source blocks, gives
\[
 6\Delta_4^2\ \ge\ 4\sum_j g_j^2(1-\max_i w_{ij}).
\]
Apply the reverse direction to \(R^T\) for the analogous output-endpoint bound. Because \(g_j^2=4p_j(1-p_j)\ge2p_j\), we have proved
\[
   \sum_j p_j(1-\max_i w_{ij})=O(1),\qquad
   \sum_i p'_i(1-\max_j w_{ij})=O(1).
\tag{5}
\]
The constants depend only on the cutoff, not on the least nonzero \(p_j\).

## 3. Separate weighted passive motion from a bounded active remainder

Match entries \(w_{ij}>1/2\); these form a partial matching. Complete it by arbitrary whole-block pairing on the remaining sets, using coordinate permutations there. Accrued occupation weight on **unmatched** blocks (those paired only in this completion) is \(O(1)\) on each side by (5). Call a matched pair heavy if either of its two probabilities is at least \(1/4\). Assign weight 1 at both positions of every such pair. Also assign weight 1 to the unmatched pairs with either probability at least \(1/4\); there are only \(O(1)\) of these. The remaining pairs are weak. Assign their actual occupation \(p_j\) on the input and \(p'_i\) on the output as their respective weights. These conventions define two nonnegative block weight matrices with weights at most one, and total unmatched weight \(O(1)\) on both sides.

For an eight-by-eight matrix \(B=P_i R P_j\) split it into complex-linear \(B^+\) and anti-complex \(B^-\) relative to the two standard \(J\)'s. They are Frobenius orthogonal, both contractions because the projections average two matrices of the same operator norm. For weak-to-weak endpoint blocks the corresponding block of \(R\Gamma_C-\Gamma_D R\) is
\[
  (z_j-z'_i)B^+J_j+(z_j+z'_i)B^-J_j .
\]
Since both \(z\)'s exceed \(1/2\), the sum of squared anti-complex norms over all such pairs of rows and columns is at most \(\Delta_2^2\).

Define an orthogonal block normalizer \(R_0\) as follows. On every heavy matched pair use a full real orthogonal polar factor of \(B\), permitting either orientation. On weak matched pairs use the full complex unitary polar factor of \(B^+\). Choose arbitrary kernel completions. On unmatched pairs keep the indicated coordinate permutation. If the total determinant is \(-1\), flip one column in an odd heavy block; an odd block exists for a negative determinant of the assembly because all other parts are passive. This costs a bounded distance affecting only one block. For implementation choose rational fixed-dimensional Givens nets of mesh \(O(N^{-4})\), with \(N=4k\), and choose the nearest point in each relevant compact group before this same determinant correction. These choices approach the optimal \(O(8)\) or \(U(4)\) squared block error to \(O(N^{-4})\), independently of conditioning.

Let \(S=R_0^T R\), with paired targets relabeled to input positions. There are three consequences.

* The sum of the **unweighted** column and row squared errors \(\|(S-I)P_j\|_F^2\), \(\|P_i(S-I)\|_F^2\) on heavy positions is \(O(1)\). For a matched pair the off-block mass is \(8(1-w_{ij})\) in either direction. The full real polar costs no more squared diagonal error than that mass via \((1-\sigma)^2\le1-\sigma^2\). Their unweighted sum on heavy matched pairs is bounded because at least one probability in each is at least \(1/4\) and (5) bounds both weighted sides. Heavy unmatched count and the orientation correction are bounded.
* For all positions, the foregoing row and column sums using the respective endpoint weights are \(O(1)\). On weak matched pairs the diagonal squared cost is at most
\[
     \|B^-\|_F^2+8-\|B^+\|_F^2
        =8(1-w_{ij})+2\|B^-\|_F^2 .
\]
The weighted off-block masses are bounded by (5), the anti-complex masses by the covariance discrepancy, and weak unmatched weights sum to \(O(1)\).
* The total anti-complex component \(S^-\) is \(O(1)\) in Frobenius norm. In weak-to-weak submatrices the left factors of \(R_0^T\) are compatible unitary maps, so the previous covariance bound applies. Wherever a row or column is heavy, anti-complex projection of the identity vanishes and the bounded unweighted row and column errors give this claim.

After pulling back the target by the even lift of \(R_0\), denote it by \(D_0\). Weak factors are still vacuum-dominant cats and heavy factors are arbitrary states of fixed local parity. Odd individual parities are possible: the whole lift is even but pairs of odd local orthogonal factors are permitted. Using local Clifford/Pin lifts ordered by blocks, any parity prefixes act as known scalars on product inputs of definite local parities (or as local parity factors for inserted words). Thus the tensor product description of \(D_0\), up to one common phase, is explicit in fixed dimension per block. No local non-Gaussian operation has been added to the dynamics.

The complex-linear component of \(S\) corresponds to a complex matrix \(A\) on \(N\) modes, with operator norm at most 1 and \(N-\|A\|_F^2=\|S^-\|_F^2/2=O(1)\). Its full unitary polar \(V\) satisfies
\[
       \|V-A\|_1=\sum_a (1-\sigma_a(A))
           \le N-\|A\|_F^2=O(1),
\tag{6}
\]
where \(\|\cdot\|_1\) is the matrix trace norm. As a real passive transformation \(S_{\mathrm p}\), it is at bounded Frobenius distance from \(S\). The global polar can be rounded to an exactly rational-complex unitary within \(O(N^{-2})\) of its full exact factor in Frobenius norm, preserving (6) with an additional bounded error. An explicit bit construction is given below. Use this rational version in what follows.

For \(h=\arg(V)\), the Hermitian angle logarithm with eigenangles in \((-\pi,\pi]\), and \(H_{\mathrm p}=d\Gamma(h)\), we obtain on each endpoint \(C,D_0\)
\[
    \|h\|_{\rm op}\le\pi,\qquad
    \sum_j \rho_j\|hP_j\|_F^2=O(1),\qquad
    |\langle H_{\mathrm p}\rangle|=O(1),
\tag{7}
\]
with the respective weights denoted by \(\rho_j\). The first two follow from the weighted column and row bounds for \(S-I\), its bounded Frobenius perturbation to \(S_{\mathrm p}\), and the eigenangle-to-chord inequality. Since \(V-I\) is normal, the weighted row norm equals the weighted column norm for the relocated target weights. For the mean let \(D_\psi\) be the one-particle physical density matrix of either product, with \(0\preceq D_\psi\preceq\operatorname{diag}(\rho_j I_4)\). It is block diagonal by fixed parity; it is a scalar occupation \(p_j\) at weak sites. The mean is \(\operatorname{Tr}(D_\psi h)\). The scalar relation \(|\theta-\sin\theta|\le C|e^{i\theta}-1|^2\) reduces its estimate to \(|\operatorname{Tr}(D_\psi\operatorname{Im}V)|\) plus the bounded weighted square cost. By (6) replace \(V\) by \(A\) at error \(O(1)\). On matched sites the complex-linear part of \(S_{jj}\) is Hermitian for exact local polar (a real symmetric matrix on heavy sites, explicitly positive complex-linear part on weak sites). For the rational net this remains true up to a total \(O(1)\) norm defect. Indeed with a polar form \(B=U_*D_*\) of the optimized block, or of \(B^+\) at a weak match, the rounded local adjoint yields \(W D_*\) for unitary/orthogonal \(W\); its deviation from \(D_*\) obeys
\[
 \|(W-I)D_*\|_F^2\le2\bigl(\operatorname{Tr}D_*-\operatorname{Re}\operatorname{Tr}W D_*\bigr)
       =O(N^{-4}) .
\]
This uses \(0\le D_*\le I\) and the squared near-optimum. Complex-linear projection respects transpose, and the single orientation correction costs a constant. The remaining unmatched total \(\sum \rho_j\) is bounded; its contribution is therefore bounded too. This completes (7). In particular it bounds the **uncentered** passive means; an energy-variance bound alone would not do so.

Finally \(S_{\mathrm a}=S_{\mathrm p}^{-1}S\) is even and has bounded Frobenius distance from the identity. The real branch split of [the long-cat proof](FactorLongCatDeterministicTransitions.md) writes its lift, up to phase, as
\[
        F e^{iH_{\mathrm a}}
\]
where \(F\) is a product of a fixed number of unit linear Majoranas and \(H_{\mathrm a}\) is a Majorana quadratic with bounded coefficient Frobenius norm. That proof also gives an exponential spectral bound on \(H_{\mathrm a}-\langle H_{\mathrm a}\rangle_C\) on \(C\), using only fixed-size local parity products. The active mean difference on \(C,D_0\) is bounded. To see this, \(\|\Gamma_{SC}-\Gamma_{D_0}\|_F=\Delta_2\); also
\[
 \|S\Gamma_C S^T-\Gamma_C\|_F
 \le O(\|S-S_{\mathrm p}\|_F)
       +O\bigl(\|(V-I)P_{\mathrm{occ},C}^{1/2}\|_F\bigr)
 =O(1).
\tag{8}
\]
Here \(P_{\mathrm{occ},C}\) is the diagonal physical occupation of the canonical source, \(\Gamma_C=J(I-2P_{\mathrm{occ},C})\) in real representation; \(S_{\mathrm p}\) preserves \(J\), and the covariance change is bounded by twice the weighted operator difference in (8), up to the fixed real/complex conversion. Thus \(\|\Gamma_C-\Gamma_{D_0}\|_F=O(1)\), which bounds the expectation difference of \(H_{\mathrm a}\) by Cauchy–Schwarz. This step avoids an erroneous dimension-dependent bound on the individual active means.

## 4. Sector estimates needed for the two remainders

We spell out the extensions of the weighted excitation argument in [the passive weak-cat proof](FactorPassiveWeakCatTransitions.md) which are needed here.

For a product of definite-local-parity states, the excitation supports are defined using the complement of each local reference ray; fermionic excitations which change the **relative** local parity count as odd defects. If a reference at block \(j\) has physical parity \(e_j=\pm1\), replace its prefix parity by \(e_j\Pi_j\), which is \(+1\) on the reference. The resulting fixed signs on physical Majoranas/creation operators are absorbed by conjugating one-particle coefficients by a diagonal sign matrix. This does not change either their operator norms or weighted squared norms. The relative-odd defects then have exactly the usual Jordan–Wigner signs. This handles odd target local factors without assuming their creation/annihilation vectors have the cat form.

**Weighted passive centered moments.** For \(H=d\Gamma(h)\), suppose each reference is either a vacuum-dominant cat at weight \(\rho_j=p_j\), or an arbitrary definite-parity four-mode state at weight 1. Then the centered spectral exponential moment is bounded whenever \(\|h\|_{\rm op}\) and \(B=\sum_j\rho_j\|hP_j\|_F^2\) are bounded. In detail, all the same sector bounds as the passive proof hold, with fixed constant slack:
- The block annihilation map \(v\mapsto\sum_a v_a a_a|\psi_j\rangle\) has norm at most \(\sqrt{\rho_j}\), and the local creation map is a contraction. At a weak cat these are the one-hole and one-particle families; in general the CAR bound \(\|a(v)\|\le\|v\|\) proves the two contractions. For \(+2\) transfers the two hop directions need not be orthogonal in general, but the squared norm is bounded by twice the sum of their squared bounds. For fixed input excitation support the squared sum is at most \(2B\); at most \(\binom{m+2}2\) preimages for an output support give \(O(m+1)\sqrt B\).
- For \(+1\), the same Hilbert-space vector-array multiplication by \(h\) (or \(h^T\)) bounds the cross part on fixed input support by \(O(\sqrt m)\|h\|_{\rm op}\); it needs only the two target-map contractions. The onsite creation vectors have square sum \(O(B)\): for a weak cat use \(\sqrt{p_j(1-p_j)}|\operatorname{Tr}h_{jj}|\); for an arbitrary factor use \(\|d\Gamma(h_{jj})\|\le 4\|h_{jj}\|_{\rm op}\) at weight 1. The \(\sqrt{m+1}\) preimage factor again gives a linear bound.
- Unchanged support restricts to the already excited modes after canceling reference means. For the remaining same-size transfers (swaps), fix the untouched relative-even spectators. Number-preserving odd-defect swaps are the compression of the defect second quantization of \(U_+h_{\rm off}U_+^\dagger-U_-h_{\rm off}^T U_-^\dagger\) to at most one defect per block, with \(U_\pm\) the above local maps. This uses only the CAR sign on different blocks and the relative parity convention, not their orthogonality. The coefficient norm is at most \(4\|h\|_{\rm op}\), so the operator norm on \(m\) defects is \(O(m)\|h\|_{\rm op}\).

Adjoints give the negative transfers. Consequently each centered transfer has norm at most \(C(m+1)(\|h\|_{\rm op}+\sqrt B)\). The same factorial iteration used in the passive proof gives a fixed positive exponential moment. By (7) both the centered and uncentered passive spectral moments are uniformly bounded in this algorithm.

**Unweighted active action on a fixed excitation sector.** We also need a bound on an active quadratic when its input has finitely many reference defects, not just on the reference itself. Let \(L\) be any Hermitian Majorana quadratic with coefficient matrix \(\kappa\) and let \(P_{\le m}\) project onto at most \(m\) excitations relative to any product of definite-local-parity four-mode states. Then
\[
       \|(L-\langle L\rangle)P_{\le m}\|
                  \le C_4(m+1)\|\kappa\|_F .
\tag{9}
\]
Here is a direct verification. For \(+2\) from fixed support, Cauchy–Schwarz in the at most \(8^2\) coefficients incident on any pair bounds the squared norm summed over created pairs by \(C_4\|\kappa\|_F^2\). The at most \(\binom{m+2}2\) predecessors give a linear factor. For \(+1\), the onsite terms obey a square-sum bound of that order, and, for fixed support, the sum over a newly touched block can include at most \(m\) previously excited blocks. Cauchy–Schwarz over them and the within-block indices bounds the squared sum by \(C_4(m+1)\|\kappa\|_F^2\). The number of predecessors is at most \(m+1\), giving the linear bound again. For unchanged support the centered reference scalars outside the support cancel; Cauchy–Schwarz on the \(O(m^2)\) active local-pair indices gives \(O(m)\|\kappa\|_F\). For swaps between unequal supports of the same size, each Majorana's reference-to-defect map is \(|u_{i,a}\rangle=c_{i,a}|\psi_i\rangle\) on the relative-odd space (local operator without its prefix), together with its adjoint for lowering. Fix the relative-even spectators. In fermionic defect notation the swap part of \(c_{i,a}c_{j,c}\) is \(d^\dagger(u_{i,a})d(u_{j,c})-d^\dagger(u_{j,c})d(u_{i,a})\) for distinct blocks. With the skew coefficient array this is a one-particle compression of \(i W\kappa_{\rm off} W^\dagger\) up to the normalization of \(\kappa\), where the block maps \(W\) have norm at most \(\sqrt8\). Thus the swapped part on at most \(m\) defects is \(O(m)\|\kappa\|_F\). Relative parity signs are treated as above. Adjoints give the negative transfers, and different input numbers of defects go to orthogonal output numbers for a fixed shift. This proves (9).

## 5. A deterministic computation with only one truncated endpoint

The transition of interest after removing \(R_0\) is, up to a phase,
\[
       \langle D_0|e^{iH_{\mathrm p}} F e^{iH_{\mathrm a}}|C\rangle .
\]
Let \(L_{\mathrm a}=H_{\mathrm a}-\langle H_{\mathrm a}\rangle_C\). By the uniform exponential moments already established, choose fixed-degree complex rational polynomials \(p_{\mathrm p},p_{\mathrm a}\), as in the exponential-weight polynomial step of the long-cat proof, so that
\[
 \|(e^{-iH_{\mathrm p}}-\overline{p_{\mathrm p}}(H_{\mathrm p}))D_0\|\le\delta,\qquad
 \|(e^{iL_{\mathrm a}}-p_{\mathrm a}(L_{\mathrm a}))C\|\le\delta
\]
for a sufficiently small fixed \(\delta\) compared with \(\eta\). Replace the left factor first, then the right. The latter error is bounded using \(\|\overline{p_{\mathrm p}}(H_{\mathrm p})D_0\|\le1+\delta\); \(F\) has operator norm one. Thus the resulting polynomial amplitude is accurate up to a scalar phase and small additive error.

For its evaluation we truncate only the **input** unmatched blocks, keeping at most \(L_0\) occupied ones, a fixed cutoff. Their expected count is \(O(1)\) by (5); the omitted norm is at most \(O((L_0+1)^{-1/2})\). Justifying the truncation after polynomial approximation needs an adjoint bound on the **output**. The vector \(\overline{p_{\mathrm p}}(H_{\mathrm p})D_0\) has bounded norm and lies in sectors with at most twice its degree in defects, relative to \(D_0\). Applying \(F^\dagger\) adds at most its fixed number of linear Majoranas to the defect count, with no norm change. Applying \(\overline{p_{\mathrm a}}(L_{\mathrm a})\) now has bounded norm on this fixed-excitation range by (9) iterated a fixed number of times. Centering at \(C\) rather than \(D_0\) adds only a bounded scalar by (8). Hence
\[
   \|\overline{p_{\mathrm a}}(L_{\mathrm a})F^\dagger
                \overline{p_{\mathrm p}}(H_{\mathrm p}) D_0\|=O(1).
\]
Cauchy–Schwarz ensures a fixed \(L_0\) suffices for the truncated polynomial amplitude. This is not an assertion that polynomial operators have bounded norm on the full Fock space.

Expand the finite-degree product of the two polynomials and \(F\) into polynomially many fixed-length Majorana words. The input unmatched occupation list has size \(O(k^{L_0})\). Each word is a fixed Pauli string in occupation coordinates (including Jordan–Wigner prefixes), whose matched matrix elements are products of fixed-dimensional local matrix elements, and whose unmatched action on each Fock word yields a readily evaluated coefficient of the untruncated product \(D_0\). This remains true of arbitrary definite-parity heavy factors; their local amplitudes are available explicitly. Evaluate with inverse-polynomial per-term precision and then take squared magnitude. The constant-degree polynomial coefficients and number of terms require only polynomial numerical precision. Centering scalars may grow polynomially before the local cancellation; this is harmless for this bit count.

### Details of the large rational unitary and angle computations

To approximate the original full polar of \(A\) without losing the trace-norm budget (6), diagonalize the rational Hermitian \(A^\dagger A\) on its **distinct** eigenvalues. The positive-eigenvalue spectral interpolation and \(2^{-\mathrm{poly}}\) separation estimates in [the Gaussian bath proof](FactorRegularGaussianBathTransitions.md) give inverse-square-root inverse-polynomial precision with polynomial bits, even when the smallest positive eigenvalue is exponentially small. Zero can be recognized exactly by rank and separated from the positive roots. The resulting partial polar is \(A(A^\dagger A)_+^{-1/2}\). Complete it by orthonormal bases in its right and left kernels (using the exact theoretical projectors and numerical approximation). Greedy projected-coordinate Gram–Schmidt has a pivot at least inverse-polynomial at each step, since the unused squared column norms sum to the unused rank; the kernel rank here is even bounded by the Frobenius defect \(N-\|A\|^2\). This determines a full polar unitary computable to sufficient precision, not just an approximation to one optimal distance.

An exactly rational-complex unitary within \(O(N^{-2})\) in Frobenius norm can be constructed by rounding complex Givens of this full factor. On each trailing unitary matrix, move a largest first-column coordinate to the pivot, of magnitude at least inverse square root of the dimension up to constant factor; while eliminating \((a,b)\), the rotation with rows \((\bar a,\bar b)\), \((-b,a)\) divided by \(\sqrt{|a|^2+|b|^2}\) increases pivot norm and so has no tiny denominator. The conceptual decomposition uses polynomially many such steps and phases; numerical errors with polynomial amplification per step still need only polynomial bits. Round each fixed-dimensional complex circle or \(SU(2)\) rotation by rational points on its normalized real sphere, at small enough inverse-polynomial precision, keeping exact unitary identities. Products telescope in Frobenius norm. This supplies the stated exact rational \(V\) with additional trace-norm error at most \(\sqrt{N}\) times its rounding error. The angle \(h\) is computed from the cosine-part real-root isolation and sine-part construction of [the passive proof](FactorPassiveWeakCatTransitions.md), which handles an exact \(-1\) eigenvalue and coincident cosines of opposite angles. The branch-safe active logarithm and \(F\) are evaluated by the constant-rank split of the long-cat proof. All specified probability and branch margins can be maintained by spare inverse-polynomial bit precision and rational gate approximations.

## Comparison and reproducibility

[Heo, Reardon-Smith, Oszmaniec, Zimborás and Oh, arXiv:2609.40187v1, Theorem 6](https://arxiv.org/html/2609.40187v1), give a randomized estimator of the full complex transition amplitude for arbitrary even four-mode endpoint products and arbitrary active Gaussian evolution, with polynomial inverse-error dependence. The class of endpoint states and dynamics for the **squared-modulus** quantity here is the same; the guarantee is deterministic at fixed additive accuracy, but gives neither an efficient inverse-error exponent nor the full overall phase. Their number-correlator result is not included. [Amidi et al., arXiv:2610.08723v1](https://arxiv.org/html/2610.08723v1) analyze learning from connected quartics and the special paired-magic orbit, not this deterministic transition estimate. The new inverse uses the high-response \((2,0)+(0,2)\) subspace to get the correct weak-magic weight and combines it with the passive/active split and a bounded-excitation adjoint truncation. No claim of priority for the local canonical form, Cayley quartic identities or free-fermion representation is made.

Run `python3 verify_factor_four_mode_active_transitions.py` in normal Python (not under -O). The checker uses exact arithmetic for the anti-complex response, projection marginal/leakage and weighted inverse inequalities, and for the passive weighted and active fixed-sector operators including relative-parity swap signs. The uniform polynomial-bit claim follows from the proof, not from finite checks.
