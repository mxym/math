# Finding unknown fault characters by coherent stabilizer sectors

The [representative-sector algorithm](FactorMaskStabilizerSectors.md) finds one unknown whole-operator fault character deterministically. For more than one character, choosing one representative loses information. Here is a separate, checkable **deterministic retrieval** condition for an unknown polynomial-size character list. It keeps the whole conditional coefficient state, not just an individual flip sector.

## 1. The exact search and what its certificate means

Use the real circuit and fault convention of the preceding note: each physical \(H_i\) may be followed by a binary \(Z_i\) fault, and the final observable is one \(Z\). The Pauli monomial \(X^xZ^z\) labels a basis \(|x,z\rangle\) of a \(2n\)-qubit coefficient register. The amplitude on that basis is the normalized Hilbert–Schmidt coefficient of the corresponding backward operator; this is a mathematical data structure, not a physical auxiliary operation of the supplied circuit.

For each nonzero **prefix of already recorded fault bits in backward order**, maintain one unnormalized coefficient state. The initial one is the terminal Pauli basis vector. At a masked Hadamard, append the value of \(x_i\) to the prefix by a computational-basis projection with both nonzero outcomes retained. Then apply the real Clifford action on the label registers: swap \(x_i,z_i\) with sign \((-1)^{x_i z_i}\). This is exactly the binary Fourier split at that fault position. Affine classical gates act by Clifford permutations and signs on the label registers. The branch weights are kept as amplitudes, not confused with probabilities.

At a diagonal cubic phase \(D_F\), first apply \(H^{\otimes n}\) to the \(z\)-coordinate register, calling the transformed coordinate \(a\). The operation in \((x,a)\) coordinates is multiplication by
\[
                         (-1)^{F(a)+F(a+x)}.
\]
At this point the current state, if the algorithm has not rejected, is a scalar times a stabilizer state. Its actual computational support \(\Omega\) in \((x,a)\) is affine and is computable from that tableau. The **derivative test** is whether \(F(a)+F(a+x)\), restricted to \(\Omega\), has Boolean degree at most two. This is computed exactly by parametrizing \(\Omega\) affinely, substituting and reducing binary squares. If it passes, extend the restricted quadratic to a quadratic on the ambient coordinates by a linear left inverse to the affine parametrization. Apply that Clifford diagonal, then undo the Fourier transform of \(z\). The extension need only agree on \(\Omega\), so this process is exact. If the test fails on any branch, report that this computational certificate failed, not that the operator has many characters.

**Theorem.** With a supplied integer cap \(K\), the search is deterministic. It either encounters a failed derivative test or too many branches, or returns all operator characters and their exact basis-input contributions. When \(K\) bounds the number of nonzero operator Fourier coefficients and all tests along the search pass, it succeeds in \(\operatorname{poly}(N,K)\) bit time, with no character or phase-tableau witness supplied. In particular it gives exact deterministic polynomial-time decision for any such ordinarily uniform family with \(K=\operatorname{poly}(N)\). The same character list works for the noiseless expectation and specified independent rational fault biases.

To see the cap claim, a nonzero branch at a prefix has a nonzero descendant at every later stage: unitary coefficient propagation preserves its norm, and the two complementary projections at the next fault cannot both vanish. Distinct prefixes never coalesce. Therefore every intermediate number of nonzero prefixes is bounded by the final nonzero character count. All tableau updates and affine ANFs above have polynomial size. The overall normalization of a branch is a stabilizer scalar with polynomial bit description; projection probabilities are \(0,1/2,1\). For the final readout one can avoid any numerical reconstruction of this scalar by using the [specified-character Gauss formula](FactorMaskStabilizerSectors.md) once per returned character. Multiplication by \(\prod_{i:d_i=1}\eta_i\) with rational \(\eta_i\) and summation are exact polynomial-bit operations.

The condition is stronger than merely a bound on Fourier sparsity. The certified phase is restricted to the **joint** affine support, not to all \(a\) at a fixed representative \(x\), and the state is tracked coherently over \(x\).

## 2. A sound readout-specific pruning

If only a basis-input scalar expectation is desired, the search can prune irrelevant flip labels without a promise on their probabilities. At every checkpoint form the linear space \(V_j\) of flip labels that can reach the input flip \(x=0\) by the remaining backward gates using the following relaxed update:

* phases and \(X\) preserve \(x\), and CNOT transforms it by its actual invertible binary map;
* \(H_i\) may replace \(x_i\) by either bit, without imposing any \(z_i\) consistency.

These spaces are computed in the opposite, chronological direction from \(V_{\rm input}=\{0\}\). The predecessor operation for an \(H_i\) simply frees coordinate \(i\) after projecting onto its complement; CNOT uses an inverse linear map, which for an individual CNOT is the same gate. Between search steps project the \(x\)-coordinate register onto the appropriate \(V_j\). Linear parity projections are exact stabilizer operations; keep only their required values.

Any actual term reaching the basis-input readout passes all relaxed spaces. Moreover an excluded label at a checkpoint cannot reach any included label at a later backward checkpoint, or its concatenated path would have reached zero. Thus after pruning the current vector is *exactly* the projection of the unpruned coefficient branch onto \(V_j\). A new branch created this way still has a nonzero full-operator prefix, so its number is bounded by the same operator \(K\). The derivative test now uses the pruned state's support. The resulting list is only guaranteed sufficient for the specified **basis-input** readout, not a full operator list; in particular the algorithm may omit purely off-diagonal characters. No bound on active prefixes follows merely from the scalar support size.

As before, if the restricted phase test fails, it only means this algorithm has not proved efficient retrieval. It makes no claim about an optimal classical simulation or a different representation.

## 3. Exact distinctions between the conditions

Use qubit indices starting at zero. Take the chronological circuit
\[
             H_0,\quad \mathrm{CCZ}(1,3,4),\quad H_1,\quad
             \mathrm{CCZ}(0,1,2),\quad H_0
\]
and read \(Z_0\). On the all-zero input both \(\mathrm{CCZ}\)'s are inactive, and the noiseless readout equals \(+1\). In the reverse evolution the last \(H_0\) turns \(Z_0\) into \(X_0\). The following reverse \(\mathrm{CCZ}(0,1,2)\) attaches a \(\mathrm{CZ}\) on coordinates \(1,2\). Its Pauli-\(Z\) coefficient spectrum has both \(z_1\) values, so \(H_1\) creates both \(x_1\) values; its own recorded fault bit was zero. The earlier \(\mathrm{CCZ}(1,3,4)\) multiplies by \((-1)^{x_1a_3a_4}\) in the coefficient position basis. Before it, \((x_1,a_3,a_4)\) ranges surjectively over three independent affine bits there: the unused wires \(3,4\) had \(z=0\). The derivative test fails on this true cubic. Nevertheless every masked Hadamard in the circuit sees fixed \(x_i\) before its own split, so the operator has exactly one character and the earlier representative algorithm applies. With basis-input causal pruning \(x_1=0\) already at this checkpoint, and the new search also succeeds.

Now insert an extra \(H_1\) just before \(\mathrm{CCZ}(1,3,4)\) in chronological order. The noiseless all-zero readout is still \(+1\). The new fault position reads \(x_1\) in the backward trajectory. This creates exactly two complete operator characters; all other fault bits remain fixed, including at the first \(H_0\) because \(x_0=1\) there. At the test of \(\mathrm{CCZ}(1,3,4)\), \(x_1\) can now be cleared by that future backward Hadamard, so both values pass the relaxed causal check. The same cubic survives, and the **pruned** derivative test also fails. Thus neither a constant-size support nor the decision gap is a substitute for the retrieval certificate.

Conversely, omitting the offending \(\mathrm{CCZ}(1,3,4)\) leaves a genuine two-character example with all tests passing. Disjoint copies with a CNOT parity readout give arbitrarily growing support, while each derivative test is still quadratic because its \(x_0\) control has fixed value until the fault-label split. Using \(O(\log N)\) copies and adding unused idle wires gives polynomial unknown character count. The procedure explores it without being supplied the branch list.

## Scope

This is a checked retrieval mechanism for the [fault-character approach](FactorMaskStabilizerSectors.md). Measurements of Pauli label registers and Clifford tableau operations are standard; the requirement is the exact quadraticity of a derivative on the current joint coefficient support, including relative-phase information in a coherent branch. It does not establish this requirement, a polynomial character count, or preservation of the readout gap under a uniform rewriting of general bounded-error circuits. Consequently \(P=BQP\) remains unresolved.

Run `python3 verify_factor_coherent_fault_retrieval.py` in ordinary Python and compares the certificate procedure to exact full coefficient propagation on small circuits, including both failed-test examples.
