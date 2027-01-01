# Three Hoffman cocliques, a forbidden common red pin, and the native Fano cap 22

Zhang, Yongxian

Let C,E,F be Hoffman 22-cocliques in any SRG(99,14,1,2), and put K=E∩F. Then, without a rank assumption,

    3|C∩K| ≤ |C∩E|+|C∩F|+floor((11−|K|)²/2).                  (1)

In particular, if the two intersections C∩E and C∩F are the same singleton then |K| is not 10, 11 or 12. At station rank 38, on every palette, the presence of even one original-native Hoffman coclique implies **at most 22 genuine Fano axes**. No four-through five-blue search is used. At equality every point of the native coclique pins exactly two Fano axes, and they make a strong (absolute-four) pair. This is not an exclusion of equality.

## The rank-free count

Write U=E outside F, V=F outside E, and R for the outside of their union. Set s=|U|=|V|=22−|K|, so |R|=77−s. Every vertex outside a Hoffman 22-set has exactly four neighbours in it. Vertices of V see four neighbours in U, since they see none in K; K and U see none in U. For n(x)=|N(x)∩U|, double-counting neighbours and common neighbours of the independent U-pairs gives

    Σ_R n=14s−4s=10s,        Σ_R binom(n,2)=2 binom(s,2)−6s.
    Σ_R (n−1)(n−2)/2=(s−7)(s−11).

Set c=|C∩K|, u=|C∩U| and v=|C∩V|. The sum of n over C is 4(s−u), since a point of U outside C sees four points of C and the others see none. Subtracting the 4v from C∩V leaves Σ_(C∩R)n=4(s−u−v) on 22−c−u−v points. Both (n−1)(n−2)/2 and (n−1)(n−2)/2−(n−2) are nonnegative for integral n≥0. Applying the latter bound in C∩R, the former elsewhere, leaves exactly

    (s−11)² + 2(u+v)−2c ≥ 0,

which is (1). At a common singleton pin use c=1,u=v=0. If |K|=10, there are only 5 units of the first convex cost in all of R but C∩R alone requires at least 6. If |K|=9 the slack is 2: throughout C∩R all but at most two n are 2 or 3; throughout R outside C all but at most two n are 1 or 2, with the two exception budgets combined.

## Applying the count to the original-native pin configuration

By the [physical native rules](../2026-12-31-rank38-native-fano-global-prices/) each Fano axis gives a pair of Hoffman endpoints, each meeting C in a singleton, one for each signed shore; its blind set misses C. Orient any two Fanos through the same C-point p positively there. The two positive Hoffman endpoints have intersection sizes 10,5,9 for red, blue, strong contacts (absolute products 1,2,4): see the [real pair tables](../2026-12-31-fano-venn-cubic-native/), using [heavy four-contact](../2026-12-31-fano-four-no-cheap-edge/). Thus (1) excludes the red contact without needing ternary rank. If at least 21 Fanos are selected then the [full ternary native-complement theorem](../2027-01-01-native-c-ternary/) excludes the blue contact as well. All pairs through the same C point must now be strong; by [no strong triangle](../2026-12-31-fano-four-contact-triangle-free/) at most two axes are pinned there. Since each axis uses two distinct pins, the count of all pin incidences is at most 44, proving the stated cap.

In the equality case each pin is occupied twice. No two axes can share both pins: a strong contact is an alternating four-cycle on the first axis, and its opposite-sign pairs are all edges, whereas C is independent and the two pins of an axis have opposite signs. Consequently the 22 pins purchase 22 different strong pairs. The simple graph on C that joins the two pins of each axis is two-regular. Its cycles correspond to cycles of distinct strong edges among the axes, hence have length at least five by the [no strong four-cycle theorem](../2026-12-31-fano-no-four-cycle/). In particular each axis has at least two different strong neighbours and h≥22.

    python3 -IB verify.py

This direct checker verifies the count identities, the two slack polynomials and their bounds using integer arithmetic, not a design search.
