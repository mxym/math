# Station rank 40: a family of 29 Fano axes is impossible

Zhang, Yongxian

Every palette at station rank 40 has at most **28** genuine unoriented Fano axes. Select exactly 29, and use the [physical angle bounds, finite coordinates and spectral inequality](../2027-01-02-rank40-fano-twenty-nine/). Call the absolute-four graph the strong graph and let e be its edge count. It is triangle-free, has maximum degree five and satisfies
~~~
2e ≥ F²/3−5F.
~~~
At 29 its even directed edge count is at least 136. Thus the deficit from degree five sums to at most 9. At least 20 vertices have degree five; at most 9 other vertices have total degree at most 36. If every five-vertex had at most three five-neighbors, the number of edges from the five-vertices to the others would be at least 40, impossible. Choose a center and four of its neighbors accordingly. This also works with exactly five five-neighbors, since any four may be used.

Normalize the center residue to e=(1,0,0,0). Its entire five-star is one of the eleven affine representatives in the preceding proof. All actual square labels have already been projected out there: these eleven are necessary possibilities, not guaranteed physical stars. For each representative try every choice of four of its five arms. For each of those arms enumerate its entire five-star. To do this also at a noncanonical arm f, pick an isotropic w with B(w,f)=1, then two orthogonal norm-one vectors s,t orthogonal to f,w; the perpendicular plane has form diag(1,1). The 49 possible four-neighbors, normalized to product +4, are
~~~
−(a²+b²)f + 4w + as + bt,   a,b in F₇.
~~~
The program checks that these residues represent exactly the 49 neighbors computed independently from the 150-vector matrix. It expands the eleven chart representatives through translations and all sixteen orthogonal linear actions of the anisotropic plane (in complex notation z→uz or u·conjugate(z), norm(u)=1). This gives exactly 5,096 different five-sets per center before conditioning on already known points. In particular the diagram is not assumed to have an automorphism interchanging arms.

Keep a required set S and a possible set P of residues. One direction can supply at most one point; neighbors of any already-complete center must be in its recorded star. Reject an induced strong triangle or excess strong degree; no possible residue can see both endpoints of an already required strong edge. Test every five-star containing all of its preselected neighbors and lying in the pool; close the star by removing the other four-neighbors. Branching order only chooses the next arm with the fewest star choices, never a single preferred choice. Reject if the pool cannot supply 29 distinct directions.

After all four additional stars are closed, branch include/exclude on the remaining residues. If 29 distinct directions remain, a unique option in any unchosen direction is forced. Upper-bound the final directed strong-edge count by summing min(5,available strong neighbors) on all selected points plus the largest requisite number of such maxima on different remaining directions. The code even allows separate possible neighbors from a single direction in this degree estimate, a conservative relaxation. It checks the even lower bound 136 and exact actual degrees and triangle-freeness when the selection is complete. The exhaustive integer run reports no surviving family.

Run `python3 -IBu verify.py` with the cited sibling directory (or pass its path). Python standard library only. The eleven charts are regenerated from the pinned previous source, not accepted from the final counts. The full search profile is checked for every initial rooted type.
