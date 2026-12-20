# The independent signed shores are impossible in the pure A4/2164 chart

Zhang, Yongxian.

Continue the [signed 2164 reduction](https://github.com/mxym/math/commit/9da1a55e9b0252d9a9e2f70046317acfe7403a45). In this file e is the edge count on **each six-point far y-shore**, not on the whole far layer. We eliminate e=0 for all three labelled small orientations. Combined with the prior e>=3 obstruction, this leaves e=1,2; the separate mixed-loss branches are unaffected.

In the e=0 case each y-shore is independent and the two shores have exactly a perfect matching between them (Fy=-y+z, with disjoint support). Each of the twelve small old vertices sees the same number of plus and minus sites (C_B^t y=0). Each y-vertex has a specified four-contact word in the large 24, and a small pair assigned so there are exactly two sites of each colour in its six contacts. Repeated small-pair and mixed small/big multiplicities cannot exceed their old two-step capacities. Apply lambda/mu also to pairs inside each proposed shore.

For clarity, use the Gram matrix M=3I-A+4J over F7. The old 39-point Gram S has rank 30. Restricting candidate far columns to the old radical gives boundary currents. With the single pure invisible direction 2164 their global rank is four (the hypothesis of this branch). For a fixed nonsingular old principal block B of size 30, put K_ij=M_ij-d_i[B]^t S[B,B]^-1 d_j[B] and let H_i be the four coordinates of the current, using independent columns of the values on a basis of ker S. Modulo the old nondegenerate space the ambient rank is 8. The 4-dimensional image of the old radical is totally isotropic, so its orthogonal complement equals itself. Consequently for **any partial set** of far candidates, all relations between their H rows pair to zero under K, even when that set itself does not yet span all four currents.

Fix the entire positive shore. The type enumeration yields precisely 37 possible six-word sets. ygramGive.cpp enumerates the assignment of physical small pairs to each chosen word; it prunes by small/mixed capacities and by zero pairing of all current relations in each prefix. In each small orientation every surviving labelled assignment has all four current dimensions. Append a single negative candidate with proposed positive mate m (six possibilities), requiring its two small sites to occur on the plus shore and rejecting a small pair whose known capacity is already exhausted. Its cross column against the plus sites is the computed Schur base column minus e_m; self pairing is the known base diagonal plus 3. The augmented current relations must still pair to zero. None of the 37 negative word sextets can get even one admissible candidate of every word for the same positive assignment; no simultaneous six-site adjacency search is needed.

| Small chart | Complete positive assignments | Of rank 4 | Admissible single negative sites with choice of mate (summed over positives) | Complete negative word groups passing even separately |
|---|---:|---:|---:|---:|
| B13 | 14116 | 14116 | 29680 | 0 |
| B26 | 14874 | 14874 | 31866 | 0 |
| B27 | 15322 | 15322 | 32428 | 0 |

The sum of single-site counts is not a graph count. Complete coverage does not assume any symmetry of the putative 99-graph.

## Reproduction

Python 3, NumPy, and a C++17 compiler; no SAT/LP solver. Inputs from the signed chart and the [24+12 small chart atlas](https://github.com/mxym/math/commit/50a3c4d42c8bccd60476b549a69707bdf83394d0) are included. From this directory:
```sh
g++ -O2 -std=c++17 puretpat.cpp -o types
./types 100000 1 19 21 < global4-2164.in > pat2164.tbl
g++ -O3 -std=c++17 ygramGive.cpp -o positive
g++ -O3 -std=c++17 yglue.cpp -o join
for j in 13 26 27; do
  python3 ygram.py "$j"
  ./positive "ygram-$j.in" 19 0 37 > "positive-$j.txt"
  ./join "ygram-$j.in" "positive-$j.txt"
  OPENBLAS_NUM_THREADS=1 python3 gramIndependent.py "ygram-$j.in" "positive-$j.txt"
done
```

The independent Python route to the last column builds the 10x10 bordered Gram [[K_++,H_+],[H_+^t,0]], of rank 8, for each positive shore. It insists on zero Schur complement in both the old radical and the new diagonal. It does not use the C++ decompositions of a negative site's three equations. Its optional third argument limits the number of positive shores only for testing; use no limit for the full replay.

The primary exact C++ run completed the full enumeration in all three orientations. At publication the independent Python route had matched its first 20 assignments; its separate full replay was still in progress.
