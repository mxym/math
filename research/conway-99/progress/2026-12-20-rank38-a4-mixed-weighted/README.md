# Mixed harmonic loss with weighted old sites and four/five far sites per sign

Zhang, Yongxian.

**Scope.** Rank 38 over F7, the three-edge-connected A4 component on 24 wing stations, the indicated one-dimensional 12-station component/relative colour, and one specified *mixed* invisible-current line. Mixed-loss indexing and the old 39-station kernel are as in [the single mixed chart atlas](https://github.com/mxym/math/commit/ade5851ee74f3e34525d3fb0c3f4d095e4396dc5). The physical six-word generator is included, not a saved list of purported surviving graphs. See results.md for the closed rows. Entries in weighted-z.json outside that list are candidate test inputs only.

## What is measured

For full adjacency A let z be the listed integer assignment on the 36 wing stations, extended by zero on the three roots and on the 60 far sites. The reader reconstructs G=A[39], the six-station contacts of each admissible far word, and the residual pair capacities. For each chart it checks, on the *entire* candidate bank, that
```
sum(z)=0,  h=(3I-A)z/7 is integral,  and  h_far takes only 0,+1,-1.
```
From A²=12I−A+2J, Ah=−4h and ||h||²=zᵀ(3I−A)z/7. Every wing station has ten far neighbours. Thus the sum of the far entries is zero and their number at each nonzero sign is k=(||h||²−||h_old||²)/2. Unlike a field with unit entries on the whole graph, h_old may contain ±2, ±3, and ±4. We use neither an equality of the two internal edge counts nor the unit-field wedge bound.

Set d=−(G+4I)h_old on the 36 wing stations; its entries on the three triangle vertices (which see no far sites) are checked to vanish. If P and N are the positive and negative far words, their 36 contact-count vectors satisfy load(P)−load(N)=d. Classify either k-set by the common vector u=load(P)−d_+=load(N)−d_−. The number of units of u is fixed by d; it is at most ten in these replays, so that its sorted base-37 encoding fits exactly in uint64. Distinct far vertices cannot use the same word because it would give six common neighbours. Distinct chosen words share at most two contacts; every physical pair of old stations has its prescribed full far common-neighbour capacity. Enumeration chooses one currently obligatory station and fixes the first chosen available word on it; if no station is obligatory it branches by the usual increasing choice of words. This visits each allowed set without relying on its labels.

For each signed far site i of sign s_i let δ_i=4+s_i sum(h_old on its six contacts). Since a far zero contributes nothing, its **opposite** far degree must equal its **same** far degree plus δ_i, both among the selected 2k sites. No use is made of an external-neighbour guess. Thus, writing e_P,e_N for the two internal far-edge counts, in each contact class
```
2(e_N−e_P)=sum_P δ_i−sum_N δ_i = h_nearᵀ (|d|+2u).
```
The code explores every e_P with admissible e_N; it does not quietly assume their difference vanishes.

## Exact mod-seven/physical rejection

Write T for old-to-new currents on the old radical, and K for the Schur residual of the new Gram matrix after eliminating the invertible 30-dimensional old block of M=3I−A+4J. The single-loss branch has full current rank four, so that the old rank plus two times the current rank exhausts 38. Hence any two relations of T must pair to zero under K, on **any subset** of physical words. (A completion with this kernel condition would still not be a proof of existence.) The ordinary SRG common-neighbour bound used throughout is |N(i)∩N(j)|+[i~j]≤2 for distinct sites.

The optimized join retains single-shore internal edge patterns permitted by these conditions. For each matching positive/negative contact class, if four positive currents are independent, fix their internal Gram first. Each negative station tries its full sixteen possible neighbour masks on the four basis stations, retaining its norm and, when k=5, its pairing to the remaining positive current relation. Pairings between two negative relations then uniquely give their mutual adjacency, allowed only when it is 0/1 and passes the physical bounds. Finally verify **all** signed degrees and old-new/new-new common-neighbour bounds. If the positive current rank is below four, no division by a singular basis is performed: row-reduce the bilinear kernel conditions and signed degree equations in the admissible unknown adjacency bits and exhaust all free 0/1 choices. Options for checking neutral sites are implemented but not needed for the three closures in results.md. The separate B27/f864 run bypasses the single-shore current tests and the four-station anchor entirely.

## Reproduce

Requires Python 3 with NumPy, and a GNU-compatible C++17 compiler. Keep assertions enabled. Use a temporary build/work directory, or run from a disposable copy here. No solver service or large binary is used.
```sh
set -eu
g++ -O3 -std=c++17 signed_shores.cpp -o shores
g++ -O3 -std=c++17 -DKS=4 signed_join.cpp -o join4
g++ -O3 -std=c++17 -DKS=5 signed_join.cpp -o join5
g++ -O3 -std=c++17 -DKS=4 direct_edges.cpp -o direct4
for row in '27 864 4' '13 675 5' '27 1247 5'; do
  set -- $row; j=$1; f=$2; k=$3; p=$j-$f
  OPENBLAS_NUM_THREADS=1 python3 mixedGram.py "$j" "$f" "mixed$p.in"
  OPENBLAS_NUM_THREADS=1 python3 fields.py "$j" "$f"
  ./shores "msf$p.in" 1 "$k" 0 > "plus$p"
  ./shores "msf$p.in" -1 "$k" 0 > "minus$p"
  "./join$k" "mixed$p.in" "msf$p.in" "plus$p" "minus$p" 0
  if [ "$k" -eq 4 ]; then ./direct4 "mixed$p.in" "msf$p.in" "plus$p" "minus$p" 0; fi
done
```
Budget 0 disables truncation. The historical output labels 'pos5' and 'masksets' mean the processed positive-set and surviving candidate-mask counts, not that a four-site row has five vertices. Positive and negative sets are distinguished; none of these statistics counts graph isomorphism classes.
