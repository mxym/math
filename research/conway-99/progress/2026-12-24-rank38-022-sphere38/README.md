# At most 38 distinct 018-splitting residues on every actual 022

Zhang, Yongxian. At rank 38 with the raw 016 and 026 shelves absent let \(E_7=\sum_q n_q\) count actual 018 splittings on the actual unoriented 022 axes. For a fixed split at a fixed \(q\), there are at most **8 distinct projective neighbor classes of real absolute product \(7/2\)**, if one half is chosen from each class. The half-splits here have squared length \(25/2\), not 18. Together with the [rooted three-point price](https://github.com/mxym/math/commit/109e7281c2c4e5248826c5cd1b3ce5fd87383c33), the joint-extension argument below precludes 39 distinct classes on a true axis and gives \(E_7^2\le38L_{022}(E_7+4U_0)\). These are necessary conditions, not a solution of the graph problem.

Write \(W_{18,22,32}\) for the sum over all actual \(q\) of the number of unordered physical pairs of splittings with absolute half-product \(7/2\). Their two other axes have square \(25\pm7\), explaining the label. The corresponding global inequality is
\[
 2W_{18,22,32}\le8(E_7+4U_0).
\]
Indeed the relevant actual absolute product depends only on the pair of different residue classes. On a fixed \(q\), assign mass \(m_i\) to class \(i\); on each geometric edge, \(2m_i m_j\le m_i^2+m_j^2\). The ordinary degree bound gives cost at most 8 times \(\sum m_i^2\). Summing these squares gives \(E_7+4U_0\); no \(U_1\) is charged.

**Angular stars.** In the notation of the preceding chart, fix an actual center \(x\) and orient the desired neighbors to have doubled real product \(d=7\) or \(5\) with it. Their normalized finite vectors are \((v,t)\) with \(t=0\) or \(3\) respectively, \(v^2=1-t^2\) in the finite four-space. Each chart has 336 oriented vectors. When \(t=0\) an antipodal pair cannot both occur in this *distinct-class* test. Let \(h=v_i\cdot v_j+t^2\bmod7\). The true doubled product is determined even at \(h=0\):

| \(t\) | \(h=0\) | \(h=1\) | \(h=6\) | \(h=3\) | \(h=4\) |
|---|---:|---:|---:|---:|---:|
| 0 | -7 | forbidden | 3 | 5 | -5 |
| 3 | 7 | -3 | 3 | 5 | -5 |

At \(t=0\) a positive 7 would violate the no-A3 theorem, and \(-3\) at \(h=1\) would give the forbidden negative \((7,7,3)\) triangle. At \(t=3,h=0\) a negative 7 would give the forbidden negative \((7,5,5)\) triangle. The products \(h=2,5\) are always impossible.

For four distinct halves, every signed sum is an actual integral neutral field; its squared length is \(50+\sum_{i<j}\epsilon_i\epsilon_j s_{ij}\ge8\). Thus a value less than 14 or equal to 16 or 26 is impossible. More generally for \(k\) selected neighbors and \(-4\le b\le4\), use \(b w_x+\sum\epsilon_i w_i\), adding \(q/2\) if \(k+b\) is odd. This is always a physical neutral field: an even sum of halves lies in the field lattice since \(q/2+w_i\) and \(q\) do. Its doubled squared norm is
\[
 25k+25b^2+2d b\sum_i\epsilon_i+
 2\sum_{i<j}s_{ij}\epsilon_i\epsilon_j+11((k+b)\bmod2).
\]
The program tests \(2\le k\le7\), discarding nonzero norms below 14 and norms 16,26. Zero is allowed. More coefficients need not be checked for this necessary bound.

**Enumeration.** In star.py the independent-color clique bound prunes only when no extension can exceed the best relaxed size. The real small-norm tests are checked against each newly formed support. Witt extension applies to ordered pairs of \(v\)'s given the signed finite product **and whether or not the pair is linearly dependent**. In the \(t=0\) distinct-class case both collinear possibilities are unavailable. In the \(t=3\) case \(v'=-v\) gives a separate actual pair orbit; it is included. The four root-pair cases at \(d=7\) have maximum 8 in the relaxation. This is the only star bound needed by the 38-class proof. These are relaxation maxima, not examples of actual graph layouts.

**Aggregating the mixed directions at the same center.** Call a selected representative perpendicular if its normalized finite product with \(x\) is 0; otherwise it is mixed (type 1 or 3). Fix \(k=3\) or \(4\) of the perpendicular representatives. Enumerate all of their labeled residues, rooting at each of the four admissible first pair orbits on the 336-point four-space sphere and applying the proved real sign and short-field filters. The four root counts are \(72,110,104,119\) at three and \(1236,2751,2481,3073\) at four, i.e. **405 and 9,541 labeled rooted possibilities**. The different rootings need not give inequivalent layouts; coverage is what is used.

For a mixed candidate \(u=(v,t)\), retain it only if, for each fixed pair of perpendicular representatives \(i,j\), there exist signs on its two real products with those representatives making \(x,i,j,u\) satisfy the triangle and four-site tests above. The existential sign choices may differ from pair to pair, so this is a relaxation. On all retained mixed points join \(u,u'\) when there is an admissible real product between them completing the three-point test with \(x\). Every genuine mixed subset is a clique. The bit-set coloring and exact clique search in mixed.py find **no 35-clique at any of the 405 three-root cores and no 30-clique at any of the 9,541 four-root cores**. Candidate removal and the coloring upper bound are purely necessary tests; no complete ambient graph extension is assumed or sought by this search.

Now suppose 39 different actual classes have been selected. If \(x\) has at least four perpendicular neighbors, choose any four. The total is at most the center \(1\), all perpendicular neighbors \(8\), and at most \(29\) mixed, namely \(\le38\). If \(x\) has exactly three perpendicular neighbors, its total is at most \(1+3+34=38\). Thus **every** center of this fixed selection of 39 must have at most two perpendicular neighbors.

**Final rooted probability certificate.** Use the [56 signed three-point variables](https://github.com/mxym/math/commit/109e7281c2c4e5248826c5cd1b3ce5fd87383c33), with 38 neighbors per root and 37 others per incident neighbor. Add the newly proved \(d_0\le2\) at population 39. The second used geometric line is the [true generator budget](https://github.com/mxym/math/commit/db4daa3ef36e3a2ef2b99200aafed2302cb584b3): among the \(t=1\) neighbors \(x+v\), a fixed \(v\) lies on two generator planes, each containing at most eight genuine splits including the center and this neighbor. Nine points there would give a squared sum \(9/2<22/4\) from their common off-diagonal product \(-3/2\), although the 22 anchor sites have half-odd coordinates in a sum of nine. Ordered pairs with \(v_i\cdot v_j=0\) are therefore at most \(12d_1\) when parallel \(v_i,v_j\) count twice (both planes). The 39-point checker combines these two rows with eight nonnegative physical squares and 31 exact equalities. Its exact upper price is less than \(-999999900\). The conclusion with multiplicities is by the same native-cluster Cauchy count as in the preceding sphere-price theorem.

Reproduce without packages:

    python -I star.py 7
    python -I mixed.py 3
    python -I mixed.py 4
    python -I verify.py
