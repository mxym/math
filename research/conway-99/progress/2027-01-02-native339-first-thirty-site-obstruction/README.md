# A thirty-site obstruction for the first of the seven native 339 frames

Zhang, Yongxian

Use the [seven-frame theorem](../2027-01-02-native339-seven-frames/): station rank 38, no ordinary 016 and no genuine 026, 121 or 230, and no **original** genuine 123 or original Hoffman 22 (T=H=0 in that theorem). For a double-fully-matched pair counted by B₆, the 18-site frame with row-major cross masks

    1,6,6,6,1,6,6,6,9

is impossible. This is zero-based entry 373 in the upstream certificate. It removes one isomorphism type, **not** the whole B₆ case or an entire rank-38 branch. The proof does not assume a bound on the number of prisms.

## Keep all thirty named sites

Use the 18 original sites and the 12 singletons belonging to nonopposite root pairs. The other 69 sites are partitioned by their six-root contact masks into ten cells of respective sizes 39,4,4,4,4,4,4,2,2,2. For every singleton i use all the roles from the upstream theorem. A role prescribes the neighborhood gᵢ on the thirty and the ten residual cell degrees fᵢᵤ. The verifier checks the upstream input digest and the source hashes. The earlier theorem supplies the validity of its arc removals and role lists; this packet does not rely on its early success in the singleton search.

Delete a role only when another named site has no compatible role: the edge must be symmetric and the minimum and maximum possible numbers of common neighbors over the cells must bracket

    bᵢⱼ = 2 − [j in gᵢ] − |gᵢ ∩ gⱼ|    (i ≠ j).

If a row still admits different neighborhoods, branch on every distinct neighborhood, **not** just on one representative role. Continue deleting and branching without a node limit. The result is 592 different 30-site graphs, each with a nonempty residual list Rᵢ for each i. The lists need not be mutually realizable. All further tests are necessary for any simultaneous choice.

## The projected test

Select one role at each of the thirty sites. A site in cell u has a contact mask m on the first 18 from the certified list. If every role at i prescribes degree equal to the cell size, i is compulsory; if the maximum is zero, i is forbidden. No two contacts can have bᵢⱼ=0. For an outside site with named contacts M every named vertex i also requires

    [i in M] + |gᵢ ∩ M| ≤ 2.

Use these tests first on m alone. For each of the twelve additional sites separately check whether adjoining it violates a saturated condition. Relax joint compatibility between the twelve decisions. For each allowed m use the following equations:

* count each cell to its size;
* for pairs of old sites and pairs of one old and one additional site, count masks containing both to bᵢⱼ;
* for every i,u, count contacts from cell u to i to the degree fᵢᵤ of its chosen role;
* at each i the role multiplicities sum to one.

A price is a signed integer vector on the equations. The price of each possible role is nonnegative. The minimum price of an outside column is its old-mask price plus the cost of each forced addition and the negative part of each optional increment. Thus there is no need to enumerate joint choices for this relaxation. All these minima are nonnegative and the target price is strictly negative. Eight price vectors, tested on their actual domains, remove 564 graphs.

## The full mask test

For each remaining graph enumerate all contacts M on the thirty extending an allowed m. Apply the same mandatory, forbidden, pair and saturation tests. For this outside site let

    dᵢ = 2 − [i in M] − |gᵢ ∩ M|.

If its degrees to the ten cells are cᵤ, they sum to 14−|M|. Its contacts with the three opposite-root double cells are Boolean: both members already have the two defining roots in common, so an outside site cannot neighbor both. Try all eight possibilities. For each root i, the contact count in its single cell is dᵢ minus the chosen opposite-pair count, and the 39-cell count follows by subtraction. Enforce nonnegativity and both original 339 neighbor sums (sum = −6 − 4 times the value at this site). Writing lᵢᵤ,hᵢᵤ for the minimum and maximum over Rᵢ, require

    Σᵤ max(0,cᵤ+lᵢᵤ−sizeᵤ) ≤ dᵢ ≤ Σᵤ min(cᵤ,hᵢᵤ).

Indeed dᵢ is the exact common-neighbor demand in those cells. Unspecified exterior edges are never assumed absent.

Now use all 435 named pair equations, all 300 cell-contact equations, 30 role-choice equations and 10 cell sizes. An outside column's multiplicity is at most the cell size, each touched row's cell maximum and each touched pair's bᵢⱼ. For every triple of named sites at most one exterior site touches all three: two such sites would have three common neighbors. This caps each mask of size at least three at one and also gives joint triple inequalities.

## Integer proof, including the last three graphs

For equations Ax=b, selected triple inequalities Tx≤1 and integer bounds l≤x≤u, a leaf supplies signed y and nonnegative z with

    Σⱼ min(lⱼ pⱼ,uⱼ pⱼ) > y·b + Σ zᵢ,      p = yA + zT.

The left side is a lower bound on p·x and the right side an upper bound. The verifier recomputes both with unbounded integers. An internal split at k is exhaustive: xⱼ≤k or xⱼ≥k+1. No solver status, rounded residual, tolerance or branch limit enters verification. There are 25 one-leaf certificates. The other three graphs (indices 564, 571, 585) have respectively 69, 133 and 13 tree nodes, with 35, 67 and 7 strict leaf prices. All 592 graphs are excluded.

## Reproduction

With the upstream seven-frame directory present as a sibling, run `python3 -IBu verify.py` (Python 3.10+, standard library only). Alternatively pass the path to the upstream directory as the first argument. Run its own domain verifier separately to regenerate the preceding reductions. The numbered base64 files here contain only gzip-compressed JSON; the verifier checks its decoded digest, regenerates all graphs and columns and checks the complete price assignment. No graph or mask list from the discovery run is needed.
