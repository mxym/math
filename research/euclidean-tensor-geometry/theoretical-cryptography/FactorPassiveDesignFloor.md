# A sharp collision floor for passive-ancilla design mixing

Let an arbitrary pure input on A⊗B pass through a unitary two-design on A alone, and then through a **fixed** equal-rank projective readout on the full system. Write d = dim A ≥ 2 and R for the rank left in each readout branch. The minimum possible mean chi-squared defect of the readout from uniform is

    (d/R − 1)/(d+1),                    when R divides d.

This minimum holds for every pure input if one is free to choose the readout. No dimension bound, stabilizer assumption, or restriction on the Schmidt coefficients is needed for the passive ancilla B. Even joint non-Pauli projectors cannot lower the floor. We prove the bound for every R and give an exact decomposition of its excess into three nonnegative terms. The sharpness claim here uses R dividing d, as in the qubit case R=2^k≤d.

This identifies a specific obstacle in the [neutral-mixer compile](FactorNeutralPauliMixer.md): adding a passive entangled register and changing the cleanup to a fixed joint projection cannot improve its asymptotic two-design floor at unchanged logical deficit. It does not rule out a deliberately non-design compiler, a larger retained rank, or flag-dependent cleanup. It is not a separation of complexity classes.

## 1. Choi effects and two-copy contractions

Let b=dim B. There are M=db/R outcomes in a complete orthogonal decomposition with projectors Π_j of rank R. For a unitary U on A let p_j(U) be the actual probability of outcome j on (U⊗I)|ψ⟩. Use an unnormalised maximally entangled vector |I⟩=sum_i |i,i⟩ on A⊗A′, with dim A′=d. There is a map T:A′→B such that |ψ⟩=(I⊗T)|I⟩ and Tr(T†T)=1. Define

    E_j=(I⊗T†)Π_j(I⊗T),   t_j=Tr E_j,   h_j=Tr(E_j²),
    a_j=Tr[(Tr_(A′) E_j)²],   b_j=Tr[(Tr_A E_j)²].

Each E_j is positive semidefinite and rank at most R, including when T has a kernel. Write |U⟩=(U⊗I)|I⟩. Then p_j(U)=⟨U|E_j|U⟩. On two copies, let F and G swap the A factors and the A′ factors, respectively. For Haar U, or any exact unitary two-design on A, the Choi moments are

    E_U |U⟩⟨U| = I/d,
    E_U (|U⟩⟨U|)^(⊗2) = [I + FG − (F+G)/d]/(d²−1).

The second formula is the two-copy case of [Collins and Śniady's Haar integration](https://arxiv.org/abs/math-ph/0402073). It also follows by applying the two-copy Haar twirl on A to |I⟩⟨I|^(⊗2): the symmetric and antisymmetric projectors P_± on A are paired with the same projectors on A′, and each A block is replaced by P_±/Tr P_±. Their dimensions are d(d±1)/2, giving the displayed coefficients. Thus, with `bar p_j = E_U p_j(U)=t_j/d`,

    E_U p_j(U)² = [t_j² + h_j − (a_j+b_j)/d]/(d²−1)
               = (t_j²+h_j)/(d(d+1)) + D_j/[d(d²−1)],

where D_j=t_j²+h_j−a_j−b_j. This D_j is nonnegative: it equals the trace of (E_j⊗E_j)(I−F)(I−G), and (I−F)(I−G) is four times an orthogonal projection. It is the q=2 linear-entropy subadditivity from [Audenaert's more general q-entropy theorem](https://arxiv.org/abs/0705.1276), with a proof here for the required case. Also h_j≥t_j²/R by the rank bound and Cauchy–Schwarz on the eigenvalues.

## 2. The exact excess and equality

Let u be uniform on M outcomes and set c=d(1+1/R)/(d+1). Multiply the second-moment equality by M, sum, and subtract one to obtain

    E_U χ²(p(U) || u)
      = (d/R−1)/(d+1)
        + c χ²(bar p || u)
        + [M/(d(d+1))] sum_j (h_j−t_j²/R)
        + [M/(d(d²−1))] sum_j D_j.

Every term after the floor is nonnegative. In particular the flatness of the **mean** distribution by itself does not lower the mean flatness defect, and neither does unlimited entanglement with the passive system. This distinction is important: an average channel can give exactly uniform marginals while the conditional channels still have a positive mean defect.

Equality requires equal t_j=d/M, equal nonzero eigenvalues of E_j of full rank R, and D_j=0 in every outcome. The last condition holds exactly when the range of E_j is contained in a subspace of the form |a⟩⊗A′ or A⊗|a′⟩. Indeed E_j⊗E_j is positive and trace zero against the projection onto the double-antisymmetric subspace iff its support is in the projection's kernel. For every v in the range, applying this to v⊗v forces v to be a product vector, by its Schmidt decomposition or the vanishing of all its 2×2 minors. A linear subspace consisting of product vectors has one factor fixed: two product vectors with both factors linearly independent would have a nonproduct sum. Comparing all pairs with one nonzero vector also excludes mixing the two different fixed-factor choices nontrivially. Conversely, a common one-dimensional factor immediately annihilates the corresponding antisymmetric projection.

To attain equality for a given |ψ⟩ when R divides d, fix any partition of A into orthogonal rank-R blocks P_i. Choose an orthonormal basis |s⟩ of B in which every diagonal entry of TT† is 1/b; the discrete Fourier transform of an eigenbasis has this property. Use Π_(i,s)=P_i⊗|s⟩⟨s|. Then E_(i,s)=P_i⊗T†|s⟩⟨s|T is a nonnegative multiple of a rank-R projector with its second factor fixed, and all traces are R/b. This proves sharpness for every pure |ψ⟩. It is an existence construction, not a claim that an arbitrary unknown input's Schmidt basis can be found efficiently. It also explains why R=d allows zero: one can leave the entire active system untouched by the measurement.

## 3. Consequence for a calibrated compiler

In the qubit setting m active qubits give d=2^m, and leaving k total logical qubits gives R=2^k. At k=1 and m≥2 the lower bound is at least 1/5 and tends to 1/2, even if the original cleanup is replaced by a nonlocal equal-rank projection over additional passive entangled qubits. It is strictly outside the [deterministic fixed-magic range χ²≤1/16](FactorExtremalSyndromeReadout.md). If the compile has equiprobable outcome flags and uses a common input and cleanup while the flagged active branch unitary varies, its full joint chi-squared defect against uniform equals the mean of the conditional defects used here. A flag determining new projectors or a new input does not fit that premise. A genuinely discarded mixed environment can also enlarge each pulled-back effect's rank; it is not a free pure passive ancilla of the fixed-deficit model.

The test is robust in a precise relative sense. Write Ω for the ensemble's unnormalised two-copy Choi moment and Ω_H for the Haar one. If Ω ⪰ (1−ε)Ω_H, taking traces against E_j⊗E_j shows that its mean chi-squared defect is at least

    (1−ε) d(1+1/R)/(d+1) − 1.

For a single logical qubit, to have χ²≤1/16 under the same flag model one needs ε≥1−17(d+1)/(24d) in this lower moment comparison, approaching 7/24 as m grows. This is a multiplicative moment condition. Ordinary additive error on the unnormalised collision probability, without compensating for the M syndrome outcomes, is not a dimension-independent guarantee of defect. The conclusion concerns this second-moment mixing route only; it gives no per-flag obstruction to a chosen exceptional unitary or certification of a general BQP compile.

Exact replay: `python3 verify_factor_passive_design_floor.py`. The checks compute 24 single-qubit Clifford moments independently using the 48 signed unit quaternions, contract the fourth-entry Haar index formula separately, and verify equality for rank blocks across unequal Schmidt spectra and passive dimensions. The proof above is not finite-dimensional evidence extrapolated to arbitrary d.
