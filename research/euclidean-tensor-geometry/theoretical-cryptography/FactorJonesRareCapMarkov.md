# A Jones plat decision with exponentially invisible Markov-trace support

Can an approximation to a fifth-root Jones plat be obtained by putting the supplied braid into a polynomial number of trace-closure contexts, keeping the usual trace normalization? The obvious link-isotopy translation can lose the relevant additive scale, as noted in [Shor and Jordan](https://arxiv.org/abs/0707.2831). Here we test a more general, algebraic rule: arbitrary context braids, extra strands and nonuniform filters are allowed, and the contexts may be selected from the complete word. The proposed signal is their **change relative to the same contexts with the program block removed**. This signal can be exponentially small on a uniformly constructed PromiseBQP-complete family, even while the physical plat gap is constant.

**Theorem.** For an explicit quantum circuit \(C\) of size \(M\) and any integer \(h\ge1\), a uniform classical compiler produces an explicit braid \(b(C,h)\) in time polynomial in \(M+h\). If \(p\) is the standard acceptance probability on basis zero and \(N\) is the number of strands, then
\[
 \left|\frac{|V_{\operatorname{plat}(b(C,h))}(e^{2\pi i/5})|}
                    {\varphi^{N/2-1}}-p\right|\le1/24 ,
 \qquad
 \|\rho_N(b(C,h))-I\|_{1,\tau_N}\le5\varphi^{-(8+2h)}.       \tag{1}
\]
Here \(\varphi=(1+\sqrt5)/2\), \(\rho_N\) is the **whole** unitary fifth-root Jones path representation, and \(\|X\|_{1,\tau_N}=\tau_N(|X|)\) uses its normalized positive Markov trace. At the same active width and \(h\), all the actual matrices \(\rho_N(b(C,h))\) are conjugate by endpoint-sector-preserving unitaries to one common matrix. This last fact is exact, not a consequence of small approximation error. The source circuit description is explicit: no circuit or tangle oracle is used.

The difference from standard Jones hardness is the uniform compilation of a conditional operation which is close to identity on **the entire complementary path space, in operator norm**. Merely adding idle strands would not yield (1). The closest ingredients are [AJL's normalized plat formula and path operators](https://arxiv.org/abs/quant-ph/0511096), [Freedman–Larsen–Wang's simultaneous Jones sector density](https://arxiv.org/abs/math/0103200), and the [Wocjan–Yard constant-block gate encoding](https://arxiv.org/abs/quant-ph/0603069). Charge-controlled braid gates on finite encodings are studied, e.g., in [Tounsi et al., controlled-injection compilation](https://doi.org/10.1103/PhysRevA.110.012603). The global number of cap conditions here grows, and the approximation is enforced simultaneously on all surrounding charge sectors rather than solely on the input code.

## 1. Path notation and the cap-controlled gate on all sectors

Paths start at vertex 1 on the line graph \(1,2,3,4\); \(\mathcal H_{m,a}\) is the span of length-\(m\) paths ending at \(a\). Write \(\lambda_j=\sin(j\pi/5)\), so the line adjacency has positive eigenvector \(\lambda\) with eigenvalue \(\varphi\). For block-diagonal \(X\), the normalized trace is
\[
       \tau_m(X)=\frac{\sum_a \lambda_a\operatorname{Tr}(X|_{\mathcal H_{m,a}})}
                       {\varphi^m\lambda_1}.
\]
This has \(\tau_m(I)=1\). Let \(E_j\) be the represented Temperley–Lieb generator on steps \(j,j+1\) and \(P_j=E_j/\varphi\) its orthogonal projection. With fixed outside path and shared two-step endpoints at \(a\), it is the rank-one projection on the local backtracks, with unit vector whose middle-\(u\) coordinate is \(\sqrt{\lambda_u/(\varphi\lambda_a)}\). It vanishes if the two endpoints differ. This is the usual AJL matrix formula; the vector is unit by the eigenvector identity. Disjoint two-step pairs have commuting projections.

Reserve the first eight strands for two encoded target qubits, and define \(\widehat U\) for \(U\in SU(\mathcal H_{8,1})=SU(13)\) as \(U\) on this first-eight vacuum sector, extended by identity if the prefix ends at a different vertex. Its action is independent of the suffix, as the prefix end is preserved. For any one later pair \(P_j\), we want the ideal unitary
\[
                 C_j(U)=I-P_j+P_j\widehat U.                 \tag{2}
\]
At \(j=9\) this is a fixed-size ten-strand target. The two endpoint sectors for ten strands are \(a=1,3\), of dimensions 34 and 55. In the end-1 sector, the subspace with first-eight end 1 and final two steps in \(P_9\) has dimension 13: the final two steps are uniquely \(1,2,1\). On it, set the target to \(U\); on its orthogonal complement set identity. The end-3 sector target is identity. This gives the two determinants **exactly one**. It is precisely (2), not a probabilistically accepted operation.

For all ten-strand sectors together, [FLW Theorem 0.1](https://arxiv.org/pdf/math/0103200) gives projective density in \(PU(34)\times PU(55)\). The Jones generators have root-of-unity determinants in each sector; in the AJL convention \(A=e^{2\pi i/5}\) their possible eigenvalues are \(A^{-1}\) and \(-A^3\). Thus the common determinant kernel is finite index in \(B_{10}\). Its compact image closure projects with finite index into the connected projective product, hence onto it. The product center is finite, so connectedness of \(SU(34)\times SU(55)\) gives density in the entire determinant-one product. A fixed finite inverse-closed gate list for that kernel comes from Schreier generators of the explicit finite determinant map. Apply the fixed-dimensional [Solovay–Kitaev algorithm](https://arxiv.org/abs/quant-ph/0505030) to the product: use a net for the joint generator set and the usual Lie-algebra commutator decomposition in each of the two factors, with the maximum as product norm. This gives one Artin word approximating both matrices, at precision \(\epsilon\), with time and length polynomial in \(\log(1/\epsilon)\). Approximating only projectively or only in the 34-dimensional sector would not suffice here.

A pair not at positions 9 and 10 can be moved there by adjacent two-strand-block exchanges, without crossing the first eight strands, and then moved back after the local operation. For adjacent pairs starting at positions \(j,j+2\), let \(a=\sigma_j,\,b=\sigma_{j+1},\,c=\sigma_{j+2}\). The exchange \(s=bacb\) has \(sa=cs\) and \(sc=as\) by the Artin relations; e.g. \(bacba=bcaba=bcbab=cbcab=cbacb\). Hence conjugation exchanges the internal crossings, and therefore their spectral projectors \(P_j,P_{j+2}\), **exactly**. Braids using generators to the right of the first eight strands commute with \(\widehat U\): they preserve the prefix and their matrix blocks depend only on its ending height. Thus transport to pair 9 and back conjugates (2) to the desired \(C_j(U)\). It uses \(O(N)\) crossings and does not worsen operator-norm error. Any extra suffix beyond the ten-strand construction contributes direct copies of the two sector matrices and also does not worsen that error.

## 2. A polynomial-size conjunction of many cap conditions

For a set \(S\) of disjoint marked pairs put \(P_S=\prod_{j\in S}P_j\) and \(C_S(U)=I-P_S+P_S\widehat U\). On the four joint eigenspaces of \(P_S,P_T\), direct multiplication gives
\[
             [C_S(U),C_T(W)]=C_{S\cup T}([U,W]).             \tag{3}
\]
The \(\widehat U\) notation defines a representation of the target unitary group and commutes with every pair control. Thus the commutator is identity unless **both** controls pass. This is an operator identity, without a measurement or knowing the path labels.

Take the final desired target \(G\in SU(13)\) to be a fixed algebraic matrix with roots-of-unity eigenvalues, as below. Any \(U\in SU(13)\) has an explicit commutator decomposition: conjugate to a diagonal, use the cyclic shift and diagonal partial products, and correct both determinants by scalar. Recursing on these factors is uniform at polynomial bit cost for \(G\) (see [the explicit phase-coordinate derivation](./FactorJonesDerivedFiniteType.md)): left children use partial sums and means of rational phases, and each right child uses the fixed Fourier basis. Depth \(s=\lceil\log_2 h\rceil\) suffices to assign one condition to each leaf of a balanced binary tree, repeating conditions if necessary. The identities remain valid for intersecting sets in (3). There are at most \(4^s\le4h^2\) actual leaf occurrences after expansion, including inverses. Leaf accuracy \(\epsilon/4^s\) makes the root error at most \(\epsilon\) by unitary telescoping at every commutator. Compile each leaf by the simultaneous-sector construction above. Thus there is a uniform explicit word \(w_h\), on \(N\) strands, with
\[
             \|\rho_N(w_h)-(I-P_{\rm buf}+P_{\rm buf}\widehat G)\|
                    \le\epsilon                                    \tag{4}
\]
and \(O(h^2(N+\operatorname{polylog}(h/\epsilon)))\) crossings. Here \(P_{\rm buf}\) projects on all \(h\) selected cap pairs. The error guarantee is on all path sectors. In particular a local phase that depended on the sector was not silently discarded.

## 3. Preserve the quantum gap while protecting the trace defect

Compile the original standard circuit \(C\) by the usual four-step vacuum path encoding \(12121,12321\), with one additional scratch qubit \(q\) and output flag \(f\) in the first two four-step blocks. These extra placements and any nearest-neighbor SWAPs cost polynomial length. The active braid \(v_C\) acts only on the first \(n_a=4n\ge8\) strands and approximates \(C\otimes I_q\) on that code to error at most \(1/96\), allowing an irrelevant common scalar. This is the ordinary constant-dimensional four/eight-strand compilation, with no restriction on its action away from the code. Append \(2h\) strands as \(h\) cap pairs, all following the active ones, and set \(N=n_a+2h\). The plat vector \(\omega=1212\cdots 1\) has all these caps in the indicated vacuum states.

On the four-dimensional first-eight code take \(G\) to flip \(q\) if and only if \(f=0\). In its 13-dimensional vacuum space adjust the determinant by placing a \(-1\) on one unused basis direction, and identity on the rest. This is a fixed \(SU(13)\) unitary with a two-dimensional \(-1\) eigenspace and \(+1\) otherwise. Define the output braid by its represented product
\[
             \rho_N(b(C,h))=\rho_N(v_C)^\dagger
                              \rho_N(w_h)\rho_N(v_C).
\]
The Artin word for \(w_h\) is independent of \(C\) at fixed \(n_a,h\), and can be compiled with \(\epsilon=2^{-4h-10}\). The ideal action on the code and initial buffers has return amplitude \(p\): the rejecting branch flips \(q\), the accepting branch stays at \(q=0\), and the conjugation by \(C\) puts total accepting probability into the matrix element. Unitary stability gives amplitude error at most \(2/96+\epsilon<1/24\). The normalized plat magnitude is exactly the modulus of this matrix element by AJL. This yields the \(5/8,3/8\) promise gap in (1), with no change of scale from the rare trace sector. Quantum membership still uses the ordinary plat estimate on the supplied word. Choosing \(h\) at least the source length gives a PromiseBQP-complete family in which the trace defect is exponentially small in \(h\), thus negligible in the explicit word length.

The trace weight can be counted exactly. For any active path ending at \(a\), each enforced adjacent buffer pair contributes *one* rank-one backtrack on \(a\), so the final height is still \(a\). Hence \(\tau_N(P_{\rm buf})=\varphi^{-2h}\). In fact \(\widehat G-I=-2Q\) for the prefix-eight two-dimensional \(-1\) projection \(Q\) in the end-1 sector. Summing weights over the remaining active \(n_a-8\) steps from height 1 gives \(\varphi^{n_a-8}\lambda_1\), by the same eigenvector identity. Therefore
\[
   \tau_N(|(I-P_{\rm buf}+P_{\rm buf}\widehat G)-I|)
       = 2\tau_N(QP_{\rm buf})=4\varphi^{-(8+2h)} .
\]
Operator approximation (4), the trace norm triangle inequality, and unitary conjugation invariance give the actual bound (1), since \(\epsilon\le\varphi^{-(8+2h)}\). Moreover \(v_C\) preserves every final sector. Thus at common \(n_a,h\), **all exact sector spectra** of the actual braid are identical, not just all low moments or spectra of the ideal limit. The data distinguishing \(p\) are in how the word aligns the physical plat vector with the protected operation.

## 4. What an explicit trace-based compiler can and cannot gain

Consider even an input-dependent choice of wrapper unitaries from the explicit word, on \(N+j\) strands after appending \(j\) extra strands. It uses \(k\) whole occurrences of the program block \(b\), or its inverse, between those wrappers, and yields normalized Markov trace \(t(b)\). Let \(t_0(b)\) be the trace of **those same wrappers**, with every occurrence of the program block replaced by identity. The extension \(N\to N+j\) preserves the normalized trace, because summing the weights of each allowed continuation from height \(a\) gives \(\varphi^j\lambda_a\). It also preserves the weighted trace norm of the defect by functional calculus. If a program block is moved as a whole by a braid conjugation, unitarity gives the same bound. Inverse occurrences have the same defect norm. Thus telescoping one occurrence at a time and using the norm inequality for a trace gives
\[
                 |t(b)-t_0(b)|\le5k\varphi^{-(8+2h)} .       \tag{5}
\]
There is no assumption that the wrappers are constant or efficiently discoverable for this inequality. If there are polynomially many such baseline-cancelled traces of polynomial length, any rescaling with polynomial sum of absolute coefficients, or any decoder with polynomial Lipschitz constant in their sup norm, leaves only a negligible dependence on their measured residuals. At inverse-polynomial additive accuracy, the all-zero residual answer is consistent with *every* such trace specification on this hard subclass. In particular a compiler intending to recover the constant gap from those residuals, with no answer-dependent baseline information at zero residual, cannot work. This remains true if it chose contexts after examining the whole word. One may strip the known writhe phase when using complex Markov-closure Jones values, or use their phase-insensitive modulus; multiplying by a unit phase does not enhance the trace effect.

There is a related filtering statement. Even selecting a word-dependent positive effect \(0\preceq F\preceq I\) and using
\(\tau(F\rho(b))/\tau(F)\) rather than the uniform trace gives
\[
  \left|\frac{\tau(F\rho(b))}{\tau(F)}-1\right|
       \le \frac{5\varphi^{-(8+2h)}}{\tau(F)} .
\]
Thus a postselection of inverse-polynomial probability in the Markov mixture, no matter how chosen from the input word, is not enough for this one-use signal. A filter that succeeds only on the exponentially rare sector can evade the error bound, but it must then provide a different additive scale.

The restriction is essential: (5) does not concern algorithms that open and rewrite the internals, compile a new representation of the whole input, use different code states or reweight by exponential factors with exact arithmetic. It is not a DQC1/BQP separation or a general classical lower bound. A still-open effective-access problem is how to recognize and then evaluate such an aligned sector without sampling at its original normalized-trace weight.

## Reproduction

[The dependency-free checker](./verify_jones_rare_cap_markov.py) counts the fixed sectors and determinant phases, checks the braid-pair transport in the free-group Artin action, verifies the exact weighted projector and marker defect via path enumeration at small widths, and checks the conjunction block identity. It exemplifies the algebra, not a substitute for the uniform compilation and norm proof.
