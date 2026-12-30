# Eight-word dependencies among original-native Hoffman sets

Zhang, Yongxian

In any hypothetical rank-38 SRG(99,14,1,2), choose eight distinct original-native Hoffman 22-cocliques. If their binary indicator sum vanishes then their **singleton graph** (an edge means intersection one) is one of: empty; two disjoint 4-cycles; the complete bipartite graph K4,4; two disjoint 4-cliques plus a perfect matching between them. This is an exhaustive **necessary** list. In the two cycle or two clique cases the two four-term indicator sums agree over the integers. In the K4,4 case the account of all 99 sites given below is forced. No graph construction, full J14 span claim or marker exclusion is asserted.

**Half-sums.** The [native intersection theorem](../2026-12-30-native-twelve-span-ten/README.md) gives pair intersections one or eight and excludes any nonzero original-native neutral vector of norm squared below 16: a shortest neutral of cost 14 is a true Fano and cannot be native at rank 38. (Neutral integer fields have even norm; each of their two shores has at least seven nonzero sites.) For any eight signs take V=Σσ_i χ_i/2, an integer vector because of the relation, and h=Σσ_i≥0 by reversing all signs. If m is the singleton edge count and z the sign cut, then its coordinate sum is 11h and
~~~
2 ||V||² = 56+4h²−7m+14z .
~~~
The norm is an integer of the same parity as 11h and is at least 11h. If h=0, V is neutral and native: it is integral, lies in the −4 space, and its pairing with each integral neutral field vanishes modulo 7, since twice the pairing does and 2 is invertible. Its norm must then be zero or at least 16.

Modulo two the degree at each label in the singleton graph is even. Make every one of the 2²¹ choices on the first seven vertices and force the seven remaining edge bits by degree parity. The last degree is even automatically. Testing all sign cuts leaves exactly the following six shapes up to relabeling, with the displayed exact labeled multiplicities. The integer checker builds each full permutation orbit explicitly rather than presuming a graph atlas: empty 1, two squares 315, K4,4 35, two 4-cliques plus a matching 840, irregular 2520, and K2,6 28. For the irregular graph the bit pattern is 108924672 (bit j(j−1)/2+i for i<j). The four degree-two labels form an independent set L; each of the four degree-four labels has exactly two singleton neighbors in L.

**Physical exclusions.** Write B for the complementary graph of intersections eight, e=|E(B)|. All multiplicities are even. Write n_j for the number of sites of multiplicity j and n_{j,i} for those lying in label i. Pair counting, and pair counting at i, give
~~~
4(n4+3n6+6n8)=7e−60,
2(n4,i+2n6,i+3n8,i)=7 deg_B(i)−15.
~~~
In K2,6 some B-degree is one, impossible. In the irregular shape e=16; each i in L has n4,i+2n6,i+3n8,i=10. The four triples in L each consist of sets meeting in eight and each has at most four common points ([three-eight theorem](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md)). At each site of multiplicity ≥4 write l for its number of L labels. We have Σl≥40−4n6−8n8, and there are 13−2n6−5n8 such sites. Since binom(l,3)≥3l−8 for integers 0..4, the triple account is ≥16+4n6+16n8. Therefore n6=n8=0 and all 13 four-sites have l=3 or 4 by equality. Each degree-four label has n4,i=3; each of its three four-sites contains three L labels, at least one of its two singleton neighbors in L. This exceeds its total of two such incidences.

For the two squares let the two components be A,B. For the two cliques plus matching let A,B be the cliques. Every label has the same total intersection with A as with B (32 in the first case, 25 in the second). Taking the squared norm proves Σ_A χ_i=Σ_B χ_i exactly.

**The complete bipartite case.** Here n4+3n6+6n8=6. The eight triples supported inside one of the two four-label parts have at least 24 incidences. A four-site contributes at most four, a six-site at most four (it splits 4:2 or 3:3), an eight-site eight. Hence 24≤4n4+4n6+8n8=24−8n6−16n8. All six four-sites must be pure. Each part has exactly three, by the triple lower bounds. Every cross pair contributes exactly one two-site, every same-part pair five two-sites, and there are 17 empty sites. This completely determines the population, not adjacency.

**Application to dimension.** If 14 or 15 chosen native sets have centered real span ≤11 or ≤12 respectively, their indicators admit at least a three-dimensional binary relation subspace (reduce nine times the centered integer matrix mod 2). By the [short-relation theorem](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6), no word can have weight <6 or 7 and distinct six-words intersect in at most two places. Fix a basis of this three-space; each label is a column in F₂³. The eight column multiplicities determine the code up to coordinate permutation, and changing basis permutes the classes by GL(3,2). The independent standard-library script enumerates the nonnegative multiplicities of sum 14 or 15 and tests every pair of six-words. There are exactly **16** and **43** profiles. For 14, each has an eight-word, and 14 of the 16 have at least two six-words. These are not 16 or 43 physical diagrams.

Run `c++ -O3 -std=c++17 eight.cpp -o /tmp/conway-eight && /tmp/conway-eight`, then `python3 -IBu profiles.py 14 15`. Neither check calls a solver or assumes that the candidate shapes occur.

