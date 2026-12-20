# Six positive and six negative far sites for weighted old fields

Zhang, Yongxian.

Same singly mixed A4+12 three-edge-connected triangle-shell assumptions and 612-orbit indexing as the [four/five-per-shore exclusions](https://github.com/mxym/math/commit/09e2a7db8a35153dfd2f0d62a2c93c4f18c16cab). This is not the unit-field six-site procedure: the 39 old sites may take arbitrary integer values. Only the rows in results.md are claimed. No solver dependency or saved large set list is necessary.

The supplied source z on the 36 wing sites, extended by zeros, has sum zero. The script checks that h=(3I−A)z/7 is integral on every admissible six-contact far word, as well as on the 39 old sites. Ah=−4h, ||h||²=zᵀ(3I−A)z/7, sum_far h=−10 sum z/7=0. The computed remote norm is 12 and every possible word has h in {0,±1}; thus there are exactly six far sites of either sign. For each station the signed contact count is d=−(4I+G)h_old, G the induced old graph. Each far site touches six old stations and has eight far neighbours.

Choose one shore P of six words, sign s, using the included incidence enumerator. Its load fixes the entire other six-site contact vector t=load(P)−s d. The projection of each selected word is exact, not truncated. For a member i of P, hypothesize all admissible internal edges, and let r_i be its required number of cross-shore neighbours, i.e. 4+sum(s h) on its six old contacts plus its internal P degree. Let b_ia=2−[a is a contact of i]−(W c_i)_a be the number of far neighbours of i touching old station a; let c_i be its old contact vector. Write e,e' for the far internal counts on the two shores. Besides 0≤r_i≤6 and r_i+deg_P(i)≤8, the finite checks use:
- 2(e'−e)=s h_nearᵀ(load(P)+t), from summing the exact signed degrees;
- for stations a,b, t_a+t_b≤6+Q_ab−#(P containing both);
- for i,j in P, r_i+r_j≤6+2−[i~j]−<c_i,c_j>−# common neighbours in P;
- r_i+t_a≤6+b_ia−# of already adjacent P sites touching a.

The last three follow by intersecting two subsets of the six opposite sites and subtracting common neighbours already accounted for. Reject a negative residual common-neighbour capacity even if its two lower bounds vanish.

For every remaining positive graph, choose opposite sites one at a time against the fixed 36-vector t. Select a still-required station and fix the first available chosen word on it; this is exhaustive without ordering or graph-symmetry assumptions. At each choice branch over **all** 0/1 adjacency masks to earlier vertices, enforcing partial signed degrees and available slots, and the remaining total e'. The final test checks all selected-site pairs and all selected-site/old-station common-neighbour bounds.

Rank is checked incrementally without presuming that either six-site shore spans all four currents: eliminate the nonsingular rank-30 old part, as in the linked package. On each set, any two relations of the old radical currents must pair to zero under the Schur residual because the true current rank four already exhausts full rank 38. A newly dependent row gives one relation to pair against all previous relations and itself. A restriction used on a partial set is only necessary; a rejection of every complete branch is conclusive for the specified chart.

### Reproduce

Linux/C++17 compiler with GNU headers; Python 3/NumPy. Run in a scratch copy of this folder:
```sh
set -eu
g++ -O3 -std=c++17 signed_shores.cpp -o shores
g++ -O3 -std=c++17 join_six_weighted.cpp -o join6
j=13; f=575; p=$j-$f; s=1
OPENBLAS_NUM_THREADS=1 python3 mixedGram.py "$j" "$f" "mixed$p.in"
OPENBLAS_NUM_THREADS=1 python3 fields.py "$j" "$f"
./shores "msf$p.in" "$s" 6 0 | ./join6 "mixed$p.in" "msf$p.in" - "$s"
```
The first program reports the full number of source sets on stderr; it must equal the number read by join6. After KS6 the counters are sets tested, sets passing initial load caps, first-shore graphs entering the opposite-shore search, complete current-compatible leaves, and physically surviving leaves. Both of the last counters are zero in the row reported here. Do not use optional index intervals or jury-rig a stopping budget for a full-coverage claim.
