# At every rank, five Fano axes through a point must include a square contact

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), at any vertex p, a selected family of genuine unoriented Fano axes through p with no common square between any two has size at most four. No rank bound or palette restriction is used. Equivalently, every five through p have a pair at absolute product four. This does not exclude general five-axis pencils.

## All-rank reduction

Orient the five axes positive at p. By the [intersection list](../2026-12-20-norm14-all-intersect-orthogonal-ten.md), the [orthogonal exclusion](../2026-12-24-no-orthogonal-fano/README.md) and the [edge theorem](../2026-12-26-all-rank-fano-light-edge/README.md), a pair meets at p alone (red) or on an edge incident to p (blue). Three axes cannot use the same tip at p: this would be a [blue triangle on one edge](../2026-12-24-fano-edge-triangle-excluded/README.md). In particular this proof does not import the station-rank-38 coedge bound.

The fourteen tips are matched by seven physical edges. If r of the ten pairs are red, then 10−r tips are used twice, 2r once and 4−r not at all. Thus r is between zero and four. A red pair uses at most two common mate groups by the [rank-free overlap bound](../2027-01-01-red-fano-pair-125-one-edge/README.md). A blue pair has a mate edge across the two exclusive triples. Otherwise all three exclusive negative tips of one axis, seeing p but no negative tip of the other, would need three distinct far negatives of the other. They are distinct because a remote vertex seeing two tips of the first axis is a positive of it. This would leave none of the three far negatives blind to the first, contradicting the [endpoint counts](../2026-12-30-fano-anypair-native/README.md).

Enumerate every graph of r red pairs up to permutations of the five axes. For each, form the fourteen incidence masks as above and try all matchings, with disjoint memberships within each mate pair. Apply the two restrictions just proved. Equal canonical keys are actual relabelings of the axes and paired tips. By the [rooted label rule](../2026-12-24-fano-site13.md), remote vertices are the nonmate pairs of tips. On each support the six remote positives are the pairs of its four tips; the three remote negatives are a matching on the six tips of the three unused groups avoiding mates. Take every such choice with disjoint remote supports. The counts before the row test are:

    red edges    diagrams    signed records
       0             1               144
       1             1             1,169
       2             2             7,355
       3             4            10,718
       4             6             6,214

## Negative rows

Use the complete [remote-neighbour rule](../2027-01-01-fano-at-most-thirtyone/README.md) and [blind masks](../2027-01-01-fano-at-most-thirty/README.md), with no square case. Each remote negative u has twelve neighbours on the remote board. Their tip degrees at a tip t must be two less the number of t and its mate in the label of u. Four home positives use the home four tips exactly twice each, omitting a perfect matching; no other selected label can touch a home tip, as this would give two neighbours on one negative shore. In each other field a tip already seen gives one remote positive and no further negative; otherwise take one of each, or neither if blind. Enumerate every simple completion of the remaining tip demands on labels outside the support union.

For red pairs no remote negative is blind to the other. For blue pairs exactly one of each triple of far negatives is blind to the other, since the single blind negative is not a tip. Track those outstanding flags directly. Require mutual adjacency, no shared blind flag at adjacent sites, and exactly two common neighbours less their adjacency for each two rows, counting the tips in both labels. A complete set of rows is an error, not a proof of a graph. There is no time or search limit. None of the 25,600 records survives (12,557,295 visited nodes, at most 125,592 on one input).

An independent generation starting with labelled blue graphs and distinguishing the tips before the mate quotient agreed on all 462 canonical matched incidence diagrams with nonempty signed lists and the number of records on each.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler; no other data or solver is needed.

## A simultaneous neighbour bound at rank 38

Now, and only now, impose station rank 38. For any selection of F Fano axes let h be its number of square pairs, k_x its support multiplicity at x, and w_x its blind multiplicity. Then [k_x ≤ 5](../2027-01-01-fano-five-at-a-vertex-33-total-510/). Write k for the number of points of multiplicity five. Each of those points uses some square by the theorem, so k≤4h. By the [all-subsets injection](../2027-01-01-fano-all-pencil-receipts/) there are at least R=Σ_x 2^{k_x} different raw charge-one fields, including the station fields and allowing nonunit outputs.

The following are separate **lower bounds** on the indicated quantities, not claims of feasibility:

    F    k    h      R
    27    1    1   1523
    28   12    3   1709
    29   25    7   1918
    30   38   10   2130
    30*  46   40   2229

The last row assumes h≥40. It applies in particular with no genuine 018 and exactly 585 genuine 026 axes, by the [thirty-axis result](../2027-01-01-fano-at-most-thirty/). Thus any selection without a square pair anywhere in the graph has size at most 26. No whole marker entrance is excluded.

Use δ=5−k_x with populations a,b,c,d,z at deficits 1,2,3,4,5. Let m=495−14F=Σδ, D=Σδ² and G=F(135−4F)−5m. For an axis with h_i square partners the sum of δ on its support and blind set is 135−4F−2h_i: these 29 points have 14 of its own support incidences, four per weak partner and six per square partner by the [physical pair table](../2026-12-30-fano-anypair-native/) and [no cheap square](../2026-12-31-fano-four-no-cheap-edge/). Summing gives Σδw=D+G−4h. Since Aδ=2(w+δ+30−F), put

    u=36−F,   v=(A+4I)δ/2−u = w+3δ−6,   Av=3v+99−3F.

Here and below a constant added to a vector denotes a constant field. Using (A+4I)²=7(A+4I)+2J gives

    Σ v(v−1) = 14(D−h)+C,
    C = (7(2G+2(30−F)m)+2m²)/4 − 9(2u+1)m + 99u(u+1).

Use baseline H=1,1,1,3,6,9 at deficits 0 through 5; write e=max(v−H,0) pointwise. The nonnegative remainder

    L = 14(D−h)+C−6c−30d−72z

is at least Σ e(e+1), since v is integral. At deficit i≥3 an individual site consumes w(2H−1+w) from L.

Let U be any union of the three classes of deficits 3,4,5 and let t_y be the number of neighbours of y in U. For any site y,

    t_y e_y ≤ e_y(e_y+1)/2 + binom(t_y,2).

For r=|U|, the sum of the last binomials is r(r−1) minus the internal edge count of U, by the SRG parameters. Consequently the following sum over x in U is at most L+2r(r−1):

    Σ_{x∈U} [ 2(3v_x + 85 − 3F − Σ_{y~x}(H_y−1)) + t_x ].

Indeed Av has the displayed exact value and the 14 baseline ones contribute 14; the sum of t_x over U pays twice its number of internal edges. This keeps the combined cost of using the same excess at several sites.

For each selected class i, independently minimize the summand by choosing the numbers of neighbours in the three high classes within their sizes, excluding x and respecting degree 14. Their total deficit j forces w≥max(0,ceil(j/2)−i−30+F); use that lower bound, rejecting it only when its individual cost exceeds L. Summing those independent minima cannot overstate the true left hand side. Exhaust all nonnegative populations of mass m with at most 99 sites. Use h=ceil(k/4) or the higher stated input bound, which only increases the available L. The script checks every potential violation of the table, and verifies that each listed minimum for k and R separately occurs in this relaxation.

Run `python3 -IB counts.py` for these integer inequalities. The local test above is independent of the rank-38 application.

