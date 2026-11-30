# Nonlinear constraint elimination through a maximal joint-nilpotent quotient

This is an exact way to remove actual **quadratic** constraints in the [physical echo path-sum](FactorEchoQuadraticAggregation.md), not just affine constraints. Simultaneous binary algebra identifies the maximum quotient for the specified matrix family. If its nilpotence length is constant, the residual signed phase has bounded degree and may admit a deterministic estimate at the reduced physical normalizer. There is no assertion that a useful block exists in every ordinary BQP circuit.

## The certificate and the largest quotient in this class

Suppose a signed scalar is
\[
 \beta=\Gamma\,\mathbb E_{z,x,y,y'}
 (-1)^{g(z,x)+y^T C(z,x)+\sum_i y_i' P_i'(z,x)} ,
\]
where \(g\) is Boolean of degree at most three, the additional \(P_i'\)'s are at most quadratic, and \(C\) comprises \(m\) quadratic constraints on \(m\) proposed latent coordinates \(x\). The certificate is that
\[
 C(z,x)=A(z)x+b(z),\qquad
 A(z)=A_0+\sum_j z_j A_j,\qquad \det A_0\ne0,\quad \deg b\le2 .
\]
These properties can be checked from the coefficients for a chosen partition. A supplied parameter value with invertible \(A\) can be translated to zero. No efficient generic discovery of a useful partition or invertibility point is assumed.

Multiply the equations by \(A_0^{-1}\); this can equally be an invertible multiplier-basis change, so it leaves the average invariant. Absorb this transformation into \(b\), and write \(A(z)=I+N(z)\), \(N(z)=\sum z_j N_j\). Start with \(W_0=\mathbb F_2^m\) and iterate
\[
                W_{h+1}=\sum_j N_j W_h .
\]
The spaces form a descending chain. Stop at the first stable term \(W_\infty=W_L\), including \(L=0\) if there is no decrease. Every \(N_j\) preserves \(W_\infty\); the induced matrices on the quotient have every word of length \(L\) zero. This is a consequence of the definition of \(W_L\), which spans the images of all such words. It is **the largest common invariant quotient on which the family is jointly nilpotent**, since the kernel of any quotient with zero words of some length \(h\) must contain \(W_h\), hence \(W_\infty\). All spaces and quotient maps take polynomial-size binary elimination, at most \(m+1\) iterations. This is joint nilpotence, not a claim that testing arbitrary pointwise invertibility over a Boolean parameter pencil is easy.

## Eliminate nonlinear equations with the correct scale

Average over \(y,y'\) to enforce the respective equations exactly. On a complement of \(W_\infty\) choose quotient coordinates \(v\), and let \(u\) be the remaining kernel coordinates. In the quotient, the selected constraints uniquely determine
\[
       v(z)=(I+\bar N(z)+\cdots+\bar N(z)^{\,L-1})\,\bar b(z)
\]
when the quotient is nonzero. The matrix polynomial is the inverse because \(\bar N(z)^L=0\). For each fixed \(z,u\), averaging over \(v\) now contributes exactly \(2^{-d}\), \(d=m-\dim W_\infty\), and the residual phase and constraints are evaluated at the specified \(v(z)\). Thus
\[
 \beta=\Gamma\,2^{-d}
       \mathbb E_{z,u}(-1)^{g(z,u,v(z))}
                 1_{\{\text{remaining constraints hold}\}} .
\]
The remaining constraints include the original core rows of \(C\) and the optional \(P_i'\)'s. If the core is nonempty there is no claim its equations are uniquely solvable. Crucially the \(2^{-d}\) pays for genuinely quadratic equations as long as their selected matrix block has the stated form, rather than counting one constraint for each written equation without checking consistency. The normalization remains in actual path units, e.g. \(\Gamma=2^{N-H_{\rm tot}/2}\) for the echo convention.

The degree of every \(v(z)\) is at most \(L+1\). Evaluating it for a given \(z\) takes only a polynomial matrix-vector computation even when \(L\) grows. If \(L\) is fixed, the phase after substitution has degree at most \(3(L+1)\), and each remaining constraint at most \(2(L+1)\). Restoring the residual indicators by averaging new binary multiplier bits does not add any inverse-probability factor and leaves degree at most \(3(L+1)\). The known bounded-degree [Viola generator](https://eccc.weizmann.ac.il/eccc-reports/2007/TR07-132/index.html) therefore gives a deterministic polynomial-time additive \(\epsilon\)-estimate in physical units if \(|\Gamma|2^{-d}\) and \(1/\epsilon\) are polynomial and \(L=O(1)\). This relies on the *reduced* \(\Gamma\), not on replacing a large-normalization estimate by a constant ordinary bias approximation. If \(d=0\), there is simply no gain.

## A physical return test with genuine quadratic clauses

Prepare independent data bits \(z\) in plus and workspace \(x_i\) in zero. In stage \(i\) use \(H\) on its target \(i\), diagonal CCZs contributing \(y_i F_i(z,x_{<i})\), then \(H\) on \(i\); \(F_i\) is a quadratic sum of products with at most one previously computed workspace bit per product. This implements \(x_i\gets x_i+F_i\), exactly by Fourier character orthogonality. Later stages use this bit only as a control. On the one-bit observable \(Z\) of a chosen workspace target, the raw \(U^\dagger Z U\) paths have phase
\[
 x_{\rm target}+\sum_i(y_i+y_i')(x_i+F_i(z,x_{<i})).
\]
Indeed forward and backward pairs see the same stored workspace \(x_i\), with fresh Hadamard intermediates \(y_i,y_i'\), and the initially prepared data has no Hadamard in between. The raw count is \(|z|+3m\) free bits and \(2|z|+4m\) Hadamards, hence \(\Gamma=2^m\). The forward-backward intermediate pair contributes one multiplier \(y_i+y_i'\) while the other is irrelevant. If the dependency graph is nilpotent, the method eliminates all \(m\) quadratic constraints, getting exactly \(\Gamma_{\rm eff}=1\). A four-data, four-workspace instance using two layers of such dependencies has exact bias \(1/2\), independently evaluated with integer amplitudes and the original full phase. This is an explicit restricted family of mostly classical reversible updates and is not claimed universal for quantum decision.

The elementary path elimination and the Hadamard conjugation identity have precedents in [Amy](https://arxiv.org/abs/1805.06908) and [Montanaro](https://arxiv.org/abs/1607.08473). The point here is the **joint family** criterion, maximum nilpotent quotient even if the full pencil is not nilpotent, and degree and physical-scale accounting after the nonlinear substitution, not the one-variable orthogonality rule by itself.

`python3 verify_factor_nonlinear_nilpotent_quotient.py` checks exact quotient coefficients and signed sums on 180 systems (59 nontrivial quotients, 35 with nonempty surviving core), the true 24-Hadamard echo with 16 free bits, and a 96-variable / 72-parameter quotient of nilpotence depth three without evaluating all parameter assignments.
