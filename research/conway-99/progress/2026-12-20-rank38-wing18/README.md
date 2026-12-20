# An 18-site triangle-wing inventory and a rank-38 determinant obstruction

Zhang, Yongxian · 2026-12-20

Research progress. No existence or nonexistence conclusion for the 99-graph follows from these tests.

Let T be any triangle in a putative SRG(99,14,1,2), with three wing shores W_i (twelve sites each) and 60 remote sites R. Each wing site sees its own center, one mate in its shore and one neighbor in each other shore: the same-shore assertion is the link matching; for each other triangle center, its two common neighbors with the site include the site's own center, leaving exactly one in the other shore. Edges between each distinct pair of shores are therefore perfect matchings. The three centers see no sites of R. For a connected component C with 2a sites on each shore (equal by matchings; even by the mates), put z=a·1_T+1_C. Its total is 9a. For M=3I−A+J/9 the coordinates of Mz at all centers and wings are zero, so z'Mz=0; since M is positive semidefinite, Mz=0. Every remote site consequently has a neighbors in C. Each C site has ten remote neighbors.

We use [the rank-38 original-field theorem](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-rank38-original-fano/README.md) only for its corollary that each cubic wing component is 3-edge-connected and the [square discriminant lemma](../2026-12-20-rank38-fano-stars/README.md#setup); we do not assume that a Fano field exists.

## Enumerating one 18-site component
On three shores of six, label sites 0..5 so the first and second intershore matchings are identity. The last is a permutation p (the edge from shore 2, label i, to shore 0, label p(i)); each shore carries a fixed-point-free involution (A,B,C). This gives 15^3·720=2,430,000 exact normalized inputs. Quotient by simultaneous S_6 conjugation, the shore cycle (A,B,C,p)↦(B,C,p⁻¹Ap,p), and reversal (A,B,C,p)↦(A,pCp⁻¹,pBp⁻¹,p⁻¹). These are the full remaining label changes: for fixed shore order, the two identity matchings force all three relabelings equal, and the cycle/reversal generate every shore permutation. No symmetry of the global graph is assumed.

Keep connected components whose site pairs already have at most 2−A_ij common neighbors among the eighteen sites and the centers (include one center when the shores agree). This leaves 563 orbits, total normalized labeled size 1,544,280. Rank 38 excludes the 77 classes disconnected by deleting at most two edges. For the 486 others, put d=nullity_F7(3I−A_C)−1. Numbers at d=0,1,2,3 are 385,86,14,1, respectively. The unique d=3 class H has code (0,4,2,477) in lexicographic fixed-point-free involution/permutation order.

## All 255 centered projective modes necessarily appear outside
Normalize a harmonic w over F_7 by sum w=0 (18 invertible); this removes constants. Each shore sum is zero too, since summing the harmonic equation over a shore gives three times its sum equal to the total. Extend w by zero off C. Its pairing under M with every center and wing vanishes. Pairings with the 60 remote sites are the negatives of the sums over their triples on C. The following computation proves the map from centered harmonic modes to these 60 coordinates is injective on every eligible C, without assuming a placement of the remote sites.

For distinct i,j in C, their required number of common neighbors among the 60 is
D_ij = 2−A_ij−[same shore]−(A_C²)_ij.
No other wing component sees either point. Set D_ii=0. For fixed i, the multiset of other sites in its ten remote triples has multiplicities D_ij and size 20. If all triple sums were zero modulo seven, the multiset of their residues would be pairable into sums −w_i. Thus every residue k and −w_i−k distinct from it must have equal frequencies; the unique fixed residue must have even frequency. For every one of 86+14·8+57=255 projective directions, export.py produces a violating (i,k,l,count_k,count_l). This is a necessary condition only, used solely to reject zero export. It does not assume all combinatorially legal triples are realized.

## Eliminating 226 ordinary partner types
Let the entire 36-wing be H plus a d=0 eighteen-site component U. Form the 39-by-39 principal block G of M modulo seven on T and both components. Direct symmetric elimination gives rank32 for every one of the 385 partners and all six relative identifications of shores. The three centered modes on H lie in rad G; their pairings with the remaining sites are independent by the previous result. Thus after splitting a nonsingular 32-dimensional part, one must append three hyperbolic pairs. More explicitly, choose three exterior combinations whose pairings with the three modes form a nonsingular 3-by-3 matrix D. Orthogonalize against the 32 old directions. The new six-dimensional block has determinant (−1)^3 det(D)^2 regardless of the lower-right block. It fills the rank-38 ambient nonsingular quotient. Since −1 is nonsquare in F_7 and the ambient determinant is square, det_nonsing G must be nonsquare.

For the displayed coordinate ordering, the determinant residues 1..6 occur 79,80,40,67,57,62 times, respectively; only the square class matters. In every case det.py checks that the square class is unchanged under each of the six relative permutations, type by type (not just equal totals). Hence 226 of these 385 entire partner-type branches are excluded. The other 159 are not asserted to extend.

## Replay
Use GNU-compatible C++17, Python 3 and NumPy. In one directory run:
```sh
g++ -std=c++17 -O3 inventory.cpp -o inventory
./inventory > inventory.tsv
python3 export.py > exports.txt
python3 det.py
sha256sum inventory.tsv exports.txt
```
Expected SHA-256: inventory.tsv = 61cc7dace5d4702fbc5ac957bc53e4dc25ffcc0e2b9b6d2cccc5cfb17cf423ca; exports.txt = 04e7c26ce086dda1e1e18949e509e075fdff9f3660f25ed973b98341c66edbec. Column layout of the inventory: three involution indices, p index, orbit size, minimum-edge-cut category (2 means at most 2; 3 means at least 3), d, fixed points of p, and the 18 neighbor bit masks in hexadecimal.