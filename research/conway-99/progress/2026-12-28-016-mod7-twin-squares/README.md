# A source with a repeated mod-7 image cannot belong to a fivefold square

Zhang, Yongxian

On either surviving rank-38 fourth-branch palette of Conway 99, let L be the saturated lattice of the real −4-eigenspace. Map each ordinary 016 f to its line in the finite nondegenerate quotient of L/7L by its radical. Its image has squared norm 16=2 mod 7 and is not zero. Distinct ordinary axes f,g with the same projective image are called twins here, oriented so that their images are equal (not merely of equal norm). For each such f:

* No physical square on f belongs to five ordinary 016s.
* Its number d4(f) of distinct ordinary partners at absolute angle four is at most the following, depending on any actual twin g:

| Actual intersection of the oriented f,g | Physical status of the indicated pair | d4(f) ≤ |
|---|---|---:|
| Two agreement sites, one per sign, no opposition | Nonadjacent | 44 |
| Same two-site case | Adjacent | 50 |
| Four agreements plus two oppositions | Oppositions nonadjacent | 17 |
| Same six-site case | Oppositions adjacent | 24 |

Multiple twins do not create multiple independent populations: apply the strongest applicable bound to that source. If R counts **sources** lying in nonsingleton image classes and H5 counts actual unoriented fivefold squares, then 5 H5 ≤20(D−R). R is not the number of equal-image pairs, nor D minus the number of classes. These are actual physical restrictions and do not eliminate either palette. In particular they do not change a relaxation point with no repeated images.

## Why every angle-four partner must transport a square

Distinct ordinary axes have real signed scalar products among 0,±1,±2,±4 here: absolute three gives a 026. Reduction is injective on these seven signed integers. Equal residue orientation forces f·g=+2, since f·f is 16. For every actual third axis h, orient h so that f·h=+4 if h is an angle-four partner of f. As h is different from f,g its scalar products with both belong to the above list. Hence g·h=+4 exactly. The entire intersections of h with f and g are agreement squares S and T, respectively, with no opposite-sign intersections.

Here the physical spectrum and scope matter. In the +2 orientation, zero oppositions gives two agreements, not both on one shore by the [pure-red exclusion](https://github.com/mxym/math/commit/2f9b94795e176ec13dce24c4ec065b5cd23995f8). The one-opposition shape is [excluded](https://github.com/mxym/math/commit/787c117fe4a8d8b24ad9db36c73544a5ed844ba0). The two-opposition shape has four agreements (two of each sign) which form an entire square C by the completed one-/two-missing-edge exclusions; its two opposition sites have different signs. No more oppositions are possible. The fivefold [purity theorem](https://github.com/mxym/math/commit/42ab6f323670f1f3b60726800374ae6f9d96a5f6) starts with pure/C5; the [subsequent whole mixed-fivefold exclusion](https://github.com/mxym/math/commit/6353a6997f32f4eb4827deb5349dde3508a6f87d) is needed and used here, so the actual fivefold square has ten pure-four pairs. We do not infer purity merely from the preliminary dichotomy.

Fix S on f. Two distinct h having this S can agree only on S: the four agreed sites exhaust both sign-cell capacities of this pair. Therefore their transported squares on g are pairwise disjoint outside S, including when the two h have red mutual product. Any such T sees exactly the same subset of the f,g agreement sites as S does, and avoids both opposition sites if present. Except when S=T=C, at most one h may use each ordered (S,T), since otherwise it would agree with another h on at least five sites of S∪T. These facts are symmetric in f,g.

## Fivefold exclusion without an optimizer

In the two-site case write the sites p+,q−. If S lacks p, four possible partners would each consume two *distinct from all others* positive g-sites outside S, and none may use p: only seven are available. The same applies when S lacks q. If S contains both then p,q are adjacent and T must be one of at most three g-squares through this physical edge; none is S since f,g only share two sites. Thus each S has at most three +4 partners. Fivefold purity would require four.

In the six-site case neither opposition site can belong to S or T: at such a site h cannot agree with both f and g, and a +4 contact has no oppositions. Both opposition sites are blind to the agreement square C, since for each of its four sites either f or g puts the pair on an independent shore. If S=C then T=C, and since the f,g pair is red the square has occupancy at most four by fivefold purity: there are at most two further partners. For S≠C in the same ordinary C8, two shared stations, if any, must be an edge: sharing a diagonal would require the same two common opposite neighbors, hence the same square; this also follows from the exact native check. If S,C share at most one site, on at least one g-shore every T uses two private sites, and there are only five after removing the two agreements and one opposition on that shore. If S,C share an edge, every T goes through that edge but is not C, so again there are at most two T. Consequently **any** S of such a red twin has at most two +4 partners.

## Reproducible sharper degrees

The 8-by-8 ordinary nucleus is the standard row-mask table 53,77,83,106,154,166,169,212. It has twenty squares, five per site, two or three per edge. The signed-core automorphisms include a group transitive on its positive shore: generate the dihedral permutations of the deficient-pair 8-cycle, retaining those inducing a column permutation. These relabel only actual native data.

For two-site twins normalize p to local 0 in each nucleus and retain every q on the negative shore. Preserve whether p and q are adjacent; exchange f,g to reduce to twenty pairs of rooted types. Group S,T by exactly which of p,q they contain. Write A,B for the lists of their masks outside these two sites. At any fixed S a set of selected T is a packing of pairwise-disjoint masks in B. At any fixed T the reverse is a packing of masks in A. Enumerate all such packs, including empty. One pack is selected per row and per column, and the chosen incidences of each ordered (S,T) match from either side. A rational price (one value per row, one per column and one per incidence constraint) has row-pack price at least the pack size and column-pack price nonnegative. Thus the sum of the row and column values bounds the total number of partners for that group. Round each group down because physical counts are integers. All 21,629 literal column inequalities are checked with exact fractions, without an optimizer. The maxima over the ten rooted nonedge and ten rooted edge cases are 44 and 50.

For red twins mark C and the two blind opposite-sign stations on each nucleus, and retain only matching adjacency of the two opposition sites. All four sign-preserving identifications of the two positive and two negative agreement sites are tried; the opposition sites themselves correspond with reversed signs. This gives 144 aligned edge and 64 nonedge types after taking the indicated single-core symmetries. For S≠C remove every square touching an opposition and group the rest by their exact trace in C. In each group the number of partners is bounded by the smaller of (number of f-squares × largest disjoint T packing outside C) and the symmetric bound. Add at most two partners for S=C. Compute the packing numbers by exact include/exclude recursion. The resulting maxima are 24 and 17. This calculation imposes only necessary physical conditions; it does not assume any core gluing is actually realizable.

Run `python3 -IBu verify.py` (standard library only). The replay reconstructs all native squares, templates, packing choices, and rational inequalities. The price file has SHA-256 3bceef88a67340c54a7b059b43590b5c46fc533ca09b71b2250d75035e56bba9.
