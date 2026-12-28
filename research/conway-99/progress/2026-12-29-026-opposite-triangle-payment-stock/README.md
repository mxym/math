# Opposite caps of internal 026 edges: exact original triangle stock

Zhang, Yongxian

Let C be the number of pairs (unoriented genuine 026 axis F, physical triangle with three nonzero F entries of mixed signs). Equivalently, C counts the internal F-edges from both shores whose unique physical triangle cap lies on the opposite shore. Let I_k be the total of actual centered-product-one through-016 payments to such axes using k occupied darks, on both singly and doubly centered edges. Then

    2 I_0 + 5 I_1 + 8 I_2 ≤ 2 C,        C = 238392 a3654 − 9 g.

The first inequality and the correction of nonunit fields are rank-free. Only the coordinates in the final equality specialize to the original rank-38 normalization; g is the charge-oriented count G121. This is an actual three-site inventory, not the number of internal edges and not an exclusion of a remaining entry.

## Why each used internal edge costs a mixed triangle

Use the [physical transfer, leaf exclusion and weighted matching](https://github.com/mxym/math/commit/dc040e585ad97985f3d937fd51f21fcce4f86f96). On a paid edge pq with F(p)=f(p)=1 and F(q)=f(q)=-1 write F=(d_p-d_q)/2+w-f. Every positive F-neighbor a of p is a positive-sign exclusive p-tip with ordinary f(a)=-1. Its unique common neighbor with p is its negative-sign mate c on the p-wing. Since c is adjacent to the ordinary-positive p and ordinary-negative a, its ordinary value is zero by independence of each ordinary shore. At a negative p-tip the transfer before subtracting f has value -1, so F(c)=-1. Sign reversal gives the counterpart at q. All internal edges incident to either paid endpoint therefore contribute to C.

On each F the internal graph has just K2, P3 and isolated components. The earlier matching theorem permits each endpoint just once, and no P3 leaf or isolated point may pay. Thus each used P3 center consumes two *distinct* opposite-capped internal edges, each unusable by any other paid endpoint. There are I_1+2 I_2 such centers. Each of the 2 I_0+I_1 remaining endpoints consumes one opposite-capped K2, shared by at most its two endpoints. This proves the stated weighted inequality. It does not count an unmarked physical incidence as a payment.

Two extra structural restrictions are sometimes useful. The mixed triangle's cap c above has own-shore degree at most one: every F-negative neighbor of a negative-sign p-tip other than named root p must be an ordinary-positive generic point (its positively signed wing neighbors or dark have nonnegative F, by the ten-role transfer). The ordinary-positive neighbors of c already include p. Its ordinary 016 footprint is outside f and has at most two positives, by the [113 balanced footprints](../2026-12-28-single121-occupied-dark-026-125-invoice/native.py). Moreover c itself cannot pay: at a paid vertex q its opposite-F neighbors consist of p and a subset of positive-sign exclusive q-tips; these form an independent set since the single same-wing neighbor of each tip has opposite sign. But c has adjacent opposite-F neighbors p,a.

## Exact raw-026 to genuine-026 correction

For the all-adjacent triple with values (+1,+1,-1) the literal [rank-38 raw shell atlas](../2026-12-21-rank38-six-type-convex/) has only its W row 3654, canonical orbit [-7,89,0,2,2], no C row. There are 231 physical triangles and three distinct choices of the negative position. Orient each axis to make its majority sign on that triangle positive. This counts every mixed triangle exactly once (not twice or six times), giving raw total 231·3·344a3654. The orientation is unambiguous and is used only at that triangle.

By the [complete inversion](https://github.com/mxym/math/commit/5f21abfdbdc2d6eb9e20c8302c4f9a57eabd22f2) and [single-edge stock proof](https://github.com/mxym/math/commit/e6613e068321512145eeb15a0afd479eba817d65), there are 3g axes with one double and g with opposite doubles and no other nonunit axes. On every opposite-double axis the positive *singles* form an independent set in both orientations, so its contribution vanishes.

Use the canonical orientation y=d_x-h of a one-double axis, with x an isolated positive of the genuine 121 h. Its positive singles are the h-negative points outside N(x); they are independent. The only four edges of its negative singles, in the [isolated-positive star](../2026-12-26-121-positive-star-code/), are the wholly-zero mate pair uv in N(x), the primary h-positive edge AB, and two edges r m with r one of the two other isolated positives, m its unique h-zero common neighbor with x. Their caps in order:

* The cap of uv is x, a double; this triangle is not counted.
* The cap of AB is h-negative by [the 121 positive-pair saturation](../2026-12-20-cost21-six-exceptional-dark-witnesses.md). It is not adjacent to x: the parent pairs of A and B in N(x) are disjoint. Hence it is a positive single of y.
* At each remaining isolate r, look at the **star rooted at r**. The other positive x has exactly two common neighbors with r, one h-negative n and the h-zero m. The star theorem says m is a tip with a negative mate, say c; hence c is the cap of rm. If c were adjacent to x, it would have to equal n. But n and m are the two common neighbors of the nonadjacent x,r and cannot be adjacent (otherwise their own edge has two common neighbors rather than one). Thus c is again an h-negative point outside N(x), a positive single of y.

Exactly three of the four negative-single edges, and none of the positive-single edges, therefore have opposite-single caps. Subtract 3·3g=9g from the raw stock. This corrects both orientations exactly once, not just a subset of the doubles.

Reproduce: `python3 -IB check.py`, or pass the established replay.tar.gz explicitly. The standard-library checker verifies its SHA-256 and reconstructs the triangle representative and coefficient row. The cap classification is the theoretical step above, not an inference from a sample.
