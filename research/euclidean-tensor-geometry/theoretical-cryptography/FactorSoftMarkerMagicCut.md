# Where the localized readout compiler first loses its all-cut Pauli bound

The [single-cut hardness compiler](FactorSingleCutCriticalHardness.md) does not give a polynomial Pauli-\(\ell_1\) trajectory. Here is an exact first-failure calculation, and a robust obstruction to **time slicing that keeps the same kind of clean marker**. Even a freshly chosen, noncommuting, high-rank soft test does not restore the polynomial bound if it maintains constant average separation from a one-bit work fault at the checkpoint. The corresponding optimum for a standalone soft selector on \(m\) independently magic-rotated wires is \(2^{\Theta(\sqrt m)}\) at fixed isolation error; for exact diagonal selection it is exponential in \(m\).

This does not require an input-uniform simulation of a whole logical circuit. The fault values are a condition on the proposed clean marker. It does not constrain a joint fixed-input compiler that can dispense with this marker or encode the work by a different physical mechanism, and it is not a P versus BQP separation.

## 1. Locate the first genuine primitive failure of the existing compiler

Use the same work unitary \(V=v_T\cdots v_1\), the coherent copy \(A=V^\dagger\operatorname{CNOT}_{{\rm flag},c}V\), and target rotation parameters \(a=98/1649,\ s=560/1649\). Just after propagating the final \(Z_t\) backwards through the target rotation and before entering \(A\), the observable is
\[
        X_t-a X_t\,|0_w\rangle\langle0_w|+s Z_t Z_c\,|0_w\rangle\langle0_w| .
\]
The copy wire is not acted on until the middle of \(A\). The first backward leg successively crosses \(v_1^\dagger,\ldots,v_T^\dagger\); thus the same formula holds on that entire leg, with the work projector replaced by
\[
       \rho_j=v_j\cdots v_1|0_w\rangle\langle0_w|v_1^\dagger\cdots v_j^\dagger.
\]
If \(w\) has \(n_w\) qubits, the \(Z_t Z_c\) Pauli block has norm \(s\|\rho_j\|_{\mathcal P,1}\). In fact the **full** norm on that leg, including all borrowed bits, is exactly
\[
          1-a\,2^{1-n_w}+(a+s)\|\rho_j\|_{\mathcal P,1}.             \tag{1}
\]
To see this, the coefficient of \(X_t\) tensored with identity is \(1-a\,2^{-n_w}>0\), all other \(X_t\)-block coefficients contribute \(a(\|\rho_j\|_{\mathcal P,1}-2^{-n_w})\), and the \(Z_t Z_c\) block is disjoint. Identity on arbitrary borrowed bits does not change the norm.

For a work list whose first gates prepare independent \(TH|0\rangle\) on \(m\) work wires, put
\[
                     \kappa=\frac{1+\sqrt2}{2}>1.
\]
After the \(r\)-th written \(T\), the work projector norm is \(\kappa^r\), since a \(\pi/4\) equatorial magic ket has Pauli expectations \(1,1/\sqrt2,1/\sqrt2,0\) and all other work factors are still one-site stabilizers. Thus (1) explicitly crosses a proposed budget \(B\) on this leg as soon as \(\kappa^r>(B-1+a\,2^{1-n_w})/(a+s)\). For a polynomial budget this is \(O(\log N)\) such gates, when the magic block is long enough. The amplifier's written \(V\) starts with an unmodified copy of its base word, so the same observation applies if that copy starts with the indicated prefix; no claim of unavoidable magic in every equivalent implementation is made.

This is a statement at actual placed cuts. In the finite Clifford+\(T\) compiler, \(H,T\) are already native and the same global per-gate synthesis budget bounds the error at *each corresponding cut* by \(2^{-21}\) in Pauli norm, by the same telescoping calculation on a shorter suffix. Thus once the ideal value crosses \(B+2^{-21}\), it also crosses \(B\) in the actual native word. Clifford frame changes inserted at block boundaries cannot reduce this value: they permute signed Pauli labels, and adding unused identity factors or pure stabilizer projector factors preserves the norm.

## 2. A lower bound for arbitrary replacement tests at a slice

Let \(M=(TH)^{\otimes m}\). Let \(W\) be **any** Hermitian contraction on the reference work register, not necessarily diagonal, positive, a projector, or the same as in preceding slices. In the computational reference frame put
\[
       f(x)=\langle x|W|x\rangle,\qquad
       f(0)-\frac1m\sum_{i=1}^m f(e_i)\ \ge\ \gamma>0.              \tag{2}
\]
Only the *average* single-bit-fault contrast is required, not separation from all wrong words. Then
\[
  \big\|M W M^\dagger\big\|_{\mathcal P,1}
       \ \ge\ \frac{\gamma}{8\sqrt2}\,
                   2^{\frac12\sqrt{\gamma m/8}}.                  \tag{3}
\]
The bound applies to a replacement chosen after reading the entire circuit, to arbitrary changes from slice to slice, and to noncommuting off-diagonal completions of the same classical test.

Write \(L=\|MWM^\dagger\|_{\mathcal P,1}\). A physical Pauli in the expansion of \(MWM^\dagger\), pulled back by \(M\) and evaluated on \(x\), is either zero or a single parity on its support \(S\) times a constant of modulus \(2^{-|S|/2}\). On one wire \(I\) gives 1, \(X,Y\) give \(2^{-1/2}(-1)^x\), and \(Z\) gives zero. Thus its weighted Fourier budget pays for at most one parity, and by the triangle inequality
\[
                  \sum_{S\subseteq[m]} 2^{|S|/2}|\widehat f(S)|
                      \ \le\ L.                                 \tag{4}
\]
If \(W\) is diagonal the inequality is an equality: each \(Z^S\) rotates into disjoint multi-Pauli labels of support \(S\). Off-diagonal terms cannot hide the diagonal test by cancellations after rotation.

One has \(L\ge\gamma/2\) as the magnitude of each \(f(x)\) is at most \(L\). Truncate the **test function** at Fourier degree \(d=\lceil2\log_2(8L/\gamma)\rceil\), for the proof only. By (4) the truncation \(g\) approximates \(f\) uniformly within \(\gamma/8\). Symmetrize \(g\) at every Hamming weight \(k\), writing its mean as \(p(k)\). This is a real univariate polynomial of degree at most \(d\): the symmetric mean of each parity monomial is a linear combination of \(\binom{k}{j}/\binom{m}{j}\) for \(j\) at most its degree, by expanding the parity as a product of \(1-2 x_i\). At integer weights \(|p(k)|\le B_0=1+\gamma/8\le5/4\), and \(p(0)-p(1)\ge3\gamma/4\).

For clarity, the needed degree estimate follows directly from the classical Markov polynomial inequality. If \(d^2>m/2\) then already \(d^2\ge\gamma m/4\) since \(\gamma\le2\). Otherwise, writing \(M_0=\max_{[0,m]}|p|\), a nearest integer is at distance at most \(1/2\) and Markov's inequality on this interval gives \(\max|p'|\le 2d^2M_0/m\). Hence \(M_0\le B_0+(d^2/m)M_0\le B_0+M_0/2\), so \(M_0\le2B_0\). The jump from \(0\) to \(1\) then yields \(3\gamma/4\le 4B_0 d^2/m\). In both cases \(d^2\ge\gamma m/8\); the definition of \(d\) now gives (3).

There is a more general form with nonidentical single-qubit rotations: if every rotated \(Z\) axis has all three Pauli coordinates of absolute value at most \(\lambda^{-1}<1\), replace \(2^{|S|/2}\) in (4) by \(\lambda^{|S|}\). The same proof uses \(d=\lceil\log_\lambda(8L/\gamma)\rceil\), giving \(L\ge(\gamma/(8\lambda))\lambda^{\sqrt{\gamma m/8}}\). A global surrounding Clifford just changes the known Pauli frame. The balanced magic case above needs no assumption about the other two transported axes.

## 3. Sharpness for a standalone soft selector, and limits of slicing

If the test is exact on the diagonal, \(f(0)=1\) and \(f(x)=0\) for \(x\ne0\), then \(\widehat f(S)=2^{-m}\). Equation (4) gives the sharper bound \(L\ge\kappa^m\), achieved by the rank-one zero projector. This remains a lower bound even if arbitrary off-diagonal matrix entries were allowed.

Conversely fix any \(0<\epsilon<1\). There is a **positive diagonal contraction** with \(f(0)=1\), \(0\le f(x)\le\epsilon\) for all \(x\ne0\), and \(L\le2^{O_\epsilon(\sqrt m)}\). For \(m\ge2\), define \(T_d\) as the \(d\)-th Chebyshev polynomial and set
\[
 f(x)=
 \left[
   \frac{T_d((m+1-2|x|)/(m-1))}
        {T_d((m+1)/(m-1))}
 \right]^2.
\]
All nonzero weights give an argument in \([-1,1]\). The denominator is at least \(\epsilon^{-1/2}\) with \(d=O_\epsilon(\sqrt m)\), since
\(\operatorname{arcosh}((m+1)/(m-1))
=\log((\sqrt m+1)/(\sqrt m-1))\ge2/\sqrt m\).
In the weighted Fourier algebra of (4), multiplication is submultiplicative by \((\sqrt2)^{|S\triangle T|}\le(\sqrt2)^{|S|}(\sqrt2)^{|T|}\). The affine argument \((1+\sum_i(-1)^{x_i})/(m-1)\) has weighted norm \((1+\sqrt2 m)/(m-1)\le4\). The recurrence \(T_{j+1}=2uT_j-T_{j-1}\) bounds the weighted norm of its \(d\)-th Chebyshev transform by \(9^d\). Squaring and dividing by the denominator squared bounds \(L\) by \(81^d\) (diagonal equality in (4)). The matching orders here concern a **standalone selector** and do not assert that this filter has a bounded-Pauli-norm unitary dilation or a cheap modular compiler.

The lower bound can be tested on any slice of a larger physical observable. A fixed Clifford first chooses the frame. Extract a desired Pauli coefficient block on other qubits, or more generally apply any fixed Hermitian linear functional \(\ell\) on the other subsystem with \(|\ell(B)|\le\|B\|_\infty\). This includes pinning those qubits to *any* fixed ancilla state and the normalized trace against a Pauli. The resulting Hermitian block satisfies both \(\|(\operatorname{id}\otimes\ell)(O)\|_\infty\le\|O\|_\infty\) and \(\|(\operatorname{id}\otimes\ell)(O)\|_{\mathcal P,1}\le\|O\|_{\mathcal P,1}\). For the first, test quadratic forms on work vectors and use the functional bound. For the second, apply \(|\ell(P)|\le1\) to each Pauli coefficient and sum by the triangle inequality. Thus (3) still applies when (2) holds for the extracted marker's reference diagonal, including markers with ancilla-assisted representations.

For fixed \(\gamma\) and polynomial threshold, (3) disallows any such retained marker over \(\omega(\log^2 N)\) simultaneous magic axes. Slicing the schedule into more pieces, adding unused clean or dirty bits, and refreshing the selector or its Clifford coordinate frame **do not change this condition at that slice**. If an extra re-encoding contains \(g_\mathrm{enc}\) bounded-local non-Cliffords of support at most \(k\), interspersed with arbitrary Cliffords, applying or undoing it can change Pauli norm by at most \(2^{k g_\mathrm{enc}}\): each conjugated local Pauli has unit coefficient \(\ell_2\) and at most \(4^k\) terms. So this approach can evade the bound only if it gives up constant fault contrast, avoids retaining many such axes at once, or uses a substantive re-encoding (at least \(\Omega(\sqrt m)-O(\log N)\) such gates at fixed \(\gamma,k\) for this norm comparison; \(\Omega(m)-O(\log N)\) for the exact selector). The statement does **not** show that such an alternative re-encoding is impossible. For example single-bit-fault contrast can legitimately be small: the average of one-wire zero tests has contrast \(1/m\) and weighted norm \(\kappa\). What is not justified is using a weak contrast to imply the same robust clean marker for arbitrary incorrect work.

We therefore have an exact obstruction to rescuing the rank-two clean-copy wrapper by just padding, time slicing, or smoothing the selectivity condition. The unresolved direction is an all-cut compiler that never needs that condition, or a deterministic algorithm under the full polynomial-\(\ell_1\) trajectory promise. The companion arithmetic checks verify the character contraction on non-diagonal tests, the primitive growth formula, and the upper filters independently.
