# Exact readout contraction of a signed Pauli coefficient code
**Result.** A real circuit of three-factor Pauli reflections with all-plus input and one fixed real Pauli readout has an exact scalar expression as a binary linear constraint system with a quadratic sign and local integer weights. With a verified small elimination width of **this scalar**, it can be evaluated even when every physical axis is quantum in the gate-factor algebra. A nonlocal 99-wire example with full symplectic rank, 98 true reflections and a physical single-wire output is verified. This is a new sufficient class, not a simulation of the two frozen complete bank sequences.

## Global scalar algebra, not a trajectory sampler
Use real symmetric factors \(P_{j,1},P_{j,2},P_{j,3}\), commuting within each gate, and let the actual gate be the reflection about their joint minus eigenspace. Signs on the factors may be included in the recorded Pauli labels. The exact local expansion is
\[
 G_j=\frac14\sum_{u\in\mathbb F_2^3}
       (-1)^{1+|u|}\left(1-4\,1_{\{u=000\}}\right)
                         P_{j,1}^{u_1}P_{j,2}^{u_2}P_{j,3}^{u_3}.
\]
The coefficient at \(u=0\) is \(3/4\); every other coefficient has magnitude \(1/4\). The factor involving the three local bits is an integer, \(-3\) or 1. All expansion variables are introduced as independent **coefficients** in the exact expression for \(U^\top O U\); they are not approximate physical states.

Take the actual written order of that operator product, including its fixed Pauli \(O\). Give each occurrence of a factor its own binary exponent \(z_i\) (the measurement's exponent is the constant 1). For unsigned labels \(X^{a_i}Z^{b_i}\), multiplication has sign
\[
            (-1)^{\sum_{i<j}(b_i\cdot a_j)z_i z_j}.
\]
This follows directly by pushing each earlier Z part past the later X parts. All recorded individual signs and the local \((-1)^{|u|}\) signs add linear terms. The global gate sign occurs twice per physical gate and cancels. On all-plus, the product contributes only when its final Z mask is zero; its X part then has expectation 1. Thus for \(g\) physical gates the biased measurement is exactly
\[
 b=4^{-2g}\sum_{\substack{z:\,Bz=b_O}}
            (-1)^{q(z)}
                \prod_{\text{gate occurrences }j}
                       \big(1-4\,1_{\{z_j=000\}}\big).
\]
Here \(q\) is a checked binary quadratic polynomial with linear terms (all fixed measurement interactions were substituted), \(B\) collects the Z masks, and \(z_j\) is the local three-exponent subgroup. This is a signed weight enumerator of an affine code. Both the signs and the affine boundary must be retained; positivity of a path distribution is not assumed.

One may replace the parity checks \(Bz=b_O\) by any verified equivalent row basis, or coalesce sign and parity factors that depend on the same small set of exponents. If the resulting scalar factor list admits a verified elimination order with intermediate binary table width \(w\), eliminate exactly by multiplying factors and summing the eliminated bit. This computes \(b\) in \(2^{O(w)}\operatorname{poly}(\text{gate count},n)\) time. A listed order and its width can be checked from supports before coefficient contraction. This is not a claim about finding optimal orders. Integer weights and the single common denominator give polynomial bit lengths: even an upper bound from all coefficient terms is \(2^{6g}3^{2g}\). There is no approximation or state-trace-distance bound in this algorithm; it computes the desired real probability exactly.

## A nonlocal class with full quantum-factor rank
Consider triples \((2j,2j+1,2j+2)\) for \(j=0,\ldots,m-1\), each with a true Z-axis cubic reflection followed by a true X-axis cubic reflection, acted on left to right. Consecutive triples share exactly one connector wire. Finally apply an arbitrary common CNOT basis encoding to the whole gate description, keeping \(Z_{2m}\) fixed. It preserves the all-plus source. This can make a gate's physical Pauli axes highly nonlocal. The decoder certificate consists of the invertible binary map taking all physical labels back to the described linear-chain geometry. Under this map the multiplication pairing \(b_i\cdot a_j\) is unchanged, and the zero Z boundary is equivalently checked in the logical chart. The quantum-factor symplectic rank stays full, since every logical wire appears in both axes. Consequently the small-\(k\) [central frontier class](FactorCentralFrontierCompiler.md) does not explain this computation.

For the scalar enumerator the only interactions between two sites are on their shared connector. Group the four echo exponent bits from each site incident to one wire (two physical axes, each in two echo occurrences). The local ternary weight depends on the three such packets in its site. On each wire the total Z parity and the quadratic sign depend only on its one or two incident packets, **but still use their actual operator order**. Sum the internal-wire packet at each site; this costs at most \(2^{12}\) small terms per site and gives a \(16\times16\) transfer factor between its two connector packets. The shared-wire factors likewise have dimensions \(16\times16\). Thus the measured scalar contracts with a constant-size interface in the spatial order, even though the original operator word contains both its forward and backward chronological parts.

A verified 99-wire case has 98 genuine reflections, physical Pauli factor weights up to 62, and one physical \(Z_{98}\) output. Its exact bias is
\[
                63382530011411470074835160269/
                      316912650057057350374175801344,
\]
approximately 0.2. Twenty smaller independently scrambled inputs are checked against full physical exact integer-amplitude evolution. The implementation independently decodes the physical labels using the supplied invertible map, constructs actual chronological sign tables, and contracts the scalar. It does not store a logical or physical \(2^n\)-entry state.

## Boundary with the original schedules
This is a sufficient *scalar factor* condition, not the same as sparsity of the full unitary or a spectral-support argument. For the full frozen sequences no such small-width certificate is given. The naive fused-wire factor would contain \(2d=32,20\) occurrence bits per true wire before any algebraic factorization; this does not show another choice of elimination width or row basis is impossible. No frozen full-state run is taken as evidence, and no claim about general P versus BQP follows.
