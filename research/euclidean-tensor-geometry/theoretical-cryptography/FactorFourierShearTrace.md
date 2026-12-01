# Exact one-bit Fourier trace from small feedback between nonlinear shears

There is a directly checkable positive regime where high Boolean degree and two full Fourier layers separated by nonlinear gates do not require a large state. The key is to sum out **unread feedback coordinates**, and then change variables by known conditional reversible circuits on the two exterior registers. This is an exact physical probability on a specified Bell-pair input, not a uniform operator approximation, a pure-state truncation, or a claim about the two original fixed full-bank fixtures.

## A physical one-bit circuit

Split an $n=p+q$-qubit register into binary coordinates $(a,d)$ of lengths $p,q$. Let $K=H^{\otimes n}$, and give two genuinely reversible shear circuits
\[
 P(a,d)=(a+f(d),d),\qquad Q(a,d)=(a,d+g(a)),
\]
where addition is binary and the controls need not be low-degree ANFs. Prepare the maximally entangled Bell state on this register and an unused $n$-qubit reference, and an extra test bit in $|+\rangle$. Apply controlled $U=K P K Q$ to the first register, and measure physical X on the test bit (or use H and a computational readout). This is a real quantum circuit; the controlled-H and controlled reversible gates are part of its description. The exact measured bias is
\[
 b=2^{-n}\operatorname{tr}(K P K Q)
   =\mathbb E_{a,d}(-1)^{a\cdot f(d)+d\cdot g(a)} .
\]
Indeed the Bell input makes the Hadamard-test overlap the normalized trace. Expand the two full Walsh kernels in the trace using $(a,b)$ and $(c,d)$ as the two complete labels. The exponent is $(a,b)\cdot P(c,d)+Q(a,b)\cdot(c,d)$; the unshifted bilinear terms cancel in pairs, and $b,c$ drop out. The normalization in the displayed identity is the real Born normalization: physical plus probability is exactly $(1+b)/2$.

## Feedback preflight and exact evaluator

Let $I$ be the output positions that $f$ may write in the first register, and $J$ the positions that $g$ may write in the second. Split them as $I=I_0\sqcup I_1$, $J=J_0\sqcup J_1$, where $g$ does not read the positions in $I_0$ and $f$ does not read the positions in $J_0$. The remaining feedback bits are $u=a_{I_1}$ and $v=d_{J_1}$. Fix their values. Averaging over $a_{I_0}$ and $d_{J_0}$ gives literal nonlinear constraints, by character orthogonality:
\[
 \begin{split}
 F(u,v)&=\mathbb E_{d_{\bar J}}
      \mathbf{1}\big[f_{I_0}(v,d_{\bar J})=0\big]\,
              (-1)^{u\cdot f_{I_1}(v,d_{\bar J})},\\
 G(u,v)&=\mathbb E_{a_{\bar I}}
      \mathbf{1}\big[g_{J_0}(u,a_{\bar I})=0\big]\,
              (-1)^{v\cdot g_{J_1}(u,a_{\bar I})},\\
 b&=\mathbb E_{u,v} F(u,v)\,G(u,v).
 \end{split}
\]
The factorization is exact after conditioning: no exterior variable of one average appears in the other, and the literal nonlinear constraints need not be expanded into any algebraic degree bound.

Now assume the supplied shear descriptions compute $f$ in the following factored way: for each feedback assignment $v$, first perform a reversible recoding $\rho_v$ of the exterior register $d_{\bar J}$, read $\ell_f$ specified selector bits of its result into a classical Boolean output circuit, and undo the recoding after XORing the desired output. Use an analogous $\pi_u$ and $\ell_g$ selectors for $g$. The omitted feedback positions $J_0,I_0$ are neither read nor recomputed as controls. Sufficient gate-table certificates for these recodings are ordinary reversible XOR/Toffoli lists controlling on the allowed fixed feedback bits and never writing them. Every conditional map is a bijection on its exterior bits, so **its selected coordinates have the exact uniform joint law**. They need not be independent functions of the original exterior coordinate names. The algorithm simply sums the signed selector table for $F$ and $G$; neither the recoding's truth table nor its inverse ANF is enumerated.

With $r=|I_1|+|J_1|$, the count uses
\[
 O\big(2^r(2^{\ell_f}+2^{\ell_g})\big)
\]
Boolean selector evaluations and polynomial bookkeeping, and admits streaming with polynomial bit space. All arithmetic for the expectation uses integer signed counts and power-of-two denominators. This is a preflight for explicitly factored shears, not a promise to find the factorization of an arbitrary gate string. In particular $r+\max(\ell_f,\ell_g)=O(\log n)$ gives a uniform polynomial-time exact physical readout for polynomial-size descriptions, irrespective of the degree and nonlocality of the recoded selectors. The rule also allows $r=0$, but does not require the feedback to vanish.

## A large nonmonomial construction with actual feedback

Take $p=q=48$, with $I=J=\{0,1\}$ and $I_1=J_1=\{1\}$, so the exterior registers each have length 46. For each exterior recoding use the conditional reversible carry chain of 22 Toffolis in the script: carry $x_i$ toggles the new carry $x_{i+2}$ under the fresh bit $x_{i+1}$, at even positions, with some stages depending on that side's unchanged feedback bit. With feedback bit one, the terminal carry (selector position 44) has an ANF term of degree 23; selector 45 is an ordinary fresh independent bit. This is certified from the gate recursion, not assumed from statistical inspection. Nonetheless the pair of recoded output coordinates $(z_0,z_1)$ is uniform for both feedback assignments.

On both sides use the same output table: its unread-coordinate write is $z_0 z_1$, and its feedback-coordinate write is the opposite side's available feedback bit times $z_0$. Thus $F(u,v)=G(u,v)=3/4$ if $uv=0$ and $1/4$ if $uv=1$. The exact physical bias is
\[
 b=\tfrac14\big(3(3/4)^2+(1/4)^2\big)=7/16,\qquad
 \Pr(+) = 23/32 .
\]
The complete Hadamard test uses 193 qubits (96 source, 96 Bell reference, one test), two genuinely applied full Fourier layers on the source, and gates controlled on at most a constant number of bits for this concrete chain. Both shears are nonlinear. Consequently the source operation is not a signed permutation in the global computational chart or the global Fourier chart. To see this, $K P K$ could be monomial only if $P$ permuted Walsh characters up to signs; on the coordinate characters that forces every inverse coordinate affine. The same applies to $Q$ in the dual chart. Multiplication by the other ordinary permutation does not change whether the respective conjugation is monomial. The two-bit feedback contraction is not simply simulation of this entire operation as a classical permutation.

Run **python3 verify_factor_fourier_shear_trace.py**. The checker tests the physical trace formula against direct full signed Walsh traces of 24 small random reversible shears and verifies the gate sequence, degree and signed selector counts of the large circuit. It does not claim an exact decomposition into the earlier mandatory full CCZ/H bank family, an application to either frozen word, or a P vs BQP resolution.
