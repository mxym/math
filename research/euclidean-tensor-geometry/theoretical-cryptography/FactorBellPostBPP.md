# One-shot Bell-pair postselection is PostBPP, not a generic BQP simulation

This characterizes the constant-gap expressive power of one of the compiler models considered here. With arbitrary nonzero syndrome mass, a fixed Bell-pair product source, linear Pauli postselection and one Pauli readout give exactly the standard class PostBPP. The lower direction preserves the true normalized acceptance probability, not just an exponentially attenuated count. In the uniform-syndrome case the earlier positive algorithms still apply, but there is a further unconditional barrier if a compiler tries to encode all inputs only by changing affine syndrome bits and signs. These are precise model statements, not a separation or proof of P = BQP.

## Representation and class equality

The source has m pairs in the Bell basis with local amplitudes (1/2,i/2,1/√2,0) on 00,01,10,11, as in [FactorUniformBellReadout.md](FactorUniformBellReadout.md). A description gives a binary parity system Ax=b of pair labels, with nonzero success probability p_b. This is one simultaneous set of signed commuting Pauli checks, diagonal in the supplied product Bell basis. Its single readout may be any Hermitian Pauli O, not necessarily diagonal. The decision promise is the usual fixed two-sided nonzero gap in the normalized Pauli expectation. Consider languages reducible uniformly in polynomial bit time to such descriptions and satisfying that gap on all inputs.

This class is PostBPP, the usual polynomial-time fair-coin computation with a nonzero postselected event and then constant bounded error. This is the postselection model of BPP_path; see [Han, Hemaspaandra and Thierauf](https://epubs.siam.org/doi/10.1137/S0097539792240467) and [Aaronson and Arkhipov, §2](https://www.scottaaronson.com/papers/optics-toc.pdf). The PostBPP lower bound already uses generators of Pauli weight at most six and a diagonal readout on one Bell pair.

### Upper bound: a true-gap stochastic simulation

Write Φ(x)=∏_i φ(x_i) and O=i^κ X^f Z^z. If Af≠0 the projected expectation is zero and cannot meet the promise, so assume Af=0. Put

    p = sum_(Ax=b) |Φ(x)|²,
    N = sum_(Ax=b) i^κ (-1)^(z·x) conjugate(Φ(x+f))Φ(x).

Then N/p is real and is the actual conditional expectation. For every unflipped pair use its original local basis distribution, sampled with two fair bits. For a flipped pair the product conjugate(φ(x+f_i))φ(x) is supported on two points and has equal absolute value there. Sample it uniformly on those two points. If the pair exchanges the heavy point with a light point, the sum of absolute values is 1/√2; if it exchanges the two lights the sum is 1/2. Let C be the product of these masses over flipped pairs. The resulting independent sampler has probability t of Ax=b, and a known pointwise sign on each surviving outcome such that the signed contribution times C is N. Specifically all local phase ratios on their two-point supports are ±1, so the global phase is constant up to sign. If that phase is imaginary then the real N is zero. This case is outside the nonzero gap promise.

By Cauchy–Schwarz and Af=0,

    C t = sum_(Ax=b) |Φ(x+f)Φ(x)| ≤ p.

Choose a dyadic C' with C/2≤C'≤C by rounding the exponent of C up to an integer. It takes O(m) fair bits to keep a trial with probability C'. A PostBPP trial chooses one of two modes equally:

* Baseline mode: sample the original product probabilities, flag keep iff Ax=b, and output a fair sign.
* Numerator mode: first keep with probability C', then sample the replacement product distribution, flag keep iff Ax=b, and output its signed contribution.

The conditional output bias is

    (C'/C) N / (p + C' t).

The denominator lies between p and 2p, so the sign is unchanged and its magnitude is at least |N|/(4p). The keep event has mass at least p/2; all nonzero original masses are multiples of 4^-m, so its bit-length requirement is polynomial. A constant number of independent trials and conditioning on all keeps amplify the fixed gap in the usual way. No free step of dividing two unknown probabilities in unconditioned randomized polynomial time is claimed.

### Lower bound: encode every classical Boolean gate with unique Bell labels

Start with the deterministic Boolean circuit for the keep flag and decision flag of a poly-time fair-coin PostBPP computation on the given input. Input bits of the instance are constants, while its r fair coins will be the free Boolean input variables. Use one raw pair for every Boolean wire; fixing its first Bell bit to zero makes the two second-bit values equally weighted, each with original probability 1/4. Affine gates and constants are imposed by affine equations relating the appropriate wire bits. Include the equation that the keep wire is one.

A triangle check allows (u,v)≠(1,1). As in [FactorBellColourSyndrome.md](FactorBellColourSyndrome.md), realize this check on two affine forms by using one triangle-support Bell label with coordinates equal to those forms. Add two independent Bell copies constrained to the two nontrivial powers of the affine three-cycle on {00,01,10}. This makes every allowed label have a unique three-pair extension with mass exactly 1/32. It introduces only affine equations of at most two pairs for equalization.

For an AND gate w=xy impose the following two triangle constraints:

    (1+x, w) ≠ (1,1),        (x, y+w) ≠ (1,1).

If x=0 the first constraint forces w=0 and the second is vacant. If x=1 the first is vacant and the second forces w=y. Therefore they give exactly the unique gate relation, and their auxiliary labels are themselves uniquely determined by the input and output wire values. At most three pair labels appear in any individual equation: a triangle bit is set to a sum of at most two Boolean wire bits (and a constant). Every equation is a signed product of the corresponding pair XX and ZZ labels and has Pauli weight at most six.

If W is the number of Boolean wires and k the number of AND gates, each accepted fair-coin seed of the keep computation has a unique complete Bell label assignment, of mass 4^-W 32^(-2k). No disallowed seed has any assignment meeting all equations. Hence after the simultaneous postselection the decision wire is distributed exactly as in the original classical postselected computation, with its original constant gap. The readout is its single second-bit Z, with a sign convention chosen to agree with acceptance. Remove redundant affine equations if independence is desired; the keep premise ensures consistency and an independent generator subset retains the weight bound. The compilation is uniform and polynomial. This proves equality with PostBPP on the stated description model.

## A separate obstruction to one fixed uniform frame for all inputs

When the d check bits are uniform, fix the matrix A and Pauli O and regard q(b)=N(b)/p_b as a function of the syndrome. [The Bell rank bound and Fourier expansion](FactorAlignedSyndrome.md) give ||q||_A≤1, where ||·||_A is the sum of absolute binary Fourier coefficients. Substitution b=b_0+B x of an affine syndrome into q cannot increase that norm: each character becomes one character, and merged terms can only cancel. Multiplying the result by a correction sign which is itself a parity character likewise preserves the norm.

Suppose a proposed compiler uses only this affine syndrome change, with fixed A and O for each input length, and at most an affine sign correction. If its corrected readout q' has gap γ on a Boolean target F(x)∈{±1}, then E_x F(x)q'(x) ≥ γ. Fourier orthogonality yields

    γ ≤ max_h |F_hat(h)| · ||q'||_A ≤ max_h |F_hat(h)|.

This fails even for the explicit polynomial-time target F(x,y)=(-1)^(x·y) on two k-bit inputs once 2^-k<γ, because its Fourier coefficients all have modulus 2^-k (sum over y first). Thus a uniform Bell compiler of this input-oblivious affine-syndrome kind cannot cover even every simple classical decision circuit. It must change more than these sign bits or use a genuinely different readout/frame. This argument also applies to a known nonlinear correction of spectral norm M by replacing the last bound by M max|F_hat|, but says nothing if the correction is unrestricted or the frame can depend freely on the input.

The class equality concerns one initial product source, one simultaneous projector, and one terminal Pauli. It does not cover adaptive interleaving of quantum measurements, nor does it identify the unrestricted model with BPP or P. A compiler of arbitrary BQP decisions to the nonuniform model would bring at least BQP⊆PostBPP, not the desired deterministic equality without another argument. No such unrestricted compilation is asserted.

Exact replay: run `python3 verify_factor_bell_postbpp.py` normally. It checks unique Boolean-gate fibers including raw product enumeration of the smallest gadget, 79 nonzero two-mode normalized readouts against the exact Pauli numerator, and the bent Fourier coefficients through four input-coordinate pairs.
