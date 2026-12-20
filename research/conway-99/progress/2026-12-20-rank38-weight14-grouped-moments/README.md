# The seven-double source: 28 exact exclusions by counted edges

Zhang, Yongxian.

Assume a hypothetical SRG(99,14,1,2) has a true +3 signed field supported on the two seven-vertex islands in the weight-14 boundary lemma (commit 79aaa21348dbb58b38f708a1f0d014240f513e29). This lemma is conditional on that field; it does not assume that every rank-38 graph has one. The seven double sites D use each of seven residual support pairs once on each shore. We start with exactly the earlier 2,732 marked 21-point diagrams (zero-based enumeration; this is not a count of graphs). Within their four edge layers e(D)=0,1,2,3 the input sizes are 166,946,1404,216. Here 0,0,13,15 are excluded, respectively, before imposing rank 38. Thus at most 2,704 remain. The other diagrams pass this test only; none is constructed.

**Populations.** Label the 14 support vertices individually. The rest are the seven individual doubles, single classes S_pn of known multiplicities 1 or 2, and a common zero class Z of size 17. Every site in a class i has the same support incidence C_i and size n_i. Let E_ij be the number of unordered edges between classes; use 2E_ii when counting incidences. For each exterior class i and each support vertex x, its total number of edges into classes containing x is n_i(2−C_ix−|C_i∩N_old(x)|), by common-neighbor counts. Its total degree into classes is n_i(14−|C_i|). The Z-neighbor count of each single is 2+h+b, where h counts its high support labels and b its double neighbors; a zero site's Z-degree is its double degree. These follow by summing over the seven positive and seven negative support labels, or from the preceding boundary lemma. For a double d the Z-degree is 4+deg_D(d).

**Shared exterior footprints.** In addition count each possible full footprint w on the 21 old vertices. Its multiplicity y_w gives the actual common-neighbor totals on old pairs, old degrees, total 78, and the above double-to-zero counts. Edge counts between each individual double and each remaining class must agree with the same multiplicities. A footprint is impossible if it violates an old-old or old-new common-neighbor upper bound. Nonzero single footprints have upper bound 2; when they see any double they have at least three old contacts and upper bound 1. A zero footprint with at least three old contacts likewise has multiplicity at most 1. In a double-occupied single class its two vertices already share both support parents, so no third point can meet both (and in particular the two are not adjacent). The detailed implementation uses compatible-or-weaker upper bounds only.

**Pair cut.** If different classes i,j share exactly two support parents, a third site x outside the support cannot have both a neighbor in i and a neighbor in j. For a target class k and caps a,b on the number of its incidences into i,j respectively, each x in k obeys n_i(x)/a+n_j(x)/b≤1. Here take the class population as cap, improve to 1 for a double-occupied single cell, and use max(1,n_i−1) for the same class. Sum and clear denominators; this is an upper bound, not an equality. When both classes have overlapping support of size at least two, their connecting edges are forbidden. This uses only the two common-neighbor upper bound.

**Certificate.** The checker constructs integer equalities Ax=r and upper inequalities Bx≤s and a box l≤x≤u. For each index the supplied dual contains signed v, nonnegative w. Write c=vA+wB. Actual feasibility requires min_box(c·x)≤v·r+w·s. All 28 certificates instead have strictly positive integer margin min_box(c·x)−v·r−w·s, from 10 to 728. No floating-point arithmetic or optimization package is needed for verification; floating LP statuses for the other diagrams are not proofs.

**Replay.** Put the public boundary files `double14.py` and `double14_emit.cpp` beside these files. Starting with no TSV:
```sh
python3 - <<'PY'
from double14 import classify
D=classify()
open('double14-reps.txt','w').writelines(' '.join(map(str,(*p,n)))+'\n' for p,n in sorted(D.items()))
PY
c++ -std=c++17 -O2 double14_emit.cpp -o double14_emit && ./double14_emit
python3 replay.py
```
The expected input hash, full case counts, each excluded index and the strictly positive margin are checked. Each certificate concerns one marked 21-vertex diagram, not an entire double-pair permutation unless every extension of it is removed.
