# A universal gap-preserving compiler with globally bounded syndrome collision

There is a deterministic polynomial-bit-time mapping from an arbitrary ordinary bounded-error quantum circuit to a product-magic Pauli readout with the following simultaneous properties. Here k≥1, s≥1, and any optional extra mixing precision ℓ≥0 are supplied in unary, and N is the number of product-magic inputs in the constructed instance.

* The commuting check group has rank N−k, and the normalized selected Pauli readout has the original decision sign at a fixed constant gap.
* The prescribed syndrome has probability between (1−2^−s)·2^−(N−k) and 2^−(N−k).
* Over **all** syndromes, chi-squared divergence from uniform is strictly less than 2^−k. More precisely it can lie within any requested inverse-exponential additive precision of (2^(M−k)−1)/(2^M+1), for an explicit physical intermediate width M.

For k=1 this advances the selected-branch result to a true global bound below 1/2 while keeping one logical qubit. It does not reach the below-1/16 regime of the [sharp stability theorem](FactorGlobalSyndromeStability.md). At higher k the global divergence becomes small, but the raised logical deficit is a different simulation problem. The construction is not a deterministic classical readout solver.

## 1. A neutral rotation pair

Let P be a signed Hermitian Pauli on M physical qubits and R_P(δ)=exp(i δ πP/8) for δ∈{±1}. Append a pair R_P(+1), R_P(−1) to a stipulated circuit exactly as written, without combining or deleting them. They cancel exactly at the stipulated signs, so any number of pairs has no effect at the prescribed sign branch.

Independently and uniformly changing the sign of each physical rotation has a different, exact second-moment effect. For a fixed post-rotation Hermitian Pauli Q and any fixed pre-rotation state ρ, if Q commutes with P the mean square of its expectation does not change. If they anticommute, conjugation yields a signed sum of Q and the Hermitian Pauli with unsigned label P+Q, with coefficients 1/√2 and ±1/√2. Therefore

    E_δ [ tr(ρ R_P(δ)† Q R_P(δ))² ]
      = (tr(ρQ)² + tr(ρQ')²)/2,

where Q' has unsigned label P+Q; its sign does not matter. In unsigned F₂^(2M) symplectic labels, the map T_P v=v+[v,P]P is an involutive Clifford transvection. A random sign thus gives the exact averaging operator A_P=(I+T_P)/2 on the squared-expectation function. A pair with independent sign changes gives A_P²=A_P. This identity concerns squares of individual Pauli expectations; it does not assert a unitary-design property of the circuit ensemble.

## 2. A fixed polynomial mixing schedule

Use all nonidentity unsigned axes of weight one or two, a set of size g=3M+9 binom(M,2), in a fixed explicit order. There is a diameter bound D=30M² for their transvections as generators of Sp(2M,2):

* Local basis swaps X↔Z are T_Y, and other local label changes use a one-site transvection. The unsigned CZ on i,j is the product T_(Z_i) T_(Z_j) T_(Z_i+Z_j), since these commute and add x_j to z_i and x_i to z_j. A CNOT uses CZ and two local swaps, and a SWAP uses three CNOTs.
* For a symplectic matrix, make its first X column X_1 by rotating all its nonzero local labels to X, swapping one occupied site to 1 if needed, then clearing other X's by CNOTs from 1. Its first Z column now has z_1=1. Rotate the remaining local labels of that column to Z, clear them by CNOTs toward 1 (fixing X_1), and use T_(X_1) to clear x_1 if needed. With both columns fixed, the matrix acts on their symplectic orthogonal complement; recurse. A stage on j sites uses at most 12j+16 generators, so the bound follows. The same first-column procedure proves transitivity on nonzero labels.

Here is a spectral proof for the **fixed-order sweep**, with no random choice of axes. On the group with uniform probability, let f have mean zero and A_i average a function with its right translate by the i-th involution. These are orthogonal projections. For independent uniform x,y write y=xh and express each h by a chosen word of length at most D. Cauchy–Schwarz on the telescoping differences, then averaging x and h, yields

    2||f||₂² = E_(x,y) |f(x)−f(y)|²
      ≤ D² sum_i E_x |f(x T_i)−f(x)|²
      = 4D² sum_i ||(I−A_i)f||₂².

Let f_i=A_i f_(i−1), f_0=f, and q_i=f_(i−1)−f_i. The norm loss of the sweep is exactly sum_i ||q_i||₂². Also ||(I−A_i)f||₂≤sum_(j≤i)||q_j||₂, so the sum of its squares over i is at most g² times the norm loss. Hence one sweep contracts the squared norm of a mean-zero function by a factor at most 1−1/(2D²g²). The same estimate holds on the nonzero-Pauli action by lifting a function F to f(x)=F(x^−1 v_0), which preserves its uniform mean and norm and intertwines the involutions. It holds for either order of a sweep.

The normalized density of a point mass on the 4^M−1 nonzero labels has mean-zero deviation of norm less than 2^M. After

    J = 4D²g² (3M+ℓ+4)

complete sweeps, its distance from uniform in total variation is at most 2^−(2M+ℓ+4) for any integer ℓ≥0, even using the coarser bound without the additional factor 1/2 from converting L² to total variation. Indeed the norm contracts by at most exp(−1/(4D²g²)) per sweep and exp(−a)≤2^−a for a≥0. This is a large but explicit polynomial-size schedule of cancelling physical rotation pairs, with deterministic generation time polynomial in M+ℓ. It is not a claim that enumerating all the signs is efficient.

## 3. Compile and preserve the prescribed branch

Take an amplified instance of ordinary BQP with error ε≤min(1/4,2^(−s−2)), using standard uniform exact Clifford+T and reversible majority. If p_0,p_1 are its answer probabilities, coherently copy the designated answer of V|0⟩ to a fresh output qubit and undo V on the junk. Let m be the total number of qubits including that copied output; pad a dummy workspace bit if necessary to ensure m≥2. The amplitudes of the states with all junk zero and copied bit 0 or 1 are exactly p_0,p_1, respectively. Their total squared mass q=p_0²+p_1² satisfies 1−2ε≤q≤1, and their conditional Pauli Z gap is no smaller than that of the original decision.

Now, as **physical prepared spectator states** before word compilation, append m−1 pairs of standard odd-π/8 magic qubits, selecting Z=+ on the first and Z=− on the second of each pair. Each specified pair mass is exactly 1/8. Also append k−1 unmeasured zero spectators. The total physical width is M=3(m−1)+k. Select the prescribed pattern on all but the copied output and the k−1 spectators. In the stipulated unitary this cleanup has mass (1/8)^(m−1)q=2^−(M−k)q. Its normalized readout is unchanged. Append on all M sites the neutral mixer of §2 after all these preparations, with no change to this stipulated state or its selected cleanup.

Compile this whole unitary via the [Pauli word representation](FactorCalibratedLogicalReadout.md). Write it with fixed Clifford C on the left and t ordered odd-angle Pauli rotations on the right. Each term in its expansion has a binary word e, a diagonal-Clifford phase, and output basis label Xe before C, where X records the X masks of those rotations. The mixer includes all single-site physical Pauli axes; their conjugates by C span the full Pauli label space, so X has rank M. Each mixer axis can be implemented by a Clifford-conjugated single-qubit odd rotation, without regard to the overall irrelevant global phase. For word compilation the pairs are retained in the stipulated gate list. A linear binary change of coordinates on e thus leaves M logical physical coordinates and t−M complementary coordinates. The latter are projected in the X basis. Their flag syndromes b have exactly uniform probability 2^−(t−M). In a given b the normalized decoded state is the full stipulated unitary with a known binary vector of angle sign modifications. This follows directly by inserting that flag's linear character in the word expansion, i.e. flipping the corresponding angles of unitary rotations. No normalized state or its amplitudes need be classically computed.

The terminal M−k cleanup measurements and Pauli readout are pulled back onto the coefficient inputs by the same fixed Clifford word decoder. The flags and cleanup form an independent commuting check group of rank (t−M)+(M−k)=t−k, on N=t coefficient magic qubits. All chosen signs and the observable are explicit binary tableau data. The desired joint syndrome starts with the stipulated word flags and then the described cleanup, with exact mass 2^−(t−M)·2^−(M−k)q. Thus the two first guarantees follow with no normalization assumption about other branches. All gate lists, the binary changes of coordinates and the signed tableau are of polynomial size and are calculated by explicitly bounded loops and binary elimination.

## 4. The global collision estimate uses every branch

Write p(c|b) for the physical cleanup distribution under the modified-sign unitary decoded at b, over its M−k terminal bits. Its Fourier coefficients are the expectations of the physical Z-products Q_u labeled by u∈F₂^(M−k). Since b is exactly uniform, Parseval on the c register gives the following divergence of the joint distribution from uniform:

    χ² = E_b [2^(M−k) sum_c p(c|b)² − 1]
       = sum_(u≠0) E_b [⟨Q_u⟩_b²].

The formal sign vectors of the word-flag syndromes form a linear transversal modulo the row space of X. Specifically a flag character is specified on ker X, with precisely row(X) as the kernel for the restriction of linear functionals, and the decoder chooses one extension per flag. Adding X^T v to a sign vector corresponds to conjugating the full pre-C word by Z^v, which fixes the computational zero input, and changes the physical output by the Pauli C Z^v C†. This can flip signs of Pauli expectations but does not change their squares. Therefore E_b of every squared expectation in the last display equals its average over **independent uniform changes of all t individual rotation signs**. This remains true when the fixed final Clifford does not preserve the computational basis.

Under that average, condition on all signs before the mixer; they yield an arbitrary pure physical state ρ. The mixer signs are independent, and §1 evolves each Q_u backwards as the fixed-order random transvection walk. By orthogonality of Pauli matrices and purity,

    sum_(nonidentity Q) tr(ρQ)² = 2^M−1.

For a uniform nonzero Pauli label, the mean square is consequently (2^M−1)/(4^M−1)=1/(2^M+1), independent of ρ. Each squared expectation is a function between 0 and 1, so its error at the finite mixing precision is bounded by the total variation in §2. Summing over at most 2^(M−k) terms yields

    | χ² − (2^(M−k)−1)/(2^M+1) | ≤ 2^−(M+ℓ+4).

The difference between 2^−k and the central value is (1+2^−k)/(2^M+1)>2^−(M+1), proving the strict upper bound. All precision is controlled by the length of the cancellation schedule. The compiler does not compute the expectations, acquire hidden characters, or use an oracle or a probabilistic classical step.

## Scope and precedent

The result uses ordinary uniform polynomial-size circuits; positive relative branch mass and the true output gap are retained, not just given additive probabilities. In the rank-one-deficit case the current deterministic theorem applies to χ²<1/16, not to χ²<1/2. In fact the selected word flag's cleanup distribution in this construction is not fully uniform (the calibrated physical pairs already have biased marginals), so reducing the mixing error alone cannot make this very construction exactly unbiased. The next question is whether a substantially different compiler gives the exact global condition, or whether a polynomial-bit-time readout theorem can exploit global bounded collision together with calibrated selected mass in a wider class. A simulation with the latter guarantees would suffice for the original P versus BQP question in the corresponding parameters.

[Cleve, Leung, Liu and Wang](https://www.rintonpress.com/xxqic16/qic-16-910/0721-0756.pdf) develop Pauli mixing in constructing designs; [Singal and Hsieh](https://arxiv.org/abs/2111.13678) study transvection random walks for approximate designs. The fixed-order polynomial sweep above is proved directly for the needed second moments. The compilation result uses these ideas differently: independently flipped signs of a physical word which is exactly identity on the stipulated branch, a flag-to-sign quotient, and physical calibration before the neutral pairs, to bound the global syndrome divergence while preserving that branch's exact quantum decision task.

Replay: `python3 verify_factor_neutral_pauli_mixer.py`. The standard-library finite checks enumerate small circuit sign variants exactly in Z[ζ_16], compare observable squares and collision terms to the transvection recurrence, verify quotient invariance, replay neutral-pair cancellation and calibrated physical cleanup, and independently enumerate the small symplectic generator actions. The all-size claims follow from the proof, not finite mixing trials.
