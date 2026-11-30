# Two independent bases from a common leading power and quadratic correction

Knowing that an integer is near an exact power need not tell which part of it is divisible by the center of that power. Here the center is a genuine product of two hidden divisors. A second computation from the same input separates them. The two bases are independent, there is no known shared radix, and the actual lower-order terms in the two blocks need not be specified.

The general result is a restricted integer factorization theorem. One natural application is a product of two finite classical group orders with the same dimension parameter but independently chosen field sizes. The integer input does not identify either group, either field, or the common dimension parameter.

## 1. The promise and the output

Fix an integer c≥1. Given only N≥2, let L be its binary length and H=(L+2)^c. Write m=min(x,y). Assume there are integers x,y≥2 with xy dividing N, x,y≤H m, an integer D≥1, a positive rational Γ of numerator and denominator at most H, and nonzero integers C_x,C_y of absolute values at most H, such that

    Γ N = (xy)^D (1 + C_x/x² + e_x)(1 + C_y/y² + e_y),           (1)
    |e_x|≤H/x³,                       |e_y|≤H/y³.

Here e_x,e_y can be real. None of the coefficients or bases is given. The hypotheses hold, for example, when N is the product of two integer blocks, the x-block is divisible by x and the y-block by y, and the separate block expansions give (1) after multiplication by their leading scale adjustments. The model does not require the existence of a specified polynomial for either block.

Require in addition at least one of these three conditions.

* **Same signed square class.** C_x=κ a² and C_y=κ b² for nonzero integer κ and positive integers a,b. In particular C_x=C_y is allowed, with no separation condition on x,y.
* **Opposite signs.** C_x C_y<0, with no square-class condition.
* **Noncritical same sign.** C_x C_y>0 and
  abs(|C_y|x²−|C_x|y²)≥m²/H.

**Theorem.** In deterministic polynomial bit time from N alone, produce a list of integer pairs containing every pair (x,y) admitting the above witnesses. Every listed pair satisfies x,y≥2 and xy dividing N, so on a promised input it supplies verified proper divisors. An unpromised input can also produce a true divisor or a nonempty list. In the abstract model it is not a membership recognizer and does not test the existence of unknown lower terms. The number of lower-order terms and their precise shapes do not enter the algorithm.

For clarity, finding both bases is stronger than merely returning the divisor xy. The latter is not necessarily prime or small enough to trivially factor by trial division. Nothing here classifies unrestricted N.

## 2. First readout: an exact list containing the product xy

If m≤128 H^8 then x,y≤128 H^9. Include every pair in this latter box with x,y≥2 and xy|N, by exact divisibility (the box can also be clipped at N). The bound and the number of tests are polynomial in L for fixed c. This takes care also of arbitrary bad relative errors on very small values, where a leading-term inversion need not work.

Otherwise put M=xy, u=C_x/x²+e_x, v=C_y/y²+e_y, and δ=u+v+uv. Now

    |u|,|v|≤2H/m²,                 |δ|≤5H/m²≤1/2,
    M≤H m².                                                   (2)

On [1/2,3/2], the absolute derivative of t↦t^(1/D) is at most 2 for every integer D≥1. Therefore

    |(Γ N)^(1/D)−M| = M |(1+δ)^(1/D)−1| ≤ 10 H².              (3)

The true exponent D is at most L+ceil(log_2 H)+2: indeed ΓN≥M^D/2≥2^(D−1), while Γ≤H. Enumerate every D up to this bound and every rational Γ=A/B with 1≤A,B≤H (duplicates are harmless). Compute the floor of the root in (3) by integer bisection, comparing B z^D with A N exactly. This needs no real arithmetic oracle. Enumerate the additive window of radius 10 H²+1 around that floor, keeping 4≤M≤N and M|N. These loops include a true (D,Γ,M). The case M=N need not be excluded, since the purpose of the second readout is to split M into two proper factors of N.

For each retained triple compute exactly the rational number

    W=M²(Γ N/M^D−1).

For the true triple equation (1) implies

    |W−(C_y x²+C_x y²)| ≤ E,       E=4H³ m.                    (4)

Indeed, M² times the neglected terms has absolute value at most
M²(2H/m³+4H²/m⁴)≤2H³m+4H⁴≤4H³m. The key feature is the **additive O(poly(L)·m) error** in this quadratic statistic: it need not be exact, and neither separate quadratic correction was supplied.

## 3. Second readout: separate the product in bit-polynomial time

For each retained triple enumerate C_x,C_y in the stated integer ranges. The bounds below apply to the true values; incorrect guesses merely generate additional candidates. Candidates are always verified by exact divisibility, and only pairs with product M and both entries at least 2 are kept.

### A. Same signed square class: exact weighted sum from a squared approximation

Enumerate κ,a,b with C_x=κ a² and C_y=κ b²; all three have magnitude at most H. In the true case

    T=W/κ+2abM,          |T−(b x+a y)²|≤E.

Replace T by max(T,0), which cannot increase this error. Since b x+a y≥2m,
the square root of the clipped T is within 2H³ of the integer S=b x+a y.
Find its exact floor by integer comparisons of rational squares, and enumerate
the radius-(2H³+1) integer window around it. For each S test the quadratic
whose sum is S and product abM using an exact integer discriminant. Assign its
two roots in both orders to b x and a y; require divisibility by the weights
and verify the resulting pair. At the true S both weighted roots are found.
This works at x=y and at the critical ratio of the weights.

### B. Opposite signs: a globally stable inverse on one coordinate

After swapping labels if necessary take C_x=A>0 and C_y=−B<0. Set

    F(z)=A M²/z²−B z²  for z>0.

It is strictly decreasing from +∞ to −∞, and |F'(z)|≥2√M for all z>0:
if z≥√M use the term 2Bz; otherwise use 2AM²/z³. The unique z_0
with F(z_0)=W consequently satisfies |x−z_0|≤E/(2√M)≤2H³.
The floor of z_0 clipped to [0,N] is found by integer bisection on
F(j)≥W, using j=0 as an always-true endpoint. Enumerate the same
radius-(2H³+1) window, keep only divisors x of M, and set y=M/x.
This step makes no algebraic square-class assumption.

### C. Same sign away from the critical ratio: square-root stability

Write A=|C_y|, B=|C_x| and T=sign(C_x) W. The true quadratic statistic is
R=A x²+B y²≤2H³m², with |T−R|≤E. Let d=|A x²−B y²|≥m²/H.
The exact identity R²−4ABM²=d² gives

    |(T²−4ABM²)−d²| ≤ E(2R+E) ≤ 32H⁶m³ ≤ d²/4.

The last inequality follows from m>128H⁸. In particular T>0 and
J=T²−4ABM²>0. Moreover |√J−d|≤32H⁷m. One of the positive roots

    w_±=(T±√J)/(2A)

is within 18H⁷m of x²: the matching exact sign is the sign of A x²−B y²,
and the error follows by summing the bounds for T and √J and dividing
by 2A. Since x≥m, the corresponding √w_± is within 18H⁷ of x.

For arbitrary guessed coefficients with T≤0 or J<0, skip this
branch. Otherwise approximate each √w_± to absolute error at most 1,
using rational bisection for the nested square roots. For example first
enclose √J to error ≤1/4, divide by 2A, and clip any approximate inner
argument at 0. Taking a square root inflates its absolute error by at
most the square root of that error, by |√a−√b|≤√|a−b| on nonnegative
inputs. A final rational approximation of absolute error ≤1/4 suffices.
Enumerate each radius-(18H⁷+2) integer window and verify exact
divisibility of M. These steps are not applied with a near-critical
guarantee where the discriminant bound could fail; the square-class
case A is an alternative that does not require it.

### Bit accounting

There are O(H² (L+log H)) choices of (Γ,D), and O(H²) integers in a first
window. Exponentiation with exponent D=O(L+log H) on at most O(L+log H)
bit inputs, including the initial root enclosure [0,H N], uses explicit
polynomial-size integers. The other exact rational numbers have bit
length polynomial in L, since they use only a fixed number of operations
on M^D, N, and the small coefficients. A root enclosure of fixed absolute
accuracy for a rational of b bits uses O(b+1) bisection steps, starting
in an interval bounded by 2^(b+1), with exact rational square comparisons
of polynomial bit length. This accounts also for the nested square roots
on incorrect guesses. Each second window and the initial small-pair box
has polynomial cardinality. Divisibility checks and deduplication are
on polynomial-size integers. No factoring subroutine, approximate gcd,
unit-cost large-power operation, or auxiliary answer is needed.

## 4. Independent finite-field sizes, no supplied group dimension

A natural source for case A is any product of two orders, each independently chosen from these four types of the same dimension parameter n≥2:

    SL_n(q), SU_n(q), PSL_n(q), PSU_n(q).

Here q is the field size for the linear type and the base field parameter
for the unitary type defined over the field of q² elements. The conventional
order formulas are recorded in [Cameron's notes on classical groups](https://maths.qmul.ac.uk/~pjc/class_gps/cg.pdf)
and in the [ATLAS chapter on classical groups](https://www.math.colostate.edu/~hulpke/lectures/m601/ATLASClip.pdf).
Use one independent prime power x for the first order and one independent
prime power y for the second. The input includes only the product N,
not the two group orders, their types, n, x, or y. No claim is needed that
names of groups or simple-group descriptions are always unique from orders.

For the linear and unitary special groups, respectively, the order has
the form

    q^(n(n−1)/2) ∏_(j=2)^n(q^j−1),
    q^(n(n−1)/2) ∏_(j=2)^n(q^j−(−1)^j).

The projective quotients divide these by gcd(n,q−1) and gcd(n,q+1),
respectively. Such divisors are coprime to q, so q divides its order
even in the projective case. In all four cases the leading exponent is
D=n²−1. After multiplication by the relevant center divisor if any,
the normalized order is

    q^D (1−q^−2+e(q)),         |e(q)|≤4 q^−3.                   (5)

The bound holds uniformly in n: for q≥2 the sum of q^−j for j≥3 is at
most 2q^−3≤1/4, and the absolute change from 1 in the product of the higher
factors is at most exp(∑_(j≥3)q^−j)−1≤4q^−3. The factor 1−q^−2 has
absolute value at most 1. Thus C_x=C_y=−1 regardless of type, rank, or
characteristic. The aggregate Γ, a product of at most two center divisors,
is at most n². The order product contains x^(n(n−1)/2)y^(n(n−1)/2), hence
n(n−1)≤L; in particular n≤L+1 and Γ is polynomial in L. For a fixed sufficiently large c,
only the bound max(x,y)≤H min(x,y) remains as an extra hypothesis.

Apply the theorem and retain candidate prime powers, which can be tested
in deterministic polynomial bit time by exact integer roots and deterministic
primality testing. Discard pairs violating the comparability bound. Enumerate n≤L+1
and the sixteen type pairs, compute
their exact orders from the displayed formulas, and keep products equal
to N. This returns all representations obeying the stated comparability
bound, and the two actual group-order blocks are then verified proper
divisors. It need not completely factor either group order. In particular,
the output is not merely one small prime divisor that might already be
common to all such orders.

The comparability condition covers a natural high-probability parameter
regime in this class. If x and y are sampled independently uniformly
from the primes up to X (rather than supplied as a function of one
another), both are at least X/(log X)^2 with probability 1−O((log X)^−2)
by the prime number theorem. On that event L is at least a fixed
constant times log X, and the ratio is at most (log X)^2. The same
conclusion, with an added o(1) error, holds for uniform prime powers
up to X since the nonprime powers are O(√X log X) in count.
There is no assertion about density among all integers or general
semiprimes, or about an arbitrary choice of widely separated field sizes.

More generally, if data satisfying (1) are generated for independent
x,y in [X,2X] with fixed nonzero correction coefficients, no arithmetic
coincidence between them is required in the typical regime. Opposite
signs are unconditional in this range. For same signs, failure of the
noncritical inequality implies

    |(x/y)²−|C_x|/|C_y||<1/H,
    |x/y−sqrt(|C_x|/|C_y|)|<1/√H.

For each y this gives O(X/√H+1) possible integers x. The proportion
for uniform independent integers is O(H^−1/2+1/X). For uniform
independent primes in the same range the prime number theorem costs
O(log X) in this bound, still tending to zero for c>2 since N≥xy.
This observation only concerns a generator for which the stipulated
expansions hold; it gives no coverage estimate after unspecified
conditioning on those expansions or for ordinary random N.

## 5. Scope and comparison

For n=2 one has the elementary exact identity
(q²−1)(r²−1)=(qr)²−(q²+r²)+1. That familiar special algebra is not a
novelty claim. The general result needs only a common leading exponent,
two corrections of known height and cubic error, and it recovers the
bases even when the full lower-order polynomials differ, the coefficients
and normalizer are unknown, and the two inputs are independent. The
square-class and noncritical branches state separately what is known
near a vanishing discriminant. A degree-one relative term q^−1 is not
covered; for example this proof cannot simply substitute GL for SL.

The numerical search for orders of single groups and the problem of
equality of semisimple orders have their own prior work; for example
[Garge, *On the order of finite semisimple groups*](https://arxiv.org/abs/math/0409452)
studies order coincidences, and [FiSGO](https://github.com/GeraGC/FiSGO)
lists simple-group orders dividing an input integer. Here the application
is an exact input-only candidate list with two independent field sizes
and explicitly charged bit cost using the shared second-order expansion.
This is not a claim about full factorization of group orders, or novelty
of integer roots, quadratic discriminants, or the order formulas. The
repository's [successive moments](../factor-bare-n-successive-moments/PROOF.md)
use near-centered scaled factors. Here the two bases can be independently
of very different sizes within the polynomial ratio bound, and the first
integer readout is their product, not a centered moment. It is also distinct
from the [rounded projection](../factor-bare-n-rounded-product-projection/PROOF.md):
there is no shared real parameter, and two bases are recovered instead of only
one aligned block.

The companion verifies finite exact synthetic inequalities and order
identities, not the asymptotic distribution statement. It has no input
and is not a factoring implementation.
