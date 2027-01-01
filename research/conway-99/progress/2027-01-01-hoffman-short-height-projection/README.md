# Every physical Hoffman 22-set meets every ordinary 016 at least twice

Zhang, Yongxian

In any SRG(99,14,1,2), every independent set C of size 22 meets the support of every actual ordinary 016 in **at least two points**. At exactly two points it contains at most one blind site of the ordinary field. The set need not be native, its ternary design need not have full rank, and no other shell need be absent. The following outside-coordinate identity also bounds the blind positions of other neutral fields with independent shores.

Let f be a signed-unit real −4 eigenfield on disjoint independent shores of size s each. Use their combined indicator u. At a vertex off the support let h count the neighbours on either shore (the counts agree); set h=0 on the support. Put O=V outside C, write B=A[C,O], v=u restricted to C, r=Σv, x=h restricted to C, y=h restricted to O, and X=Σx². Then on all 77 outside points there is the exact integer identity
~~~
 || 6y + 3u_O − (2s−r)·1 + Bᵀv + 2Bᵀx ||²
           = 21 [(2s−r)² − 6s − r − 4X].                          (1)
~~~
In particular when the support misses C this gives
~~~
 Σx=4s,        X ≤ s²−3s/2−s/42.                                    (2)
~~~
This parity saving is needed if using (1) by itself at s=8. A separate simpler pair count below gives both disjointness and singleton exclusions.

**Proof.** Every signed station has four opposite neighbours and no same-sign neighbour, so Au=4u+2h. Applying A²=12I−A+2J gives Ah=2s·1−4u−5h. The outside-of-support heights total 10s: each positive station has ten off-support neighbours. Counting common neighbours of pairs of positive sites gives Σ binom(h,2)=2 binom(s,2)−6s, subtracting the four-neighbour contributions of the s negative vertices. Thus ||h||²=2s²−4s.

The Hoffman equality gives four C neighbours at every station of O. Alternatively the first two moments of their C counts are 308 and 1232, forcing constant four. Two C points have exactly two common neighbours, hence BBᵀ=12I+2J. On C the two height equations become Bu_O=4v+2x and By=2s·1−4v−5x. As the columns of B have size four, Σx=4(s−r). The projection of y+u_O/2 onto the real row space of B is Bᵀa for
~~~
 a=(BBᵀ)⁻¹(2s·1−2v−4x)=((s−r/2)·1−2v−4x)/12.
~~~
Indeed (BBᵀ)⁻¹=(I−J/28)/12. Here x·v=0. The unprojected squared length is 2s²−4s−X+(2s−r)/4, while the projected squared length is (−4s²+28sr−7r²+4r+16X)/12. Subtract and multiply by 36 to obtain (1). With r=0 all the 2s support coordinates of the scaled residual in (1) are odd, contributing at least 2s. This proves (2).

**Applications.** A signed-unit ordinary 016 has independent shores even without using the known classification of its 16-site board. If e is their common number of same-sign edges, a negative vertex with same-sign degree d has 4+d positive neighbours. The common-negative witnesses to positive pairs therefore number at least 8·6+4·2e, but the total graph budget is only 2 binom(8,2)−e, so e=0. If C missed those shores, distributing Σx=32 over 22 integer entries would give X≥52 (ten twos, twelve ones), whereas (2) requires X<52.

For a [true 018](../2026-12-25-all-rank-018-slot-and-support/) missing C, Σx=36 and X≤66 (the sum of squares has the parity of Σx), so C has at most one blind site. For a true 024 with independent shores missing C, Σx=48 and X≤124, so C has at most two blind sites. For an ordinary 016 with r=4, Σx=16 and X≤22 implies at most five blind sites among the 18 non-support points. In particular on a native C orthogonal to the ordinary field, the one-of-each case has at most one blind point by the count below, and the two-of-each case at most five. To see that there cannot be three of each, three same-shore sets of four opposite neighbours have union at least six by pair codegree at most two; only two opposite sites remain available to an independent C.

## Two hits, and the price of a blind site

For 016 one can obtain the two-hit conclusion even without the projection. The entire graph has just

    Σ binom(h,2) = 8.

Write Γ for this sum restricted to C. Since Σx=4(8−r) and binom(j,2)≥j−1 at every positive integer j, we have Γ≥4(8−r)−(22−r−t), where t counts the blind sites of C (zero height **off** the support). At r=0 this already costs at least ten. At r=1 it costs at least seven. But a support point c in C has ten neighbours off the support, all outside C, and the sum of h on these ten is Ah(c)=12. They cost at least two **additional** units. Thus r=1 too is impossible.

At r=2, Γ≥4+t. Again at least two units are necessary outside C, so t≤2. If t=2, there are exactly two units left outside C. They can only be two different height-two sites: height three alone costs three. Each of the two support points of C must see both of them. Each of the two blind points of C must also see both of them, since its fourteen neighbours all lie outside C and have height sum sixteen. The two exterior sites would have four common neighbours, impossible. Thus t≤1.

In particular every Hoffman end of a Fano axis, comprising a seven-point shore together with its fifteen blind points, meets each ordinary support at least twice. If exactly twice, at most one other point of that end is blind **with respect to the ordinary field**.

    python3 -IB verify.py

The arithmetic check rebuilds the normal-equation inverse, verifies the quadratic identity by rational polarization and the discrete projection bounds before checking the additional 016 pair budget. The graph theorem is the preceding argument and is not based on a numerical optimizer.
