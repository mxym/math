# Global flatness rigidity under two commuting Pauli rotations

Uniform computational outcome probabilities alone do not identify a pure quantum state. The same is true even after every single quarter turn by a binary translation. However, uniform probabilities following **two** such turns force a particular orthogonal product basis. This remains true quantitatively for arbitrary complex pure states, with a dimension-independent bound, and has a polynomial-size explicit diagnostic family.

## 1. Statements

Let \(n\ge1\), \(G=\mathbb F_2^n\), \(M=2^n\), and \(X^a|x\rangle=|x+a\rangle\). Put
\[
             V_a=(I+iX^a)/\sqrt 2 .
\]
This is the Clifford rotation \(\exp(i\pi X^a/4)\); when \(a=0\) it is a scalar. Let \(\psi\) be a pure unit vector on these qubits. Write \(d(U)=\operatorname{TV}(\operatorname{Law}_Z(U\psi),\operatorname{Unif}(G))\) for the computational measurement deficit. Define the normalized characters \(|\chi_\xi\rangle=M^{-1/2}\sum_x(-1)^{\xi\cdot x}|x\rangle\), the product \(X\)-basis vectors, and
\[
  D=\min_\xi \sqrt{1-|\langle\chi_\xi|\psi\rangle|^2},
  \qquad \Delta=\mathbb E_{a,b\sim\mathrm{Unif}(G)}d(V_aV_b).
\]

**Uniform directions.** For all pure \(\psi\),
\[
                         D^2\le 334\,\Delta,\qquad \Delta\le D.             \tag{1}
\]
In particular the common flat states are exactly the characters, up to a global phase. If \(\psi\) is an equal-amplitude real sign state, the constant 334 in the first inequality improves to 4, and 4 is sharp. By contrast all normalized sign states have \(d(V_a)=0\) for every single turn \(V_a\).

**Polynomial family.** Let \(\mu\) be any direction distribution with \(|\mathbb E_\mu(-1)^{\xi\cdot a}|\le1/4\) for all \(\xi\ne0\). Let
\[
  \Delta_0=d(I),\quad
  \Delta_1=\mathbb E_{a\sim\mu}d(V_a),\quad
  \Delta_2=\mathbb E_{a,b\sim\mu}d(V_aV_b),\quad
  L=\Delta_0+\Delta_1+\Delta_2 .
\]
Then \(D^2\le180L\) and \(L\le3D\). An explicit \(\mu\) with \(O(n^2)\) equally weighted labels is given below. Thus this version uses at most \(O(n^4)\) bases, specified uniformly by polynomial-size circuits, with repetitions counted. It is a stability statement about deficits, not a claim that total variation to uniform on \(2^n\) outcomes can be estimated with polynomial samples.

## 2. Interference components

Set \(w_x=\sqrt M\langle x|\psi\rangle\), so \(\mathbb E_x|w_x|^2=1\). For fixed \(x,a,b\) use \(w_0,w_1,w_2,w_3\) for \(w_x,w_{x+a},w_{x+b},w_{x+a+b}\). For independent formal signs \(r,s\in\{-1,1\}\) the rescaled output probability of \(V_a^rV_b^s\) is
\[
                 I(r,s)=|w_0+irw_1+isw_2-rs w_3|^2/4 .
\]
Here \(V_a^-=-iX^a V_a^+\), so each sign choice permutes the output law of the plus-plus circuit. Thus \(\mathbb E_{x,r,s}|I(r,s)-1|=2d(V_aV_b)\) for any fixed \(a,b\), without needing additional test circuits. The constant, \(r\), and \(rs\) Walsh coefficients of \(I-1\), by expansion, are
\[
  (\textstyle\sum_{j=0}^3|w_j|^2)/4-1,\quad
  \{\operatorname{Im}(w_0\overline{w_1})+\operatorname{Im}(w_2\overline{w_3})\}/2,\quad
  \operatorname{Re}(w_1\overline{w_2}-w_0\overline{w_3})/2.              \tag{2}
\]
These formulas also hold for zero or equal shifts.

For uniform directions average the constant coefficient over \(a,b\) conditional on \(x\); this gives \((|w_x|^2-1)/4\). Average the \(r\) coefficient over \(b\) conditional on \(x,a\); \(w_2,w_3\) are a uniform \(a\)-separated pair with zero mean imaginary product, by swapping the two points. Jensen's inequality gives
\[
\begin{split}
 \mathbb E_x\big||w_x|^2-1\big|&\le8\Delta,\\
 \mathbb E_{x,y\ {\rm independent}}|\operatorname{Im}(w_x\overline w_y)|&\le4\Delta,\\
 \mathbb E_{x,a,b}|\operatorname{Re}(w_1\overline{w_2}-w_0\overline{w_3})|&\le4\Delta .
\end{split}                                                            \tag{3}
\]
For arbitrary \(\mu\) use \(\Delta_0\) for the first expression (equal to \(2\Delta_0\)), the single-turn sign coefficient for the second (with \(y=x+a\) and upper bound \(2\Delta_1\)), and the same \(rs\) coefficient for the third (upper bound \(4\Delta_2\)). No independence of \(x+a,x+b\) is needed for this latter extraction.

## 3. Projective signs and curvature

Write \(w_x=r_x z_x\) with \(r_x\ge0\), \(|z_x|=1\), assigning \(z_x=1\) at zeros. For independent uniform \(x,y\),
\[
 \mathbb E|r_xr_y-1|\le(1+\mathbb E r_x)\mathbb E|r_x-1|
 \le2\mathbb E\big|r_x^2-1\big|.
\]
For general uniformly distributed endpoints the same last upper bound follows pointwise from
\(\left|r_xr_y-1\right|\le |r_x^2-1|+|r_y^2-1|\): if the radii straddle 1 use the larger deviation in the appropriate direction, if they are above 1 use the arithmetic mean of their squares, and if below 1 use \(1-r_xr_y\le(1-r_x)+(1-r_y)\).

For uniform directions, (3) gives \(\mathbb E_{x,y}\operatorname{Im}(z_x\overline z_y)^2\le20\Delta\), using \(u^2\le|u|\) for \(|u|\le1\). The phase-square field \(v_x=z_x^2\) has variance
\[
  \operatorname{Var}(v)=1-|\mathbb E v|^2
       =2\mathbb E_{x,y}\operatorname{Im}(z_x\overline z_y)^2
       \le40\Delta .                                                     \tag{4}
\]
In the \(\mu\)-case write \(\epsilon=1/4\) and apply the Walsh spectral bound for the averaging operator \(\mathbb E_a v_{x+a}\). All eigenvalues off constants are at most \(\epsilon\), so
\[
 \operatorname{Var}(v)\le
 \frac{\mathbb E_{x,a}|v_x-v_{x+a}|^2}{2(1-\epsilon)}
 \le\frac{2(2\Delta_1+4\Delta_0)}{1-\epsilon}.                             \tag{5}
\]

Choose \(u\) on the unit circle with \(u^2\) the direction of \(\mathbb E v\) (arbitrary if that mean vanishes), and choose \(f_x\in\{-1,1\}\) nearest to \(\overline u z_x\). In \((z_x-u f_x)(z_x+u f_x)=v_x-u^2\), the second factor has modulus at least \(\sqrt2\). Therefore
\[
    e:=\mathbb E|z_x-u f_x|^2
     \le \mathbb E|v_x-u^2|^2/2=1-|\mathbb E v|
     \le\operatorname{Var}(v).
\]
Write \(t_x=z_x/(u f_x)\). For any endpoints the discrepancy between \(\operatorname{Re}(z_x\overline z_y)\) and \(f_x f_y\) is \(\frac12|t_x-t_y|^2\). This has mean at most \(2e\) for uniform marginals, and at most \(e\) for independent endpoints, since \(1-|\mathbb E t|^2\le2(1-\operatorname{Re}\mathbb E t)=e\).
The squared trace distance from \(\psi\) to the normalized sign state \(f/\sqrt M\) is at most
\[
                           e+2\mathbb E|r_x-1|,                         \tag{6}
\]
using \(\operatorname{Re}\langle u f/\sqrt M|\psi\rangle=\mathbb E r_x\operatorname{Re}t_x\), \(2(1-\operatorname{Re}\mathbb E t_x)=e\), and \(1-|z|^2\le2(1-\operatorname{Re}z)\) for normalized overlaps.

For uniform directions, the endpoint pairs \((x+a,x+b)\) and \((x,x+a+b)\) are independently uniform within each pair. Consequently the sign curvature
\[
 B_\mu=\mathbb E_{x,a,b}|f_{x+a}f_{x+b}-f_x f_{x+a+b}|
\]
is bounded by \(4\Delta+2(16\Delta+40\Delta)=116\Delta\) using (3). Equation (6) is at most \(56\Delta\). The Walsh identity gives
\(B_{\mathrm{Unif}}=1-\sum_\xi \widehat f(\xi)^4\), with \(\widehat f(\xi)=\mathbb E_x f_x(-1)^{\xi\cdot x}\). Since \(\sum_\xi\widehat f(\xi)^2=1\), the squared distance of the sign state to its best character is at most \(B_{\mathrm{Unif}}\). The triangle inequality for trace distance gives \(D^2\le(\sqrt{56}+\sqrt{116})^2\Delta<334\Delta\) for \(\Delta>0\), and also \(D=0\) for \(\Delta=0\).

For arbitrary small-bias \(\mu\), the same discussion gives \(B_\mu\le4\Delta_2+8\Delta_0+4e\). To compare with uniform curvature, fix \(a\) and use \(h_a(x)=f_xf_{x+a}\). Then
\[
 \mathbb E_{x,b} h_a(x)h_a(x+b)
       \le\epsilon+(1-\epsilon)(\mathbb E_x h_a)^2 .
\]
This is again the Walsh spectral bound; \(h_a\) has squared norm 1. Also \(\mathbb E h_a=\sum_\xi\widehat f(\xi)^2(-1)^{\xi\cdot a}\), and hence
\[
 \mathbb E_{a\sim\mu}(\mathbb E h_a)^2
       \le\epsilon+(1-\epsilon)\sum_\xi\widehat f(\xi)^4 .
\]
Subtracting the resulting curvature expectation from 1, \(B_\mu\ge(1-\epsilon)^2(1-\sum_\xi\widehat f(\xi)^4)\). With (5), \(1-\sum\widehat f^4\le91L\), and (6) is at most \(15L\). Thus \(D^2\le(\sqrt{91}+\sqrt{15})^2L<180L\) for \(L>0\), with the zero case immediate. On any character every tested unitary changes only the overall phase, so applying the measurement contraction of trace distance proves the stated reverse bounds.

When the original state itself is a real sign state, the exact output probabilities of the two-turn test satisfy \(I(1,1)-1=(f_{x+a}f_{x+b}-f_xf_{x+a+b})/2\). Thus \(\Delta=(1-\sum_\xi\widehat f(\xi)^4)/4\). The constant 4 is attained for \(f(u,v)=(-1)^{u\cdot v}\) on \(\mathbb F_2^j\times\mathbb F_2^j\), \(j\ge1\), since all its Walsh coefficients have the same absolute value. One turn is uniform for every real sign state. Conversely, zero uniform average single-turn deficit gives \(d(I)=0\) from \(a=0\), and then all pairwise imaginary products vanish, so the state is real sign up to global phase. Purity is necessary for the rigidity result, as the maximally mixed state is a counterexample.

## 4. Uniform finite diagnostics and a restricted deterministic simulation

Take a field of size \(q=2^m\in[4n,8n)\) and choose \(p,t\) uniformly in it. Output the direction with coordinates \(\operatorname{Tr}(p t^{j-1})\) for \(j=1,\ldots,n\). The bias of every nonzero mask is the probability that its nonzero degree-\((n-1)\)-or-less polynomial vanishes at \(t\): conditional on other \(t\), the trace pairing makes the average over \(p\) zero. Indeed the trace polynomial is nonzero and has degree \(2^{m-1}<q\), hence is not identically zero on the field; multiplication by a nonzero element permutes the inputs. Hence the bias is nonnegative and at most \((n-1)/q<1/4\). This is the standard powering small-bias family, here with constant bias; its \(q^2\) labels can be listed in polynomial bit time, including finding a field polynomial by testing the \(O(q)\) monic candidates for irreducibility. Every \(V_a\), and its measurement basis, is explicit using a Clifford conjugation of a one-qubit rotation by a linear change of coordinates taking \(a\ne0\) to a coordinate vector.

As a complexity corollary, consider an explicitly listed, uniformly computable fixed-locality unitary circuit starting in a specified \(X\)-basis product, with a final single-qubit or Pauli-string two-outcome readout at \(1/3\) versus \(2/3\). If every true prefix satisfies either \(\Delta\le1/20000\) uniformly, or \(L\le1/10000\) in the finite diagnostic version, the promised decision is in deterministic P. Indeed the preceding bounds give a nearest \(X\)-basis vector within \(r<1/7\) at each step. Given the previous center, applying the next local gate to it puts it within \(2r<2/7\) of the next true center by trace-distance contractivity and the triangle inequality. The unaffected product coordinates therefore agree, and the local \(X\)-basis outcome of the required next center has probability at least \(1-4r^2>1/2\). It is the unique maximal outcome and is recoverable by constant-precision calculation on the affected qubits; the fixed gap makes the bit cost polynomial. The final readout can be computed on the last product center (for a Pauli string, multiply local factors) with error at most \(r<1/6\) before rounding. This is a promise for actual states, not an efficient method to certify it from a circuit. As with other closed-basis proximity results, it does not settle the unrestricted \(P\) versus \(BQP\) question.

## References and reproducibility

Linearity tests for supplied signs and Walsh/Gowers identities have a long prior history; see [Blum, Luby and Rubinfeld](https://people.csail.mit.edu/joanne/selftestcorrect.pdf). The field construction is from the [Alon–Goldreich–Håstad–Peralta small-bias constructions](https://doi.org/10.1002/rsa.3240030308). [Gross, Nezami and Walter](https://arxiv.org/abs/1712.08628) test general stabilizer states with a multi-copy protocol; here the mathematical hypothesis is near-flatness of particular one-copy outcome distributions and the conclusion is proximity to one specific orthogonal product basis. The step beyond a linearity test on signs is recovering and rounding the projective sign field of an arbitrary complex input from the measured interference coefficients, with dimension-independent error, then transferring the curvature bound.

[Exact regression](verify_factor_two_turn_flatness.py) checks the coefficient identities, the full uniform sign-state formula and equality, and the small-bias curvature comparison and pure-state bounds on finite instances. It is not an enumeration proof of the general assertions.
