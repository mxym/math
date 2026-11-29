# Quantitative terminal Pauli slack for deterministic readout

Let \(\|A\|_{\mathcal P,p}\) be the \(\ell_p\) norm of the coefficients of a matrix in the standard Hermitian Pauli basis. At \(p=2\) this is the normalized Hilbert–Schmidt norm. Write
\[
                  q=\frac{2\sqrt2}{3},\qquad
                  L_* = 2+\frac13-q=\frac{7-2\sqrt2}{3}.
\]

**Readout theorem.** Let \(O\) be a Hermitian unitary with \(\|O\|_{\mathcal P,1}\le L_*-\nu\), where \(\nu>0\), and let \(x\) be a computational basis string such that \(|\langle x|O|x\rangle|\ge 1/3\). Set
\[
                t=\min\{1/200,\nu/20\}.
\]
From any Hermitian Pauli proxy \(\widetilde O\) whose coefficient list is supplied and satisfies \(\|\widetilde O-O\|_{\mathcal P,2}\le t/100\), recover the promised sign by retaining the proxy coefficients of magnitude at least \(t\), and taking the sign of their expectation on \(x\). The thresholded expectation is nonzero and has the correct sign. The procedure takes one pass through the list and only compares coefficient magnitudes and sums signed coefficients. It uses neither access to the unknown exact support nor algorithmic knowledge of the proxy error other than the promised bound.

This replaces [the fixed-slack result](FactorCriticalTerminalMass.md)'s multiscale accuracy requirement, exponential in the inverse slack, by a linear accuracy requirement. In particular, for explicit fixed-locality circuits over \(\mathbb Q(i,\sqrt2)\), logarithmic true backward operator Rényi entropy at any one fixed order \(0\le\alpha<1\) and terminal slack \(\nu\ge1/{\rm poly}(N)\) suffice for deterministic polynomial-time decision at the standard gap. Here \(N\) is description length, the entropy bound holds at every listed gate, and the polynomial and entropy exponents are fixed as part of the promise family. A known rational lower bound for \(\nu\) can be used. Neither promise has to be recognized. The result does not include circuits at \(L_*\) or exponentially close to it, settle the entire critical Rényi-order class, or settle \(P\) versus \(BQP\).

## 1. From a proxy to a well-controlled split

Write \(L=L_*-\nu\), so \(1\le L<7/5\) for nonempty instances. The retained label set is \(S=\{P:|\tilde o_P|\ge t\}\), and let \(A=O_S\), \(B=O-A\). Set \(r=(101/100)t\). Every coefficient of \(B\) has magnitude at most \(r\); every true coefficient on \(S\) has magnitude at least \(99t/100\). In particular \(\|B\|_{\mathcal P,2}^2\le Lr\).

Let \(a\) denote the largest absolute true coefficient and \(P\) its signed Pauli, so the leading contribution is \(aP\). Since \(\sum|o_P|^2=1\le aL\), we have \(a\ge1/L\), and its label belongs to \(S\). Put \(C=A-aP\), \(d=\|C\|_{\mathcal P,1}\), \(b=\|B\|_{\mathcal P,1}\), and \(h=a+d\). With \(c=11/10\),
\[
                   r(|S|-1)\le \frac{101}{99}\,d\le c d .
\]
Write \(\tau=|\langle x|\widetilde O_S-A|x\rangle|\). By Cauchy–Schwarz,
\[
       \tau\le(t/100)\sqrt{|S|}
           \le(t/100)\sqrt{L/(0.99t)}<1/100.
\]
If \(P\) is diagonal, its leading contribution to \(A\) and \(O\) has sign \(\langle x|P|x\rangle\) and dominates the remaining terms by at least \(2a-L\ge 2/(7/5)-7/5=1/35\). That margin exceeds \(\tau\), proving the theorem in the diagonal case.

If \(P\) is off diagonal, let \(|y\rangle=P|x\rangle\), thus \(y\) is a different basis vector up to a phase. The leading label contributes no diagonal readout error, so
\[
          \tau\le (t/100)\sqrt{|S|-1}
                    \le \frac{\sqrt{td}}{100\sqrt{0.99}}
                    \le \frac{t+d}{190}.                           \tag{1}
\]
Suppose the proxy sign is wrong, including that its expectation is zero. Then
\[
     |\langle x|B|x\rangle|\ge 1/3-\tau,\qquad
     h\le L-1/3+\tau\le323/300 .
\]
Here \(ah\ge\|A\|_{\mathcal P,2}^2\ge1-Lr\), so \(a>9/10\) (already \(Lr<7/500\) suffices), \(d<9/50\), and \(b\le1/2\). Unitarity and the promised readout give \(|\langle y|O|x\rangle|\le q\) by Pythagoras.

## 2. Project the convolution before counting its coefficients

Set \(E=PC\), with phase-free Pauli label support \(R\). It contains no identity, and \(|R|=|S|-1\) because left multiplication by \(P\) translates labels bijectively even when its scalar phases are nontrivial. Since \(PA=aI+E\),
\[
       A^2=(aI+E)^\dagger(aI+E),\qquad
       A^2-I=-(AB+BA+B^2).
\]
In the second identity, **both** \(PB\) and \(BP\) vanish upon restricting their coefficients to \(R\): the labels of either are exactly the translate by the label of \(P\) of labels outside \(S\). Therefore each coefficient of \(A^2-I\) *on \(R\)* has magnitude at most \(r(2d+b)\), using the \(\ell_\infty\)-by-\(\ell_1\) convolution bound on \(CB,BC,B^2\). This bound follows directly by fixing the output label, which determines one input label from the other, while all multiplication phases have modulus one. Also \(\|E^\dagger E\|_{\mathcal P,1}\le d^2\). The support of \(E+E^\dagger\) is contained in \(R\), so the two identities imply
\[
       \left\|\frac{E+E^\dagger}{2}\right\|_{\mathcal P,1}
       \le \frac{d^2+r(2d+b)|R|}{2a}
       \le \frac{(1+2c)d^2+cbd}{2a}=:\gamma .                         \tag{2}
\]
Estimating every label of \(A^2-I\) without separating the \(PB\) and \(BP\) terms would replace \(d\) in the effective cost by the large leading coefficient budget.

The real part of \(\langle y|A|x\rangle\) is \(a+\langle x|(E+E^\dagger)/2|x\rangle\ge a-\gamma\). A Pauli sends a basis vector to one basis vector up to phase, so the column absolute sum for \(B\) is at most \(b\). The two **distinct** coordinates \(x,y\) imply
\[
             L\ge h+b
                  \ge a+d+1/3-\tau+a-\gamma-q .                      \tag{3}
\]
A negative lower bound for the second coordinate is harmless in this sum. Since \(a^2+d^2\ge\|A\|_{\mathcal P,2}^2\ge1-Lr\), we have \(2a\ge2-2(d^2+Lr)/(1+a)\). Substitution in (3) gives
\[
 L\ge L_*-\tau-\frac{2Lr}{1+a}
       +d\left[1-\frac{cb}{2a}
               -d\left(\frac2{1+a}+\frac{1+2c}{2a}\right)\right].
\]
For \(a>9/10,\ d<9/50,\ b\le1/2\), the bracket exceeds
\[
        1-\frac{11}{36}-\frac9{50}\left(\frac{20}{19}+\frac{16}{9}\right)
                > \frac9{50}.
\]
It absorbs the \(d/190\) term in (1). The remaining error satisfies \(2Lr/(1+a)+t/190<2t\). Consequently \(L\ge L_*-2t>L_*-\nu=L\), a contradiction.

## 3. Uniform circuit consequence and comparison

Run [true-trajectory Pauli oversampling](FactorSparseHeisenbergTruncation.md) with best \(R\)-term normalized Hilbert–Schmidt tails \(d_j\) of the true trajectory. Its potential bounds the proxy error squared by \(30\sum_jd_j^2\), using lists of length at most \(R(1+64T^2)\) for \(T\) gates. For fixed \(0<\alpha<1\), logarithmic true entropy bounds the sorted squared coefficients by \(p_i^\alpha\le N^{O(1)}/i\), whence \(d_j^2\le N^{O(1)}R^{1-1/\alpha}\). For \(\alpha=0\) the exact support bound is polynomial. Thus for a desired inverse-polynomial \(t\) a sufficiently large polynomial \(R\) supplies the required proxy. With exact gate entries in the fixed field \(\mathbb Q(i,\sqrt2)\) and fixed locality, the propagation, sorting, threshold and readout arithmetic have polynomial bit complexity, as detailed in the oversampling proof. For \(T=0\) no propagation is needed.

[Wang and Li, Efficient Pauli Truncation from Operator Stabilizer Rényi Entropy](https://arxiv.org/abs/2611.07545) studies entropy-based coefficient-tail and truncation estimates; the above terminal inference uses the nonlinear equation \(O^2=I\) and a small global coefficient budget rather than inferring a basis-input error directly from normalized Hilbert–Schmidt error. The earlier [sharp-terminal construction](FactorSharpTerminalBQP.md) has PromiseBQP-complete instances with terminal mass strictly below \(L_*\) but with no inverse-polynomial slack guarantee, for orders \(1/2<\alpha<1\). This theorem does not simulate that family. Any route from this criterion to general decision would still need a separate uniform reduction that produces the logarithmic true trajectory and polynomial terminal slack together.

The accompanying finite rational checker tests the arithmetic margins, translates Pauli labels in the projected convolution, and tests sign recovery on exact unitary examples. The universal quantifiers follow from the proof, not the checker.
