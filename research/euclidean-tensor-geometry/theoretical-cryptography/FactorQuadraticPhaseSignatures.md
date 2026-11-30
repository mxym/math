# A quadratic phase-signature compiler for a fixed physical readout
**Result.** With all-plus input, few non-diagonally mixed directions, and a small rank of the conditional quadratic phases seen by the remaining coordinates, a real single-Pauli measurement can be computed exactly without evolving the full amplitude array. The output is allowed to **flip** one of the otherwise static coordinates. The method is constructive and has a 99-wire exact example with non-negligible physical bias. It is not a uniform approximation of the circuit operator, nor a simulation theorem for the frozen complete matching words.

## Recognizable structure
Fix a binary computational coordinate chart \(x=L(\alpha,z)\) with invertible \(L\), \(k\) active bits \(\alpha\), and \(s=n-k\) remaining bits \(z\). Such a CNOT reparameterization preserves all-plus. Assume the given circuit list is composed of:

* Diagonal signs from Boolean polynomials \(f_j(L(\alpha,z))\) of degree at most three.
* Real dyadic gates acting on \(\alpha\) alone in this chart, with the same active matrix for all \(z\).

For example a Fourier reflection whose shift support lies in the chosen active direction space meets the second condition. Both conditions can be checked from the input gate descriptions and the proposed chart. The gate count in the example is not the number of retained trajectories; no operations are deleted.

Split every cubic into a common exterior term and a conditional part:
\[
 f_j(L(\alpha,z))=f_j(L(0,z))+\Delta_{j,\alpha}(z).
\]
For fixed \(\alpha\), the terms involving active variables contribute degree at most two in \(z\), so \(\Delta_{j,\alpha}\) is quadratic. Remove constants from these polynomials and let \(r\) be the binary coefficient rank of all the remaining quadratic and linear forms. Enumerating the \(2^k\) active configurations and doing binary elimination gives an exact basis \(Q_1,\ldots,Q_r\) and each signature label \(\tau_{j,\alpha}\). This is a parameter on **phase functions of \(z\)**, not a bound on how many \(z\) bits are touched or simultaneously live.

## Exact amplitude representation and update
After any prefix, the actual signed vector has the expression
\[
 \psi(\alpha,z)=2^{-n/2}(-1)^{C(z)}
       \sum_{\ell\in\mathbb F_2^r} c_{\alpha,\ell}(-1)^{Q_\ell(z)},
          \qquad Q_\ell=\sum_i\ell_i Q_i,
\]
where \(C(z)\) is the sum of the common exterior cubics. Initially \(c_{\alpha,0}=1\) and all others zero. A diagonal sign adds the common exterior cubic to \(C\) and translates the signature label in row \(\alpha\) by \(\tau_{j,\alpha}\), with an overall row sign for the constant. A real active gate multiplies the rows independently for each signature. This is exact signed aggregation, even if the functions \((-1)^{Q_\ell(z)}\) are not orthogonal or independent as real vectors. Such dependence does not invalidate the expression or require an orthogonalization.

For an \(X\)-\(Z\) monomial observable, decompose the shift as \((a_\alpha,a_z)\) and the sign as \(b_\alpha\cdot\alpha+b_z\cdot z\) in the same coordinates (include the known Pauli phase if needed). The exact expectation is the sum over \(\alpha,\ell,\ell'\) of the signed coefficient product \(2^{-n}(-1)^{b_\alpha\cdot\alpha} c_{\alpha,\ell}c_{\alpha+a_\alpha,\ell'}\) times the exterior sum
\[
 \sum_z(-1)^{
      b_z\cdot z+C(z)+C(z+a_z)+Q_\ell(z)+Q_{\ell'}(z+a_z)}.
\]
The only otherwise cubic contribution is the difference \(C(z)+C(z+a_z)\), of degree at most two. Thus **even an exterior-coordinate flip in the physical readout** is evaluated by exact binary quadratic Gauss elimination. No dephasing those coordinates is assumed. This is essential: treating every static coordinate as a classical diagonal sector would erase this off-diagonal observable rather than compute it.

With dense active matrices the exact bit complexity is
\[
   2^{O(k+r)}\,\operatorname{poly}(\text{input size})
\]
for explicitly supplied dyadic entries, using \(2^{k+r}\) coefficient entries. An explicit final upper bound is \(2^{k+2r}\) Gauss sums; if \(a_\alpha=0,\ b_\alpha=0\), form the active Gram first and only \(2^{2r}\) distinct sums are needed. For local reflected gates a common active denominator grows by at most a fixed number of bits per step, and each Gauss sum has at most \(O(s)\) bits; the full cost includes these exact integers. The single readout need not approximate the state in any basis or error norm.

## Exact checks and limits
The example starts from physical all-plus on 99 wires. There are 18 repeated active reflections on three coherent coordinates, interleaved with 1,630 genuine cubic sign terms on the active/exterior variables; the independent conditional quadratic rank is only three. A fixed single-bit exterior X readout with a final local H in the measurement convention has exact signed bias
\[
          -469763327/2147483648 .
\]
The algorithm uses 64 signature coefficient entries and 64 final quadratic sums, even though 96 exterior bits are not being explicitly sampled. Thirty independently generated small circuits, with various active and exterior shift/sign pairs in the readout, match exact physical integer-amplitude simulation. The accompanying implementation demonstrates this sparse-direction case in the supplied chart, while the identity allows arbitrary certified binary charts.

In the original frozen sequences each full reflected matching has nonzero shifts spanning all physical coordinates. Under any invertible binary coordinate chart its direct shift span still has \(k=n\), so this theorem does not rescue that unmodified gate list. That gate-table check avoids a frozen-state benchmark. A cancellation exposing a smaller effective shift space would be a separate new result, not implied here. The positive class is distinct from a bound on the number of simultaneously live linear flags, because many exterior bits can occur in every stage through a handful of dense quadratic phase functions, and the output can shift those bits coherently.
