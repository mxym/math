# Five red pairs at every fivefold vertex; at most 29 Fano axes

Zhang, Yongxian

At station rank 38, for any palette, choose five genuine Fano axes through the same site. At least five of their ten pairs have absolute product one. Consequently **there are at most 29 Fano axes in total**. If there are exactly 29, at most 50 pairs have absolute product four. For the genuine 018 and 026 counts N,T we obtain **T≥588 if N=0 and T+13N≥580 unconditionally**. This does not exclude an entire marker entrance.

## Remaining local domain

Use red, blue and strong for absolute products one, two and four. By the [four-red theorem](../2027-01-01-fano-at-most-thirty/), we have only to exclude r=4 red pairs. If q pairs are strong, 2(r−q) tips are single, and this number is at least four. Hence q is 0, 1 or 2. With x the common site, orient positives at x. On the five labels enumerate all disjoint edge sets for the strong and red colors, up to simultaneous permutation. Each blue pair uses one tip and each strong pair two, with no third user. Each axis has degree four in this multigraph including its single tips, so the number of red incidences must be at least the number of strong incidences at every label. Assign the remaining places by single tips and q empty tips. As in the preceding theorem, form the seven physical mate edges in all possible ways respecting disjoint labels at mates and the exclusive-triple crossing for each blue pair. Keep only one instance of each matched configuration up to actual label and mate permutations. Try all compatible remote sign assignments, without a further quotient.

    strong pairs    diagrams     signed records
          0             6            7085
          1            12           60556
          2            14          138503

## Complete rows with several repeated vertices

Apply the [negative-row test](../2027-01-01-fano-at-most-thirtyone/) with the [blind restrictions](../2027-01-01-fano-at-most-thirty/). The only possible coincidences between remote supports are q repeated positives, one per strong pair: the two shared tips of that pair label this unique fourth vertex on the common square. A repeated positive cannot occur in three axes because its two tips would each have three users. The same argument works when two strong pairs share an index.

For the row of u in the three remote negatives of label i, guess the subset of the repeated positives that are neighbors. Each of the five per-axis lists must agree with this subset on all its repeated positives. In the home block the four selected positives already pay exactly two units on each of its four tips. Charge the remaining repeated positives in the guessed subset once each, and in each of the five lists charge only choices outside both the home block and the repeated set. These latter charges are disjoint. This is why a repeated positive selected as a home positive remains eligible as a contact in another block, but does not consume tip demand twice. All other remote choices are as before, including exact completion of tip demands by distinct pairs outside the union. For all fifteen negatives require symmetric row entries, exact pairwise common-neighbor counts and the two blind flag restrictions from the preceding proof.

The search branches on a shortest list, considers every surviving choice, and stops with an error on a simultaneous row assignment. There is no node cutoff. The 206,144 signed records give 46,462,044 search nodes, at most 889,103 on one input, and no simultaneous assignment. A separate generation with signed orbit reduction and initial template propagation checked 163,155 representatives. All preliminary search-limit stops were retained and rechecked; no unresolved case was counted as an exclusion.

## Global count at 30

Use the [deficit identities](../2027-01-01-fano-at-most-thirtyone/) with support and blind multiplicities k,w, δ=5−k, D=Σδ², and populations a,b,c,d,z at deficits one to five. Write h for the number of strong pairs and F for the number of axes. At F=30,

    a+2b+3c+4d+5z=75,
    B=28b+78c+138d+208z ≥ 492+14h.

The total number of red pairs is R=435−h−(435+D−6h)/2. Each can be used by just one common vertex. Yet five red pairs are required at each vertex of occupancy five. The resulting shortage is

    X=5(99−a−b−c−d−z)−R=6b+13c+21d+30z−60−2h,
    104X ≥ 15B−6240−208h ≥ 1140+2h > 0.

Thus 30 is impossible.

## A two-vertex excess bound at 29

At F=29 the corresponding mass is 89. Each support together with its blind set has total deficit 19−2j at strong degree j, so Σδw=D+106−4h. The blue degree sum is 367+D−6h and the number of edges used by exactly one axis is 445−D−2h. Write A for adjacency. We have Aδ=2(1+w+δ), v=w+3δ−6=(A+4I)δ/2−7 and Av=3v+12. As in the preceding proof, (A+4I)²=7(A+4I)+2J gives Σv(v−1)=14(D−h)−1828.

Let L=14(D−h)−1828−6c−30d−72z≥0. Hence B≥582+14h. Using the same single-degree minima as in the 31-axis theorem gives 445−D−2h≥198−a−b−2z, so 3b+9c+16d+23z≤247−2h. Thus 3B≤28(247−2h) gives 98h≤5170, or h≤52.

For h=52,51 enumerate all nonnegative populations of mass 89 with L≥0, Σδw≥0 and the single-degree inequality. Require

    5(99−a−b−c−d−z) ≤ 406−h−(367+D−6h)/2.

Use baseline allowances 1,1,1,3,6,9 for v at deficits 0 to 5. Every excess unit costs at least two from L. If the largest deficit is at least three, its baseline H therefore gives the further necessary condition

    3H+12 ≤ 14+2c+5d+8z−(H−1)+floor(L/2).

There are no tables at 52 and just 21 tables at 51. Each has L≤24 and z−floor(L/18)≥2. Since an increase from nine to ten costs eighteen units, take two distinct deficit-five sites with v=9 and w=0. Each neighborhood has total deficit twelve. Its baseline sum is at most 14+16=30: maximize 2c′+5d′+8z′ at 3c′+4d′+5z′≤12. But the required sum is 39, so at least nine excess units are needed in each neighborhood.

A nonnegative integer excess e above the allowance at a site costs at least e(e+1) of L. For a site in only one neighborhood use e≤e(e+1)/2. For a common neighbor use 2e≤e(e+1)/2+1. The two sites have at most two common neighbors, so at most L/2+2≤14 units can be supplied to the two neighborhoods together. They require eighteen. This excludes h=51 as well.

## Rounding

The correction 292(binom(F,2)−h)−18600F is at least −435448 for F=29, and at least −430864 for smaller F by the strong degree bound five. Apply the [exact-37 price](../2027-01-01-ordinary-exact37-price-579/) when N=0 and the [matching price](../2027-01-01-ordinary-pencil-matching-price-573/) in general:

    2399T ≥ 1845815−435448 = 2399·588−245  (N=0),
    2399(T+13N) ≥ 1824629−435448 = 2399·580−2239.

Either rounded equality requires F=29. In particular at N=0,T=588 the slack is below 292, so h=50 and M₃=0 are necessary. No witnesses for the endpoint counts are claimed.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler to regenerate the diagrams and check the local and global calculations. No external solver, precomputed table or floating point decision is used.
