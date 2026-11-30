# Conditional readout tensors lose their independent high-label blocks at the earlier bank

The [mixed readout chart](FactorMixedReadoutChart.md) suggests a different tensor compression after standard spectator projection has failed. It has five low wires that can flip and all other labels are classical block indices. Here we give the exact small class representation and test whether it can be transported before one more actual bank, where independent sector evolution could avoid a dense live array. On both original fixtures it does **not** yield such a computational-coordinate decomposition of useful size.

## 1. Only 32 types at the mixed cut

Use the fixed mixed layout with five low bits \(F\): target \(t\) and the four controls of the two local projectors \(Q_u,Q_v\). The readout is \(O_{\rm mix}=H_F D_B X_t(I-2Q_uQ_v)D_B H_F\). For a fixed high tuple:
* The two high bits \(u,v\) select either \(\Pi_{--}\) or \(I-\Pi_{--}\) for each pair of low controls.
* The three relevant \(B\) triples give three further high AND guards, each activating its low sign.

Hence only five guard bits determine a \(32\times32\) real block. More explicitly let \(P\) be four times the two-control \(|--\rangle\) projector, \(Q_0=P,\ Q_1=4I-P\); write \(W\) for the integer five-bit Walsh. The numerator of that block over denominator 256 is
\[
             W D_{\mathrm{guards}}
                  \bigl[X_t\otimes (8I-Q_u\otimes Q_v)\bigr]
                       D_{\mathrm{guards}} W .
\]
The checker verifies exact symmetry and its squared involution equation. Both actual layouts realize **all 32 distinct integer blocks**, repeated over 1,024 and 8,192 high tuples. This is an exact reduction of **readout data**. It would suffice to know one 32-dimensional reduced Gram per type, because its expectation is the corresponding block trace. It is not yet a reduction of the **prefix state**, whose amplitudes would still need to produce those Grams.

## 2. No nontrivial high-label partition on 15 wires; only two halves on 18

To move the class tensor to an earlier cut, conjugate by the actual preceding bank \(A\) in the mixed chart, \(V=L D_A L\), where \(L\) is H on the high variables. We ask whether there is any nontrivial partition on the high labels only, including partitions not defined by linear parities, such that the transported readout contains no inter-block couplings. Define the projected support graph: an edge between high labels \(h,h'\) exists if some low input/output pair gives a nonzero entry of \(V O_{\rm mix} V\) between them. A projector or scalar weight diagonal in the high labels commutes iff its values agree on each connected component of this graph.

It is not necessary to construct the giant matrix. Given a full basis index \(x\) at an earlier high label, apply \(V\), the compiled small matrices and \(V\) again to the basis vector, exactly modulo an odd prime. Modulus arithmetic is legitimate because all denominators are powers of two. Every **nonzero** residue certifies a nonzero true matrix element. The columns selected in the verifier have six and nine entries in their witness lists, respectively; their nonzero edges already connect all 1,024 high labels at 15 wires, and give two equal components of 4,096 at 18. This supplies a sufficient set of edges, not a density inference from a sample: more true edges cannot refine those components.

For 18 wires the surviving high label is exactly the physical computational \(Z_6\). The gate table verifies that the \(A\)-triple containing wire 6 is \((3,5,6)\), all in the high basis, and the conditional readout itself never depends on bits 3 or 5. The conjugated reflection on that triple is
\[
       V_{3,5,6}=(I-P_{35})\otimes I_6+P_{35}\otimes X_6,\qquad
       P_{35}=|--\rangle\langle--|_{3,5}.
\]
If the old conditional query has blocks \(O_0,O_1\) at bit 6, its new block at value \(b\) is \(O_b\otimes(I-P_{35})+O_{1-b}\otimes P_{35}\). Thus no cross-bit-6 edges exist, also after the other disjoint gates. Together with the modular witnesses this proves the **exact** component partition for high-label-only masking, not just the rank of a linear invariant test. The conditional operator could still factor in other bases or into a non-diagonal kernel.

At the actual prefix this 18-wire split has masses \(0.5860042572\) and \(0.4139957428\), with certified error below \(3\times10^{-11}\) for each. This extra observable is computed as the \(X_6\) expectation after the preceding global Fourier of the input, using the actual prefix and the usual reflector/dot roundoff guard. It is not the physical output \(t\). Neither half can be omitted by a \(0.05\) absolute-bias mass certificate. Evaluating **both** still requires constructing their correlated prefix input, so the edge result alone does not establish a smaller total live array or fewer traversals. We stopped the independent sector method rather than timing an incomplete suffix. The check itself uses temporary columns (about .04 / .30 seconds on one thread); these are exact witness costs, not a proposed estimator.

This rules out a particular projected-coordinate tensor quotient across one additional bank. It neither prevents a conditional calculation at the existing mixed boundary nor rules out non-coordinate joint spectator/active subspaces, signed cancellation, or readout-directed tensor contraction on a different partition.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_conditional_readout_blocks.py**.
