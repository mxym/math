# Two-ended stabilizer quotients for a signed observable word

This note replaces the final cube-count parameter of the [Heisenberg fusion compiler](FactorHeisenbergCubeFusion.md) by an ordered, observable-dependent quotient width. It also gives a physical \(\ell_2\) truncation certificate with no exterior normalization assumption, and a lower barrier for that particular truncation on the two frozen deep cases. It does not give a universal simulator.

## 1. Reachability from both ends

The previous compiler keeps one real Clifford times a word of real Pauli-cube reflections, \(K W\). Each reflection on an independent three-dimensional totally singular label space \(S_j\) has a Pauli expansion with coefficients \(3/4\) at identity and \(\pm1/4\) at each of the seven other labels. Work in a real Clifford basis taking the initial stabilizer state to \(|0\rangle\), conjugating the word and tester accordingly. Write the remaining scalar as
\[
\langle\phi|G_\ell\cdots G_1|0\rangle,\qquad
|\phi\rangle=K^\dagger|0\rangle.
\]
For a single Pauli readout of a real Clifford–CCZ circuit this is the *physical* expectation after the prior rewrite. More generally it is a normalized stabilizer-to-stabilizer transition amplitude. Compute the tester's affine support \(A=o+B\), quadratic sign, and signed stabilizer group \(L_\phi\) by ordinary real Clifford operations; its global sign is retained.

For a Pauli label \(v=(a,b)\), let \(X(v)=a\), with action \(X^a Z^b|x\rangle=(-1)^{b\cdot x}|x+a\rangle\). At time \(t\) (just after \(G_t\)), define the two linear spaces of possible shifts
\[
F_t = \sum_{j\le t} X(S_j),\qquad R_t=\sum_{j>t} X(S_j),
\]
and the affine set \(D_t=F_t\cap(o+B+R_t)\). Every Pauli-choice path from zero reaching the support of the tester goes through \(D_t\). This statement uses only support, not the signs; conversely each point in \(D_t\) has at least one nonzero Pauli-choice summand from the input and on to a tester-support word, before summands with the same translation are added. This is because every label of every \(S_j\) appears with nonzero Pauli coefficient, and the translation is additive. Actual amplitudes can still cancel. If this intersection is empty, the observable is zero exactly. All affine equations are computed by binary elimination, without enumerating its points.

## 2. Identify labels with their exact suffix phase

Let \(H_t=\sum_{j>t}S_j\). Among the tester's actual signed stabilizers, define \(J_t\) to be the subgroup whose label commutes with \(H_t\) and whose X projection lies in \(F_t\). The notation \(J_t\) refers to the **signed** group even when we take ranks of its labels. Write \(C_t=X(J_t)\) and \(c_t=\dim C_t\). The spaces \(C_t\) grow monotonically since \(F_t\) increases and \(H_t\) shrinks. They lie in \(\operatorname{dir}(D_t)\): a tester stabilizer must preserve the tester support under its X shift. These groups are constructed by solving linear constraints in the coefficients of a basis of \(L_\phi\), then computing the actual signed Pauli products.

The exact future functional \(f_t(x)=\langle\phi|G_\ell\cdots G_{t+1}|x\rangle\) is unchanged by applying any \(P\in J_t\) to \(|x\rangle\), since \(P\) fixes the tester and commutes with every remaining gate. For \(P=(-1)^s X^a Z^b\) this says
\[
f_t(x)=(-1)^{s+b\cdot x}f_t(x+a).
\]
This can be a position-dependent phase, not simply a quotient by X translations. A diagonal element of \(J_t\) acts with positive sign on every \(D_t\) word: it does so on \(o+B\) by stabilization and the eigenvalue is unchanged by adding any future X shift, by the commutation condition. Therefore the relation between two words in one coset is independent of the signed stabilizer chosen to implement the shift.

Use one canonical representative for each coset of \(C_t\) inside \(D_t\), with a phase computed by signed Gaussian elimination. Transfer the eight terms of the next cube and merge them at the next quotient uses. Algebraically this is exact because every term of the next cube commutes with \(J_t\), \(J_t\subseteq J_{t+1}\), and the shifts cannot move a discarded non-coreachable representative into a coreachable one. At the last cut multiply each signed representative coefficient by its actual tester phase, including the global sign. A useful expression for the number of structural keys is
\[
k_t=\dim D_t-\dim X(J_t),\qquad \#\text{keys}\le 2^{k_t}.
\]
The quotient labels need only exist at the active cut; they do not define a fixed denominator for the whole circuit.

**Theorem.** This gives a uniform exact evaluator for the single readout in \(\operatorname{poly}(n,\ell)\sum_t2^{k_t}\) bit operations with a corresponding one-layer memory bound, after polynomial-time signed data preparation. In particular it is deterministic polynomial time if the maximum quotient width is logarithmic, even when the number of residual cubes and the total X span are both large. Bit complexity is straightforward: carry a common denominator \(4^t\), whose numerator bound for each signed path sum is \(10^t\), and at the end multiply by a signed \(2^{-\dim B/2}\). Thus no hidden exponentially long precision is required. A general real amplitude may lie in \(\mathbb Q(\sqrt 2)\); the checked single-Z physical biases are dyadic.

## 3. Physical error for an online cap

Let \(\Pi_t\) be the group average over \(J_t\), the orthogonal projector onto its \(+1\) common eigenspace. It commutes with the coordinate projector onto \(D_t\): the orbit translates each member of this affine set within it, and leaves its complement invariant. Insert their product at cut \(t\). On the reachable space \(F_t\), the suffix functional is unchanged by this product. Inserting the projectors after every gate is therefore exact for the desired scalar; during the forward run all approximated vectors still have support inside their reachability spaces. Each projected gate is a contraction.

For one coset in \(D_t\) with \(2^{c_t}\) basis words, the group projector creates the normalized signed orbit sum with individual absolute amplitude \(2^{-c_t/2}\). Distinct cosets give orthogonal orbit vectors. If \(\widetilde a_t(x)\) is the quotient coefficient at representative \(x\), before division by \(4^t\), its coefficient in the **normalized** orbit basis is \(\widetilde a_t(x)/(4^t2^{c_t/2})\). Hence an online drop of quotient rows \(E_t\) contributes precisely
\[
\delta_t=
 \sqrt{\,\frac{\sum_{x\in E_t}|\widetilde a_t(x)|^2}
 {16^t2^{c_t}}\,}
\]
to the norm of that step's removed physical vector. This follows directly by taking the inner product of the unprojected amplitude vector with the normalized signed orbit sum. It remains valid for previous truncations: each step uses the actual current integer message and orthogonal projections.

For an additive physical tolerance, budget \(\sum_t\delta_t\le\epsilon\) using upward exact dyadic square-root bounds. A chronological replacement telescopes the dropped vectors through norm-at-most-one suffix contractions and a unit tester, so the total physical error is at most that budget. This keeps the actual normalization and does not assume that any unnormalized signed-table suffix is bounded by 1. It makes no assertion that a useful number of coordinates can get dropped for a given circuit. The checker chooses its largest signed magnitudes under a cap, and refuses (rather than returning an uncertified estimate) if the next physical norm exceeds the remaining budget.

## 4. Exact physical examples, and the independent-coordinate obstruction

A shared-flag family illustrates width rather than merely residual term counts. Use one flag \(f\) in plus, and on each block prepare \(a_i,b_i,c_i\) in plus and a clean bit \(s_i=0\). The three-gate gadget computes \(s_i=f a_i\) by Toffoli, applies \(\mathrm{CCZ}(s_i,b_i,c_i)\), and reverses the Toffoli. Measure the product of \(X_{a_i}\) by a final real Clifford and one Z. In the \(f=0\) sector the bias is 1; in the \(f=1\) sector it is the product of the CCZ derivatives, each having bias \(1/2\). The expected physical bias is \(1/2+2^{-m-1}\). The quotient program on 129 wires and 32 residual cubes uses width one, at most two nonzero rows, 504 Pauli transitions and 380 exact reachability skips, returning \(4294967297/8589934592\). It is not a state-vector timing comparison.

A second physically realized separation uses disjoint copies of a fixed six-wire circuit found in the exact fixtures (seed and code supplied). Its physical bias is \(1/2\), the simplified analyzer has three residual cubes, and its tester has affine support dimension two. In the product readout of 32 copies (192 wires), raw two-ended reachability width is 64, whereas the signed stabilizer quotient has width zero. Since the original blocks are disjoint, using the tensor product of their recognized Cliffords and concatenating their shortened cube words is exact. The product expectation \(2^{-32}\) is reproduced with 96 residual cubes and at most one live signed representative. This is a separation for exact representation cost; the particular output is small at constant additive precision.

On the frozen deeper same-matching cases, both support width and quotient width reach the full physical wire count:

| Wires / layers | Residual cubes | Reachability / quotient width | Sum of \(2^{k_t}\) over cuts | Initial full independent cube stages |
|---|---:|---:|---:|---:|
| 9 / 6 | 27 | 9 / 9 | 11,410 | not tabulated |
| 15 / 16 | 139 | 15 / 15 | 4,269,202 | 5 |
| 18 / 10 | 95 | 18 / 18 | 22,094,994 | 6 |

Here the independent prefix is computed in the chronological action of the **exactly rewritten residual word**, not by counting original circuit layers. For each such step, the X projection has rank 3, the successive images are linearly independent, all reachable labels are coreachable, and the signed quotient has no stabilizer shift. The \(8^j\) labels after \(j\) independent cubes therefore receive *unique* path terms. Their magnitudes are \(3^{j-w}/4^j\) with multiplicities \(\binom jw7^w\). At that prefix, keeping \(M\) coordinate rays captures squared norm at most \(M(9/16)^j\). Thus using this physical drop norm alone to charge at most 0.05 requires exponentially many rays as the independent prefix grows. Specifically, the exact best one-step keep counts in these two tests are 30,147 of 32,768 after five stages and 220,201 of 262,144 after six, with the full 0.05 allocated to that one step. At these two widths the minimum coefficient squared is \(16^{-j}\), and there are enough such minima that taking the \(\lfloor 16^j/400\rfloor\) smallest removals gives precisely those thresholds.

The tested complete-run caps 256, 1,024, 4,096 and 16,384 refused on both deep inputs: their first oversized drop exceeded 0.05, with smallest of these attempted initial norms 0.125. On 9/6 the tested caps up to 256 refused and the 512 cap reproduced the exact \(3309/8192\) without a drop. This is a barrier for this fixed word, coordinate basis, and norm-only trimming scheme; it says nothing about a particular input's true signed error following the tail, or about a different low-rank/contracted representation. The [exact sliced integer buckets](FactorTiledSignedBuckets.md) remain the tested low-memory choice for the frozen deep inputs. No runtime improvement over them is claimed here.

## 5. Scope, relevant precedent, and replay

The stabilizer/destabilizer basis for quantum simulation and Pauli-induced shifts are established, e.g. [Masot-Llima and Garcia-Saez](https://arxiv.org/abs/2403.08724); the Clifford action and quadratic packet signs are standard [Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0304125). The scope here is two-ended affine support combined with an explicitly computed **suffix-centralizer stabilizer quotient and its signed phase**, the exact physical norm for trimming that quotient, and verified physical separations and failures. This is a sufficient restricted compiler, not a priority claim or a total BQP derandomization.

Run in ordinary Python mode from this directory. The default performs 128 direct physical integer-state comparisons. Modes:
```sh
python3 verify_factor_stabilizer_suffix_quotient.py
python3 verify_factor_stabilizer_suffix_quotient.py repeat
python3 verify_factor_stabilizer_suffix_quotient.py norms
python3 verify_factor_stabilizer_suffix_quotient.py deep
python3 verify_factor_stabilizer_suffix_quotient.py approx
```
The independent projector averaging in `norms` checks 734 norms and 249 accepted/42 refused targeted trims, including 12 actual omitted quotient directions. The completed approximations were compared against exact physical biases. The deep modes test structural widths and rejected caps; they do not label a rejected run an estimate.
