# Gate-only obstruction to a small low-rank correction of a monomial block
**Scope.** A large-scale algebraic proposal: approximate a true four-bank alternating block by a cheap unitary permutation-with-phases \(M\) plus a low-rank update \(L\), instead of evolving its complete state. Rank and residual are required in the fixed alternating computational chart. The proof below rules out a small rank for a uniform real-error certificate on the two original middle blocks; it does not constrain a compression specific to the actual input and measured bit.

## A checkable kernel bound
Let \(n=3m\), and let \(R_A,R_B\) be the reflected complete matching banks of two true triple matchings. Between them and at the end allow *arbitrary diagonal unitaries* \(D_1,D_2\). In chronological order examine
\[
                     U=D_2 R_B D_1 R_A.
\]
A reflected matching acts by XOR convolution. A single triple has kernel \(3/4\) at displacement \(000\) and sign times \(1/4\) at each other displacement. Thus
\[
  |K_A(z)|=4^{-m}\prod_{g\in A}(1+2\,1_{\{z_g=0\}}),
\]
and analogously for \(B\). The corresponding squared absolute kernels are normalized probability distributions because each reflected block is unitary.

For any matrix entry, triangle inequality on the sole intermediate label gives
\[
        |U_{x,y}|\le\sum_z |K_A(z)K_B(z+x+y)| .
\]
Every displaced overlap is at most the zero-displacement one \(h=\sum_z |K_A(z)K_B(z)|\). To see this without numerical matrix entries, expand the two products of the positive indicator factors. A selection of cubes from \(A\) imposes \(z=0\) on their union; a selection from \(B\) imposes \(z=x+y\) on its union. At zero displacement every pair of selections is compatible. More generally a pair either contributes zero by conflicting labels or the same number \(2^{n-|\text{union}|}\) of completed assignments. Hence zero displacement maximizes the overlap term by term. In particular \(h\) is an exact rational gate-table quantity calculable by \(2^{2m}\) cube selections and their coordinate unions, without an amplitude trajectory.

### A family-scale bound from pair-linearity
If \(A,B\) are pair-linear, the bound becomes structural as \(n\) grows, even with arbitrary intervening signs. Let \(p_A=|K_A|^2,\ p_B=|K_B|^2\). On a single \(A\) cube the first distribution has probabilities \(9/16\) at zero and \(1/16\) otherwise. The \(B\)-distribution on those three wires is an independent product of three Bernoulli bits with probability \(3/4\) of zero, since the wires belong to three different \(B\) cubes. Their single-cube overlap is
\[
              \eta=\sum_z\sqrt{p_A(z)p_B(z)}
                   =\frac{6\sqrt3+5}{16}<1 .
\]
For a subset of \(A\) cubes with disjoint \(B\)-neighbor sets, both restricted marginals factor across the chosen cubes. Greedy packing obtains at least \(\lceil m/7\rceil\) such cubes: an \(A\) cube meets at most six others through the three adjacent \(B\) cubes. Summing out other coordinates can only increase the overlap, by Cauchy–Schwarz in each fixed kept label. Therefore
\[
                        h\le\eta^{\lceil m/7\rceil}.
\]
The verifier uses the exact finite-table count for the frozen cases rather than this weaker universal estimate.

## From a kernel bound to actual representation cost
Let \(M\) be any unitary monomial, with unrestricted permutation and phases, and let \(L\) have rank at most \(r\). For \(B_0=U-M\),
\[
            \|B_0\|_{F}^{2}
                  =2N-2\operatorname{Re}\operatorname{Tr}(M^\dagger U)
                  \ge2N(1-h),\qquad N=2^n .
\]
Indeed each paired entry in that trace has modulus at most \(h\). If \(\|U-(M+L)\|\le\epsilon\) in operator norm, then \(B_0\) is bounded by \(\epsilon\) on \(\ker L\), which contains at least \(N-r\) orthogonal directions. On all remaining directions \(\|B_0\|\le2\) by unitarity. Summing squared norms on that orthonormal basis gives
\[
                r\ge N\,\frac{2(1-h)-\epsilon^2}{4-\epsilon^2}.
\]
For pair-linear families this is a linear-in-\(N\) rank requirement at fixed small \(\epsilon\); asymptotically its fraction approaches \((2-\epsilon^2)/(4-\epsilon^2)\), close to one half. The rank parameter is not small, so an ordinary unstructured low-rank update cannot serve as the hoped-for inexpensive substitute. This does not lower bound implementations with independently fast structured \(L\), or an alternative basis that is not represented by a computational monomial \(M\).

For a true norm-one measured effect \(O\) after this block and its suffix, the uniform certificate
\[
       \big\|U^\dagger O U-(M+L)^\dagger O(M+L)\big\|
                     \le (2+\epsilon)\epsilon
\]
holds even when the approximation itself is not unitary. Choose \(\epsilon=1/41\), which gives a bias certificate below 0.05. This is a **sufficient** condition, not a necessary condition on estimating a specific output's bias. Failure to satisfy it does not imply the actual physical bias changes by 0.05 on the original all-plus state.

| Frozen word | Actual middle block, 0-based | Exact \(h\) | Necessary correction rank at \(\epsilon=1/41\) | \(N\) |
| --- | --- | ---: | ---: | ---: |
| 15/16 | 7–10 | \(11239/16384\) | \(5141\) | \(32768\) |
| 18/10 | 3–6 | \(83269/131072\) | \(47772\) | \(262144\) |

Both greatly exceed the proposed rank cap \(N/64\). The calculation uses \(2^{10}\) or \(2^{12}\) positive mask terms, without forming a frozen unitary or applying one to a state. Thus the strategy stops before any full benchmark. Even on generally good schedules, a bare small-rank model fails for one true four-bank block if these hypotheses hold. This is not a general lower bound on quantum simulation or a P versus BQP result.

## Independent checks
Eight independently relabelled pair-linear nine-wire controls use direct integer kernel overlaps at every displacement and independently form the complete four-bank matrices through integer Walsh butterflies with arbitrary intervening diagonal signs. All obey the bound. A repeated same reflected matching separated by identity also verifies the limiting compatible case: \(R_A I R_A=I\), so one must not apply the pair-linear decay estimate without its hypothesis.
