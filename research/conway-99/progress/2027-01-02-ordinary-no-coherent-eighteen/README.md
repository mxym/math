# No eighteen coherent ordinary axes

Zhang, Yongxian. In a hypothetical strongly regular graph with parameters (99,14,1,2), a family of ordinary 016 axes that can be oriented with *all* mutual products +2 has **at most seventeen members**. There is no Seidel-rank, palette, or Fano hypothesis. This does not bound by seventeen an arbitrary family of ordinary axes, or a family whose products are allowed to be zero or one. At Seidel rank 42 the previously open 34-ordinary allocation 18+16 is excluded; the only remaining allocation for 34 is 17+17. The Conway 99 problem itself is not settled here.

We assume eighteen and use the [full-cover theorem](../2027-01-02-ordinary-eighteen-full-cover/README.md). All sites are occupied, by one to five axes. After simultaneous reversal the common sign e has 50 plus and 49 minus sites. There are five budgets (L,U,a,B)=(1,15−a,a,0) for a=0 through 4. Here a counts pairs of axes whose common two sites are nonadjacent, U counts unused cut edges, and there are no triple-used edges. The verifier replays both upstream packages beginning with the original 642 budgets.

## Integer shore censuses

Let C be the unsigned support incidence matrix, m=C1, and let l_xy=(CCᵀ)_xy, so l_xx=m_x. Write q_x=9−d_x where d_x is the opposite-sign degree. Each sign shore of a field has eight sites and meets the same shore of another field exactly once. Each of the two shore incidence matrices therefore has Gram matrix 7I+J. The population of the values m=1,…,5 on a shore of size n satisfies

    sum h_j=n,   sum j h_j=144,   sum j² h_j=450.

Enumerating h₁,h₅ and solving for the other three counts gives 21 lists on the minus shore and 34 on the plus shore. The checker includes a zero sixth slot throughout. Append the indicator columns for a specified list of multiplicities to the global station accounting. The total is now known as an exact integer vector. At a fixed root the corresponding target is that same vector with the root itself subtracted. We first remove impossible root types or single-shore lists with integer prices, and then do the same on each surviving combination of the two shores. Removed types may be used by a subsequent certificate only after all their still-possible columns have passed a strict exclusion.

Where a global price on station columns is insufficient, use the symmetric two-site ledger of the full-cover theorem with both specified histograms. Population columns supply the global station features and the negative local demands. The same site pair supplies flags at both endpoints; for identical endpoint types we can count ordered pairs and supply only one block. Since both shore histograms are given, each local demand can now count all other sites of every shore/load class, not just their first two moments. There are 128 joint two-site tests: 125 are separated immediately. The remaining three have a=0,1,2 and the *same* shore populations in load order 1,…,5:

    minus: 1, 9, 34, 2, 3      plus: 1, 14, 29, 2, 4.

These numbers denote potential site populations, not the existence of an incidence system.

## Full site types and two marked sites

The six entries of a full type are (m,e,c,b,g,d), as in the [original edge ledger](../2027-01-02-ordinary-eighteen-edge-ledger/README.md). The type contribution c counts nonedge field pairs at a site, one incidence on *each sign* for each such pair, since the two common sites have opposite signs. Similarly each unused cut edge charges g once on each sign. Thus on each shore sum c=a and sum g=U. The sign moments further give sum mq=0 and sum q²=53 over the whole graph. Enumerate the nonnegative number of sites of each type by distributing the known h_j over exactly those types with the indicated sign and m=j. Join the separate-shore lists on mq and q². The program explicitly compares the complete regenerated integral domain with the supplied keys; no integral point is discarded based on a numerical solver report.

For each resulting full census, type populations N_i are fixed. The number of unordered vertex pairs of different types i,j is N_i N_j; for equal types it is binom(N_i,2). Impose this total for each pair of types, together with the two end flags of every possible pair and the exact local demand at type i multiplied by N_i. Both orientations count at equal types too, since pairs are now unordered. This excludes 127 of the 137 full censuses. The census counts by a=0,1,2 are 36,55,46 before the test, then 5,4,1.

For a pair of distinct named sites x,y with adjacency h and overlap l, every remaining z supplies two flags simultaneously. Both existing rooted demands subtract the actual flag of the other named site. Incidence and the strongly regular graph additionally give five cross demands; the following sums are over z other than x,y, and A is physical adjacency:

    sum A_xz A_yz         = 2−h
    sum l_xz l_yz         = 14l+2m_x m_y−(m_x+m_y)l
    sum e_z l_xz l_yz     = −(e_x m_x+e_y m_y)l
    sum A_xz e_z l_yz     = −4e_x l−h e_y m_y
    sum A_yz e_z l_xz     = −4e_y l−h e_x m_x.

The middle identities follow from CᵀC=14I+2J and Cᵀdiag(e)C=0. The last two follow because the columns of diag(e)C are minus-four eigenvectors. All five explicitly remove x and y. The space of permissible flags for any site pair comes from the original projector bounds.

For three distinct sites require a feasible nonnegative Venn diagram of their three subsets of the 18 axes (the lower bound on triple intersection must not exceed the upper bound). The two residual projector matrices of the 438-cut theorem have nonnegative three-by-three principal determinants, as well as the old pair minors. The entries used are the same integer-scaled entries from the edge ledger; the determinant test for diagonals X,Y,Z and off-diagonals p,q,r in pair order xy,xz,yz is XYZ+2pqr ≥ Xr²+Yq²+Zp². In the three local c-ledgers the only repeated charges are binom(l_uv,2) for nonadjacent pairs u,v. No charged pair can occur at all three sites, since any two fields intersect at exactly two. In the three g-ledgers the only repeated charge is one when u,v themselves form an unused cut edge. The resulting unions must not exceed a and U, respectively. Multiplicities of the three actual types may not exceed their census.

Five full censuses are excluded by selecting two populated types and pricing *every* possible flag between those two marks. For the remaining five, fix just one actual root x of a specified populated type. Split each of the other sites y according to its type and its flag xy. Impose the root's demands and the census with x removed. For each such y impose the entire just-described two-mark demand, including the five cross identities. An unordered distinct pair y,z supplies contributions at both y and z simultaneously using the *same* flag yz and the already recorded flags to x. Root blocks may be grouped by the sign/load of y and the flag xy; the generator nevertheless checks each actual type and both endpoint columns. This final symmetric ledger has negative integer target price in all five cases. Thus no full census remains. The three-point test and the symmetry ledger do not infer that a feasible local type is realizable.

## Replay

Use Python 3.10+ with the standard library. No solver or network access is required. Defaults expect the two published upstream packages as adjacent directories:

    python3 -IBu verify.py --full ../2027-01-02-ordinary-eighteen-full-cover --edge ../2027-01-02-ordinary-eighteen-edge-ledger

All certificates are integers. To keep files short, each JSON shard holds separately keyed price records, each base64-encoded after zlib compression of JSON integer lists. The checker decodes them as data, reproduces the five domains, verifies every relevant column and strictly separates every rejected target. The index and data files are sealed, and every price key must be used exactly once.
