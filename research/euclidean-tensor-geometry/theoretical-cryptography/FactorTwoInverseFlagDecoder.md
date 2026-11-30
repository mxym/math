# Two nonlocal inverses suffice for the three actual logical flags

This follows the [seven-wire detector](FactorDetectorMarginalAmbiguity.md), but transmits a joint logical instrument rather than additional reduced marginals. Work at precisely one earlier cut, immediately before the true reflected bank at index $d-3$. We allow at most the three flag-relevant inverse triple gates of that bank, followed by one Clifford basis change (any global Clifford is allowed for the admission test) and arbitrary classical classification into eight labels. The predeclared performance test was at least 10% lower complete median time on **both** fixed circuits, with no-reference certified bias error at most $0.05$. There is an exact nonlocal decoder with two such inverse gates, but the complete implementation does not clear the performance threshold.

## Derive and test the allowed decoder family

At the later seven-wire cut, before the final two banks, write the commuting involutions as
$$F_0=Z_t,\qquad F_1=X_u\operatorname{CZ}_{ab},\qquad F_2=X_v\operatorname{CZ}_{cd}.$$
The gate table determines distinct wires $(t,u,a,b,v,c,d)$. If $s_i=\pm1$ are their joint outcomes, the measured sign is $s_0(1+s_1+s_2-s_1s_2)/2$. In the alternating frame the preceding bank is a product $R$ of disjoint reflections about products of $| - \rangle$. Exactly the triples meeting the five $Z$-active sites $F=\{t,a,b,c,d\}$ can affect any of the flags; other triples have only $I$ or $X$ on their wires in every flag term. There are three relevant triples in both cases.

Let $S$ be any subset of these triples that a decoder first inverts. Since the actual gates commute within this bank and are involutions, the flags remaining to decode are $R_{\bar S}F_iR_{\bar S}$. Exactly compute their signed Pauli supports using the finite triple adjoint: a nonzero conserved word permits only orthogonal changes to the other word, with the dyadic signed Walsh coefficients. A final arbitrary Clifford followed by computational measurement and classical relabeling would make **all** those Pauli words diagonal in a common Clifford basis. Their labels must therefore commute pairwise, not merely the three full operators. Conversely a pairwise commuting support is an isotropic binary Pauli subspace and extends to a commuting Pauli diagonal basis by Clifford linear algebra. Thus an anticommuting exact pair in the support rejects this decoder even with nonlocal Clifford changes allowed.

Among the eight inverse subsets (the triples in the original gate-table order), only masks $6,7$ at 15 wires and $3,7$ at 18 admit a Clifford readout. The unique shortest admitted subset on either input uses **two** inverse gates. This is a lower bound on the number of inverses **in this family**, not on arbitrary Clifford+CCZ circuits, adaptive measurements, or just measuring the product sign rather than all three flags.

## The remaining gate is an AND, not another state update

The three relevant gates contain $1,2,2$ of the $Z$-active wires. The shortest solution leaves the single-$Z$ triple $G=(q,p,r)$ unapplied. The two sites $p,r$ are outside the seven detector wires on the actual instances. In the basis measuring $X_p,X_r$, this gate is a conditional $X_q$ on the pair's two negative outcomes. Therefore all residual flags are diagonal after measuring the old $u,v$ in X and $t,a,b,c,d$ in Z, plus measuring $p,r$ in X. The only dependence on the extra pair is the AND $e=x_p\land x_r$ of their negative-eigenstate bits:
$$z_q\longmapsto z_q\oplus e.$$
This substitution in the original three flag polynomials is the compiled circuit, independent of the enumeration and of any prefix amplitude or known bias. The compiled truth tables agree bit-for-bit with the exact diagonal flag tables from the exhaustive Pauli support calculation.

For a full replay, run the true alternating-frame prefix to the stated cut, apply the two exact inverses, and apply Hadamards on $u,v$. Do **not** materialize two more full Hadamard output arrays for $p,r$. Group the remaining amplitudes by the seven displayed detector labels and the four coordinates of $p,r$. For each group obtain the total mass and the single squared Walsh coordinate for $|--\rangle_{p,r}$, divided by four. Their difference is the complementary mass. Feed these two masses into the two corresponding exact classical label tables. Thus the extra pair measurement is a rank-one nonlocal projection plus its complement, and **all eight** flag probabilities are retained. This avoids the last relevant state's complete update but retains a $2^n$-entry vector to supply the groups. There is no asymptotic storage advantage.

An independent exact modular active-space test applies all three relevant physical inverses followed by the old local Hadamards and computes all eight masses. It compares with the two-gate decoder followed by four fully applied Hadamards, and independently compares the deferred extra-pair computation to those full local Walsh transforms. Eight independent signed inputs per actual active support were tested. These tests verify the entire joint measurement and not just its one-bit combination.

## Error and complete cost

Use $u=2^{-53}$ and $\gamma_k=ku/(1-ku)$. With $r$ reflected updates in the prefix plus the two actual inverses, a bound on relative physical vector error after the two displayed local Hadamards is $g=\gamma_{32r+8}$. Each eight-cell reflected update has norm-relative error at most $32u$; the exact maps are unitary and copies, signs and power-of-two scaling do not add error. Any projective measurement's outcome vector changes in $\ell_1$ by at most $g(2+g)$ due to this vector perturbation. In the decoder each unnormalized pair coordinate is a four-entry, two-level signed sum, with aggregate vector error at most $2\gamma_2$ times the Frobenius norm of its input tensor. Dividing its squared norm by four and taking its complement produces two mass lists; all total masses of the exact normalized arrays sum to one. Each accumulation is bounded by at most $2^n$ inner-product terms, the complement rounding costs at most the sum of its two input masses times unit roundoff, and there are only 128 groups in each bucket sum. The combined physical $\ell_1$ and final bias error are conservatively bounded by
$$g(2+g)+64\gamma_{2^{n+1}+64}(1+g)^2.$$
This is evaluated rationally. It requires no reference bias or output-dependent threshold. On the actual fixtures the error bounds are below $4.67\cdot10^{-10}$ and $3.73\cdot10^{-9}$, respectively.

Nine cold interleaved runs pinned to one CPU include matching generation, live compilation by the closed gate-table rule, true prefix, nonlocal inverses, all eight bucket masses and the certificate. Milliseconds below are medians of complete runs:

| Wires / banks | Complete alternating frame | Two-inverse joint decoder | Independent replay, complete / decoder |
|---|---:|---:|---:|
| 15 / 16 | 25.44 | 22.79 | 24.80 / 22.78 |
| 18 / 10 | 80.73 | 76.35 | 78.26 / 76.54 |

This modest cost difference does **not** reach the predeclared 10% on both instances. It is valid to retain the smaller exact joint instrument, not to advertise a robust two-case speedup. The fastest complete binary reference has the smaller output task, only one scalar; the comparison explicitly gives it that advantage. Reference bias checks happen after timing.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_two_inverse_flag_decoder.py` with NumPy 2. No general P versus BQP consequence is asserted.
