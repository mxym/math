# Redundant magic checks must have short support in exact full-product Choi synthesis

A restricted obstruction to extending the minimum-T [product-magic width argument](FactorProductMagicWidth.md) by adding a few rotations. It concerns exact synthesis of a full unitary on a fixed register, not fixed-input semantics. The theorem does not exclude compilers with greater redundancy or different representations, and does not resolve P = BQP.

## One-check characterization and a general distance bound

Let μ be a product of m one-qubit states whose X expectations are zero and whose Y and Z expectations each have magnitude 1/√2. This includes the word-coordinate states of odd-π/8 Pauli rotations. Let H be a signed commuting Pauli group of rank e≥1 with no −I, such that each nonidentity check has expectation zero in μ (so success of the chosen joint projection is exactly 2^-e). Suppose the normalized projected state is Clifford-equivalent to e stabilizer qubits and a product of q=m−e states of the same magic type, with no additional stabilizer qubits. Then:

1. If e=1 the sole check is supported on just one site and is ±X there. Conversely every such check satisfies the hypothesis.
2. In general the minimum weight d of a nonidentity check satisfies d < 4e+10.

The projected stabilizer group is exactly H under the hypothesis. Its logical Pauli quotient H^⊥/H is symplectic. In that quotient exactly 2q cosets have expectation magnitude 1/√2. Their anticommutation graph is q disjoint edges, since after a Clifford decoding they are precisely the paired Y and Z components of the product.

For a Hermitian lift P of a quotient label, projection gives the exact expectation

    <P>_projected = sum_(h ∈ H) <P h>_μ.

Every nonzero summand has magnitude 2^(-wt(P h)/2) with its true sign, since each local nonidentity factor must be Y or Z. For a nonzero logical label no identity term occurs.

### The distance bound

If d ≥ 4e+10, any coset contains at most one representative of weight less than d/2, by the Pauli-support triangle inequality. In a coset with no nonzero single-site term, the sum therefore has magnitude at most

    1/2 + (2^e−1) 2^(-d/4) < 1/√2.

Indeed, a possible short term has weight at least two, and all other terms are small; if no term is short the same upper bound is still valid by choosing any term as the distinguished one, since all terms then have weight at least two. Each logical maximizing coset thus has a representative consisting of a single Y or Z. This representative commutes with H (as every lift does). The two representatives of each anticommuting pair must be at the same physical site, and then H acts trivially there. Different matched edges use distinct sites, since there are only two allowed labels per site and each representative belongs to exactly one coset. Hence at least q sites are untouched by H, and every check has weight at most m−q=e, contradicting d≥4e+10. This argument is independent of the actual site count.

### Exact single-check case

Write the nontrivial check as h, with x≥1 local X sites and z local Y/Z sites. Unbiasedness implies x≥1, and write w=x+z for its support size. The projection acts only on those w sites. Off the support the product is unchanged. Under the full-product hypothesis there are no extra stabilizers, and every nonstabilizer expectation in the support factor has magnitude at most 1/√2. Thus a full maximizing coset is either from a single untouched magic site or from the support factor alone: the product of a nonstabilizer expectation in both factors is at most 1/2. Exactly 2(w−1) maximizing cosets are required from the support.

Consider their two-term expectations on the support, <P>_μ+<P h>_μ. If exactly one term is nonzero, it must have weight one. Commutation rules out a Y/Z term on a local X site; on a local Y/Z site only the matching axis is allowed. This gives exactly z such cosets.

If both terms are nonzero, they can sum to modulus 1/√2 only with both weights three and equal signs. To see this, an even weight contributes a nonzero rational power of two, and an odd weight a nonzero rational multiple of √2; parity must be odd in both terms. After dividing by 1/√2 a weight-one term has modulus one and cannot sum with another nonzero term to modulus one. With both weights at least three the triangle inequality is sharp only at the stated pair.

At each X site, both local factors are nonidentity and exchange Y and Z. At each Y/Z site one factor is identity and the other has the check's local direction. Thus 2x+z=6. Commutation requires x even, since those X sites are exactly the local anticommutations when both terms survive. The only possibility is x=2, z=2. The two factors each choose one of those two Y/Z sites, and may each choose Y or Z at each of the two X sites; modulo h this gives four candidates. Exactly two of the four have agreeing signs: conjugate signs of the initial product locally to make its nonzero components positive (the check's overall sign may change); at the two X sites, equal Y/Z choices produce the opposite phase from different choices, since YX=−iZ and ZX=iY. The coset switch toggles both choices and preserves this distinction. Therefore this exception contributes two further cosets, giving four in total for w=4, still fewer than 2(w−1)=6. In every other w≥2 case there are only z≤w−1, again insufficient. For w=1 unbiasedness forces ±X, and projection just replaces that site by its exact eigenstate.

## Consequence for T-count optimality plus one

Let U be an n-qubit unitary with an independent length-2n Pauli rotation decomposition, and with no extra workspace in the representation. Then it cannot have any decomposition on the same register using exactly 2n+1 genuine T gates. More generally, in any decomposition with 2n+e genuine T gates, a nontrivial word-relation check must have weight less than 4e+10 in the Clifford word coordinates.

To verify the transfer, absorb intermediate Cliffords into Pauli axes and keep an endpoint Clifford. Axis labels of any such decomposition must span the full 2n-dimensional Pauli space: each label in their symplectic orthogonal complement supplies a distinct Choi stabilizer by conjugation, and the target Choi state has no such stabilizer (it is Clifford-equivalent to the independent product magic state). The word-label map A:F₂^(2n+e)→F₂^(2n) is therefore surjective. Complete it by e complementary binary output coordinates to an invertible map. Ordered Pauli-word phases (a Clifford diagonal product of powers of i and bilinear signs) map the coefficient product to this enlarged word space. Postselecting the e extra coordinates on |+> yields exactly 2^(-e/2)|U>> in an appropriate Clifford Choi frame. Every sign of that syndrome is equally probable as well: it merely flips some rotation angles in the word sum and still yields a unitary. Thus the pulled-back projector is unbiased, and its check X labels run through ker A, since the diagonal word phase does not alter X masks. Its normalized state has exactly the full-product property above. If e=1 a one-site X check would mean a unit vector in ker A, i.e. an identity axis, impossible for a genuine T gate. This rules out the one-extra-T workaround to the fixed-register minimum-T obstruction, not all bigger budgets.

The premise that every single check is unbiased is essential here; the finite two-term maximal-signature argument is not an unrestricted claim about postselected magic distillation. Existing stabilizer-nullity techniques prove a lower bound for minimum T count, not this missing count immediately above it; see [Jiang and Wang](https://arxiv.org/abs/2103.09999). The related [single-check stabilizer classification](FactorMagicProjectionFusion.md) asks when a new stabilizer appears. Here there may be no new stabilizer, and the stronger requirement is exact preservation of a whole logical product of magic states, tested at the largest nonstabilizer Pauli moments.

Finite verification: run `python3 verify_factor_redundant_magic_checks.py` in normal mode. It exhausts 440 signed unbiased checks through four sites, and 52 further support patterns through eight sites, with exact signed Pauli sums in Q(√2). In particular it distinguishes the case with an extra stabilizer from the case with a full logical product of magic factors.
