# A two-ended load deficit for ordinary stars on thirteen tips

Zhang, Yongxian

At any vertex of a putative rank-38 SRG(99,14,1,2), take the full family of m through ordinary 016 lines and suppose it has k=13 active tips. Let s count the distinct full pairs and P the sum of binomial(load,2) over those pairs. Without excluding any palette, the following are lower bounds on P. Read consecutive s from left to right.

| m | s range | lower bounds |
|---:|:---:|:---|
|17|29–32|104, 93, 84, 76|
|18|29–33|120, 111, 101, 93, 83|
|19|30–34|126, 117, 108, 99, 90|
|20|31–35|132, 124, 114, 107, 96|
|21|32–35|140, 132, 123, 114|
|22|33–36|147, 138, 129, 120|
|23|34–37|153, 146, 137, 126|

For example at m=23 these improve the [single-tip bounds](../2027-01-01-ordinary-nonlinear-transfer-539/) 151,140,132,125. At s=38 use instead the [low-tip clique bound](../2027-01-01-ordinary-low-cliques-119/). The new test is local; it neither constructs the equality rows nor rules out an entire entrance.

## A deficit with a fixed sum

Use the [ordinary block rules](../2026-12-28-rank38-ordinary-016-cap142/). A line selects four pairwise nonmate tips; five pairs are full and one private. No pair private to one block occurs in another block. No triple repeats. At a tip i let a count blocks using i, r count those where i is private and c count its full partners. The statistic

    D(i) = 8 + a − r − 2c

has sum 104+2m−4s, since the three variable totals are respectively 4m,2m,2s. For an upper bound on that sum it is safe to count only tips with D positive. Such tips split into two classes that need quite different resources: small loads with private ends, and loads above three.

The following finite test retains all possible signatures. Let p=1 for a tip with active mate and p=0 for the unique lone tip. Its c incident full loads n have sum 3a−r. Use

    1≤a≤23,    0≤r≤a,     c≥2,    c+r≤12−p,
    3a≤L(c+r),     3a−2r≤L(c),    L(t)=binom(t,2)−max(0,t−6).

Indeed all pairs of other tips used in the blocks at i are distinct, and there are only six other mate groups. All three pairs are among the full partners if i is not private and one is among them otherwise. A full edge of load n uses 2n distinct further tips, respecting all active mates. Thus n≤5 and even n≤4 if both endpoints are paired. Consequently at a paired tip only the edge to the lone tip can have load five.

For each incident full edge let x count its blocks private at i. Then 0≤x≤min(n,r), Σx=2r and x≥2n−c+1: all but x of the 2n further tips must be among the other c−1 full partners. If the other endpoint has its own mate in this partner set, this last bound increases by one, since that mate cannot occur. At least 2(c−6) endpoints have their mates in the set. Allow every edge with 2n<c−1 to absorb this extra requirement at no cost. Thus we impose

    Σ max(0,2n−c+1) + max(0, 2(c−6) − #{edges with 2n<c−1}) ≤ 2r.

Enumerating the nondecreasing lists of loads from 1 through 5 with these tests leaves 45 positive-D signatures at the lone tip and 11 at a paired tip. These counts are for a relaxation, not a realization claim.

## Two upper bounds on positive contributions

For a histogram with n_j full edges of load j, first consider positive-D tips with a<13. In each signature count the incident edges of loads one and two, and lower bounds on their private uses. For an incident edge of load j use x≥max(0,2j−c+1); if a=r use the exact x=j. After projection, each row has the following five entries: D, number of ones, number of twos, private uses on ones, private uses on twos.

    1 0 3 0 3      1 1 3 0 3      1 1 4 0 0      1 3 1 0 1
    2 0 3 0 6      2 2 1 2 2      3 3 0 0 0      4 2 0 2 0

The four consumption totals cannot exceed 2n₁, 2n₂, n₁, 2n₂ respectively. The first two count ends. For the last two, on a full edge at most **one** end can be private in each occurrence; otherwise that edge would be private. Also no one tip sees more than n₁ or n₂ edges of the respective load. Maximize the sum of D over at most thirteen rows with repetition subject to these tests. The checker either skips the current row or consumes one copy and recurses with one fewer tip available.

Next let h count positive-D tips with a≥13. There are at most six since 13h+(13−h)≤4m≤92. The signature enumeration verifies that only the lone tip may have D>1 here. A tip with D=1,2,3,4 in this class uses at least 9,18,21,24 incident units of excess, where the excess of an edge is max(0,n−3). Put E=n₄+2n₅. When h>0, choose one of them with largest value δ, and let J be its quoted minimum excess plus 9(h−1). Necessarily

    J ≤ 2E,       J ≤ E + binom(h,2) + h−1.

For the second inequality only edges with both ends in this group can pay twice. Such an edge contributes at most one extra unit unless it meets the lone tip. Maximize δ+h−1 over these possibilities and zero. Adding this maximum to the previous one yields a necessary upper bound on 104+2m−4s.

## Exact check

The histogram satisfies Σ n_j=s, Σ j n_j=5m and

    P = 15m − 6s + 3n₁ + n₂ + n₅.

For each claimed bound enumerate n₁,n₂,n₅ within that last budget, recover n₃,n₄ from the first two equalities and discard negative counts. All 4,230 histograms strictly below the stated bounds fail the deficit test. A second enumeration using n₁,n₂,n₃ as free variables and a forward state table on tip budgets gave the same exclusions.

Run `python3 -IB verify.py` with Python 3.10+ and the standard library only.
