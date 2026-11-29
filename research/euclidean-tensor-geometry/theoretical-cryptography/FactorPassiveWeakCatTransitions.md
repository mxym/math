# Deterministic passive cat transitions without a magic-strength gap

**Theorem.** Fix an even block length \(b\ge4\) and a positive additive accuracy \(\eta\). Let each of \(|C\rangle,|D\rangle\) be a product of \(k\) normalized \(b\)-mode cats \(\alpha_j|0^b\rangle+\beta_j|1^b\rangle\) on specified whole blocks of \(N=bk\) modes. Assume only **vacuum dominance** on both endpoints: \(p_j=|\beta_j|^2\le1/2\). There is no positive lower bound on any \(p_j\), and they may be zero or depend on the instance. If \(U\) is any **passive** fermionic Gaussian unitary (particle-number-preserving in these occupation coordinates), \(|\langle D|U|C\rangle|^2\) has a deterministic polynomial-bit-time estimator to error \(\eta\). The exponent and constants may depend on \(b,\eta\). Inputs may use exact rational-complex single-particle unitaries, or usual effectively approximable passive rotation lists, with rational occupation probabilities and effectively described phases.

This removes the fixed non-Gaussianity gap on both endpoints in this passive class. It is not a result about active pairing transformations, cats with arbitrarily mixed vacuum/full dominance, number correlators, sampling, or P versus BQP itself. A common global particle-hole change also covers the all-full-dominant version, because after complementing **every** mode a passive unitary remains passive. More generally the theorem applies in any specified particle-hole coordinates in which its assumptions hold.

The proof combines (i) a holomorphic high-degree overlap witness, (ii) occupation-weighted block matching and (iii) a weighted spin moment estimate that does not require the single-particle Frobenius norm to be bounded. Here \(N\) always counts complex modes.

## 1. A holomorphic witness retains arbitrarily weak blocks

Let \(V\) denote the unitary single-particle action of \(U\) on creation operators. For increasing \(b\)-sets \(I\) of modes define \(M_I=\prod_{j\in I} a_j^\dagger\) in increasing order and \(\tau_I(\psi)=\langle\psi|M_I|\psi\rangle\). For a product of the stated cats, \(\tau\) is supported on the \(k\) whole-block volume vectors. Its \(j\)-th block coefficient \(\lambda_j=\overline{\beta_j}\alpha_j\) satisfies \(|\lambda_j|^2=p_j(1-p_j)\). The tensor transports under a passive unitary by an exterior power of the single-particle unitary (or its complex conjugate, according to whether expectations or coefficient kets are written as column vectors). Below only its consistency and the modulus of the block minors matter.

For a coefficient vector \(v\) on increasing \(b\)-sets, consider the Hermitian observable \(\operatorname{Re}(\sum_I\overline v_I M_I)\), where \(\operatorname{Re} A=(A+A^\dagger)/2\). Its standard deviation on any input cat product is at most \(2\sqrt{\binom{b^2}{b}}\|v\|_2\). To see this, for the creation sum group its centered actions on the product by their sets of touched blocks; these excitation sets give orthogonal sectors. If a monomial touches more than one block, each local creation degree is between 1 and \(b-1\), and its local action takes the cat to a component orthogonal to the cat (or zero). The Jordan–Wigner prefix parities on untouched blocks act as scalars; on touched blocks they preserve the local excitation conclusion. If it touches one block, center there. Each centered action has norm at most 2, and for one touched set at most \(b^2\) physical modes are available, so Cauchy–Schwarz gives the bound. Apply the same reasoning to annihilation words and take the mean of their bounds. Passive changes of basis keep these purely creation or annihilation spaces and preserve the coefficient norm, so the bound also applies on a passive image of a product.

For two normalized states \(u,w\), the difference of expectations of a Hermitian observable with standard deviations \(\sigma_u,\sigma_w\) is at most \(\sqrt{(1-P)/P}(\sigma_u+\sigma_w)\) when \(P=|\langle u,w\rangle|^2>0\). This follows by expressing the difference times \(\langle u,w\rangle\) as the sum of two centered cross inner products and projecting away each state's own ray. Use the test vector \(v=\tau(UC)-\tau(D)\). Its expectation difference is \(\|v\|_2^2\); thus with \(z=\|v\|_2\),
\[
 z\le4\sqrt{\binom{b^2}{b}}\sqrt{(1-P)/P}.
\tag{1}
\]
Testing \(z^2\) rejects to zero on large discrepancies at any fixed target error. In the rest of the proof \(z\) is bounded by a fixed constant. Computing this discrepancy is polynomial at fixed \(b\), using degree-\(b\) minors on the sparse block-volume tensors.

## 2. Weighted matching and a passive normalizer

Let \(P_i,P_j\) denote the physical single-particle output and input block projectors. Define \(w_{ij}=\|P_i V P_j\|_F^2/b\); \(w\) is doubly stochastic. The block-volume compression of the exterior transport is a matrix \(G\) with entries \(\det(P_i V P_j)\) or their conjugates. Since the determinant is the product of singular values, \(|G_{ij}|\le w_{ij}^{b/2}\le w_{ij}^2\). Consequently both \(\sum_i|G_{ij}|\le\max_i w_{ij}\) and its row counterpart hold. In the cross inner product between the two volume tensors bound each term by \(|G_{ij}|(|\lambda_j|^2+|\lambda'_i|^2)/2\). This yields
\[
\begin{split}
 z^2 &\ge \sum_j|\lambda_j|^2(1-\max_i w_{ij})
       +\sum_i|\lambda'_i|^2(1-\max_j w_{ij})\\
 &\ge \frac12\left[\sum_j p_j(1-\max_iw_{ij})
          +\sum_i p'_i(1-\max_jw_{ij})\right].
\end{split}
\tag{2}
\]
The second inequality uses the vacuum dominance. Strictly \(>1/2\) entries of \(w\) form a partial matching, because a row or a column sums to 1. The total \(p_j\) of **unmatched** input blocks, and separately the total \(p'_i\) of unmatched output blocks, is at most \(4z^2\). The count of these blocks need not be bounded.

Complete this match by an arbitrary block-to-block pairing of the remaining input and output blocks. Define \(V_0\) there by simple coordinate permutations, and on originally matched blocks by local full unitary polar factors of \(B_{ij}=P_i V P_j\), with arbitrary completion on kernels. \(V_0\) is a passive block normalizer and sends product cats to product cats, up to local full-word phases and the whole block permutation. It costs \(\|V-V_0\|^2\) measured **with occupation weights only**. On a matched column block or row block the squared error is at most \(2b(1-w_{ij})\): the off-assignment mass is \(b(1-w_{ij})\) and the close polar block costs at most that, by \((1-\sigma)^2\le1-\sigma^2\). On any unmatched block use the bound \(4b\), since both unitaries have operator norm one. Equation (2) thus bounds each of
\[
 \sum_j p_j\|(V-V_0)P_j\|_F^2,\qquad
 \sum_i p'_i\|P_i(V-V_0)\|_F^2
\tag{3}
\]
by a constant when \(z\) is bounded.

The local polar choice can be implemented with exactly rational complex \(V_0\): on each fixed-sized matched block choose the nearest point of a rational Givens net of mesh \(O(N^{-4})\), and leave the residual permutations exact. This adds only \(O(N^{-4})\) error to the optimal **squared** distance in each block, since their size is fixed. In addition the imaginary trace of the assigned subblock of \(V_0^\dagger V\) is \(O(N^{-2})\) there. Indeed if \(B=U_*S_*\) is a polar form then \(V_0^\dagger B=WS_*\) for unitary \(W\). In an eigenbasis of \(S_*\) with eigenvalues \(\sigma_\ell\),
\[
 \Delta=\operatorname{Tr}S_*-\operatorname{Re}\operatorname{Tr}(WS_*)
       =\sum_\ell \sigma_\ell(1-\operatorname{Re}W_{\ell\ell})
       =O(N^{-4})
\]
by near-optimality of the squared distance. Since \((\operatorname{Im}W_{\ell\ell})^2\le2(1-\operatorname{Re}W_{\ell\ell})\), Cauchy–Schwarz gives \(|\operatorname{Im}\operatorname{Tr}(WS_*)|\le\sqrt{2b\Delta}\). This does not assume invertibility.

Put \(S=V_0^\dagger V\) and let \(h\) be a Hermitian logarithm with \(S=e^{ih}\) and eigenangles in \((-\pi,\pi]\) (use \(+\pi\) at \(-1\)). Let \(H=d\Gamma(h)=\sum_{a,c}h_{ac}a_a^\dagger a_c\), and let \(D_0\) be \(D\) pulled back by the passive lift of \(V_0\). Both \(C,D_0\) are cat products on the same block partition. For either product let \(P_{\rm occ}\) be its diagonal one-particle occupation matrix, constant on each block. By (3),
\[
 B_{\rm occ}:=\operatorname{Tr}(P_{\rm occ}h^2)=O(1)
\tag{4}
\]
for both products. Indeed \(h^2\preceq(\pi/2)^2(S-I)^\dagger(S-I)\) by the eigenangle-to-chord bound. For input \(C\) use the column version of (3). For \(D_0\), the row version gives the trace with \((S-I)(S-I)^\dagger\) and the conjugated occupation matrix \(V_0^\dagger P'_{\rm occ}V_0\); \(S-I\) is normal and \(V_0\) maps whole blocks, so this equals the desired column weighting. Here \(\|h\|_{\rm op}\le\pi\) with no Frobenius premise.

For both products also
\[
 |\langle H\rangle|=|\operatorname{Tr}(P_{\rm occ}h)|=O(1).
\tag{5}
\]
The diagonal-block imaginary traces of \(S\) on the originally matched blocks are zero for exact polar factors and \(O(N^{-2})\) for the rational net, independently of the block weight. On unmatched blocks each trace is at most \(b\) in modulus, and their total occupancy is bounded by (2). Thus \(|\operatorname{Tr}(P_{\rm occ}\operatorname{Im}S)|=O(1)\), where \(\operatorname{Im}S=(S-S^\dagger)/(2i)\). Finally \(|\theta-\sin\theta|\le C|e^{i\theta}-1|^2\) uniformly for \(\theta\in[-\pi,\pi]\), for example by a Taylor estimate near zero and compactness away from it. Functional calculus and (3) bound the trace of the difference in absolute value. This proves (5); merely bounding a weighted Frobenius norm would not by itself bound the mean.

## 3. A weighted moment bound for the passive spin lift

We prove the following auxiliary lemma, used for both products. If a Hermitian one-particle matrix \(h\) has bounded operator norm and \(B_{\rm occ}=\operatorname{Tr}(P_{\rm occ}h^2)\) is bounded on a cat product \(\psi\), then the spectral measure of \(H-\langle H\rangle_\psi\) in \(\psi\) has a bounded exponential moment, depending only on these two bounds and \(b\). Neither \(\|h\|_F\) nor the total expected particle count is assumed bounded.

For each local cat set \(P_i=|\psi_i\rangle\langle\psi_i|\), \(Q_i=I-P_i\) in the local **Fock** space (different from the single-particle projectors above). A support \(A\) of excited sites denotes the tensor sector with local \(Q_i\) at \(i\in A\) and \(P_i\) elsewhere. Use the direct sums over \(|A|=m\) as the number-\(m\) excitation sectors. Since \(H\) touches at most two blocks, it changes \(m\) by at most 2. We bound each of the five possible transfers from sector \(m\) by \(C_b(m+1)(\|h\|_{\rm op}+\sqrt{B_{\rm occ}})\). It suffices to treat nonnegative transfers and use Hermiticity for the adjoints.

**Two newly excited sites.** On reference sites \(i,j\), a hop \(a_{i,u}^\dag a_{j,v}\) takes their reference factors to \(\alpha_i\) times a one-particle vector and \(\beta_j\) times a one-hole vector. These vectors are orthonormal within each type, with the displayed scaling. The reversed block hop gives an orthogonal sector of these two-site vectors since \(b\ge4\) and the local particle counts \(1,b-1\) are distinct. For a fixed support \(A\) the squared norms summed over all disjoint newly excited pairs are therefore at most \(B_{\rm occ}\) times the squared input norm: a pair's two directions are bounded by \(p_j\|h_{ij}\|_F^2+p_i\|h_{ji}\|_F^2\). Pairs are distinct output supports, and all Jordan–Wigner strings on other sites act unitarily without changing them. For a general input in sector \(m\), an output support of size \(m+2\) receives at most \(\binom{m+2}{2}\) such contributions. Cauchy–Schwarz gives the required linear-in-\(m+1\) norm.

**One newly excited site.** A centered onsite term creates a new excitation at \(i\) with norm \(\sqrt{p_i(1-p_i)}\,|\operatorname{Tr}h_{ii}|\), since its action is zero on the local vacuum and \(\operatorname{Tr}h_{ii}\) on the full word. The sum of these squared norms is at most \(bB_{\rm occ}\). For the intersite terms fix an initial support \(A\) of size \(m\), an input vector \(u\) therein, and consider creation at a reference site \(j\notin A\) while \(i\in A\) stays excited. The vectors \(X_{i,v}=Q_A a_{i,v} Q_A u\), where \(Q_A\) is its full tensor sector projector, satisfy \(\sum_{i\in A,v}\|X_{i,v}\|^2\le bm\|u\|^2\). Group the factors in \(a_{j,u'}^\dag a_{i,v}\) by target site \(j\). The \(j\)-prefix parity can be pulled out as one norm-one operator for that site. The local target map from mode index \(u'\) to \(a_{j,u'}^\dag|\psi_j\rangle\) is a contraction, by its orthogonal one-particle vectors. Thus the square sum over \(j\notin A\) is bounded by the Hilbert-space vector application of the one-particle matrix \(h\) to the array \(X\), at most \(bm\|h\|_{\rm op}^2\|u\|^2\). More explicitly each \(X_{i,v}\) still factors the same reference at any \(j\notin A\), so suppressing that factor in the target map is isometric. For the reverse orientation reorder \(a_{i,v}^\dag a_{j,u'}=-a_{j,u'}a_{i,v}^\dag\) and use \(h^T\), source vectors from \(a^\dag\), and the orthogonal one-hole target vectors. The same bound holds. Adding onsite and both directions bounds the output direct sum for fixed \(A\) by \((\sqrt{bB_{\rm occ}}+2\sqrt{bm}\|h\|_{\rm op})\|u\|\). Each output support of size \(m+1\) has at most \(m+1\) input supports, adding only a \(\sqrt{m+1}\) factor. This is linear in \(m+1\).

**No change in excitation number.** For an unchanged support \(A\), the terms surviving that compression are the restriction of \(d\Gamma(h_{AA})\) on its \(bm\) modes, minus the sum of their onsite reference means. The latter cancels all diagonal means of untouched reference factors. The norm is at most \(2bm\|h\|_{\rm op}\), also after compressing to their local \(Q_i\)'s. The nontrivial case changes one excited site into a reference and one reference into an excitation (a swap of sites). These excitations must be locally odd, since each involved operator changes the local parity. Fix the set of spectator even excitations; their internal factors are untouched. View the remaining odd excitation spaces \(\mathcal O_i\) as one-defect species spaces and embed the sector with \(m'\) odd excitations into \(\wedge^{m'}(\bigoplus_i \mathcal O_i)\), with at most one excitation per block. The Jordan–Wigner prefix is precisely the fermionic sign of preceding odd defects; even spectators have no such sign. Define \(u^+_{i,v}=a_{i,v}^\dagger|\psi_i\rangle\) and \(u^-_{i,v}=a_{i,v}|\psi_i\rangle\), and let the block maps \(U_\pm\) have those respective columns. (Local operators without their external Jordan–Wigner prefixes are meant in this definition.) Both maps are contractions by the orthogonal vectors already noted. The swap part is the compression of the defect second quantization of
\[
 U_+ h_{\rm off}U_+^\dagger - U_- h_{\rm off}^{T}U_-^\dagger ,
\]
where \(h_{\rm off}\) omits onsite blocks, also excluding the even spectator indices. Indeed the two off-site \(\text{reference}\leftrightarrow\text{odd}\) pieces of \(a_i^\dagger a_j\) with unchanged odd count are \(d^\dagger(u^+_i)d(u^+_j)\) and \(d(u^-_i)d^\dagger(u^-_j)\); reorder the latter by the anticommutation of operators on distinct blocks. Compress to at most one odd excitation per block to obtain exactly the permitted swaps. The defect one-particle norm is at most \(4\|h\|_{\rm op}\), since removing diagonal blocks costs at most \(2\|h\|_{\rm op}\); on \(m'\)-particle space its second quantization has norm at most \(4m'\|h\|_{\rm op}\). This estimate is uniform over the spectator choice and \(m'\le m\).

These are all excitation transfers. For a fixed change in \(m\), different input values of \(m\) go to orthogonal output sectors, so on the sum up to \(m\) the full centered \(H\) has norm at most a constant times \(m+1\) as a map into the sum up to \(m+2\). Starting in sector zero, after \(l\) applications the sector bound is \(2l\). Therefore for a constant \(C_1\) depending only on the stated bounds,
\[
 \|(H-\langle H\rangle)^l|\psi\rangle\|\le C_1^l\,l!.
\]
The \(2l\)-th spectral moments are the squares of those norms, bounded by \(C_1^{2l}(2l)!\). Summing the nonnegative even series gives a uniform \(\langle e^{a|H-\langle H\rangle|}\rangle\) for a sufficiently small fixed \(a>0\). By (5) the same holds for uncentered \(H\) on **both** \(C,D_0\) in the algorithm. This moment lemma is unrelated to a bound on the full Fock-space operator norm, which can grow with \(N\).

## 4. Approximation, weighted occupation truncation, and bit cost

As in [the weighted polynomial approximation of the long-cat proof](FactorLongCatDeterministicTransitions.md), the dimension-free exponential moment lets us choose a fixed complex rational polynomial \(p_*(x)\) with
\[
 \|(e^{iH}-p_*(H))|C\rangle\|\le\epsilon,\qquad
 \|(e^{-iH}-\overline{p_*}(H))|D_0\rangle\|\le\epsilon
\]
for arbitrarily small fixed \(\epsilon\) by weighted uniform approximation of \(e^{ix}\). Use loose common spectral-moment constants for both sides; the same polynomial works, and conjugation provides the second inequality. This is why a bound on the **two** occupation weights and the **uncentered** means was retained. Initial state-dependent phases are irrelevant to the squared probability.

Let \(\Pi_L\) retain at most \(L\) fully occupied unmatched input blocks, leaving all matched factors untouched. The squared occupation coefficients of the product are independent Bernoulli weights with expected unmatched count at most \(4z^2\). Hence \(\|(I-\Pi_L)C\|^2\le4z^2/(L+1)\). There is no truncation at the target. By Cauchy–Schwarz with the output polynomial norm,
\[
 |\langle D_0|p_*(H)(I-\Pi_L)|C\rangle|
    \le (1+\epsilon)\sqrt{4z^2/(L+1)} .
\]
Choose fixed \(L\) to make this as small as needed. This avoids using a growing worst-case operator norm to justify truncation.

To evaluate \(\langle D_0|p_*(H)\Pi_L|C\rangle\), expand the polynomial into products of at most \(2\deg p_*\) Majoranas via the quadratic representation of \(H\). The count is \(N^{O(\deg p_*)}\). Expand the unmatched input into \(O(k^L)\) occupation words only. Each Majorana word is a Pauli string with Jordan–Wigner phases. Its matrix elements on the matched product factors are tensor products of fixed-size entries, and on an unmatched input occupation word its action is an explicit Fock word and phase, queried against the full output product by local coefficient multiplication. The arbitrary residual matching used \(V_0\) to align the remaining whole-block partitions, so this target is still an ordinary product. The resulting polynomial count and bounded terms allow inverse-polynomial numerical accuracy per term; squared magnitude is stable under a fixed allocated amplitude error.

For an explicit deterministic bit path to \(h\) when \(S\) has arbitrary branch geometry, diagonalize the Hermitian rational-complex real part \(X=(S+S^\dagger)/2\) by its **distinct eigenvalues** and spectral projectors. They can be isolated and approximated as in the rational polar argument of [the Gaussian-bath proof](FactorRegularGaussianBathTransitions.md): its characteristic polynomial is rational real, squarefree discriminant bounds give \(2^{-\mathrm{poly}}\) distinct-root gaps, and interpolation gives projectors with polynomial-bit evaluation, including multiplicities. Write \(Y=(S-S^\dagger)/(2i)\). On the \(X\)-eigenspace \(\lambda\in(-1,1)\) set \(h=\arccos(\lambda)Y/\sqrt{1-\lambda^2}\), on eigenvalue \(1\) set 0, and on \(-1\) set \(\pi I\). This gives a Hermitian angle logarithm even if both sine signs occur in the same cosine eigenspace. Rational real-root isolation distinguishes exact \(\pm1\) from nearby roots with polynomial bit margin; \(\arccos,\sqrt{\cdot}\) can be evaluated by bisection to enough bits, including polynomial-bit slack for inverse denominators. All entries and spin moment constants remain bounded as claimed. Usual effectively approximable passive gates round to exact rational-complex unitary Givens rotations to inverse-polynomial accuracy: a small single-particle relative logarithm changes its second quantization by at most \(N\) times its operator norm. Approximate the local occupation probabilities within \([0,1/2]\) and their phases at enough precision to bound the norm of the product-state change by telescoping, using square-root slack near endpoints. These allow reduction to the exact rational action and preserve the vacuum dominance constraint. No Boolean oracle or random choices appear.

## Context and checks

[Heo et al., arXiv:2609.40187v1, Theorem 6](https://arxiv.org/html/2609.40187v1) give randomized additive estimation for arbitrary even four-mode endpoint products and arbitrary active Gaussian evolution, with efficient inverse-error dependence. The present result treats the different deterministic, fixed-accuracy regime and the stated common passive polarization; it allows arbitrarily weak (or exactly zero) cat weights in that regime and any fixed even \(b\ge4\). [The midpoint Wick theorem](FactorMidpointWickRegularTransitions.md) applies to active evolution with a uniform regularity premise on one endpoint, an incomparable condition. Here the purely creation tensor uses occupation-weighted alignment, and the sector lemma allows the Frobenius norm of the passive logarithm itself and the number of occupied modes to grow. No claim is made to derandomize the unrestricted active estimator.

Run `python3 verify_factor_passive_weak_cat.py` in the normal interpreter (not under -O). The finite checks test determinant volume leakage, both weighted sides, support transfers including odd-defect swap signs and exact truncated-side polynomial evaluation identities. The all-size bounds and bit guarantee are given by the proof.
