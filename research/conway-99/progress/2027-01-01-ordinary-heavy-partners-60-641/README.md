# Full partners at both ends of a heavy pair: 60 and 641

Zhang, Yongxian

Assume station rank 38 in a hypothetical SRG(99,14,1,2), with no palette exclusions. For counts N,T of genuine unoriented 018,026 lines,

    T+13N ≥ 641,        N=0 ⇒ T≥641,        T=0 ⇒ N≥60.

This rules out the N=59 endpoint of the [triangle price](../2027-01-01-ordinary-triangle-price-59-630/), not a whole entrance. We keep its notation and counting rules. The main changes are a stronger test on the two sets of full partners, a second triangle inequality that also marks vertices of multiplicity 22, and a cut from an arbitrary selection of single vertices.

## Heavy pairs require more full pairs

At a vertex with m ordinary 016 lines and k active tips, each through line marks a block of four nonmate tips. Five of its pairs are full and one private. A private pair is never used by any other block. No three tips occur twice. Let s count different full pairs. Call two mated tips x,y heavy if each is marked in at least ten blocks. The preceding theorem gives 20≤m≤22 and s≥38. We prove

    s≥39, and s≥40 for k≥13.

Only k≥12 needs consideration by the through-star bounds. On each side i=x,y let a_i count blocks marking i, c_i distinct full partners and r_i private partners. Since no block marks both, a_x+a_y≤22. In the pool of k−2 other tips there is a graph H₀ of full pairs with h₀=s−c_x−c_y edges. The i-blocks account for 2a_i+r_i **distinct** edges in H₀ by triple uniqueness, as in the preceding proof. Put

    l_i = h₀−2a_i−r_i,       L(c)=binom(c,2)−max(0,c−6),
    D_i = L(c_i)−(3a_i−2r_i).

Both quantities are nonnegative. Indeed the i-blocks use 3a_i−2r_i distinct pairs among the full partners of i; these partners have at most six mate groups. The number of available nonmate pairs among them that are missed is at most D_i. Every pool vertex has at least one incident H₀ edge: take a block marking that vertex, which has at least two full edges there, at most one to x or y. Thus the tips not partnering i give

    k−2−c_i−r_i ≤ 2l_i.

Here is the whole short enumeration, with the two sides counted up to interchange. Use 10≤a_i≤12, 0≤r_i≤a_i, 2≤c_i≤k−2−r_i, and the above inequalities. The first column of counts is after these tests.

    (k,s)    pairs   after degree test   after private test
    12,38      1            1                    0
    13,38      0            0                    0
    14,38      0            0                    0
    13,39      4            1                    0
    14,39      2            1                    0

**Degree test.** In each surviving parameter row c_i−2−D_i≥3 for both sides (checked directly). Every full partner v of i has at least c_i−2 possible nonmate companions in this partner set. At least three of the pairs with v therefore occur in i-blocks, so v appears in at least two i-blocks. Each gives at least one H₀ edge at v, distinct across these blocks. A private partner of i already gets two H₀ edges in its block, since its pair with i is private. A vertex partnering neither side gets two full edges in a block avoiding x,y. Thus the minimum degree of H₀ is at least two. If l_i<2 then every pool vertex must partner i.

**Private test.** The three remaining rows have l_x=l_y=0. A private partner v of x now has exactly two H₀ neighbours: its unique x-block supplies those two, and every H₀ edge occurs in an x-block. If it were private at y too, its y-block would use the same two neighbours, repeating the triple consisting of v and those two. So v is full at y. It can occur with y at most twice, as each such block needs a distinct incident H₀ edge. It can thus account for at most four other full partners of y in these blocks. At least c_y−2−4 of its possible nonmate companions are missed. Summing over the r_x distinct private partners of x gives

    r_x(c_y−6) ≤ 2D_y,

since every missed pair is incident with only two vertices. Apply also the reversed test. The surviving side triples (a,c,r) are identical on both sides and are (10,8,2), (10,8,3), (10,7,5) respectively. All violate the test.

## One collision more in the full 13-tip star

For k=13,m=23,s=38 we have **P≥118**, where P sums binomial(load,2) over full pairs. The 115 uses on these 38 pairs give at least 117 by convexity. Equality would require all loads three except a single edge of load four. Let δ be the indicator that a tip is on that edge. At this tip use a,c,r as above. Then

    3a−r=3c+δ,     3a≤L(c+r),       3a−2r≤L(c),
    (c−δ) max(0,7−c) + δ max(0,9−c) ≤ 2r.

The last line is the [two-endpoint test](../2027-01-01-ordinary-star-full-edge-23/): on an incident full pair used n times, at least 2n−(c−1) of its blocks mark the tip as private, since all their other tips are distinct. Sum over the full pairs.

Twelve tips have active mates and c+r≤11. For the last tip c+r≤12 and a≥11: U=0 so the sole inactive tip receives twelve transfers, and the inactive-tip inequality gives a≥23+12−24. The minimum of 3a+r under the displayed tests, 0≤r≤a≤23, c≥2, is 24+2δ on a paired tip and 33+2δ on the last tip. But the total would then be at least 12·24+33+4=325, exceeding 3·92+46=322.

## Two triangle inequalities

Use X,Y from the triangle price. Its H now takes the value 1 (4 if k=14) only if 20≤m≤22 and s≥39+[k≥13], and zero otherwise. The first inequality is still ΣV≤0 for V=X−Y−2H.

Define X′=1 when m≥22, k=13, d=1, m+O*≥34 and 2z−G≥12, and zero otherwise. Here d counts nonempty unused neighbours, O* is the lower bound on outgoing transfers and 2z−G a lower bound on incoming transfers. This marks a single unused edge receiving twelve and sending at least eleven. If the other endpoint has m≥22 then it too has multiplicity plus outgoing edge load at least 34. Thus both endpoints give tip load at least ten in the star of the third vertex, and the same H pays for that edge.

Otherwise charge the other endpoint via Y′=min(d, floor(I*/11), floor((m+R)/12)) when m<22, the individual outgoing cap is at least twelve and z≥11, taking zero otherwise. Here I* bounds incoming transfers and m+R bounds outgoing transfers. Thus ΣV′≤0 for V′=X′−Y′−2H. Each inequality is separately true; multiplying them by different nonnegative coefficients and adding does not require disjoint sets of triangles.

## A cut from selected single vertices

Write e for the number of empty vertices (m=0), b for the number of empty neighbours, and U=84−s−2m for the degree in the graph of physical nonedges not sharing an ordinary shore. At nonempty vertices U′=U−e+b is exactly the remaining degree on deleting the empty vertices. For any selection of n single vertices (m=1),

    Σ_nonempty max(0,n−U′) ≤ 22n.

Indeed, each chosen vertex has only fourteen physical neighbours and eight vertices on its unique shore, including itself. For each chosen vertex take the union of these two sets. A given nonempty vertex y lies outside at most U′(y) of the n unions, since every such omission gives a different uncovered nonedge at y. Thus the number of unions containing y is at least max(0,n−U′(y)). Summing proves the bound. No assumption about disjoint lines is made.

## Rates

Use the full domain and integral edge recurrence of the triangle price with the two pointwise improvements above. Each row of weights.txt gives the case, γ,β,t,p,θ,λ,χ and the 78 lower-triangular edge entries. At each nonempty vertex start with

    10000 C + Σ W[a(x,y),a(y,x)] + γ(O₀−2π) + β(2z−m+π)
       − t[m even] − p[b=1] + θ V.

Add the indicated adjustments below. A boundary means a nonsingle vertex adjacent on an ordinary line to a single vertex. Write B₀ for its indicator, using the [boundary tests](../2027-01-01-ordinary-active-gaps-58-619/) when claiming its discount. Those tests are local and apply whether or not the graph has empty vertices.

    rate   e    singles             adjustments
    0      0    0..2                −λ B₀ + χ[m=1]
    1      0    ≥3                  −λ B₀ + χ max(0,3−U′)
    2      1    none                χ V′
    3      1    ≥1                  −λ B₀ + χ max(0,1−U′)
    4      1    ≥8 on one line      λ[U<5]
    5      2    any                 none

Rates 1 and 3 assume at most seven singles per line. There are at least 4,6,7 boundary vertices for one, two, or at least three singles under this assumption. This uses only the internal bipartite core, uniqueness of same-shore pairs on two different lines unless both common neighbours are shared, and the actual common-neighbour counts, as in the two linked papers. When a line has eight or more singles, at most 16 vertices have U<5, even with one empty vertex: at most eight nonsingles on that line, and at most eight exterior vertices seeing four sites of the line. All other exterior vertices miss at least six singles and cannot share a shore with them. With no empty vertex this exceptional case already gives K≥1950761 by the active-gap theorem. For e≥3 that same theorem gives K≥1928679.

For the local minima q the resulting lower bound on the inventory constant is

    K = 2354099 + ceil(((99−e)q + (9−e)t + (17e−3e²)p + Aλ − Bχ)/40000).

Here (17e−3e²) bounds the number with one empty neighbour from below for e≤2. At e=2 remove at most two incidences between empty vertices and at most four incidences from their common neighbours from the 28 incidences. The pairs A,B below use the boundary counts, single counts, or the selected cut as appropriate.

    rate          q          A       B       K
    0       −173810000       0       0    1929488
    0       −173810000       4       1    1934986
    0       −173810000       6       2    1936272
    1       −146342842       7      66    1940670
    2       −184030002       0       0    1928534
    3       −186986000       4      22    1928291
    4       −153442393     −16       0    1969355
    5       −193090714       0       0    1935397

## Rounding and equality

Thus the triangle inventory gives

    2399 T + 30223 N ≥ 1928291 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F,

with the same Fano count F, strong pair count h, and mixed absolute-three and absolute-four counts M₃ and A₄. By the [Fano deficit bound](../2027-01-01-fano-four-at-a-point-26-total/),

    2399(T+13N) ≥ 1535795 + 964N + 292(M₃+A₄).

At T+13N=641 the slack is 1964. This forces F=26 and N≤2. Then 13−h costs 292 per unit, so h≥7. If N is positive, h≥10, hence h=13 by the gap theorem. If N=2 then M₃=A₄=0. At T=0 we have F≤8, h=0 by the [eight-axis bound](../2026-12-31-fano-two-clique-cap-eight/), so 30223N≥1787667>59·30223. At N=60 this permits only F=7 or 8 and M₃+A₄≤31 or 88 respectively. These are necessary conditions; no endpoint or complete graph is asserted to exist.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler. It takes an optional path to the sibling 2027-01-01-ordinary-two-way-price-546 directory for the hash-pinned initial tip table. A separate implementation enumerating incoming totals in reverse and applying the marks at those totals reproduced all six q values.
