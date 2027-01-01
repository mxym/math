# A third-vertex toll on ordinary transfers: 59 and 630

Zhang, Yongxian

In a hypothetical station-rank-38 SRG(99,14,1,2) let N and T count genuine unoriented 018 and 026 lines. On every palette,

    2399 T + 30223 N ≥ 1902759 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

In particular **T+13N≥630**, so N=0 requires **T≥630**. If T=0 then **N≥59**. The new point is to charge a large transfer on an unused edge to the structure of the star at its unique common neighbour, rather than just to the two endpoints. This eliminates the previous first-entrance endpoint N=58 but not any entire entrance.

## A pair of heavy mates

Use the [ordinary star rules](../2026-12-28-rank38-ordinary-016-cap142/) and the [full-neighbour test](../2027-01-01-ordinary-nonlinear-transfer-539/). At a star with m ordinary lines, k active tips, j active mate pairs and s distinct full pairs, call a mate pair heavy if each tip occurs in at least ten through lines. Then

    a heavy pair forces 20≤m≤22 and s≥38.
    There is at most one heavy pair if k≤13, and at most four otherwise.

Indeed, for a tip used in a blocks (sets of four selected tips), let r count the blocks with this tip on the private pair, and c be its number of full partners. There are c+r distinct partners. We have

    c+r≤12,       3a−2r≤binom(c,2)−max(0,c−6).

The second inequality counts pairs among the full partners: three when the tip is not private, one otherwise, without repetition since no triple repeats. These partners come from at most six other mate groups. For a≥10 this gives 2c+r≥18, with equality requiring c+r≤10. The small range is checked in verify.py.

Write x,y for the heavy mates and M=a_x+a_y. They cannot occur together; thus 20≤M≤m. Count, in their M blocks, occurrences of full pairs avoiding x,y. A block contributes two such pairs, or three when its marked tip is on the private pair. Each pair occurs at most once in an x-block and once in a y-block, again by triple uniqueness. Hence

    2M+r_x+r_y ≤ 2(s−c_x−c_y),       s≥M+18.

If m=23 then s≤84−2m=38, so all inequalities are equalities. Every full pair avoiding x,y occurs with **both** x and y. Every other active tip lies on such a pair: take any block containing the tip, which has at least two full edges incident with it and at most one of x,y. Thus all other tips belong to the partner set of x, giving k≤2+10=12. But a 23-line star requires k≥12, and at twelve tips [s=37](../2027-01-01-ordinary-23-star-exact-37/), a contradiction.

If two heavy pairs occur at a star with k≤13, at least 40−m≥18 blocks meet both. Each of the four possible cross pairs occurs at most floor((k−4)/2)≤4 times: exclude the two tips and both their mates, then each occurrence needs two fresh tips. This is impossible. At k=14 the sum of tip loads is 4m≤88, giving the other bound.

## Transport through an actual physical triangle

Use the definitions and all the local restrictions of [active gaps and singleton boundaries](../2027-01-01-ordinary-active-gaps-58-619/). On an unused edge xy, write a(x,y) for the number of lines through x with exterior height two at y. The third vertex t of the triangle xyt is unique. Write r(xt) for the number of ordinary lines containing xt. Then

    m_x+a(x,y)−r(xt) ≤ 24.

In fact the left side counts negative occurrences on the twelve remote labels at x involving y, after orienting the through lines positive at x. This is the [inactive-tip identity](../2027-01-01-ordinary-twelve-tips-inactive-mates/), using the [transfer bijection](../2027-01-01-ordinary-height-flow/). Each remote label is a nonneighbour of x and lies opposite x on at most two ordinary lines by the [no-triple theorem](../2027-01-01-ordinary-no-opposite-triple/). In particular, when **both endpoints have m=23 and both directions carry at least eleven**, each of xt,yt lies on at least ten lines. The pair x,y is heavy at t.

For local pricing put u=14−k, f=2(7−k+j). Of the u unused tips, f have an unused mate. An edge to one of these carries at most c₂=min(m,24−m,k,12) outgoing units by the identity with r=0. On the others use c₁=min(m,k−1,12): an active mate is not an available second tip. Thus O≤(u−f)c₁+fc₂ and we can use a common individual cap L=c₁ if f=0, max(c₁,c₂) otherwise.

We make one further cut from the [unused-tip matching](../2027-01-01-ordinary-unused-tip-matching/). For k=11,j=5 and d=3 nonempty unused tips, z≤G+13 where G=binom(k,2)−j−m−s. Indeed first discard the at most G exterior high lines with one whole tip pair active. The remaining lines all meet the three unused tips on both shores, and the 13-line argument applies to these lines unchanged. It does not require G to be zero before discarding.

## One global inequality

At a nonempty vertex use U=84−s−2m, B=binom(u,2)−f/2, R=U−B. Use O* and I* for the previous lower and upper bounds on outgoing and incoming sums. Put

* X=1 if m=23, k=13, d=1, O*≥11 and 2z−G≥11, and zero otherwise.
* Y=min(d, floor(I*/11), floor((m+R)/11)) if m<23, L≥11 and z≥11, and zero otherwise.
* H=1 for 20≤m≤22 and s≥38, except that for k=14 use 4 in place of 1. In all other cases H=0.

Then **Σ V≤0**, where V=X−Y−2H. Each X marks its unique unused edge: it has at least eleven transfers in each direction since I≥2z−G. If its other endpoint has m<23, Y there pays for all such marks, using I≤I*, O≤m+R and the individual caps. Otherwise the pair of endpoints is heavy at the third vertex; there are at most H such pairs at that vertex, and at most two marks per edge. The third vertex need not itself have an unused edge. Empty vertices have no part in these marks.

## Integral rates and cases

In the notation of the active-gap theorem, read a row of weights.txt as

    case, γ, β, t, p, θ, λ, ρ, 78 lower triangular entries of W.

The local price is

    10000 C + Σ W[a(x,y),a(y,x)] + γ(O₀−2π) + β(2z−m+π)
      − t[m even] − p[b=1] + θ V − λ[boundary] + ρ[m=1].

Here C=19012k+292P−13133m, with P the sum of binomial(load,2) over the full pairs. Boundary means a nonsingle vertex adjacent on an ordinary line to a vertex lying on just that line. The improved P and the two extra local tests for a boundary are exactly those of the active-gap theorem. A vertex not known to be on that boundary can always use the unrestricted row. In particular the program minimizes over both alternatives where permitted. The additional V uses the bounds O*, I*, not adjusted actual transfers, so the same monotone two-way recurrence on W is valid. The rate θ is nonnegative. All computations use integer arithmetic.

For e empty stations, n single stations and at least D boundary stations, if the minimum price is q then use

    K = 2354099 + ceil(((99−e)q + (9−e)t + 14ep + Dλ − nρ)/40000)

when e is zero or one. There are at least 9−e even nonempty stations; with exactly one empty station its fourteen neighbours have b=1. All terms beyond 10000 C cancel or have the indicated one-sided bounds, including the new triangle term.

    case     e   n            D       q             K
      0      0   0            0      −178854465    1911435
      0      0   1            4      −178854465    1917656
      0      0   2            6      −178854465    1919503
      1      0   ≥3           7      −192702132    1903922
      2      1   any          0      −195909780    1902759

For n=1 take the four neighbours on its unique ordinary line. For n=2, if the two singles are adjacent on that line their other triples of neighbours are disjoint, since the ordinary core is bipartite. Otherwise take the union of their respective four neighbours on their lines: these are nonsingle and overlap in at most two by the common-neighbour rule (if on different lines, neither can be on the other's line). For case 1 assume no line has eight or more singles, giving D≥7 by the active-gap theorem. The exceptional case e=0 with at least eight singles on one line already has K≥1950761 there, and e≥2 has K≥1904520 there. These two cases need no new rate.

## Consequences

The previous inventory uses F for the genuine Fano count, h for its absolute-four pairs, and M₃,A₄ for Fano/ordinary and Fano/018 pairs of absolute product three and four, respectively. The [26-axis bound](../2027-01-01-fano-four-at-a-point-26-total/) gives the correction 292(binom(F,2)−h)−18600F≥−392496, improving to −388204 if F≤25. Since 13·2399−30223=964,

    2399(T+13N) ≥ 1510263 + 964N + 292(M₃+A₄).

At T+13N=630 the slack is 1107. Hence e=1, F=26, N≤1, and 13−h≤3, forcing h=13 by the strong-pair gap. With N=0 this permits M₃≤3; with N=1 it requires T=617 and M₃=A₄=0. For T=0 use [F≤8 and h=0](../2026-12-31-fano-two-clique-cap-eight/); the correction is at least −140624, so 30223N≥1762135>58·30223. At N=59 we need F=7 or 8 and M₃+A₄≤15 or 71 respectively. These are necessary conditions, not examples.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler. Optionally pass the sibling 2027-01-01-ordinary-two-way-price-546 directory as the first argument. Its tip.cpp is hash-checked and regenerates the initial 2523 rows. A second implementation using decreasing incoming totals, with the actual incoming total rather than its lower bound in the test for X, reproduced all three local minima.

