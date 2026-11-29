# The calibrated low-collision one-logical readout class is AWPP

Consider classical uniform polynomial-time descriptions, one for each binary input x (and requested precision s in unary), of a product of N standard odd-π/8 magic states with N−1 independent commuting signed Pauli checks and a Pauli decision observable. Require a known selected syndrome with probability in

    [(1−2^−s) 2^−(N−1), 2^−(N−1)],

conditional decision probability at least 2/3 on yes inputs and at most 1/3 on no inputs, and global syndrome chi-squared divergence strictly less than 1/2. This defines a class of ordinary **languages**, with the guarantees for every input. The class is exactly AWPP. More generally the same statement with any fixed k≥1 holds using rank N−k, reference 2^−(N−k), and global divergence strictly below 2^−k.

The [neutral-mixer compiler](FactorNeutralPauliMixer.md) proved that this promise is attainable for ordinary BQP. The class equality below locates the strength of the **generic** calibrated readout problem more precisely. A polynomial-time classical algorithm correct on all of these promised descriptions would imply P=AWPP, not just P=BQP. This does not assert that BQP and AWPP differ, nor does it supply such an algorithm.

## 1. From AWPP to a clean two-amplitude circuit

Use the standard characterization of AWPP: there is a GapP function g and a polynomial q such that f(x)=g(x)/2^q(|x|) is in [0,1], at least 2/3 on yes inputs, at most 1/3 on no inputs. Its error can be reduced to ε≤2^(−s−2) by the majority polynomial for an odd number O(s) of repetitions. The numerator is still a GapP function of (x,1^s) and the denominator is an explicit power of two, by closure under polynomial-length signed sums and products. Indeed nondeterministically select a subset of successful trials of majority size, run either the GapP numerator machine or its complement-to-denominator machine at each trial, and multiply the signs. The Hoeffding bound for a Bernoulli variable at distance 1/6 from the threshold suffices. Thus no nonuniform rebuilding of the GapP machine for arbitrary precision is needed.

Write the amplified dyadic ratios as h_1/2^q and h_0/2^q, with h_0=2^q−h_1 and a known q now including the repetition factor. Both h_i are GapP; h_i are nonnegative and their sum is 2^q. They can be used as two simultaneously cleaned quantum amplitudes as follows.

Fix GapP counting machines for h_i, and take a known polynomial bound t≥q on the number of nondeterministic binary choices in either. For a string y of t candidate branch bits, simulate the corresponding machine reversibly and require the *unused* branching bits of y to be all zero. Each genuine computation path is now encoded by exactly one valid y. Attach one extra bit e. On a valid y assign the sign of the accepting/rejecting path, independent of e; on invalid y use (−1)^e. This is a polynomial-time Boolean phase rule. Its sum over y,e is exactly 2h_i, since all invalid y terms cancel. The simulation can be compiled reversibly, phase kicked, and undone, leaving its internal work bits zero.

Prepare an output qubit i in |+⟩, prepare the y,e registers in uniform superposition, and use the chosen phase rule controlled on i. Hadamard the y,e registers again. The amplitudes with every register except i set to zero are precisely

    α_i = h_i / (√2 · 2^t).

This uses only exact uniform Hadamard, reversible classical, and sign gates, hence exact Clifford+T. The cleanup mass is 2^−a Q, with explicit integer a=2(t−q)+1 and Q=(h_0/2^q)^2+(h_1/2^q)^2. We have 1−2ε≤Q≤1. Conditional on cleanup, measuring i has the same decision sign as the dyadic gap, with at least its original gap in absolute value, because if f=h_1/2^q then

    (f²−(1−f)²)/(f²+(1−f)²) = (2f−1)/Q.

In particular there is no requirement to compute either GapP numerator or physically sample the rare cleanup event in the reduction.

## 2. Calibrate either way, then mix

Let w be the number of existing physical cleanup sites, all but i. The prescribed cleanup probability has known relative factor 2^(w−a)Q compared with 2^−w. If w≥a, append w−a **physical** pairs of standard magic states, each with the selected Z signs + and −. Each pair divides the relative factor by exactly two, contributing probability 1/8 to a two-bit cleanup with uniform reference 1/4. If w<a, append a−w physical zero qubits with selected Z=+: each doubles the relative factor, contributing probability one to a one-bit cleanup with reference 1/2. These are distinct cases, and the powers are known integers. Next append k−1 unmeasured zero qubits if desired. The physical width M is polynomial, the number of terminal cleanup sites is M−k, and the stipulated branch has cleanup mass exactly 2^−(M−k)Q.

Append the fixed neutral mixer of [the bounded-collision compiler](FactorNeutralPauliMixer.md) to all M physical sites and use its Pauli word compilation *on the entire prepared circuit*. In particular all the calibrating qubits are included before the mixer, not as an independently multiplied final distribution. The rotation pairs cancel exactly at the stipulated signs and the output Pauli is unchanged. The proof in that compiler only needs the clean selected mass and gap of the stipulated state for its selected-branch part. Its global bound holds for any pure state before the mixer in each individual sign variant. It gives all the other asserted guarantees with χ²<2^−k, and gives exactly N−k independent checks. The unary-precision compiler is uniformly polynomial time. With s as requested, Q≥1−2ε≥1−2^−s.

## 3. The upper bound directly in the Pauli description

There is a short counting upper bound which needs no claim about approximate circuit gate sets. It is consistent with [Morimae and Nishimura's postBQP-aFP characterization of AWPP](https://arxiv.org/abs/1502.00067), but can be proved using exact signed Pauli expectations here.

Fix s=3 for the upper bound. Let d=N−k, Π the selected signed projector, and R the sign-selected Hermitian Pauli whose + outcome means acceptance. The gap excludes R anticommuting with any of the checks: in that case ΠRΠ=0. Let

    U = 2^d · Pr[selected check result and R=+].

It is in [0,1], is at least (7/8)(2/3)=7/12 on yes inputs, and at most 1/3 on no inputs. As R commutes, the probability is ⟨Π(I+R)/2⟩. Expanding the actual signed check group, including the specified signs, writes U as half the sum over h of ⟨h⟩+⟨hR⟩, where h includes its signed eigenvalue condition. Each expectation is zero if any local X appears; otherwise it is a computable sign times 2^−(weight/2). Its sign, type, and weight are polynomial-time binary tableau data. Consequently

    U = (A+B√2) / 2^T,   T=1+ceil(N/2),

with A and B GapP. In detail, after multiplication by 2^T, a nonvanishing expectation of even weight v contributes a signed integer 2^(T−1−v/2) to A. One of odd weight v gives 2^(T−1−ceil(v/2)) to B. Choose h and the identity-or-R term nondeterministically and count that known dyadic weight with sign. Such weighted sums are GapP: branch over enough extra bits to count the integer weight, with surplus cases cancelling between accept and reject. The absolute value of B is at most 2^(d+T).

Use a dyadic approximation to √2 with error ≤2^(−d−8), computed by integer square root of 2^(2(d+8)+1) and division by 2^(d+8). Replacing √2 by this dyadic gives a ratio V of a GapP numerator and a positive FP denominator, with |V−U|≤1/256. All weights involved have polynomial bit length. In particular Y=(V+1/128)/(1+2/128) belongs to [0,1]. On yes inputs Y is greater than 0.56 and on no inputs less than 0.36. Repeated majority of this GapP/FP ratio converts this fixed gap around 1/2 into the AWPP accuracy definition by the same closure argument as in §1. This upper bound uses the relative selected-mass promise, not the global collision bound; the latter is essential only to establish a representation falling in the restricted class on the lower-bound side.

## Consequence for the P versus BQP route

The two stages should be kept separate. An algorithm for the entire bounded-collision calibrated model would decide every ordinary AWPP language. An algorithm for the exact unbiased rank-(N−1) model is already available through [the one-logical classification](FactorOneLogicalMagic.md); the sharp stability result proves it also applies below χ²=1/16. Neither argument gives a new simulation in the intermediate regime, where a more structured BQP-only compilation or a different general algorithm remains necessary. This class equality also does not identify the complexity of the unpromised set of descriptions that happen to meet all checks; the language assertion quantifies over uniform promised descriptions on all actual inputs.

Replay: `python3 verify_factor_calibrated_awpp.py`. The dependency-free finite checks compare irregular signed path trees to the reversible phase sum, verify both directions of exact dyadic calibration, and evaluate the GapP coefficient conversion for small complete signed Pauli tables. They check arithmetic and branch construction, not the unbounded class equality, which follows from the proof.
