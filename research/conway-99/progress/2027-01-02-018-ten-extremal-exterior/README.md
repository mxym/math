# No true 018 has five ten-neighbors

Zhang, Yongxian

Let N count genuine unoriented signed-unit neutral fields of norm 18 and a10 their unordered pairs at absolute product ten. In a putative SRG(99,14,1,2) at station rank 38, on **every palette**, their ten-contact graph has maximum degree **four**. Writing H₃ for the number of these vertices whose field has a height-three vertex, the [independent three-height cap](../2027-01-02-018-ten-triple-three/) then gives
~~~
2 a10 ≤ 4N − H₃ .
~~~
The local obstruction below itself needs no station rank. It applies to an explicit 9+9 marked board without a triple height. It does not assert that an unmarked 018 with that board is impossible, or that all four-neighbor fans are impossible.

**Input from the preceding finite classification.** The [degree bound five](../2027-01-02-018-ten-degree-five/) and the [five-fan support](../2027-01-02-018-ten-five-support/) imply that a putative vertex of degree five has no height-three station and may be signed with board number 13, its five ordinary differences using halves 0,1,3,4,5. In fact only one of the five is needed. Number the first shore 0..8, the other 9..17. The incidence rows as masks on an unshifted opposite 9-shore are
~~~
15,51,101,153,198,330,368,404,424
~~~
if read from A[0..8] divided by 512 (the verifier regenerates the rows, and is authoritative for the labels). The marked half is the integer 19991, that is positives 0,1,2,4 and negative indices 0,1,2,5 before adding 9. Sign the middle w and let q=w−y be the ordinary difference for this half. Its restriction there agrees with w. The other eight sites of q are four of each sign, oppositely signed in y, and the published single-direction enumeration gives exactly 224 labelled induced graphs on 26 sites (whole w, whole q, whole y). Each marked 018 or 016 here is an actual graph field, not merely a congruence class. All 224 are generated, including every private four-by-four adjacency.

**All possible next sites.** On a current K of 26 or 27 labelled sites, B is the entire induced adjacency, including prescribed nonedges. An outside site has one unique binary mask v on K: its complete set of neighbors there. It is zero in all three named fields. At the first 18 positions, Aw=−4w and our no-triple hypothesis leave the empty mask, one vertex on each shore, or two on each shore. For the double case use the pinned upstream list of all 2+2 masks passing old-neighbor and pair-capacity bounds; these are necessary, not a construction. Append **every** eight-bit mask on the private q sites. At a later marked site append both values independently. Filter masks only by:
1. On q the numbers of positive and negative neighbors agree and are ≤2; on y they agree and are ≤3. An outside height-two site for q cannot be adjacent to any already named q-height-two site, by [their independence](../2026-12-20-independent-height-two/). If a y-triple is already present in K there cannot be another.
2. For each i∈K, the known common neighbors of i and the proposed site number at most 2−v_i.
3. For any two marked sites i,j, there are exactly r_ij=2−B_ij−|B_i∩B_j| missing common neighbors. When this is zero a proposed mask cannot include i and j.

At 27 sites, restrictions already impossible on the 26 can continue to be ignored. The remaining multiplicities x_v of actual sites are nonnegative integers. For the empty subset, singletons and pairs M of K the sum of x_v over masks containing M equals respectively 99−|K|, 14−deg_K(i), or r_ij. For every three-element set M the sum is **at most 1**: two distinct outside vertices adjacent to all three would have three common neighbors. The y-height-three class has total at most one minus the number of named y-triples. These are necessary constraints on actual finite graph sites, not an assumption that a real solution to a relaxation is an actual graph.

**Exact certificate.** In each price an integer coefficient is assigned to some of these rows. Coefficients on an inequality are nonnegative, those on an equality may have either sign. For every remaining admissible mask, the weighted column is nonnegative; the same weighted sum of row targets is strictly negative. This is impossible even for nonnegative real multiplicities. A one-step marking is sometimes needed: if some mask v is actually used at K, choose one such station, extend K by its entire adjacency v, and apply the same exact test. If all columns on that augmented K are priced out, v is impossible in the preceding problem and may be removed. Each successive exclusion retains all real graphs until the last price; no solver output or timeout is accepted as a proof.

The 224 root prices, including their attached 27-site subprices where necessary, are split into plain-text shards. A hash of the ordered eight footprints and four private edge rows matches each price to its proper labelled 26-site input. The checker reconstructs all 224 from scratch and requires equality of the two sets of chart hashes, not merely the same count. The fixed masks/row bounds are regenerated in pure integer arithmetic. The exact numbers of prices, columns and nonzero terms are printed on completion.

**Four-fan corollary.** On the same board no degree-four middle exists either. By the three-height bound such a middle would have no triple. All its five candidate four-half families are the four-subsets of 0,1,3,4,5; each contains 0 or 4. The permutation (images of 0..17)
~~~
17,14,13,15,16,12,9,11,10,6,8,7,5,2,1,3,4,0
~~~
preserves native adjacency, interchanges the two shores, and sends half 0 to 4, so the same result applies after reversing all signs. For uses across other boards keep only the universal degree cap four.

Reproduce with Python 3.10+ and node: `python3 -IBu verify.py ../2027-01-02-018-ten-degree-five`. Only the two pinned source files of that published input are read outside this package. No optimization software, numeric tolerances, cached graphs or external downloads are used.
