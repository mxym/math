# Exact stabilizer recovery at bounded Pauli path dependence

A deterministic algorithm that finds **all signed Pauli stabilizers**, including accidental relations at fixed Clifford+T angles, without tomography or searching all Pauli labels. Its parameter is the nullity of a binary *path-coordinate* map, not the number of magic states, the state's unknown stabilizer nullity, or the strict chronological rank. This supplies additional exact relations available to state-dependent compilation; it does not solve general BQP decision.

## Results

1. Let \(m\) qubits be in a product of explicitly known states
   \[
   |\mu_j\rangle=\cos\theta_j|0\rangle+i\sin\theta_j|1\rangle,
   \qquad \theta_j\in(\pi/8)(2\mathbb Z+1).
   \]
   Postselect the positive eigenspace of a given signed Pauli stabilizer group of rank \(k\), with supplied or checked success probability \(p\ge2^{-k}\). The entire signed stabilizer group of the resulting nonzero normalized pure state can be generated in deterministic \(2^{O(k^2)}\operatorname{poly}(N)\) bit time from the product-state and check descriptions. Output is a polynomial-sized independent signed tableau, not an exponential listing.
2. For an \(n\)-qubit Clifford+T circuit on an explicitly supplied stabilizer input, express it as ordered odd Pauli rotations and move the Clifford frame to an endpoint. In coordinates where the input is \(|0^n\rangle\), let \(A\) be the binary matrix of the **X masks** of all \(m\) axes. The above algorithm recovers the exact output-state stabilizers, with \(k=m-\operatorname{rank}A\). Equivalently, \(A\) records axis labels modulo the input stabilizer space. It applies to every prefix with its own \(k\), which cannot increase when passing to an earlier chronological prefix.
3. With the full ordered Pauli label map (both X and Z) in place of \(A\), it likewise recovers all stabilizers of the unitary Choi state, and therefore its exact stabilizer nullity, in the same bound with \(k=m-\operatorname{rank}A_{\rm Choi}\).

If a known Clifford stage is factored out when writing the word, transport the result by its ordinary signed Pauli tableau. The circuit reductions in parts 2 and 3 have \(p=2^{-k}\) exactly. None requires a postselection oracle.

## 1. Complete low-support witnesses in the product coordinates

Let \(\mathcal H\) be the supplied signed check group, not containing \(-I\), with \(2^k\) elements. Its projector is
\[
 \Pi=2^{-k}\sum_{h\in\mathcal H}h.
\]
Put \(\mu=\bigotimes_j\mu_j\) and \(\psi=\Pi\mu/\sqrt p\), where \(p=\langle\mu|\Pi|\mu\rangle\). If a Hermitian Pauli \(Q\) anticommutes with a check, its expectation on \(\psi\) is zero. Otherwise
\[
 \langle\psi|Q|\psi\rangle=\frac1{2^kp}\sum_{h\in\mathcal H}
                                 \langle\mu|Qh|\mu\rangle .
\]
Each product term is zero if it contains a local \(X\) axis, or otherwise is a sign times \(2^{-w/2}\), where \(w\) counts its nonidentity sites (all \(Y\) or \(Z\)). This is because the local nonzero nonidentity Bloch components have magnitude \(1/\sqrt2\). The factor \(2^kp\) is explicitly computed the same way, so the probability condition and equality to either \(+1\) or \(-1\) can be checked exactly.

If \(Q\) is a stabilizer up to sign, the numerator has magnitude \(2^kp\); with \(2^k\) summands at least one has magnitude \(\ge p\ge2^{-k}\). Thus \(Qh\) in its check coset has local labels in \(\{I,Y,Z\}\) and weight at most \(2k\). Since \(h\) fixes \(\psi\), this representative has the same signed eigenvalue as \(Q\). To recover the full group it is enough to find all its such representatives, together with the checks. This uses exact unit magnitude: it does not infer a stabilizer from a nearly extremal expectation.

## 2. Quotient the low-weight search by permutations

For each position record the ordered tuple of its local Pauli labels in the \(k\) check generators, and its one-qubit magic state up to phase. There are at most \(4^{k+1}\) types: the four odd angles modulo \(8\) in units of \(\pi/8\), and one of four unsigned local labels for each check. Actual generator signs are kept globally. Permuting sites within a type leaves each signed check and the input product ray invariant. It leaves the projected ray invariant as well.

A template specifies, in each type, how many of its sites carry \(Y\) and how many carry \(Z\), with total at most \(2k\), respecting the type size. The number of templates is at most
\[
 \binom{2\cdot 4^{k+1}+2k}{2k}=2^{O(k^2)} .
\]
Check one representative per template using the exact sum, at cost \(2^k\operatorname{poly}(N)\). No need to enumerate its permutations. A successful template contributes the signed representative itself and, for each pair of distinct local labels \(a,b\) present in a type, all two-site differences with local label \(a+b\) at the two selected positions. Here addition is of binary Pauli labels, not a multiplication without phases.

More explicitly, for each such pair, choose one pivot position of the type and each other position in turn. Permute a representative so that \(a,b\) occupy the pivot and the other position, then multiply its two Hermitian Pauli words before and after swapping those positions. They have the same signed eigenvalue on \(\psi\), so their product has eigenvalue \(+1\); ordinary Pauli multiplication gives the correct global sign. This realizes the signed difference. Differences using two nonpivot positions have labels given by the sum of two pivot differences. Every permutation is a product of transpositions, so these generators and one representative span the full label orbit. Since a nonzero state cannot have two different stabilizer signs for the same label, spanning labels with valid \(+1\) representatives suffices for the whole signed group. Binary elimination with sign tracking now outputs independent generators. Only a polynomial number of Pauli operations per template is needed.

Arithmetic is in \(\mathbb Q(\sqrt 2)\) with a common denominator a power of \(\sqrt2\) of exponent \(O(m)\). Coefficients of the sum add at most \(k+O(1)\) bits. Checking commutation and equality to either sign is exact polynomial bit work per term, so the template bound is the stated total complexity. Position permutations are a mathematical compression of candidate witnesses, not operations on the physical circuit.

## 3. From a Clifford+T word to uniform-rank projection

After a stabilizer Clifford change of input frame, assume input \(|0^n\rangle\). Write the rotation word in algebraic order, with \(A\) the X-mask map. In the sine/cosine expansion, the selector \(a\) contributes the magic-product coefficient \(\mu_a\), a scalar \(i^{f(a)}\) from the ordered Pauli word, and a computational basis vector \(|Aa\rangle\). The phase \(f\) modulo four is a sum of one-site linear exponents and twice a sum of two-site Boolean products (from normal ordering the \(X,Z\) Paulis). It is thus implemented by a Clifford diagonal gate. Choose coordinates \(y\) for the image of \(A\) and a linear complement giving extra coordinates \(t\) such that \(a\mapsto(y,t)\) is invertible with \(\dim t=k\). Apply the phase followed by this CNOT basis transformation on the \(m\) coefficient qubits; call their product \(E\). Contracting \(t\) in the \(\langle+^k|\) basis produces the exact output in image coordinates multiplied by \(2^{-k/2}\), as the factor is the same for every selector. Its norm squared is \(2^{-k}\), since the original rotation word is unitary and the fixed input is normalized.

Pull the \(k\) commuting \(X_t\) checks back through \(E\) and run the algorithm on the magic product. Conjugate the result back through \(E\). The projected state after \(E\) is a product of the desired state on \(y\) with \(|+^k\rangle_t\), so every Pauli stabilizer has \(I\) or \(X\) factors on \(t\); strip these factors, with their known signs, to recover the exact group on \(y\). Append the stabilizers of any extra initialized output-coordinate zeros and undo the data-coordinate changes. In particular no conditionally selected distribution is being interpreted as an unconditional sampler.

Exactly the same contraction works for the normalized Choi vector by mapping \(a\) to its full Pauli word label in the Bell basis. The normal-order scalar is the same type of Clifford phase and all full operator-label basis vectors are orthonormal. The normalized Choi vector again has norm one, proving the same exact selection scale. This recovers its full stabilizer group even when Pauli axes are dependent. For independent labels \(k=0\), it reduces to the product-Choi description in [the independent-axis note](FactorIndependentPauliCosets.md).

## 4. Use and limitations

A uniform sufficient stabilizer at each prefix simply survives if it commutes with all already applied axes. For fixed angles the complete group can be strictly larger. For example on \(|00\rangle\) the two distinct axes \(X_1\), \(X_1Z_2\) with the same \(\pi/8\) angle act as two \(X_1\) rotations and give a \(Y_1\) eigenstate. Here \(k=1\); \(Y_1\) is obtained by the exact test and is not a surviving initial \(Z\) relation. Such relations can be used to certify more fixed-input rewrites than the all-angle safe subgroup. They must be rechecked on any modified prefix where they are used. The later circuit can have greater defect, and this note does not say that feeding these relations into a general compiler will give small remaining rank or character count. Indeed for a single Pauli readout the existing quotient-rank method can be faster; full signed stabilizer recovery is the additional task here.

Classical stabilizer-group recovery is known for other descriptions, such as matrix product states (Lami and Collura, [arXiv:2401.16481](https://arxiv.org/abs/2401.16481)), and unitary stabilizer nullity is studied by Jiang and Wang, [arXiv:2103.09999](https://arxiv.org/abs/2103.09999). The parameter and method here are instead the number of uniformly projected product-magic checks and their permutation types, not the available tensor bond width, access to Bell samples, or prior small output nullity. The [MASQ compiler](https://arxiv.org/abs/2611.22232v2) uses already available stabilizer relations for elimination; this result supplies an exact recovery procedure in a specified regime.

Finite replay: run python3 verify_factor_projected_magic_stabilizers.py (normal mode; imports exact Pauli helpers from the ordered-dilation verifier). The checker builds the selector projector directly from its Gram matrix, compares all recovered small stabilizer groups with literal enumeration of every Pauli, and pulls back all small physical observables to compare with direct Heisenberg expansion.
