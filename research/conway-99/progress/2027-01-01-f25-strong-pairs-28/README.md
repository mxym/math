# At 25 Fano axes, at most 28 strong pairs

Zhang, Yongxian

In a putative SRG(99,14,1,2) at station rank 38, take **any 25 distinct genuine Fano axes**. Among them at most **28** pairs have absolute inner product four. At 28 there are only four possible populations of points with fewer than four supports, and at least twelve axes have three strong partners. We do not assert that any of the population rows are realizable.

For the full family, the consequence for genuine unoriented 026 and 018 counts T,N is

    F ≤ 25   ⇒   T + 13N ≥ 663.
    F ≤ 25 and T + 13N = 663   ⇒   F = 25, h = 28, N = M₃ = A₄ = 0.

Here h counts strong pairs, M₃ counts Fano/ordinary-016 pairs of absolute product three, and A₄ counts Fano/018 pairs of absolute product four. This does **not** exclude F=26. In particular the unrestricted lower bound 661 has not been increased by this argument.

## Deficit identities

Write k for support multiplicity, w for blind multiplicity and δ=4−k at each point, using just the selected axes. By the [four-at-a-point theorem](../2027-01-01-fano-four-at-a-point-26-total/) we have 0≤δ≤4 and Σδ=396−25·14=46. For each axis i with support Sᵢ, blind set Wᵢ and strong degree jᵢ,

    Σ_{Sᵢ ∪ Wᵢ} δ = 6−2jᵢ.

In particular jᵢ≤3, so h≤37. Summing gives

    L = Σ δ(k+w) = 150−4h.

A support vertex has four neighbours in the support, a blind vertex none and any other vertex two. Hence adjacency A satisfies

    Aδ = 2(δ+w−1).

Let the four positive deficit groups be A₁,B,C,Z with deficits 1,2,3,4 and populations a,b,c,z. Set X=A₁∪C, x=a+c. We have

    a+2b+3c+4z=46,      L≥3x+4b.

Every vertex has an even number of neighbours in X. Consequently a nonempty X has size at least eight: Σ binom(deg_X,2) is at least 7x by evenness and at most 2 binom(x,2) by codegrees. At eight both inequalities are equalities, so X is independent and every outside vertex has zero or two neighbours in X.

## A useful additional cut

Write W(Y) for the sum of w on a group Y, and E(Y,Z) for its edges to Z when the groups are disjoint. Each vertex of Z with w=0 has neighbour-deficit total six. If it has no neighbour in B, the Z-neighbours contribute multiples of four, so it needs at least one X-neighbour and hence at least two. Therefore

    2z ≤ E(A₁,Z)+2E(B,Z)+E(C,Z)+2W(Z).

Every neighbour in Z contributes four units of deficit. Thus for a group of deficit i=1,2,3, twice its edges to Z are bounded by its blind sum plus (i−1) times its size. This gives

    4z ≤ W(A₁)+2W(B)+2b+W(C)+2c+4W(Z),
    L ≥ 3x+4b+4z−2b−2c = 46+2x−4c.

In particular when x=0 we already have h≤26. The proof below retains this cut for speed; a second count omitting it gave the same final rows.

## A four-group integer check

For a vertex of deficit i, choose its numbers (a′,b′,c′,z′) of neighbours in the four groups. Respect the group sizes with the vertex itself removed, their total at most fourteen, and the X conditions just proved. Its blind multiplicity is forced:

    w = 1−i+(a′+2b′+3c′+4z′)/2.

Require a nonnegative integer and debit iw from the remaining budget L−3x−4b. Inside each group take multisets of these rows; no ordering carries information here. Require equal totals on the two sides of each intergroup adjacency count and even internal degree totals. In any one group an internal degree cannot exceed the sum of the others, nor can it reach the number of vertices of positive internal degree if the given degree is positive. Across two groups a vertex cannot have more neighbours than there are positive reverse degrees. These are necessary tests on a simple graph, not sufficiency tests. All residual budget must be spent since points of deficit zero contribute nothing.

The table gives the number of population lists entering this test and the number of surviving multisets of local rows across the groups.

    h              31–37     30     29     28
    populations        0      2      6     14
    row multisets      0      0      0      5

The five multisets at h=28 have the following populations:

    a  b  c  z    row multisets     lower bound on degree-three axes
    0  1  8  5          1                      14
    0  3  8  4          1                      14
    2  1  6  6          2                      12
    2  2  8  4          1                      14

In every surviving row, each C vertex has w=0 and sees exactly one Z vertex and no other vertex of positive deficit. It belongs to exactly one support. Any axis containing one such vertex has strong degree at most one, and one containing two has degree zero, since its total deficit on support and blind set is 6−2jᵢ. None can contain three. Writing n_j for the number of axes of strong degree j, we get

    n₃ = 2h−50+2n₀+n₁ = 6+2n₀+n₁ ≥ 6+c.

## Consequence for the full family

Use the [joint count](../2027-01-01-ordinary-star-restrictions-661/) on the **full** F-axis family:

    2399(T+13N) ≥ 1975846 + 292(binom(F,2)−h+M₃+A₄) − 18600F + 964N.

For F≤24 use [h≤floor(3F/2)](../2027-01-01-fano-strong-degree-three/). Even without the nonnegative mixed and N terms the right side is greater than 663·2399 in every one of these cases. At F=25 and h=28 it is 663·2399−267 before those terms. Losing a single strong pair costs 292, leaving a strict margin of 25 above 663·2399. This proves both assertions.

Run `python3 -IB verify.py` with Python 3.10 or newer. No solver, precomputed graph database or numerical infeasibility decision is used.
