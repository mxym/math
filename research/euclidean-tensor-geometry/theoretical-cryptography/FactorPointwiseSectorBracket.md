# Pointwise physical readout bracket on one gate-defined sector
**Scope.** The same frozen real H/CCZ schedules, \(15/16\) and \(18/10\). Test one fixed rule for replacing the coherence between two local X sectors with a positive upper/lower operator witness, while keeping all quantum correlations inside each block. The gate table determines the single tested sector, not its measured leakage or the final bias. The acceptance gates were absolute bias error at most 0.05 and at least 10% improvement on both complete costs. No other sectors or witness families were fit.

## The actual readout and one exterior control wire

Use the fastest alternating Fourier frame: even-index banks are diagonal CCZ banks; odd-index banks are products of three-wire reflections about \(|---\rangle\). Both tested schedules have even depth, so the exact final signed physical readout in this frame is \(Z_t\), \(t=\lfloor n/2\rfloor\).

The last true reflected triple at \(t\) has neighbors \(u,v\). Pulling \(Z_t\) back through it gives \(Z_t(I-2|--\rangle\langle --|_{uv})\). The earlier diagonal matching has distinct triples \(g,h\) containing \(u,v\). These are the only two diagonal triples which act on this pulled readout. Written as logical flags, the two-bank effect is \(Z_t (I+A+B-AB)/2\) with \(A=X_u CZ_{g\setminus u}\) and \(B=X_v CZ_{h\setminus v}\). Pull it through one more reflected bank. Only its triples meeting the Z-active set \(\{t\}\cup(g\setminus u)\cup(h\setminus v)\) can change the effect because the bank is diagonal in X. These are three actual triples, and the resulting observable \(M\), a self-adjoint involution, acts on at most eleven identified wires.

In the next earlier diagonal bank choose the least numbered outside wire \(w\) sharing a triple with that set. This fixes \(w=3\) in \(15/16\), with partners \(\{0,5\}\), and \(w=2\) in \(18/10\), with partners \(\{11,13\}\). All other gates of that bank enter the true prefix, since they commute with this gate. If \(C\) is the CZ on the two partners, the true detector on this prefix is \(O=\operatorname{diag}_Z(M,CMC)\) in the Z basis of \(w\). In the X basis it is \(O=A_0+B_0\), with
\[
 A_0=\begin{pmatrix}M_+&0\\0&M_+\end{pmatrix},\qquad
 B_0=\begin{pmatrix}0&M_-\\M_-&0\end{pmatrix},\qquad
 M_\pm=(M\pm CMC)/2 .
\]
Here \(A_0^2+B_0^2=I\) follows by averaging the two squared involutions; \(B_0^2\) is block diagonal. This is an operator identity, not a prescription to measure \(w\) in the actual circuit.

## Pointwise certified interval

For any \(\lambda>0\), use the exact Löwner-order bounds
\[
 A_0-\left(\lambda I+\frac{B_0^2}{4\lambda}\right)
 \ \preceq\ O\ \preceq\
 A_0+\left(\lambda I+\frac{B_0^2}{4\lambda}\right).
\]
Their nonnegative gaps are \((B_0\pm 2\lambda I)^2/(4\lambda)\), so the inequalities hold pointwise on every vector, without a hypothesis about unknown coherences. The two bounding operators are exactly block diagonal in the chosen X flag. The Fourier change on \(w\) need not be computed: \(A_0\) and \(B_0^2\) are identical in its two sectors, so their expectations can be computed in its original Z slices.

For the actual cut state \(\psi\), compute only \(A_0\psi\) and the two scalars \(\mu=\langle\psi,A_0\psi\rangle\), \(\eta=\langle\psi,B_0^2\psi\rangle=1-\|A_0\psi\|^2\). Within each Z slice, apply \(M_+=P_C^+MP_C^++P_C^-MP_C^-\) by retaining only the matching \(C\)-sector inputs and outputs. The operator \(O\psi\), its exact bias, and a full-simulator result are never computed by this route. This is one actual full prefix followed by two disjoint \(C\)-routed lanes per \(w\) slice, not an assumption that the cut state factorizes along \(w\).

An outward dyadic \(r\ge\sqrt{\eta_{\rm hi}}\) gives \(\lambda=r/2\) (when \(r>0\)), hence \(\lambda+\eta/(4\lambda)\le r\). If \(r=0\) the actual state has zero defect. The interval is \([\mu-r,\mu+r]\) with the roundoff enclosure of \(\mu\) added, intersected with \([-1,1]\). This selected positive quadratic certificate is distinct from an observed signed error. The sharp symmetric spectral slack within this blockwise functional calculus is \(|B_0|\); since \(\|B_0\|\le1\), its expectation is at least \(\eta\). This lower bound is meaningful for \(15/16\) below. It does not rule out other asymmetric or noncommuting pointwise witnesses, nor suffice to reject the sharper spectral slack on \(18/10\).

### Arithmetic enclosure

Every local reflection on four or eight coordinates is a fixed signed sum, a binary shift, and one add/subtract per entry. In the Euclidean norm its local roundoff is bounded by \(\gamma_{32}\) times its input norm: a length-\(L\) signed sum has absolute error at most \(\gamma_{L-1}\sqrt L\) times the input fiber norm, the reflected estimate scales the sum by \(2/L\), and one final rounding adds the \(\gamma_1\) term. Signs, disjoint mask projections, layout permutations, and recombination by selecting disjoint outputs are exact. The circuit starts with raw ones, and the number of binary shifts keeps nonzero intermediate entries far above underflow. A combined error with \(k\) prefix reflections and \(\ell\) suffix reflections is \(p=\gamma_{32k+8}\) for the normalized cut state and \(a=\gamma_{32(k+\ell)+8}\) for the normalized pinched action (the direct sum of \(C\)-lanes is norm preserving until the final projection). With \(g=\gamma_{2^n+8}\), the scalar errors are at most \(p+a+pa+g(1+p)(1+a)\) for \(\mu\) and \(a(2+a)+g(1+a)^2\) for the norm squared. They are evaluated as rational bounds with \(u=2^{-53}\) and \(\gamma_m=mu/(1-mu)\).

## Real-schedule results

| Schedule | Center \(\mu\) | \(\eta\), outward | Certified bias interval, outward | Full / bracket (ms) |
| --- | ---: | ---: | ---: | ---: |
| 15/16 | 0.1072484580 | [0.10923835277, 0.10923835278] | [-0.223264, 0.437761] | 24.08 / 24.94 |
| 18/10 | 0.1516970034 | [0.02870042400, 0.02870042407] | [-0.017715, 0.321109] | 73.62 / 102.80 |

The pointwise inequalities are valid but the intervals fail the 0.05 acceptance target. In \(15/16\), even the sharp balanced spectral slack is at least \(0.10923835>0.05\) under the actual cut input. On \(18/10\), only the tested polynomial bound is rejected. None of these statements implies a lower bound on the actual error of the reported centers. The certified rounding contributions to the centers are below \(3.88\cdot10^{-12}\) and \(2.93\cdot10^{-11}\), negligible relative to the operator slack.

The table gives seven same-process cold interleaved pinned medians with matching generation, prefix, both sector routes, and rational interval construction. A noisier paired repeat gave full/bracket \(36.67/32.99\) and \(88.57/127.16\) ms and does not alter the two-case verdict. The complete baseline is the fastest alternating frame, with its own rigorous output error checked, not a deliberately inflated dense Walsh baseline. For arithmetic controls, 24 independent modular full Fourier **suffix** adjoints on arbitrary local inputs agreed exactly with the implemented pinched action, without running either true full input as part of the certificate. No computational or general complexity speedup is claimed.

The default uses the gate schedule only; `--test` adds the modular suffix controls, and `--benchmark` adds the same-machine reference timing.
