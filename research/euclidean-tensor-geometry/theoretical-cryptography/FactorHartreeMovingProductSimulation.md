# Moving-product-frame simulation under bounded interaction action

**Theorem.** Consider \(n\) bounded-dimensional quantum sites, a specified product input, and a piecewise constant time evolution with a polynomial number of explicitly listed one- and two-site Hamiltonian terms and segments. The terms need not be geometrically local, translation invariant, or commuting. In a segment write
\[
 H=\sum_i h_i+\frac12\sum_{i\ne j,a,c}
                    J_{ia,jc}A_{ia}A_{jc},
\tag{1}
\]
where there are a bounded number of local Hermitian directions \(A_{ia}\) of norm at most one, and \(J\) is a real symmetric array with zero onsite blocks. Use the displayed decomposition to measure resources. For the bit statement, take rational binary durations and rational (real or complex) matrix entries with polynomial bit descriptions; fixed-dimensional algebraic local entries with standard polynomial-bit exact algebraic operations work as well. In particular the numerical norms and durations of the one-site terms may be exponentially large. There is no bound on them in the cutoff or in the step count, apart from their input bit length.

For a pure product input \(u=\otimes_i u_i\), solve the deterministic product Hartree frame
\[
\begin{split}
 i\dot U_i(t)&=\Bigl(h_i(t)+\sum_a(J(t)m(t))_{ia} A_{ia}(t)\Bigr) U_i(t),\qquad U_i(0)=I,\\
 m_{ia}(t)&=\langle u_i,U_i(t)^\dagger A_{ia}(t)U_i(t)u_i\rangle.
\end{split}
\tag{2}
\]
Let \(W_i(t)\) have columns \((U_i^\dagger A_{ia}U_i-m_{ia}I)u_i\) in the fixed space \(u_i^\perp\); put \(W(t)=\oplus_i W_i(t)\). Define
\[
            L=\int\|J(t)\|_{\rm op}\,dt,\qquad
            S=\frac1{\sqrt2}\int\|W(t)J(t)W(t)^T\|_F\,dt .
\tag{3}
\]
For fixed upper bounds on \(L,S\), the entire evolved state, represented as an explicit sum of product states, can be approximated in vector norm in **deterministic polynomial bit time** at any specified fixed additive accuracy. The number cutoff in the moving product frame can be taken to be
\[
                m_{\max}=\left\lceil C e^{C L}
                     (1+S^2+\log(2/\epsilon))\right\rceil ,
\tag{4}
\]
or the whole space if this cutoff exceeds \(n\). In particular \(\int\|J(t)\|_F dt=O(1)\) gives a sufficient upper bound on both resources, regardless of the one-site fields; its value admits polynomial-bit certified upper estimates with prescribed slack. Deterministic specified product-effect readout and randomized total-variation product-POVM sampling have the same meaning as in [the fixed-frame theorem](FactorIntegratedExcitationAction.md). Mixed local product inputs follow by bounded-dimensional local purification. There is no inference for general BQP.

The time partition cost here does not sample at the frequencies of the fast fields. It uses interaction-picture averaging with exact finite Fourier descriptions in each segment and a stability bound in the norm of \(J\), not a stability exponent proportional to the system size.

## 1. Exact cancellation by a nonlinear product frame

The right side of (2) is smooth on the compact product of local unitary groups in any segment; its Hermitian fields give a unique solution preserving unitarity. At the boundaries join the solutions continuously. Let \(U=\otimes_i U_i\) and \(A_{ia}'=U_i^\dagger A_{ia}U_i\). The transformed state \(U^\dagger\psi\) sees the generator
\[
          K(t)-\tfrac12m(t)^T J(t)m(t)I,\qquad
 K(t)=\tfrac12\sum_{i\ne j,a,c}J_{ia,jc}
          (A_{ia}'-m_{ia}I)(A_{jc}'-m_{jc}I).
\tag{5}
\]
Indeed expanding the centered factors uses the symmetry of \(J\), and their linear term cancels the Hartree field in (2); the bare one-site fields cancel identically. The scalar does not affect the cutoff and may be restored for vector accuracy.

Use the fixed number \(M=\sum_i(I-|u_i\rangle\langle u_i|)\) in this rotating frame. There is no centered one-site field at all in (5). Its vacuum creates only two-site excitations, and by [the dense sector bound, equations (5) and (6)](FactorBosonicDefectDenseCLT.md),
\[
 \sqrt{\operatorname{Var}_u K}=\|WJW^T\|_F/\sqrt2,\qquad
 \|P_{j+r}KP_j\|\le C((j+1)\|J\|_{\rm op}
                      +\sqrt{j+1}\sqrt{\operatorname{Var}_u K})
 \quad(r=1,2).
\tag{6}
\]
Here \(P_j\) projects to excitation number \(j\). These are exactly the two coefficients used by the exponential excitation count and the compressed Duhamel estimate of the [fixed-frame theorem](FactorIntegratedExcitationAction.md). Those analytic estimates are pointwise norm inequalities and integrate equally for the continuous coefficients inside each segment; thus they give (4), with the true compressed time-dependent generator \(P_{\le m_{\max}} K P_{\le m_{\max}}\). The diagonal part is included when simulating. Since \(\|W\|\le2\sqrt q\) for at most \(q\) directions per site, \(S\le C_q\int\|J(t)\|_Fdt\), and \(L\le\int\|J(t)\|_Fdt\).

This step is finite-size. It neither replaces the fluctuation generator by a quadratic approximation nor assumes that different sites share a common Hartree vector.

## 2. Stable frame evolution without following fast frequencies

Rescale each segment to \(s\in[0,1]\), absorbing its duration into \(h_i,J\). Write \(G=\|J\|_{\rm op}\) for the scaled segment, so that \(\sum_{\rm seg}G=L\). Put
\[
 R_i(s)=e^{-ish_i},\quad \widetilde A_{ia}(s)=R_i(s)^\dagger A_{ia}R_i(s),
       \quad U_i(s)=R_i(s)V_i(s).
\]
The initial \(V_i(0)\) in this segment is the accumulated \(U_i\) at its start, and the final local frame is \(R_i(1)V_i(1)\). Then
\[
 i\dot V_i=B_i(V;s)V_i,\qquad
 B_i(V;s)=\sum_a(Jm(V;s))_{ia}\widetilde A_{ia}(s),\quad
 m_{ia}(V;s)=\langle u_i,V_i^\dagger\widetilde A_{ia}(s)V_i u_i\rangle.
\tag{7}
\]
Use \(\mathrm d(V,V')=(\sum_i\|V_i-V_i'\|_F^2)^{1/2}\) for unitary tuples, and the same \(\ell_2\)-sum norm for a tuple of fields. Uniformly in the frequencies and in \(s\),
\[
\begin{split}
 \|B(V;s)\|_{\ell_2(F)}&\le C\sqrt n\,G,\\
 \|B(V;s)-B(V';s)\|_{\ell_2(F)}&\le CG\,\mathrm d(V,V'),\\
 \mathrm d(V(s),V(a))&\le C\sqrt n\,G|s-a|
\end{split}
\tag{8}
\]
for an exact trajectory in the last line. For the first two inequalities, \(\|m\|_2\le\sqrt{nq}\), and each difference of local state expectations is bounded by \(2\|V_i-V'_i\|_F\) times the direction norm. Cauchy--Schwarz over the bounded directions at a site turns the action of \(J\) on this real array into (8). The speed bound follows from \(\dot V_i=-iB_i V_i\).

On a step \(I_0=[a,a+\delta]\), use the nonlinear but explicitly computable unitary update
\[
            \mathcal F_{I_0}(V)_i
                  =\exp\!\left(-i\int_{I_0}B_i(V;s)\,ds\right)V_i .
\tag{9}
\]
Here the tuple \(V\) is frozen while the \(\widetilde A\)'s in the integral are not. Unitary Duhamel and (8) give
\[
 \mathrm d(\mathcal F_{I_0}(V),\mathcal F_{I_0}(V'))
                         \le (1+CG\delta)\,\mathrm d(V,V').
\tag{10}
\]
Starting from the exact tuple at \(a\), the local error in (9) is at most \(C(n+1)^2G^2\delta^2\). First freeze the tuple in its own field: compare the time-ordered evolution of each exact \(B_i(V(s);s)\) with that of \(B_i(V(a);s)\) by Duhamel and integrate the Lipschitz and speed bounds of (8). Second, for any bounded Hermitian matrix function \(D(s)\), both its time-ordered unitary and \(\exp(-i\int D(s)ds)\) differ from \(I-i\int D(s)ds\) by at most \(\frac12(\int\|D(s)\|ds)^2\). For the former, expand the integral equation once and use unitarity on the remainder; for the latter use the integral Taylor remainder and unitary norm. No derivative of \(D\) is involved. Apply this to each frozen field and sum the errors in the tuple norm. The bound \(C(n+1)^2G^2\delta^2\) follows even by using the maximum local norm bound from (8).

Divide each segment into \(k\) equal parts. Multiplication by \(R_i(1)\) at segment boundaries is an isometry in the tuple distance. The local errors and (10) give global tuple error
\[
        e^{CL}\left(C(n+1)^2\frac{\sum_{\rm seg}G^2}{k}
                                  + \text{sum of rounding budgets}\right)
\tag{11}
\]
at all mesh nodes. In particular \(\sum G^2\le L^2\). This bounds the required mesh independently of the fastest one-site field. Implement the update within any desired tuple error while retaining an exact nearby unitary tuple for the estimates: round each matrix to a dyadic matrix \(V_i^{\rm dyad}\) close to the ideal unitary and regard its exact polar unitary as the stored mathematical value. In fixed dimension the polar map on matrices near a unitary can be evaluated at polynomial bit cost, and the exact polar factor is at most twice the original rounding distance from the ideal unitary in Frobenius norm. The next step needs only an approximation to this implicit factor to controlled precision. The same reasoning applies to boundary multiplication by \(R_i(1)\).

## 3. Bit computation of averaged fields and compressed fluctuations

Each \(\widetilde A_{ia}(s)\) is a finite sum of fixed-size matrices times \(e^{i\omega s}\), with frequencies the differences of eigenvalues of the scaled \(h_i\). Its length is bounded by the square of the local dimension. In fixed dimension take the spectral projectors of \(h_i\) via algebraic root isolation and exact matrix operations in their number field, or take an algebraic orthonormal eigenbasis. Exact repeated eigenvalues use a single spectral projector. The fixed-dimensional rational data have polynomial bit bounds for these algebraic representations. Every entry in (9), at frozen tuple, has a Fourier expansion whose frequencies are sums of at most two such differences: each \(m_{jc}(V;s)\) is linear in \(\widetilde A_{jc}(s)\). There are polynomially many coefficients in total, before any collection of coinciding frequencies. Centering in (5) is likewise linear in each \(\widetilde A\) separately at frozen \(V\). Thus the same representation applies to the entries of \(K(V;s)\), and to \(m^TJm\) if keeping the scalar phase.

Integrate each exponential explicitly over rational step endpoints. At zero frequency use the interval length; at \(|\omega|<1\) one can use its uniformly convergent Taylor series without division; away from zero use \((e^{i\omega b}-e^{i\omega a})/(i\omega)\). Near the switch, either valid formula may be used on a fixed overlapping region. Fixed-dimensional exact algebraic data, or sufficiently accurate approximations with this overlap, control near cancellations of frequencies; they never entail division by a small uncertain frequency. For large frequencies compute the phase by argument reduction to \(2\pi\) with \(O(\log(2+|\omega|))\) extra bits, then use an elementary Taylor evaluation with polynomial precision. The log frequency magnitudes are part of the polynomial bit cost. Hermiticity can be preserved in the numerical inputs to the small matrix exponentials by taking the Hermitian part. This averaging, rather than a Riemann sum sampled at the shortest oscillation period, is crucial.

To compute the compressed fluctuation solution, keep the same cutoff \(P=P_{\le m_{\max}}\) at all times. At each mesh interval use a similar update
\[
     \exp\!\left(-i\int_{I_0}P K(V_{\rm node};s)P\,ds\right),
\tag{12}
\]
where \(V_{\rm node}\) is the approximated frame tuple at its start. The centroid and directions in \(K\) are computed in that frozen tuple in the local fast picture. To bound this error, with \(p(n)\) an absolute polynomial for fixed local dimension and \(q\), uniformly in \(s\),
\[
   \|K(V;s)\|\le p(n)G,\qquad
   \|K(V;s)-K(V';s)\|\le p(n)G\,\mathrm d(V,V').
\tag{13}
\]
For example bound the sum of absolute coefficients by \(nq\|J\|_F\le(nq)^{3/2}G\), and bound each centered local factor and its unitary change in operator norm. Compression does not increase either bound. Freezing the frame within the step costs \(p_1(n)G^2\delta^2\) by the speed bound, while use of the approximated node incurs \(p(n)G\delta\) times the global tuple error. Replacing time ordering by its integral exponential costs \(p_2(n)G^2\delta^2\) by the derivative-free second-order bound above. Unitarity makes these errors additive. The scalar in (5) uses the same averaged products; its norm and Lipschitz bounds follow from the two expectation arrays and are polynomial in \(n\) times \(G\), so it can be kept to comparable accuracy. Finally the product-frame error contributes at most \(\sqrt n\,\mathrm d\) in operator norm by factorwise telescoping. Choose \(k\) and rounding in (11) to make all these errors \(O(\epsilon)\), after using a smaller constant times \(\epsilon\) as the analytic cutoff budget. For fixed \(L\) this uses polynomially many mesh points in \(n\), number of listed segments and \(1/\epsilon\), not in the numerical sizes of the \(h_i\).

There are at most \((2+n\max d_i)^{m_{\max}+1}\) compressed basis states. Each matrix entry in (12) is constructed from the actual on- and two-site terms between those product basis states. Untouched sites give Kronecker deltas. Elementary scaling and rounded squaring (or norm-bounded Taylor series) computes each exponential at polynomial bit cost in the matrix dimension and needed precision, as in the fixed-frame proof. The output is the compressed coefficient list together with the final local frames applied to the product basis. At fixed accuracy and bounded resources this is deterministic polynomial bit time. If \(\epsilon\) varies there is explicitly a factor \((2+n\max d_i)^{O(e^{CL}(1+S^2+\log(2/\epsilon)))}\) from the cutoff and a polynomial factor in \(1/\epsilon\) and input size at fixed \(L\). The resource bounds are promises; general exact testing of the oscillatory actual \(S\) is not required. A supplied upper bound on \(\int\|J\|_F\) avoids that promise on an uncomputed trajectory by the inequality following (6).

One may also include separately specified standalone product-unitary pulses at segment boundaries. Apply their local factors to the corresponding \(U_i\)'s and leave the transformed state unchanged, so no contribution to (3) is needed. For local mixed products purify each site as in the fixed-frame theorem and tensor all physical operators with identities. The Hartree means and dynamics remain well-defined on the enlarged bounded-dimensional sites, with the same \(J\) and a well-defined moving pair resource.

## 4. Scope and nearby prior work

For example, on an all-zero qubit input take
\[
              H=a\sum_i X_i+\frac{g}{n}\sum_{i<j}Z_iZ_j
\]
for a unit interval, \(g\) a bounded fixed nonzero rational, and \(a\) an arbitrary large binary rational, possibly \(2^n\). The fixed-vacuum source action of the earlier theorem is \(|a|\sqrt n\). In the moving frame the interaction has \(\|J\|_{\rm op}\le |g|\) and \(\|J\|_F\le |g|\), and the full state is in the theorem's bounded range, with no small time step proportional to \(1/|a|\). The two directions need not commute. The [logarithmic-action BQP-complete construction](FactorLogActionBQPBoundary.md) uses a distinct fixed-frame resource and its logarithmically many spreading layers have unbounded total interaction action in (3); no hardness conclusion is being claimed here for constant \(L,S\). Running a number-preserving encoded computation for a long time need not be inexpensive in the moving resource: (3) charges the whole coupling \(J\), not merely its number-changing part at one fixed frame.

Moving Hartree frames and norm approximations by fluctuation dynamics have precedents, notably Lewin–Nam–Schlein [arXiv:1307.0665](https://arxiv.org/abs/1307.0665) for symmetric mean-field bosons, and time-dependent mean fields in stochastic spin simulations, e.g. [Phys. Rev. B 104, 024408](https://doi.org/10.1103/PhysRevB.104.024408). Matrix exponential integration of a time-averaged Hamiltonian is the first Magnus step, not a new numerical technique. The present claim is a finite heterogeneous bounded-site strong classical simulation criterion using the moving pair-creation norm and coupling operator norm; the fast one-site averaging and the site-count truncation are both needed for the stated uniform bit bound. It is not a generic global simulation guarantee from low-order marginal mean-field accuracy.

The companion verifier uses exact Laurent-frequency matrix arithmetic for cancellation and moving pair coefficients, including large and nearly canceling frequencies, and checks the derivative-integral identities and the fixed-dimension norm inputs of the frame scheme. It is a structural test; the uniform real-time and bit estimates are proved above.
