# Weak-angle calibration of arbitrary BQP and a fixed-magic substitution obstruction

Consider the commuting-Pauli readout model with one logical output and a stipulated true normalized decision gap. If the product source is allowed to use an explicitly specified common small angle θ=π/(8L) rather than the fixed π/8 magic angle, an arbitrary BQP circuit has a deterministic polynomial-size reduction with selected probability between (1−2^−s) times uniform and uniform and all-syndrome chi-squared defect O((G/L)^4). Here G is a polynomial-size exact rotation count determined before splitting, and the compiler takes L in unary. Thus the global defect in this variable-resource model can be made arbitrarily small to inverse-polynomial tolerance, preserving the decision task.

This is **not** a fixed-magic noiseless readout theorem or a proof of P=BQP. In particular a seemingly direct substitution to remove the variable resource is impossible: an exactly unbiased one-logical gadget using standard π/8 magic inputs cannot prepare a nonstabilizer output while keeping *all its outcomes* uniformly close to one-qubit stabilizer states, even with arbitrary syndrome-dependent Clifford byproducts. Such a gadget either has stabilizer outputs on every branch, or its mean squared-axis defect is at least (1−1/√2)/2. The proof below gives an explicit one-qubit circuit representation of the outcome ensemble.

## 1. A stipulated computation using a constrained Pauli alphabet

Take the amplified BQP computation V on m data qubits, with answer probabilities p_0,p_1 and error at most ε≤2^(−s−2). Apply V, the ordinary phase gate S=diag(1,i) on the answer bit, and V†. The all-zero amplitude of this physical data state is p_0+i p_1. In the standard [realification of complex Hilbert space](https://arxiv.org/abs/0810.1923), write complex components a+i b as a|0⟩_o+b|1⟩_o for a real auxiliary qubit o:

    U=A+iB  maps to  [[A,−B],[B,A]]

on that qubit and the data. Realification is multiplicative and preserves squared norms. In the realified stipulated computation the two amplitudes with data all zero are consequently p_0,p_1 on the output o. The conditional output sign has the original decision gap or better, and the clean-data mass is q=p_0²+p_1²∈[1−2ε,1]. No additional copied output bit is needed.

Prepare m physical calibration pairs, using a real Y-axis rotation of angle π/8 on each fresh site. On the pairs choose Z=+ followed by Z=−, so the specified mass of each pair is 1/8. Each pair is independent of the realification qubit because its preparation is real. There are M=3m+1 physical sites total; the selected cleanup checks Z on all M−1 data and calibration sites, with stipulated mass 2^−(M−1)q. Its Pauli decision is Z on o with the known convention for acceptance.

Let C=H on all these data and calibration sites and identity on o. Write the chosen full unitary as C W, and synthesize W in the following alphabet, with angles integer multiples of π/8:

    X_o, X_o X_j                       (on any non-output site j),
    Y_o Z_S                            (S a set of 0,1,2 non-output sites).

Axes may be negated to carry rotation signs. The synthesis preserves the realification on the stipulated signs. To see it, a real data Pauli P is realified as axis −Y_o P for the rotation exp(iθP), whereas an imaginary data Pauli P gives I_o P. Realified Z_j and Z_i Z_j rotations and a realified global phase already use the displayed Y_o class. The realified X_j rotation uses Y_o X_j, obtained by Clifford-conjugating X_o X_j with a Z_o quarter-turn of angle π/4. That Z_o turn itself is a conjugate of a Y_o turn by an X_o turn. A Y_j rotation with no factor on o is obtained by Clifford-conjugating X_o Z_j with a π/4 rotation about X_o X_j, since their product is proportional to Y_j. X_o Z_j in turn is obtained from Y_o Z_j using the same output quarter-turns. These conjugations are exact; choose the sign of the target angle according to the Pauli tableau.

For completeness, the standard complex Clifford+T gate set can be expressed by X_j, Z_j and Z_i Z_j rotations at multiples of π/8 and an overall phase of the same form. For H one uses R_Z(π/4) R_X(π/4) R_Z(π/4)=iH; for CZ use the commuting phase exp(iπ(1−Z_i)(1−Z_j)/4); then CNOT consists of CZ and two H's. T and S are a Z rotation and known phase. Those phases are realified as Y_o turns, so their effects on o are not discarded. The same construction includes the C† used in the stipulation and the real Y_j rotations used for calibration. Append cancelling rotation pairs so X_o and all X_o X_j occur at least once. Let G be the sum of absolute angle multipliers in π/8 units in this full description of W. All these operations, including classical knowledge of their signs and the selected branch, use only uniformly polynomial bit time.

Split each rotation of angle a·π/8 into |a|L signed rotations of angle θ=π/(8L) about its same axis. There are t=GL factors. Every split block multiplies to the original rotation when the signs are stipulated. It is essential that the **formal** word outcomes below can change the individual signs independently, not the single sign of a whole block.

## 2. The flag compiler and the fourth-order collision bound

Use the signed linear-coordinate [Pauli word compilation](FactorCalibratedLogicalReadout.md), now with product coefficient inputs cosθ|0⟩+i sinθ|1⟩ and predetermined local signs. These are explicitly specified algebraic states: the given unary L determines the root of unity ζ_(16L) that represents their amplitudes by half-sums and half-differences, so the input description does not contain any unspecified real number. The rank of the physical X-mask matrix is M, because X_o and all X_o X_j are present. The t−M word flags are jointly uniform: varying a flag inserts a linear character of the expansion bits, which flips some angle signs and still gives a unitary applied to the fixed zero state. The t−M flags and physical cleanup pull back to t−1 independent commuting Pauli checks on N=t weak-magic coefficient sites. The stipulated branch has exact mass 2^−(t−1)q and unchanged normalized decision, by construction. The signed local angle variants can be absorbed into the checks by physical Z conjugations on the resource sites.

As in [the neutral-mixer compiler](FactorNeutralPauliMixer.md), the joint chi-squared defect is

    χ² = sum_(u≠0) E_b [⟨Z(u)⟩_b²],

where Z(u) are the products of the physical terminal data checks. The flag b ranges over a transversal of the binary angle sign vectors modulo the physical X-mask row space. Translation by that space is conjugation of the pre-C word by a computational Z product; after C it changes the physical state by a Pauli. This preserves each squared expectation, so its flag average equals its average under all independent uniform sign changes.

For a random sign on a rotation θ with axis P, the backwards second-moment channel on unsigned Pauli labels is exactly

    (1−p) I + p T_P,       p=sin²(2θ),

where T_P(v)=v+[v,P]P is the binary symplectic transvection. This follows by squaring the two-term Pauli conjugation (the random sign cancels the cross terms); if P and the Pauli commute the transvection already fixes it. Thus sample one independent Bernoulli(p) choice per rotation. For a fixed sample, its transvections map the terminal subgroup under C to a binary isotropic subgroup, and the sum of squared Pauli expectations on the input |0⟩ equals the size of its intersection with the standard pure Z group. The initial terminal subgroup immediately before those backwards steps is W_X={pure X labels with x_o=0}, since C puts all measured Z's into X's.

There can be no nontrivial intersection created by fewer than four chosen transvections. To verify this, track a nonzero initial w=(x,0) in W_X. Each effective step (one that changes the label) adds the axis label; every allowed axis has X-mask coordinate 1 at o. Ending with pure Z requires an even number of effective steps. Zero effective steps cannot meet pure Z. For two effective steps with axes P_i=(x_i,z_i), P_j=(x_j,z_j), necessarily x=x_i+x_j is nonzero and the two commutation tests are

    a_i+x_j·z_i=1,   a_j+x_j·z_i=1,     a_i=x_i·z_i, a_j=x_j·z_j.

In particular the two axes must have the same a value. In the a=0 class both are pure X, so the first commutation is impossible. In the a=1 class their X masks are both precisely e_o, giving x=0. This rules out exactly two effective steps. Chosen ineffective transvections do not help.

A transvection changes the dimension of intersection with any fixed subspace by at most one: its difference from identity has rank at most one, so any subspace and its image share a subspace of codimension at most one in each. Starting with trivial intersection, if K is the number of chosen transvections, the number of nonidentity matches is at most 2^K−1 and is zero for K<4. Averaging and using the factorial-moment identity for K~Bin(t,p) gives

    χ² ≤ E[2^K 1_(K≥4)]
       ≤ binom(t,4) (2p)^4 (1+p)^(t−4)
       < 2 (G/L)^4            when L≥G.

Indeed p<1/L², tp<G/L, and t^4·16/4! times p^4 is a valid binomial bound. This yields any desired inverse-polynomial defect by a polynomial choice of L, while q is unaffected by the splitting. The elementary exact isolation bound for [general local Y/Z weights](FactorUniformityGapDeficit.md) scales with the smallest squared local axis weight, which here is p; it does not give an angle-independent threshold. In fact the stipulated word flag has a nonuniform cleanup distribution as long as a biased calibration pair exists.

The order four is real for the stated support mechanism. In backwards order on one data site j and o, the four axes Y_o Z_j, X_o, Y_o, X_o X_j take X_j to Z_j with all four steps effective. Splitting each into a block of L identical axes makes its net random transvection active precisely on an odd Bernoulli count, with probability [1−(1−2p)^L]/2=Θ(1/L). Thus the collision of this pure-X character can be Θ(L^−4) in the allowed alphabet. This is a claim about the collision mechanism, not a separate lower bound for every calibrated circuit.

## 3. Exactly unbiased fixed-angle one-logical gadgets have a rigid branch ensemble

Take any standard angle product source of n qubits and n−1 uniformly unbiased commuting Pauli checks, now measuring the magic of a retained pure logical qubit, not just its known Pauli sign. The [one-logical classification](FactorOneLogicalMagic.md) gives a symmetric graph B with a total order, a nonzero parity mask r with S=supp r, and B_ij=χ_i·1_[j∈S] for i earlier than j. On S, χ_i=B_ii∈{0,1}; outside S, χ_i=1 and B_ii=0. After removing the signed diagonal Clifford graph phases, the selected X-basis affine line is {y,y+r}. The two amplitudes have common mass 2^−(n−1).

Read the existing two-state calculation as a unitary on the prefix parity t. Write σ_i=(−1)^y_i times the known sign of the local angle θ=π/8. At each site, in the computational basis for t, the update matrix M_i for the product amplitudes is respectively

    i∈S, χ_i=0:     exp( i σ_i θ Z),
    i∈S, χ_i=1:     exp(−i σ_i θ Y),
    i∉S:            exp( i σ_i θ X).

For χ_i=0 in S the transfer is diagonal because t is unchanged and the pair phase is (−1)^(t u_i). For χ_i=1 in S the u_i=1 local factor is real because i^−1 cancels the input i, and the flip with sign (−1)^t is XZ=−iY. Outside S there is a flip and no pair phase. The final sum over t gives ⟨+|. More precisely after the unconditional common amplitude factor, α(y)=2^−((n−1)/2)⟨+|M(y)|0⟩ where M(y) is the ordered product with the first update on the right. Replacing y by y+r flips just the S signs, so M(y+r)=X M(y) X, and α(y+r)=2^−((n−1)/2)⟨+|M(y)|1⟩. The normalized logical vector is therefore M(y)^T|+⟩. The transpose just reverses the fixed order and may reverse a Pauli angle sign, which does not affect the argument below.

Sampling all y uniformly gives independent fair signs at the one-qubit rotations. Each actual syndrome is counted twice; its two representatives y and y+r differ on the normalized logical output by the logical X, a Clifford. Thus any Clifford-invariant quantity of the branch output can be averaged exactly in this independent sign circuit. This description concerns both amplitudes, with their relative phase, not merely the probabilities of different y.

## 4. A dimension-free gap from arbitrarily weak magic on all outcomes

For a pure single-qubit state v in Bloch coordinates, put D(v)=1−max_i v_i². This vanishes exactly at the six Pauli eigenstates, and is invariant under arbitrary Clifford byproducts. The positive-angle rotations above are Bloch rotations by π/4 about a coordinate axis with independent sign. Two consecutive rotations about the same coordinate axis have net angle 0 or ±π/2, hence are Clifford and can be stripped from the end when evaluating D on every branch. Repeat this stripping as long as the last two axes agree.

If no rotation remains the output is stabilizer. If one remains, the starting axis of |+⟩ is either the same, giving a stabilizer output, or is perpendicular, giving D=1/2 in both signs. Otherwise the last two axes a,b are distinct. The last sign is irrelevant to D for a fixed first sign, because the two options differ by a Clifford rotation of π/2 about a. Fix an earlier input v to these last two gates. For each of the two signs at b, the largest squared coordinate of the resulting state is the maximum of (u·v)² over the corresponding six backwards images of the coordinate axes. The maximum absolute dot product between one axis in the first set and one in the second set is 1/√2. In fact after a common orthogonal change this is the overlap of the sets

    {±X, (±Y±Z)/√2},    {±Z, (±Y±X)/√2},

taking a=X, b=Y by permuting coordinate names. Their dot products have absolute values at most 1/√2.

For any one unit vector u from the first set and w from the second set,

    ((u·v)²+(w·v)²)/2 ≤ (1+|u·w|)/2,

by the top eigenvalue of uu^T+ww^T. Taking the actual maximizing axes for each sign proves E[D]≥(1−1/√2)/2 even after conditioning on every preceding sign. Trailing Clifford pairs preserve D on each branch, so this bound also holds before stripping. This establishes the stated zero-or-constant-average gap.

In particular no exactly unbiased fixed-magic one-logical gadget can give a genuinely nonstabilizer target on its selected branch while making every branch's logical state tend to a stabilizer, even when each branch is allowed a separate Clifford correction. This rules out a direct uniformly weak resource substitution into §§1–2. It does not rule out joint multi-logical gadgets, approximate rather than exactly unbiased gadgets, or unrelated compilers and dequantizations. No general deterministic polytime readout algorithm is derived for the variable-angle model.

Replay: `python3 verify_factor_weak_angle_calibration.py`. The exact checks replay the allowed axis transformations and four-event minimum, the phase-sensitive realification, the one-logical two-amplitude transfer, and the two-sign angular comparison using exact arithmetic.
