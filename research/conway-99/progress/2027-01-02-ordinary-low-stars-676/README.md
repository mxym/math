# Low ordinary stars and their eligible neighbours: joint threshold 676

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station 7-rank 38, let N and T be the numbers of genuine unoriented 018 and 026 axes. For every palette, **T+13N ≥ 676**. No ordinary light-pair exclusion is needed. This removes equality in the [675 bound](../2027-01-02-ordinary-directed-675/), not an entire entrance.

The verified lower bound on K is 1,983,228. With F the count of genuine Fano axes, the same scalar step as in 675 gives

    2399(T+13N) − 964N = 2399T + 30223N ≥ 1,619,552,

or at least 1,627,932 when F≤24. The former exceeds 675·2399 by 227; the latter exceeds 678·2399 by 1,410. Thus **F≤24 implies T+13N≥679**. At equality T+13N=676, necessarily F=25 and 964N≤2,172, hence N≤2. This does not say that any of the three remaining numerical possibilities is realizable.

## How much three mate pairs can carry

Use the [four-tip block rules](../2026-12-28-rank38-ordinary-016-cap142/): at a station, an ordinary through line picks four active neighbouring tips, no physical mates together and no repeated triple between blocks. Let m count the lines and k the active tips. For a physical mate class write l for the number of blocks touching it. For any three different classes,
~~~
l₁+l₂+l₃ ≤ 2m+8.
~~~
Every block not meeting all three contributes at most two; the others use distinct triples of signs, at most eight. For two classes with both members active, l₁+l₂≤m+4⌊(k−4)/2⌋: for each choice of the two members, every common block needs two fresh tips outside all four. These block bounds do not themselves use rank. In the rank-38 star with m≤23 at most two pairs can have l≥19; at k≤13 even two are ruled out by the [thirteen-tip uniqueness theorem](../2027-01-01-ordinary-mate-nineteen-unique/). Three classes of load at least 18, if present, require m=23, all three loads exactly 18 and exactly eight blocks hitting all three classes.

Refine the [total-21 bound](../2027-01-02-ordinary-mate-cap21/). A mate pair of total load 20 requires at least 39,40,40 full edges at k=12,13,14; at total 21 the requirements are 40,41,42, respectively. The pre-existing cap allows total 21 only at m=21 and no total over 21. To check the new restrictions, use the variables of the [total-nineteen proof](../2027-01-01-ordinary-mate-nineteen/): loads a≥b≥1; full-neighbour counts c,d; private counts r,t; H the full graph on the other k−2 tips, with h=s−c−d edges. Set
~~~
L(c)=binom(c,2)−max(c−6,0),
D=L(c)−3a+2r, E=L(d)−3b+2t,
g=k−2−c−r, f=k−2−d−t, u=h−2a−r, v=h−2b−t.
~~~
We have 3a≤L(c+r), D≥0, g≤2u and the swapped tests. All g nonpartners of the first principal have H-degree at least two when d−2−E≥3. If g=2,u=1, they both have degree one and E≥2(d−4)−1 as in the cited proof. At least r−2u of the private partners of the first principal have H-degree two and cannot be private on both sides (that repeats a triple); at most f are nonpartners of the other. Each remaining one is full there, appears in at most two blocks on that side and misses ≥d−6 possible same-side companion pairs. Hence max(0,r−2u−f)(d−6)≤2E, and symmetrically. The checker enumerates at the asserted lower bound minus one; allowing these many full edges only relaxes every test. The six initial row counts are 1,6,4 and 0,2,13; the degree and private-partner tests leave zero. For total at least 20 this also covers 21, whose restrictions are stronger.

## The uncovered nonedge graph and weak incoming tips

Two remote sites are covered when some ordinary line contains both on the same shore. At a site y the uncovered nonedge graph has true degree U=84−2m−s: the distinct positive labels of the through blocks are their s full labels and two private extra labels per block. This graph is symmetric. The familiar 21-site cap for a single is in the [659 proof](../2027-01-01-ordinary-pair-crossings-659/); here remote and adjacent sites are charged together.

Choose n₀ sites on exactly one ordinary line (singles) and e₀ entirely empty sites. At a nonempty y let b be its empty neighbours and d=14−k−b. Let c₁ be an upper bound for the number of these d nonempty unused edges receiving at most one transfer into y. With G=binom(k,2)−j−m−s, the previous proof gives total incoming at least lo=max(0,2z−G) and per-edge upper bound L. Thus take c₁=d if L≤1, else min(d,⌊(dL−lo)/(L−1)⌋). Then
~~~
Σ_nonempty y max(0, e₀+n₀−U−b−c₁) ≤ 11 n₀.
~~~
Indeed a selected empty is at an uncovered nonedge or an empty adjacent tip. For a selected single p, if y is remote and covered it is one of only seven other points on p's own shore. If y is adjacent on a used edge it is one of only four occupied neighbours on p's unique line. Otherwise it is remote uncovered or on a nonempty unused edge whose transfers from p number at most one. Distinct stations counted as uncovered or as tips use distinct positions. For y=p we have U=77 and the summand is zero for our choices e₀+n₀≤9. Each p can therefore be responsible for at most eleven missing positions. The maximum is bounded by these actual exceptions, not by treating the local extrema as simultaneous. In particular there are at most eleven saturated sites having no eligible low incoming tip per selected single (with no other selected sites).

## Two-ended receipt

The notation and receiver bounds are those of [675](../2027-01-02-ordinary-directed-675/). For a marked unique unused edge whose origin has multiplicity ≥m₀, outbound ≥x, inbound between y and t, let m denote the receiving site's multiplicity. At the receiver update the directional lower bounds to X=max(x,lo−(d−1)L) and V=max(y,O−(14−k−1)cap). The receiver cannot be used if X>12 or V>t. The mate pair at the third triangle site has total load at least g−48, where g=m₀+m+X+V. Thus g≥70 is impossible. Divert eligible edges at threshold g=67,68,69 to the third site with respective mate totals ≥19,20,21. Both tip loads are positive at those thresholds: either single-tip lower bound is at most 11 since m≤23 and the directed transfer cap is 12. Apply the above full-edge and multiplicity restrictions. If x>t only one orientation per edge can be marked. The same holds at mate threshold h when 46+2t<48+h: if both directions were marked both transfers would be ≤t and the endpoint multiplicities are at most 23. Otherwise allow two uses. Each receipt type is a separate nonpositive global charge; multiple types may be used with nonnegative multipliers.

## Singles on the same ordinary line and the three-empty case

A through support is a four-regular bipartite graph on 8+8 sites. For a points of a shore write f(a) for the following lower bound on their neighbour union: the least v≤8 for which the most balanced allocation of 4a incidences among v points has max≤4 and sum of binomial(degree,2)≤2 binom(a,2). At a=0,...,8 the bounds are 0,4,6,6,7,7,7,7,8. For r singles on the line, split a and r−a between the shores. Its nonsingle vertex boundary has at least (f(a)−r+a)₊+(f(r−a)−a)₊ points. For r=1,...,8 this gives 4,6,6,6,6,6,6,5. This uses no specific isomorphism classification of the support. If there are multiple singles, at most seven per line, either some line has at least two or each single has its own line. In the latter case the four nonsingle neighbours of two singles overlap in at most two points, so again six boundary sites are available.

Exactly two empties have 24 external sites adjacent to just one, whether the empties themselves are adjacent or not. In the published 657 rate 12 use 24 such sites, four boundary sites with ≤7 singles per line or five if the chosen line has exactly eight. The ≥9 case is already above threshold in 675.

For exactly three empties the [660 proof](../2027-01-01-ordinary-missed-arrow-660/) handles zero singles and ≥8 on some line; use its rate 6 otherwise. Its uniform minimum is −161362390. With multiple singles improve its boundary count from four to six. With exactly one single the sites of odd m form a nonzero even-neighbour set: each ordinary has an even number of support neighbours at every vertex. Its size is even since Σm=16D, and size two is impossible since two different vertices cannot have identical fourteen-site neighbourhoods. There are therefore at least three nonsingle odd sites. On all odd m≥3 the same rate has minimum −133433811, verified by rerunning the original integer enumeration with just that restriction. Charge the difference three times. No upper bound on the number of odd sites is assumed.

## Exact replay

The joint arithmetic is the 675 inequality with unchanged K=2354099+Σ(19012k+292P−13133m)/4. With no empties or singles split the count D of ordinary lines into ≤138, exactly 139, and ≥140; the signed multiple of Σm−16D₀ in each row is nonpositive globally. With no empties and one or two singles choose one such single in the eleven-site test; the boundary and exact single-count corrections retain the actual population. With one empty and ≥2 singles but ≤7 per line, choose the empty and one or two singles; with ≥8 on a line simply choose eight singles, and take no boundary credit or single-test penalty. The coefficient on the total single count in the latter row is nonpositive. Other empty/single branches inherit the explicit earlier values listed in the verifier. Each rate uses the rounded integer coefficients actually in the source, not a floating-point optimum. The 675 checker rebuilds the tip table and rates; the two new Python files and the pinned prior sources suffice, with Python standard library and C++17.

Run `python3 -IBu verify.py` with the published source directories as siblings. Alternatively pass the 675 directory, the 660 directory, then the four source directories taken by 675 in their documented order. All numeric claims concern station 7-rank 38; the uncovered-neighbourhood and single-boundary arguments themselves are elementary graph counts.
