# Deterministic additive approximation for dephased two-read rotation blocks

The exact \(\#\mathrm P\)-hard instances of the [width-three read-twice construction](FactorWidthThreeReadTwiceCount.md) nevertheless admit a deterministic additive approximation. This is not just a property of the particular arithmetic encoding. It extends to arbitrary-angle, common-axis blocks, with a polynomial algorithm at any fixed additive error and a fully polynomial absolute-error algorithm for a fixed finite angle-difference alphabet.

## 1. Model and statements

A qubit bus starts on the Bloch \(X\) axis. In each block, uniformly random independent input bits select \(Z\)-axis rotations, in addition to a specified constant \(Z\)-rotation. An input bit may be used at most twice in the entire circuit, possibly in a common block. Separate consecutive blocks by an independent exact dephaser onto the \(X\) direction, implemented with a fresh unused leaf selecting \(I\) or \(X\), as in [the single-terminal-bus construction](FactorSingleBusExactCount.md). The circuit is unitary up to final \(X\) measurement. The complex phases of the angles and their halves are computable in polynomial time in the description length and requested bit precision (for example the angles may be explicit rational multiples of \(\pi\)). Only the difference between the two bit-controlled angles at each occurrence matters, since the offset can be moved to the block constant.

Let \(\varepsilon\in(0,1)\) be the desired additive tolerance.

- For arbitrary angles as above, the bus expectation has a deterministic additive algorithm of bit time \((\text{input size}+1)^{O(1+\log(1/\varepsilon))}\) times a polynomial in the requested bit precision. In particular every fixed-gap decision in this model is in P.
- When the conditional angle differences come from a fixed finite alphabet modulo \(2\pi\) with its trivial edge pairs known, the bit time is polynomial in the input and \(1/\varepsilon\). This covers all the cycle/reflection blocks of the exact lower bound. The constant block offsets need not come from the alphabet.

Both statements concern absolute error on the normalized expectation. They neither approximate the corresponding unnormalized count to relative accuracy nor imply a result for unrestricted two-contact circuits.

## 2. Soft pair constraints with bounded complex unary weights

For a fixed assignment of the input bits, a block's scalar transfer is the cosine of its total rotation angle. Expanding every cosine into its two complex phases gives one spin \(\sigma_v\in\{\pm1\}\) per block \(v\). A bit shared between two distinct blocks \(u,v\), with angle differences \(\theta,\phi\), contributes the factor
\[
     \tfrac12(1+e^{i(\theta\sigma_u+\phi\sigma_v)})
         =e^{i\theta\sigma_u/2+i\phi\sigma_v/2}
                    \cos\bigl((\theta\sigma_u+\phi\sigma_v)/2\bigr).
\]
A bit used only in one block (or twice in the same block) contributes a unary factor of modulus at most 1. Block offsets are unit phases, and the prefactor on each edge above also splits into unaries. The remaining two-body factor is a real function \(m_e(w)\in[-1,1]\) of \(w=\sigma_u\sigma_v\): it takes the two values \(\cos((\theta+\phi)/2)\) and \(\cos((\theta-\phi)/2)\).

The sign of each real two-point table is either constant or a constant times \(w\), assigning signs at zeros arbitrarily. Its contribution can therefore be absorbed into the bounded complex unaries and one global sign. Write \(M_e=\max_w|m_e(w)|\). If \(M_e=0\) the answer is zero. Otherwise choose a maximizing sign \(\tau_e\), and write
\[
             |m_e(w)|=M_e\bigl((1-p_e)+p_e\,\mathbf1[w=\tau_e]\bigr),
   \qquad p_e=1-\min_w|m_e(w)|/M_e .
\]
The overall factors \(\prod M_e\le1\) can be restored after estimating
\[
 Z=\mathbb E_\sigma\Big[
       \prod_v h_v(\sigma_v)
       \prod_{e=uv}\bigl((1-p_e)+p_e\mathbf1[\sigma_u\sigma_v=\tau_e]\bigr)\Big],
                 \qquad |h_v|\le1 .                                  \tag{1}
\]

## 3. Truncate the activated constraints by their rank

Independently activate edge \(e\) with probability \(p_e\); conditionally impose its parity constraint when active. Then (1) is exactly the probability-weighted average of the spin expression with the activated constraints imposed. If a signed cycle is inconsistent its contribution is zero. If the active graph has graphic rank \(r\), meaning \(|V|\) minus its number of components including isolates, its constraint system has success probability \(2^{-r}\). If consistent, each component is determined by one fair root sign, and the product of complex unaries can be summed over those two root assignments independently for each component. In particular the absolute value of the resulting spin expectation is at most \(2^{-r}\). This is a normalized, possibly frustrated signed version of the standard random-cluster expansion; no relative estimate is needed.

Process edges in a fixed order with a disjoint-set structure storing relative signs. If the endpoints are already in one component and the new constraint is consistent, both activation outcomes give the same result and can be summed immediately. If it is inconsistent, retain only the inactive branch and its probability \(1-p_e\). At distinct components branch between not imposing the edge and joining them with its sign (multiplying weights by \(1-p_e,p_e\)). Prune a branch as soon as its rank exceeds \(R\). Every completion of such a branch has absolute value at most \(2^{-(R+1)}\); the discarded activation probabilities over all completions sum to at most one. Thus the total absolute error is at most \(2^{-(R+1)}\). This holds even if there are many redundant active edges after a pruned prefix.

At any layer a retained state is determined by the at most \(R\) earlier edges on which it made a rank-increasing active decision. All other decisions are either forced inactive or already marginalized. Hence there are at most \(\sum_{i\le R}\binom{m}{i}\) possibilities at each of the \(m\) layers. Terminal states are evaluated by the component rule above. Choosing \(R=\lceil\log_2(2/\varepsilon)\rceil\) proves the arbitrary-angle bound.

To implement this at finite bit precision, form the real two-point tables and complex unaries to errors \(O(\varepsilon/(\text{number of factors}+1))\) and keep their moduli at most one (one can round into a rational interval for the real values and shrink the approximated complex unaries by a known rational factor). Telescoping the products bounds the change by \(O(\varepsilon)\) with the constant chosen small enough. Perform the sign factorization and the activation ratios exactly for these rounded values, treating a zero table as zero, so there is no sign or near-zero division oracle. Rational products and sums along the enumeration have common denominator bit length polynomial in the input and requested precision: each weight has a fixed rational representation per edge or unary, and it is used at most once per term, plus powers of two from the root averages. This proves the claimed uniform bit bounds.

## 4. Finite alphabet: a sharper spanning-forest bound

For any edge table prior to the activation normalization, the mean absolute value on a fair relative sign is
\[
     c_e=\bigl(|\cos((\theta+\phi)/2)|
                   +|\cos((\theta-\phi)/2)|\bigr)/2 .
\]
If \(c_e=1\), then both \(\theta+\phi\) and \(\theta-\phi\) are multiples of \(2\pi\). The original complex edge factor is identically one on either relative sign, so that edge can be omitted. For a fixed finite alphabet, all other \(c_e\) have a known constant rational upper bound \(\gamma<1\), as there are finitely many pairs. Remove the trivial edges and let \(r\) be the remaining rank. Relative signs on any spanning forest are independent uniform under the original uniform spin measure. All omitted edge factors and unaries have modulus at most 1. Hence the whole expectation in the original normalization has absolute value at most \(\gamma^r\).

If \(\gamma^r\le\varepsilon/2\), return zero. Otherwise \(r=O(\log(1/\varepsilon))\); there are at most \(2r\) nonisolated vertices (each component of at least two vertices contributes one less than its size to \(r\)). Enumerate them exactly or to the requested precision and sum isolated unary factors separately. This gives polynomial time in \(1/\varepsilon\). On a tree with every nontrivial real table equal to \(1\) on one sign and \(1/2\) on the other, and no residual unary factors, the normalized expectation is exactly \((3/4)^r\). So the general forest statement does not require a spectral or cutwidth argument. For the width-three cycle blocks, \(3/4\) is a valid bound on the nontrivial edge means.

## Scope

The [Fortuin–Kasteleyn expansion](https://inspirehep.net/literature/69638) supplies the activation viewpoint. The algorithm here keeps only histories with few *independent* constraints, not few activated edges, and allows arbitrary complex unary weights of modulus at most one because the approximation is absolute and normalized. The finite-alphabet bound relies on input variables entering at most two blocks, so their averaged phases are real pair tables after extracting unaries. This route does not apply to general noncommuting blocks or to obtaining a relative approximation of the exponentially small signals that encode exact counts. It gives no resolution of standard \(P\) versus \(BQP\).

[Exact regression](verify_factor_dephased_rotation_truncation.py) checks the spin and activation identities, truncation at every rank, and spanning-forest bounds for finite rational tables.
