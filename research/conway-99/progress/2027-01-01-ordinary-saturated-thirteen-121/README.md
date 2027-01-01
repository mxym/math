# At least 121 collisions in the saturated 13-tip, 23-line ordinary star

Zhang, Yongxian

In station rank 38, suppose a vertex of a putative SRG(99,14,1,2) has 23 ordinary 016 lines using 13 active tips and 38 distinct full pairs. For each full pair let n be its block multiplicity. We prove

    P = Σ binom(n,2) ≥ 121.

This removes 119 and 120 from the [previous bound](../2027-01-01-ordinary-low-cliques-119/). It does not exclude the star, another tip count, or any complete rank-38 entrance. No palette restriction is imposed.

## Saturation has an orientation

Orient the lines positive at the vertex. Its 14 neighbors (tips) form seven mate pairs. Each line uses a block of four nonmate negative tips. Five pairs are full: their second common neighbor is a positive of the line. The sixth pair is private, used on no other block, and each of its two endpoints supplies a further positive at a label joining that endpoint to a tip outside the block. These last two labels per line never repeat and cannot be full. No three tips occur on two blocks. These are the [ordinary block rules](../2026-12-28-rank38-ordinary-016-cap142/).

Here 38 + 2·23 = 84. So **every** nonmate pair of the fourteen tips is used as a positive label. On each label that is not full direct an arrow from the private endpoint paying for the label to the other tip. The inactive tip is paired to the lone active tip. Write p=1 on any of the twelve active tips with active mate and p=0 at the lone tip. Let r count private occurrences of an active tip. Each of the twelve labels joining the inactive tip to one of its nonmates must be paid by the active end. Thus r≥p and the remaining outgoing degree on active nonfull nonmate pairs is exactly r−p. In particular two zero-outdegree tips are either full partners or mates. The checker allows either when both are paired, and requires full when one is lone. It does not require a global choice of directions on the other labels.

The lone tip is used by at least eleven blocks, by the [inactive-tip bound](../2027-01-01-ordinary-heavy-partners-60-641/): the unused tip receives twelve transfers and 23+12−24=11.

## A small exhaustive entrance

Write c for the number of full neighbors of a tip, a for its through-block count and hₙ for the number of incident full edges of load n. From triple uniqueness the 2n other tips of the n blocks on an edge are distinct and cannot be either endpoint or either endpoint's mate. In particular n≤5 and a 5-edge must use the lone tip. For n=1,...,5 let Hₙ count such edges globally. We use

    ΣHₙ=38,     Σ nHₙ=115,     Σ binom(n,2)Hₙ=P.

The first two give H₄=1+2H₁+H₂−2H₅. The short loop in `hist` tests all nonnegative possibilities for each of the two P values.

At each tip,

    c+r≤12−p,     Σ hₙ=c,     Σ n hₙ=3a−r,
    3a≤L(c+r),     3a−2r≤L(c),     L(t)=binom(t,2)−max(t−6,0).

Indeed there are only six other mate groups. Each through-block supplies three new pairs among the other tips; on a private occurrence just one of these is a pair of full neighbors, otherwise all three are. Also c≥2, since a tip is in at least one block.

On a full edge of load n let x count the blocks where this endpoint is private. Then

    max(0, 2n+1−c, n−(a−r)) ≤ x ≤ min(n,r).

Only x of the 2n other tips can fail to be full neighbors. When the far endpoint's mate is also a full neighbor, the middle lower bound increases by one. This happens for at least 2·max(c−6,0) incident edges. The sum of the x's over incident full edges is 2r. The verifier takes the cheapest admissible increments for just the compulsory number of such edges, dropping all further correlations.

Enumerate one lone tip and a sorted multiset of twelve paired tips. Their totals for a,r,c are 92,46,76 and their load frequencies are twice H. We can omit h₃ from the stored tuple since c fixes it. The lone tip must use every 5-edge. The recursion caches the entire family of solutions for each remaining target and suffix of the type list. The extra components in `cols` are linear forms in that tuple used only for bounding the attainable sums by the individual minima and maxima times the number still to choose.

## Full-neighbor rows

We use the [complete-row method](../2027-01-01-ordinary-eleven-five-cap-seventeen/) on thirteen rather than eleven tips, allowing loads through five, with the saturation cut above. The following details specify the relaxation.

* Use seven colors: unused (including mates and gaps), private, or full of a specified load 1,...,5. At each tip the required multiplicities are 12−c−r, r and the five hₙ. For each subset of colors count pairs forced into it. Reject an excess; at equality remove those colors from every remaining pair at the tip.
* A private pair needs two possible common full neighbors joined by a possible full edge. At a full pair of load n the two local private-use minima must fit in n, since both tips cannot be private together on this pair. There must be n or more possible common full neighbors, enough one-sided corners for the private minima, and enough for 2n distinct corners even allowing up to n one-sided. Counting some possibilities twice in this last upper bound is safe.
* For each prospective full neighborhood S, at least 2a−r pairs in S must be full and at least a−r nonfull, by counting each block through the tip without repeating any triple. At equality of an available count with its minimum every available pair of that kind is required. Each member of S needs a possible load no greater than its number of possible full neighbors within S. Propagate only requirements shared by every surviving S.
* A tip with c=4 and a=r=6 uses every pair in S once and privately takes six different partners outside S. Each partner must be full to both ends of its assigned pair. Check this by matching. Its four incident edges have load three, and each such neighbor spends three nonprivate occurrences. At a tip adjacent to q of these rigid lows at most min(binomial(q,2),floor(3q/2)) of the 3q charges can be duplicates: at most two lows occur per block and their private pair cannot recur. The resulting minimum must fit a−r.

Branch on one entire full-neighbor row at a time, not on complete block assignments. Remaining tips of identical type and identical full incidences to the previously fixed rows may be permuted arbitrarily while fixing those rows. With the new pivot fixed, keep one choice per vector of neighbor counts in these classes. The four-bit counters in the class key cannot carry since a row has at most twelve neighbors. These permutations are of the abstract instance with its fixed rows, not asserted graph automorphisms. Every actual solution obeys all propagated facts. Once all full rows are fixed the program would report an unexcluded population, without requiring any further realization test.

## Reproduction

Run `python3 -IBu verify.py` with the Python standard library and GNU C++17. The checker is compiled with undefined-behavior and bounds checks. There is no solver, numerical decision, node limit or imported result file.

| P | H₁,H₂,H₃,H₄,H₅ | populations | after initial propagation | row nodes | unexcluded |
|---|---|---:|---:|---:|---:|
|119|0,1,36,0,1|0|0|0|0|
|119|0,2,33,3,0|501|137|5,094|0|
|120|0,2,34,1,1|0|0|0|0|
|120|0,3,31,4,0|44,196|3,493|128,113|0|
|120|1,0,34,3,0|29|3|19|0|

All 44,726 populations are covered. A second multiset enumeration in a different type order produced the same five population totals. A second row run reversing the labels and removing the zero-outdegree pair cut (but keeping r≥p) also closed, visiting 6,069, 143,869 and 19 nodes on the three nonempty domains respectively.
