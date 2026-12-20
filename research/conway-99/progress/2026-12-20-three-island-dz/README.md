# Three seven-islands, three D-edges: 54 of 307 precharts remain

Research: Zhang, Yongxian.

This conditional obstruction is for the uniform-uniform-uniform realization of an A2 pair of actual +3 eigenfields in a hypothetical SRG(99,14,1,2). It does not prove that this triple occurs, or exclude every triple. On each seven-island, 0 is the high, 1,2,3,4 are mids and 5,6 are lows. The internal edges are 01,02,03,04,12,34,56,15,35,26,46. Only the three highs are adjacent across islands; they form a triangle. Each outside vertex touches the same number of sites in each island: zero for 11 Z vertices, one for 60 S vertices, two for 7 D vertices. On each island the seven D contacts are the distinct pairs 14,15,23,26,35,46,56.

Write a_d=deg_D(d), c_z=deg_D(z), b_s=deg_D(s), and e the number of internal D-edges. For an island B set u=(A-3I)1_B. It is 1 on the three highs and the 60 S, 2 on D, zero otherwise. From A²+A-12I=2J, Au=14·1-4u. Counting neighbors by these weights yields deg_Z(d)=2+a_d and deg_Z(z)=c_z; the latter uses that Z has no island neighbors. Thus Σ_Z c=14+2e. Every mid occurs on two D contacts and every low on three, giving, by counting common neighbors of all pairs in D,
Σ_Z binom(c_z,2)+Σ_S binom(b_s,2)=12-e-Σ_D binom(a_d,2). Indeed the 21 unordered D pairs have 42−e common neighbors counted with multiplicity, and the three islands supply 30 of them.

Suppose e=3. Then Σ c=20, and the left side is ≥20−11=9. The right side is ≤9. Thus D is a matching of three edges and one isolate, there are two Z with c=1 and nine with c=2, and every S meets at most one D. For fixed d let k_d count its six island neighbors that are lows. Sum over its six other D partners of their residual common-neighbor counts after deleting the islands and D. The six common-neighbor totals sum to 12−a_d, the islands contribute 6+k_d (one other D per mid and two per low), and D contributes zero since D is a matching. There remain exactly 6−a_d−k_d double-contact Z adjacent to d. Its other Z neighbors, necessarily single-contact, therefore number
`2+a_d−(6−a_d−k_d)=2a_d+k_d−4`.
In particular each matching endpoint must touch at least two lows and its isolate at least four.

In the finite labelled-convention prechart file from the complete island-contact generator, 307 rows have e=3; 27 are not matchings; 226 of the 280 remaining have a negative single-contact count. For the 54 remaining, 22 put both one-contact Z at the same D; 32 put them at distinct D. These are prechart counts, not full graph counts. For each of the 54, a check also found at least one graph on the eleven Z of the specified degrees with all known common-neighbor upper bounds on the 39 vertices holding. This is a relaxation, not a full extension.

## Replay

From this directory, with standard C++17 and Python 3.10+:

    g++ -O3 -std=c++17 uniform28.cpp -o uniform28
    ./uniform28 > generator.log
    python3 endpoint.py double14-A2uni28.tsv
    g++ -O3 -std=c++17 three_dz.cpp -o dz
    ./dz < double14-A2uni28.tsv

Last stderr: 307 280 54 54 nodes=502. The last stage assigns each double-contact Z its compulsory D pair (known pair deficit); assigns the two singleton Z the remaining D degrees, then builds the Z graph by filling the degree of the lowest unfinished vertex. Each added edge checks all affected pair capacities. For each of the 54 it stops after one feasible Z graph; no isomorphism-type count or nonexistence is inferred from those witnesses. Source of the base enumeration: the collaborating uniform three-island census, bundled here for replay.
