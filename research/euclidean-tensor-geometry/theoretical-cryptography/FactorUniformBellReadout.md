# Uniform Bell syndromes: exact conditioning, readout bounds, and a gap-specific simulation

A uniform rare syndrome is not necessarily expensive to condition on. Here a supplied Bell-pair product source gives an exact sampler after linear postselection, with no factor equal to the inverse success probability. The same model allows a normalized arbitrary Pauli readout to be estimated in randomized polynomial time, and has a deterministic obstruction to large bias for many particular off-diagonal flips. But exact normalized bias is still #P-hard even for triangular check systems. This separates the achievable bounded-error algorithm from exact simulation and from deterministic P. It is not a compiler theorem for arbitrary BQP.

## Exact conditioning without rare-event rejection

Use identical product magic inputs as in [FactorBellColourSyndrome.md](FactorBellColourSyndrome.md) and a supplied partition into m pairs. In the standard Bell basis labeled by binary outcomes of XX and ZZ, the pair state has amplitudes

    φ(00)=1/2, φ(01)=i/2, φ(10)=1/√2, φ(11)=0.

For example the basis map is Hadamard on the first bit followed by CNOT to the second. The heavy point is c=10. Its probability law is the fair mixture of the uniform distributions on lines c+span(v_0) and c+span(v_1), for v_0=10 and v_1=11. Thus draw r∈F₂^m uniformly; then draw independent fair s_i and set x_i=c+s_i v_(r_i). Let A be the d-row independent binary check matrix on the 2m Bell bits, and B the syndrome A x (overall check signs just translate B). Assume B is uniform; its probability at any requested value b is exactly 2^-d.

For fixed seed r, let A_r have column i equal to the image under A of v_(r_i) at site i. The conditional law of B given r is uniform on Ac^m+im A_r. Every affine component contains the same point Ac^m. Consequently

    Pr(B=Ac^m) = E_r 2^(-rank A_r) ≥ 2^-d.

Equality holds only if every choice has full row rank; conversely full rank makes B uniform. The seed distribution therefore remains uniform after conditioning on any b. For each fair seed, solve A_r s=b+Ac^m by Gaussian elimination and sample uniformly in its affine solution space. Then x is an exact classical sample from the conditioned Bell-coordinate distribution using a polynomial number of fair bits and operations, even when d is linear in m. The algorithm takes uniformity as a structural premise, not an assertion that checking it for an arbitrary A is easy.

The same argument works for any efficiently sampleable mixture of uniform affine flats with a common point and efficient bases. A stability version uses only common-point mass: if it is at most (1+ε)2^-d with ε<1/2, the fraction of prior deficient seeds is at most ε because E(2^(d−rank)−1)≤ε. For any b the total conditional mass at full-rank seeds is at least (1−ε)2^-d in unnormalized units, and the entire conditional deficient-seed fraction is at most 2ε/(1−ε). Indeed its numerator, multiplied by 2^d, is bounded by E[2^(d−rank)1_deficient]≤2ε. Sample after discarding deficient seeds to get the stated total variation error. Only the exact uniform case is needed below.

## A normalized arbitrary Pauli

In the same Bell basis the normalized postselected pure state has amplitudes proportional to 1_[Ax=b] ∏_i φ(x_i). Consider an output Pauli O=i^κ X^f Z^z on these coordinate qubits, with its actual Hermitian phase. If Af≠0 its projected expectation is zero. Otherwise, at an exact sample x from the conditioned basis distribution estimate the real part of

    i^κ (-1)^(z·x) · conjugate(φ_product(x+f)/φ_product(x)).

It is defined at all sampled x. Its mean is the exact normalized Pauli expectation. Its absolute square has expectation at most one: taking the ratio cancels the source mass, and x↦x+f maps injectively within the same postselected syndrome. The algebraic number in a sample has polynomial bit length, since the amplitude table is fixed and the factors are roots of unity and powers of √2. Sample averages and median amplification therefore yield additive accuracy η with failure δ using O(η^-2 log(1/δ)) samples and polynomial bit work. No precision proportional to 2^-d is imposed. This is the usual computationally tractable-state estimator (see [Van den Nest](https://arxiv.org/abs/0911.1624)); the conditional sampler just proved supplies its nontrivial premise here. A single normalized constant-gap Pauli decision in this supplied class is consequently in randomized polynomial time, not thereby in deterministic polynomial time.

There is also an exact absolute bound. At each pair where f_i≠0, the two nonzero factors of conjugate φ(x_i+f_i)φ(x_i) are the two points of S∩(S+f_i), with S={00,01,10}. They form an affine line of direction f_i. In absolute value the local sum of the two masses is 1/√2 when they are the heavy point and a light point, and 1/2 when they are the two light points. Their ratio of phases is a sign, since the original amplitudes have phases 1 or i; multiplying by the Z character keeps this a signed linear character on the line.

Let a be the number of heavy–light flipped pairs and b' the number of light–light flipped pairs. Resolve the two-line mixtures at unflipped sites only. For each choice, the numerator is a known scalar times a signed character sum on one affine linear syndrome system. Use its column for the intersection line at each flipped pair. Every heavy–light direction is one of the original two choices, so a full-rank reference is available by using those directions and arbitrary original choices at the b' light–light sites. Replacing their columns by the light–light directions can reduce rank by at most b'. Each affine branch consequently has probability at most 2^(-(d−b')) for the requested syndrome (or zero), and its character expectation is at most that probability in modulus. Dividing by 2^-d cancels the factor (1/2)^b' from the light–light sites, proving

    |<O>_conditional| ≤ 2^(-a/2).

This calculation also gives an exact contribution for each mixture choice with one Gaussian solve, even if the number of choices is large. In particular a 1/3-gap Pauli readout can flip a heavy point to a light point on at most three pairs, regardless of how many light–light flips it uses. The bound is sharp unprojected on the heavy–light factors with phases aligned. Light–light flips cannot be counted the same way: postselect the XX bit to zero on every pair (a uniform syndrome); then each remaining light pair state is (|00>+i|01>)/√2. The product of Y on their second Bell bits has expectation one and flips both lights on every pair.

## Even a triangular uniform system can have #P-hard exact bias

The distinction between bounded-error readout and exact arithmetic persists under a full-rank condition that is syntactically evident. Consider a topologically ordered stochastic binary program

    z_i = r_i s_i,   s_i = t_i + sum_(j<i) V_ij z_j,

where fresh r_i are all independent and fair. In the Bell mixture notation above each coordinate pair's outcomes are (1+s_i, r_i s_i). The program is exactly the conditional law obtained from the m checks

    x_i[first] + sum_(j<i) V_ij x_j[second] = 1+t_i.

For every mixture seed the coefficient matrix in the unknown s_i is triangular with diagonal one. Hence all joint syndromes are uniform and the specified syndrome has exactly probability 2^-m. The right-hand constants are just signed Pauli generators built from Bell XX and ZZ. An output product of ZZ on selected pairs gives the expected sign of any indicated parity of z_i.

Reduce a classical Boolean circuit C on n input bits, written with affine gates and k AND gates. Realize the fair inputs as z_i=r_i by s_i=1. All affine wires can be kept as explicit affine forms in existing z bits. To simulate an AND of stored affine wires X,Y, create two more program rows with respective s values Y,1+Y. Their resulting bits z,z' have exactly one active fair bit and one forced zero. Record the linear consistency test z+z'+X=0. Conditional on any previous values, this test holds with probability 1/2; whenever it holds, z equals X·Y. Use z as the gate output and continue. The tests need not be conditioned on explicitly while generating the program. Add the final affine test 1+output=0.

At the end, for every recorded linear test ℓ add one fresh row with s=ℓ, and take the parity of all their z bits as the output sign. Averaging their independent challenge coins sends this sign to the indicator that all tests passed. Sequentially conditioning on previous consistency tests, each AND introduces exactly a 1/2 success factor independent of the fair circuit input. The resulting *normalized* diagonal Pauli expectation is exactly

    2^(-n-k) · # {inputs accepted by C}.

The check list and output Pauli have polynomial descriptions. This is #P-hard exact arithmetic and NP-hard exact nonzero testing, with a known uniform denominator and one output Pauli. It does not make the significant gap constant: the 2^-k consistency factor is real, and replacing it with free postselection would no longer be a bounded-error simulation. On the actual constant-gap domain the randomized estimator above remains valid. Thus the known uniform mass and cheap conditional sampler remove a major bottleneck in a positive direction, but do not imply exact evaluation or deterministic simulation. No general compiler to this pair-basis class, or derandomization of its estimator at fixed gap, is provided.

Exact finite replay: run `python3 verify_factor_uniform_bell_readout.py` in normal mode. It checks latent-mixture counts and exact normalized Bell amplitudes, 357 arbitrary Pauli numerators by both direct enumeration and the affine character formula, the sharp many-light case, and four uniform triangular counting programs, including direct amplitude checks of the smallest programs. These are independent finite checks of the formulas, not an estimate of a general complexity-class equality.
