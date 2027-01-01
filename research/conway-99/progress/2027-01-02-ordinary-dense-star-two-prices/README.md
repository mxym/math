# Full-pair and collision bounds for every ordinary star of size 20 to 22

Zhang, Yongxian

In a putative SRG(99,14,1,2) of station 7-rank 38, let p be on m≥20 ordinary 016 axes. Write k for the number of active tips at p, s for the number of different full pairs of tips, and P for the sum of binomial(load,2) over those pairs. By the [22-axis theorem](../2027-01-02-ordinary-all-stars-cap-twenty-two/) and the [eleven-tip cap](../2027-01-01-ordinary-eleven-four-cap-eighteen/), 20≤m≤22 and 12≤k≤14. For all palettes we have

    173s ≥ 190k + 171m + 11R,
    4865P + 50295s ≥ 47124k + 80661m + 2947R,

where R is the following nonnegative integer. Call an active tip single if just one of the m blocks uses it. Count singles with no single full neighbor once each, and full pairs of load one with two nonsingle ends twice each. Add these counts to get R.

In particular the table gives **(minimum required s, minimum required P if s is at that value)** from these inequalities alone. The second entry need not hold at higher s. No endpoint is claimed realizable. For example, the [dedicated twelve-tip exclusion](../2027-01-01-ordinary-twelve-22-requires-36/) already gives s≥36 in its 22-axis case, stronger than the first row below.

| k | m=20 | m=21 | m=22 |
|---:|---:|---:|---:|
|12|33, 107|34, 113|35, 120|
|13|35, 96|36, 102|37, 109|
|14|36, 96|37, 102|38, 108|

At k=12 every displayed boundary s additionally requires **no full pair of load one**. In fact there is no single: deleting its block would leave at least nineteen blocks on at most eleven tips. The first inequality at the tabulated s gives 11R≤9,11,13 respectively; without singles R is even, hence zero.

## Keep the slack in the single-tip cut

Use the full graph H of the 22-axis theorem, with vertex degree d, load histogram cⱼ, t blocks on each tip and y peripheral uses there. Let S denote the singles. The earlier proof at m=23 used |S|≤2. We do **not** assume that here. Instead no block can contain three singles: deleting that one block would leave at least nineteen blocks using at most eleven tips. The earlier eleven-tip and smaller caps hold for retained subfamilies, as explained in the [site argument](../2027-01-02-ordinary-all-stars-cap-twenty-two/).

Thus the subgraph of H on S is a matching with possible isolated tips. Every incident full pair at a single has load one. In the sum

    Σ_{i in S} (dᵢ−1) − Σ_{i not in S} c₁(i)

the crossing edges cancel, the internal edges count twice, and every load-one full pair wholly outside S counts negatively twice. The sum equals **−R** exactly. The private pairs of tips are not edges of H; neither are the extra positive labels charged by the site theorem.

## Two prices on a common domain

Use the [same tip and two-endpoint balance columns](../2027-01-02-ordinary-all-stars-cap-twenty-two/), with **one relaxation**. In the earlier notation do not exclude the two profiles at (t,y,d)=(10,3,8), since the argument there required m>21. The (10,2,8) exclusion requires only m>19, and the twelve-edge endpoint theorem needs only m>18. The (10,0,9) exclusion uses just that one edge. All remaining profile tests depend on rank and the ordinary local structure, not the maximum size m=23. The [all-rank no-light theorem](../2027-01-02-all-rank-ordinary-no-light-pair/) applies as before.

The resulting 1,280 tip columns give the same 23 classes and 1,412 allowed full-edge columns. In addition to the previous coordinates record on each tip

    Z = Σ j(j−4)cⱼ = 2 Σ binom(j,2)cⱼ − 3(3t−y).

Its total is 4P−30m. The other five non-balance coordinates have totals k, 4m, 2m, 2s and −R respectively. Edge columns have zero in all six coordinates and implement only the seven class balances per class.

The original 62-term price is still nonnegative on every column. Its total is 24 times the first left side minus 24 times the first right side. The second price, in `collision.json`, has 64 nonzero coefficients. Its six global coefficients are −942480, −314545, 187355, 502950, 58940, 24325 in the order above with Z last. Its total is 20 times the second difference. Both tests are exact and separate; no fractional candidate or incidence histogram is treated as a graph.

Run `python3 -IBu verify.py` in this directory. Python 3.10+ and the standard library suffice. For an alternate repository layout, use `--base PATH` for the 22-axis theorem and `--prior PATH` for its nonuniform-edge generator. The two extra tip profiles are restored before either price is checked.

