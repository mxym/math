# Twenty strong pairs force five path components and a black direction

Zhang, Yongxian

Select 25 distinct genuine Fano axes at Seidel rank 38 in a hypothetical SRG(99,14,1,2). If their number of absolute-four pairs reaches the [upper bound 20](../2027-01-02-rank38-two-red-through-point/), then the strong graph has maximum degree **two**, with exactly **five path components** (including single vertices) and possibly cycles of length at least five. There is also an integral +3 direction of squared norm 14 whose two seven-shores meet each Fano support in at most two sites apiece. Precisely four of the 25 axes are exceptional, one for each vertex of a specified square. This is a conditional structure theorem, not the exclusion of 25 axes or even of equality.

### The deficit set

Write k,w for support and blind multiplicities, δ=4−k, and a,b,c,z for the populations of deficits 1 through 4. The previous bound at h=20 gives

    a+2b+3c+4z=46,    a+5b+10c+16z≤124,
    L=Σ δ(k+w)=70 ≥ max(3a+4b+3c,46+2a−2c).

Use the [four-group integer check](../2027-01-01-f25-strong-pairs-28/) with these bounds. The checker here reimplements it. At a site of deficit i with degrees d₁,…,d₄ to the four groups, the identity Aδ=2(δ+w−1) forces even d₁+d₃ and w=1−i+Σ j dⱼ/2. Sum iw over the groups with total 70−3a−4b−3c; require mutual degree totals to agree, and only use elementary capacity tests on the positive degrees. For x=a+c, the even-neighborhood bound is x=0 or x≥8, and at eight the odd sites are independent with every outside degree at most two into them. Twelve population lists enter, and a single degree table survives:

* There are 16 sites of deficit one. Four have two neighbors of deficit one and no other neighbor of positive deficit; the other twelve see none of positive deficit. The four induce a square Y and have w=1.
* There are no deficit-two sites. Each of the six sites C of deficit three sees just one site of positive deficit, in the group Z of deficit four. Each of the three sites of Z sees just two such sites, both in C. All positive-deficit sites outside Y have w=0.

Thus X, the odd-deficit set, consists of Y plus 18 isolated vertices. In the pointwise count of nonred pairs in the cited upper bound all allowances must be tight, since 16+60+48=124. At each point with four supports exactly two pairs are red (absolute product one), and at each point with three supports no pair is red.

### Saturating a signed inequality

Use A for physical adjacency, and also write a set for its indicator. Put

    B = (A+4I)X/2 − 2·1.

All neighborhoods meet X evenly. As |X|=22 and X spans four edges, the parameter identity (A+4I)²=7(A+4I)+2J gives AB=3B and B·B=14. By the [seven-shore lemma](../2026-12-31-plus-three-near-clique-directions/), B=P−M, with each shore of size seven inducing the graph with edges

    01 02 03 04 12 34 15 35 26 46 56.

The only edge between shores joins their centers 0. On X the values of B are +1 on Y and zero otherwise. All of Z is in M.

For a selected axis i, let S,W be its support and blind set, j its strong degree, t=|S∩C|, s=|S∩X|, v=|W∩X|=|W∩Y|. Since every site in Z is bright for all 25 axes and C has no blinds, the deficit identity on S∪W gives

    s + v + 2t = 6 − 2j.

Using AS=2·1+2S−2W gives

    B·S = 3s−v−6 = 6(2−j−t)−4v.

But S cannot hit six or seven sites in P. Seven would contain a triangle in a bipartite support; if exactly six, the omitted site has at least three neighbors in S, impossible off S. Thus B·S≤5. If 2−j−t exceeded v, this product would be at least 6+2v. Consequently 2−j−t≤v at each axis. **The sums are equal:** the left sum is 50−40−6=4, and the right sum is four by the blind counts on Y. Hence at every axis

    j=2−t−v,     s=2+v,     B·S=2v.

In particular j≤2. The strong graph has 25 vertices and 20 edges, hence five path components. Its cycles have length at least five by the [triangle](../2026-12-31-fano-four-contact-triangle-free/) and [four-cycle](../2027-01-02-all-ranks-fano-no-four-cycle/) obstructions.

### Traces on P and M

Each signed Fano vector is a −4 eigenvector, hence perpendicular to B. Its positive and negative shores therefore each have B-sum v. From AS above, B·W=−v. The local check assigns each of the seven sites of a black shore one of four symbols: bright, blind, positive, negative for the selected Fano. Blind sites see only bright sites. A support site sees no blind and no support neighbor of its own sign. A bright site sees at most one of each sign and at most three blinds on the shore. These are the [Fano role counts](../2027-01-01-red-fano-pair-125-one-edge/). Keep the same restrictions across the central edge (the test of the bright site's blind count can be weakened there). There are 178 individual shore words. Try all four possible squares Y in P and both independent triples Z in M. Require Z bright, |S∩Y|≤2+v and the three B-sums just proved.

For each marked pair Y,Z the tests leave 675 signed traces if Y contains the positive center and 654 otherwise. In all of them each black shore contains at most two Fano support sites. If v is positive it is one: P has two support sites, one of each sign, at most one in Y; M has none. There is one blind in P (on Y) and two in M. These four exceptional axes are distinct since Σv=4 and every point of Y is blind once. All other axes meet P and M equally in each of the two signs and equally in blinds.

Run `python3 -IB verify.py` using Python 3.10 or later. No graph input, external solver or saved list is required.
