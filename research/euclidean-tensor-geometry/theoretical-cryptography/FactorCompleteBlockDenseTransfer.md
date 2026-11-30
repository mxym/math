# Whole contiguous complete-bank words have dense exact transfer support
**Question.** Can grouping genuine gates of a fixed complete alternating word create exact cancellations that put its *whole block transfer* into a proper set of computational shift directions, before testing a small-active-direction signature simulation? For any contiguous block containing a reflected complete bank, the answer is no in the computational alternating chart. This is an exact transfer statement, not a requirement on an algorithm evaluating the single actual input/output scalar.

**Theorem.** On \(n=3m\) wires write \(D_j\) for the genuine Z-phase matching of bank \(j\) and \(K=H^{\otimes n}\). In the alternating frame the bank is \(D_j\) for even \(j\), \(K D_j K\) for odd \(j\). If a contiguous block has \(r\ge1\) odd banks, then **every entry of its exact matrix** equals an odd integer divided by
\[
                            2^{m(r+1)}.
\]
This uses complete cubic coverage but no adjacent pair-linearity or permutation symmetry. It covers each true prescribed block, not a closure that permits arbitrary gate deletions. Missing genuine cubes can invalidate the assertion and can permit exact cancellation.

## Boundary basis states preserve the unique full-cover path term
Multiplying the alternating-frame banks of a contiguous block \([a,b]\) gives the operator identity
\[
 U_{a:b}=K^{b\bmod2}\,D_b K D_{b-1}K\cdots K D_a\,K^{a\bmod2}.
\]
If \(a\) is even and \(r\ge1\), its initial \(D_a\) just contributes \((-1)^{D_a(x)}\) to the chosen basis input \(|x\rangle\), so remove it for this proof. The remaining interval starts at an odd bank.

From that odd start there are exactly \(2r\) full Hadamards, counting both boundary transforms prescribed by the formula (there is no final transform for an even endpoint). There are \(2r-1\) complete **summed** cubic layers; if the endpoint is even its final label is held fixed, whereas at an odd endpoint the final Hadamard makes that complete layer summed as well. The integer matrix path sum thus has \(q=n(2r-1)\) free variables. Its phase includes the cubic gates on each free-layer triple, the bilinear links between consecutive variables, and boundary **linear** terms from the fixed input/output labels. Any exterior phase is just a common sign for that entry.

Expanding each signed monomial by \(1-2M\), a subset of \(k\) chosen monomials touching \(u\) distinct free variables contributes \((-2)^k2^{q-u}\). Its 2-adic exponent is at least \(\max(k,q-2k)\), which is at least \(q/3\). Equality forces \(q/3\) disjoint degree-three terms covering all free variables, so the only minimum term is the collection of all true complete summed cube gates. No linear boundary term competes. After dividing by \(2^{q/3}\) the path sum is odd for every \(x,y\). Including the normalization \(2^{-nr}\) from the \(2r\) Hadamards gives precisely \(2^{-m(r+1)}\). This extends the [unique-cover state argument](FactorCompleteBankOddSupport.md) to independent basis labels at **both** ends of an arbitrary contiguous true block.

## Cost preflight and limits
All matrix entries are nonzero, so the set of realized displacements \(y+x\) is the whole \(\mathbb F_2^n\). The transfer cannot be split into exact invariant coset blocks of a proper linear shift subspace in that chart. Replacing computational coordinates by any invertible binary chart, even different ones at the two ends, only permutes rows and columns and does not change this. Indeed even arbitrary independent basis-label permutations keep the dense support. This does **not** apply to Fourier or other non-permutation changes of basis, and does not exclude a compact description of a dense convolution.

There is therefore a gate-table-only failure condition for the direct small-active-direction method: **one reflected complete bank in the unmodified contiguous block already forces full exact shift span for the true product**, not just for a single displayed gate factor. In the actual 13- and 7-bank frozen prefixes the full matrix denominator exponents are 35 and 24, and the ranks of their shift spans are 15 and 18. For the full 16- and 10-bank transfers the denominator exponents are 45 and 36. This preflight uses no frozen matrix or trajectory, so it offers no reason to run a larger benchmark for that compression attempt.

Neither the prescribed pure input nor a particular one-bit effect requires an algorithm to represent all entries of \(U\). A state-specific coherent cancellation or a genuinely effective symmetry of the measured scalar would be a different mechanism. There is no lower bound here on uniform or actual real bias error under approximate sparsification, or on P versus BQP.

## Verification
The independent small verifiers form each true block both by complete integer Walsh transforms and by the product of local signed rank-one reflections, matching after their known scale difference. Thirty random gate tables including repeated/overlapping neighboring matchings give 56 non-diagonal test intervals and \(5{,}067{,}776\) checked matrix entries, with both start/end parities and no assumed pair-linearity. Intervals without a reflected bank are checked to remain diagonal. The two large cases only verify the exact gate-table hypothesis and the symbolic exponent.
