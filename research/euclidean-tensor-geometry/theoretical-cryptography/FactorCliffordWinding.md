# A mixed Fourier winding normal form for Clifford+T decisions

The real [signed Clifford Fourier normal form](FactorSignedCliffordFourier.md) uses a degree-four local Boolean sign at a CCZ. A different, equally standard universal gate basis gives a simpler signed comparison. Its phase is an ordinary one-dimensional sum modulo eight, and each specified coefficient is an exact quadratic mod-four sum. The missing part is aggregating the winding bins at deterministic polynomial total cost.

## 1. Mixed physical characters and the exact comparison

Write \(\zeta=e^{\pi i/4}\). Take an explicit Clifford+\(T\) circuit, with \(T^\sigma=\operatorname{diag}(1,\zeta^\sigma)\), \(\sigma\in\{1,-1\}\), displayed at \(m\) marked positions. Write Clifford gates in \(H,S,\mathrm{CNOT},X,Z\), with \(S=T^2\). The input is computational basis and the readout is one terminal \(Z\). Real \(H\)/CCZ circuits can also be put in this basis exactly: on Boolean bits,
\[
 4abc=a+b+c-(a\oplus b)-(a\oplus c)-(b\oplus c)
                     +(a\oplus b\oplus c)\pmod8.
\]
Implement the seven parity phases with \(T^{\pm1}\) and affine compute/uncompute. This is the standard phase-polynomial representation, not a claimed improvement to [T-count synthesis](https://arxiv.org/abs/1601.07363).

Before each displayed \(T^\sigma\), place a conditional \(S^{r_j}\), where \(r_j\in\mathbb Z_4\) is encoded by two independent physical fault flags: make each flag by \(HH\) on zero under the usual following \(Z\) faults, take the first flag bit for the 1-position and the other for the 2-position. Their second Hadamard faults have no data effect. Controlled \(S\) between a classical flag \(a\) and data bit \(b\) uses the exact phase exponent \(2ab=a+b-(a\oplus b)\pmod8\), so it can be built with two \(T\)'s, one \(T^\dagger\), and CNOT compute/uncompute, no extra \(H\). The 2-position merely controls \(Z\). These *pad implementation* \(T\)'s are not marked source positions. At fixed masks the pad is exactly the Clifford \(S^{r_j}\) on data; at zero masks it is identity.

Call the compiled value \(g(w,r)\), where \(w\) are the physical binary faults after the original data Hadamards, and \(r=(r_1,\dots,r_m)\) are the flag values. Let \(b(w,r)\) be the comparison deleting the marked source \(T^{\pm1}\)'s but keeping their pads. At every fixed \((w,r)\), \(b\) is an ordinary Clifford expectation and can be computed exactly. The true noiseless value \(g(0,0)\) equals the source value. The Fourier group is now explicitly \(\mathbb F_2^h\times\mathbb Z_4^m\) on these coordinates. The cyclic flag characters use the indicated carry-encoding \(r=a+2b\); they are not the individual Boolean XOR characters of those two masks.

Let \(d\) be a binary Hadamard character and \(\lambda=(\lambda_j)\) a cyclic character, with forward expansion \(g(w,r)=\sum_{d,\lambda}a_{d,\lambda}(-1)^{w\cdot d} i^{r\cdot\lambda}\). If \(x_j,y_j\) are the basis bits in a ket/bra path pair at that source phase, then \(S^{r_j}\) contributes \(i^{r_j(x_j-y_j)}\). The cyclic Fourier constraint fixes \(x_j-y_j=\lambda_j\bmod4\); \(\lambda_j=2\) is impossible. For the remaining values the signed lift \(\widetilde\lambda_j\in\{0,1,-1\}\) is exactly the **oriented** integer difference. Therefore
\[
                 a_{d,\lambda}
          =\zeta^{\sum_j\sigma_j\widetilde\lambda_j}
                                      b_{d,\lambda}.           \tag{1}
\]
The same proof works for arbitrary input operator matrix elements, because it filters every surviving basis path pair before the other weights are summed. The normalization and bit cost below refer to the specified basis-input readout.

## 2. A specified coefficient is an exact Gaussian sum

Fix \(d,\lambda\). At each data Hadamard the binary Fourier constraint fixes the XOR of the two output choices, and all other basis positions are affine in the chosen output bits, since CNOT and \(X\) are affine and phases are diagonal. Thus the two paths are parametrized by just the \(h\) ket output choices before imposing the remaining affine equations. A \(\lambda_j=0\) imposes \(x_j=y_j\), while \(+1\) fixes \(x_j=1,y_j=0\) and \(-1\) fixes the reverse. The terminal basis words must match, also affinely. Solve this system or reject the coefficient as zero.

On the free coordinates \(v\), all remaining Clifford path phases and the readout sign give a polynomial
\[
        Q(v)=c+\sum_i a_i v_i+2\sum_{i<j}b_{ij} v_i v_j
                                                          \pmod4.
\]
For example a Clifford \(S\) uses the integer lift of an affine bit modulo four, whose expansion has linear coefficients and even quadratic coefficients. A Hadamard kernel contributes two times a product of affine bits in its \(\mathbb Z_4\) exponent. These properties are unchanged by binary affine substitution. The specified comparison coefficient is \(2^{-h}\sum_v i^{Q(v)}\), with the cyclic phase in (1) applied afterwards.

For an elementary evaluation, if a variable has odd linear coefficient \(a\) and cross part \(2x L(v)\) with \(L\) binary affine, then
\[
                 \sum_{x=0}^1 i^{a x+2xL(v)}
                    =(1+i^a)i^{-aL(v)}.
\]
The resulting exponent is still of the stated mod-four form. If all linear coefficients are even, ordinary binary quadratic elimination applies, pairing variables at a nonzero cross term or checking whether the remaining affine bit is constant. All arithmetic has polynomial bit length, including powers of two and the fixed algebraic field \(\mathbb Q(\zeta)\). This gives deterministic polynomial cost **per supplied character**, not per aggregate bin.

## 3. Eight winding bins are not four Clifford probes

For \(s\in\mathbb Z_8\), let
\[
    A_s=\sum_{d,\lambda:\,\sum_j\sigma_j\widetilde\lambda_j=s\bmod8}
                                                     b_{d,\lambda}.
\]
Then the target is \(\sum_s \zeta^s A_s\). The eight sums need not be easy just because there are only eight bins. For instance assume all \(\sigma_j=1\). Evaluating the comparison at \(w=0\) and all \(r_j=r\in\mathbb Z_4\) is one ordinary stabilizer evaluation. The four such values recover exactly the four sums \(A_s+A_{s+4}\); the target instead needs their differences. With negative signs, set \(r_j=\sigma_j r\) with the same conclusion.

The missing lift sign is real even at constant promise gap. Take a \(|+\rangle\) wire, probe \(X\) at the end by a Hadamard and \(Z\), and put four displayed \(T\)'s on that wire, or put all four on an unused zero wire. For the two sources every common-\(r\) comparison is the same (four \(S^r\)'s are identity). But the target phase \(T^4=Z\) reverses the probe in the first and not the second, giving \(-1\) versus \(+1\). This is a limitation of common-phase interpolation, not an inability to inspect or simplify either source. At the other extreme, if an additional argument gives at most one possibly occupied lift per residue modulo four, the four probe values suffice. No such promise is obtained for arbitrary BQP.

Exact general winding-bin evaluation would already compute exact circuit expectations by (1). In particular it would compute the exact acceptance fraction of a reversible Boolean verifier, by preparing uniform basis randomness with Hadamards, evaluating the verifier reversibly with Toffoli (as above), and reading the answer. This is an exact counting obstruction, not a claim about approximate promise evaluation.

## 4. Bounds for source-oblivious linear interpolation

Consider a universal linear rule built from comparisons with arbitrary fixed flags \(r\in\mathbb Z_4^m\). At the level of possible oriented paths it must interpolate \(\prod_j\zeta^{\lambda_j}\) from \(\prod_j i^{r_j\lambda_j}\) for all \(\lambda\in\{-1,0,1\}^m\). We can take all \(T\) signs positive, since \(T^\dagger\) just conjugates the corresponding coordinate. This is a deliberately specified **source-oblivious linear interpolation** model, not an unrestricted compiler lower bound.

An exact rule needs at least \(2^m\) distinct comparison points, even with arbitrary complex weights. View its comparison nodes as \(z\in\{1,i,-1,-i\}^m\) and its target as \(z=(\zeta,\ldots,\zeta)\). If fewer than \(2^m\) nodes are used, choose two independent uniformly selected grid values as zeros in each coordinate (without replacement within a coordinate). A particular node avoids all selected zeros with probability \(2^{-m}\), so some choice leaves none of the queried nodes uncovered. The Laurent polynomial
\[
                \prod_j z_j^{-1}(z_j-a_j)(z_j-b_j)
\]
then vanishes on every query and not at the target. It is a linear combination of the allowed oriented monomials. This disproves the exact linear rule.

There is also a sharp weight bound. For one coordinate use the linear functional
\[
 L(f)=\tfrac{1-i}{2} f(1)+\tfrac{1+i}{2}f(-1)
\]
on functions of the orientation. It takes values \(\pm1\) on the four Clifford characters, and \(\sqrt2\) on the target character. Its absolute coefficient sum is \(\sqrt2\). Applying the product functional shows that an exact correlated linear rule has \(\sum_r|c_r|\ge(\sqrt2)^m\), and a rule with uniform pointwise phase error at most \(\epsilon<1\) has \(\sum_r|c_r|\ge(1-\epsilon)(\sqrt2)^m\). Exact equality is attained by tensoring the one-coordinate weights \(c_0=c_1=(1+\sqrt2)/4\), \(c_2=c_3=(1-\sqrt2)/4\). Large-weight exact arithmetic is not itself excluded; that is why the separate query-count bound matters.

## 5. No automatic sparsification

Even this mixed representation may have exponentially many indispensable physical characters. On \(m\) independent \(|+\rangle\) wires use \(T T^\dagger\) on each and read the parity of their \(X\) probes. The no-fault expectation is one. With the two independent cyclic pads on one wire, the readout is, up to the preparation mask sign, \(\cos(\pi(r_1+r_2)/2)\). Its Fourier support has two terms and its squared mass is \(1/2\). Independent products give squared mass \(2^{-m}\); by Cauchy–Schwarz any \(K\) individual terms with bounded unit multipliers retain at most \(\sqrt{K\,2^{-m}}\). As before this refutes automatic polynomial sparsity of the displayed compiler, not source optimization.

Thus the real sign problem was converted exactly to a modular winding problem, but a uniform polynomial way to compute the needed aggregate, or a compiler that ensures both sparse support and its deterministic extraction, remains missing.

Run `python3 verify_factor_clifford_winding.py` in ordinary mode for exact cyclotomic paths, mixed transforms and aggregate examples.
