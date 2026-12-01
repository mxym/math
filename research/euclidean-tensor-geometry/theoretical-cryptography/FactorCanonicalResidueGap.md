# Exact modular certificates and the bounded-error quantum gap are independent tasks

**Tested route.** One classical, no-device certificate proposal would bind the claimed probability to the gate table by giving independently checkable residues of its exact normalized integer. For an explicit real Hadamard/Toffoli word, enough coprime moduli would reconstruct that probability by CRT and decide the standard bounded-error gap. If the residues were also deterministically produced in polynomial bit time for all such inputs, this would be a deterministic circuit-gap algorithm. We test the **exact arithmetic** requirement, versus merely binding an inequality at the original error scale.

**Theorem.** For an arbitrary explicit BQP source circuit C, Boolean circuit F on r inputs, binary modulus m>=1 and any polynomially specified nonnegative precision padding lambda, one can construct a single explicit native real circuit T on all-zero input and a designated ordinary output bit, such that:

* T preserves C's original YES/NO promise at thresholds 2/3 and 1/3. Its ordinary probability depends on F by at most `2^-lambda`.
* In its **reduced** dyadic representation `p_T=M/2^b`, the exponent b is known from the construction and M is always odd.
* Given just the residue of M modulo 2m, one can recover `#F mod m` using only known parameters. The normalized residue is independent of C's acceptance value.

This is a polynomial bit-size direct product of two tasks in *one actual acceptance probability*, with no postselection and no need to query C or F during the compiler. It shows that an exact modular certificate can be substantially stronger than the gap it was intended to certify. It does not say that arbitrary white-box circuits or approximate inequalities have no classical certificates.

For related but differently scoped results, see [Fortnow–Rogers](https://arxiv.org/abs/cs/9811023) for counting upper bounds on BQP, [Montanaro](https://arxiv.org/abs/1607.08473) for counting hardness of exact amplitudes, and [Valiant](https://doi.org/10.1137/0208032) for the counting-complexity setting. The elementary counting fact used below is not a new exact amplitude hardness result; the issue is the independence of the fixed physical gap and canonical exact residues.

## 1. A physical output with two independent scales

Use native H, X, CNOT and Toffoli gates. This finite real set suffices for BQP via Hadamard and Toffoli. Amplify C by a fixed number of independent copies and reversible majority, to acceptance `p_C'<=1/100` or `p_C'>=99/100`. For example 101 copies suffice by Hoeffding. This is a fixed explicit quantum circuit with no intermediate measurement. Write h for its count of H gates. Every basis amplitude is an integer times `2^(-h/2)`, hence its probability is `n_C/2^h` with integer n_C; we do not need n_C.

Choose an integer `H>=max(2,h,r+2+lambda)`. Independently prepare H fair bits and implement this Boolean census into a wire:

* On the first branch of one bit, run F on r of the other bits, allow one extra free bit, and require the rest to be zero.
* On the other branch require all other bits to be zero, independently of F.

Exactly `2 #F+1` inputs pass. Thus the census probability is `p_F=(2 #F+1)/2^H`. The odd offset is important to the reduced representation and introduces no conditional computation or postselection. Its magnitude is at most `2^-lambda` (and at most one). Evaluation of F and all predicates is by ordinary reversible computation with clean or discarded scratch, without changing the input count.

Let `A=8(2m)`, `ell=floor(log_2(2m))+4`, and `B=2^ell`. Then `1/2<=A/B<1`, `B>=32`, and `B-A` is at least 8; in particular one census selector slot in addition to the main region exists. Prepare ell new independent fair bits (selector z) and a separate fair bit. The final decision wire, computed reversibly into a fresh zero wire, is:
~~~text
z < A     : amplified C output;
z = A     : census result;
z > A     : independent fair bit.
~~~
The compared constants have O(log m) bits; these tests are built by ordinary reversible arithmetic, not by listing the A slots. The source C is run unconditionally on its own registers. There is no need to control H gates, to insert gates after observing a result, or to branch the quantum computation on an unknown truth value. The selector, census, fair input and the source are independent in the squared computational-basis law before the final reversible reader. Write `alpha=A/B, beta=1/B`. The measured probability is exactly
~~~text
p_T = alpha p_C' + beta p_F + (1-alpha-beta)/2 .
~~~
Since alpha>=1/2 and beta<=1/32, in a NO it is at most `1/2-(49/100)/2+1/64<1/3` (bounding p_F<=1), and in a YES it is at least `1/2+(49/100)/2-1/64>2/3`. This uses the actual one-bit Born probability, not multiplying a rare-event sign back up. The change due to changing F is at most `beta 2^-lambda`. The number of written gates and wires is polynomial in their input descriptions, h, r, log m and lambda; lambda may for example be a desired precision supplied in unary.

## 2. Canonical numerator and independent modular channel

The displayed expression gives *exactly*
~~~text
2^(H+ell) p_T =
 A 2^(H-h) n_C + (2 #F+1) + (B-A-1) 2^(H-1).
~~~
The first and last terms are even; the middle term is odd. Thus `b=H+ell` is the exponent of the **minimal** dyadic denominator, never an arbitrarily inflated denominator whose low bits are automatically zero. Moreover A is a multiple of 2m. Modulo 2m the term carrying the whole quantum source disappears. Subtracting the public last term leaves the residue of `2 #F+1` modulo 2m. Its unique odd representative can be decremented and divided by two, recovering the count residue modulo m, also for even m. The same construction can equivalently use the signed bias `1-2p_T`, whose reduced numerator is `2^(H+ell-1)-M` and is still odd. A fixed-basis signed return can implement that bias by the real echo with output Z, if desired.

There are two distinct ways this falsifies an exact arithmetic shortcut:

1. **Exact auxiliary certificates can require much more than the input's decision bit.** Take C to be an explicit known rejecting word. With binary m bigger than `2^r`, a polynomial-time exact-residue algorithm already computes the full counting function on F, although the compiled circuit lies on the NO side and F can have exponentially small effect on its probability. For fixed m it recovers ordinary counting modulo m. Moreover, a uniform polynomial-time classical verifier with polynomial-length sound, complete certificates of the exact claimed residue for binary m would place PP in NP intersect coNP. To see this, use the standard threshold-count decision for a polynomial-size Boolean acceptance predicate, choose m above all possible counts, and guess the exact residue and its proof; the extracted exact count decides either threshold direction. The same exact-count consequences hold if the residue mechanism is offered only for moduli of polynomial *numeric size*. Put `t=r+2` and choose m to be the least common multiple of 1 through `2t`. This m exceeds `2^r`: every prime valuation of `binom(2t,t)` is at most the largest exponent with that prime power at most `2t` (each floor term in the factorial difference contributes at most one), and the central binomial coefficient is at least `2^(2t)/(2t+1)`. Generate the maximal prime powers in this lcm by a polynomial-size sieve; each is at most `2t`. Residues of M at those factors give its residue modulo m, and one extra low-bit digit gives its residue modulo 2m (use the needed power of two, still at most `4t`, rather than the old power). CRT on these values, or guessing all their exact certificates and checking them, recovers the count as before. This is an implication, not an assertion that such a class inclusion has been refuted.
2. **Preassigned modular summaries do not certify the sign on their own.** For a finite prescribed list of moduli use their least common multiple as m. Use the same F, H and selector parameters in two source instances on opposite sides (common h can be arranged, or H dominates both h values). Their reduced denominator exponents and residues on all those moduli agree exactly while their actual decision bits differ. The source achieving a pass and the source achieving a fail can be completely explicit fixed-output circuits. This does not refute inspecting their full words or choosing sufficiently many moduli after seeing the actual denominator. In this construction the exponent of the canonical denominator grows with the modulus budget, so the equality is consistent with ordinary CRT uniqueness when the modulus product is large enough.

An exact-residue certificate is a valid mathematical goal with a clear stated computational cost, but it is unnecessarily strong for the original decision. A viable approximate global binding mechanism would have to certify a coarse interval without also authenticating arithmetic residues below the physical error tolerance. We do not obtain that mechanism or a class separation.

[The exact finite verifier](verify_canonical_residue_gap.py) checks census selection and modular reduction, that the denominator is reduced, equal-residue opposite-gap cases, and native Hadamard/controlled-NOT normalization for selected small complete reader words.
