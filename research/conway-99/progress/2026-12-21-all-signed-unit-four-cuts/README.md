# The only four-vertex cuts of signed-unit neutral supports are station neighborhoods

Zhang, Yongxian

In any SRG(99,14,1,2), let f be any nonzero signed-unit neutral field: its values are 0 and ±1 and Af=−4f. Write H for the graph induced on its support. If a four-set K disconnects H, its deletion leaves precisely one isolated vertex and one connected component containing all the other surviving vertices. Thus K is the full neighborhood of that single vertex in H. The two shores can have arbitrary size and can contain edges. There is no rank, symmetry, station eligibility or short-shell hypothesis. This strengthens [four-connectivity](../2026-12-21-opposite-color-four-connectivity.md) and is a necessary structural condition, not a solution of the graph existence question.

Here we give a small all-integer proof with the standard-library script verify.py. Its only surviving tuple, at shore size twelve, is excluded by an odd cycle. There is also a [separate hand proof through size thirteen and for independent shores of every size](../2026-12-21-signed-unit-super-four-cuts.md).

## Reduction to two anticomplete pieces

The adjacency identity gives nonprincipal eigenvalues 3 and −4. In particular the two symmetric matrices
```
                 3I−A+J/9,       A+4I−2J/11
```
are positive semidefinite (both vanish on constants). At every site of H, opposite-color degree minus same-color degree is four. Summing globally gives equal shore sizes r, 1≤r≤49, and summing opposite incidences on both shores shows each has the same number s of internal edges. The total number of edges on H is 4r+4s. Testing both PSD forms on the support indicator gives
```
      max(0,ceil(r(r−22)/11)) ≤ s ≤ floor((2r²−9r)/36).
```

Any monochromatic component of H−K can only be a singleton: each of its sites must see all four roots, which is impossible for two sites by the common-neighbor bound. There can be at most one singleton in total, by the same argument. Since original support degree is at least four, H has more than five vertices (in fact both shores contain at least four). It remains to exclude two components containing both colors. Assume these exist. Among them choose C with adjacency spectral radius at most 3: two anticomplete sets both having spectral radius greater than 3 would give, by subtracting rescaled nonnegative Perron vectors, a zero-sum vector with Rayleigh quotient greater than 3. Put D=H−(K∪C). D contains both colors and may be disconnected or include a singleton. All edges from C or D into the rest of H not in that piece meet K.

After interchanging signs, K has kp≤2 positives and kn=4−kp negatives. Its total number of edges is k, of which tp,tn are within the two root colors. Put q=2(tp+tn)−k, root same-color edges minus opposite-color edges. The script enumerates all 64 root graphs, rejecting only a pair with more common root neighbors than allowed in the ambient graph. Counts (p,n) on C and (P,N) on D are positive, with p+P=r−kp and n+N=r−kn. Write m=p+n, M=P+N and let l,h be the numbers of opposite-color edges within C,D.

## Enumeration of the two opposite-color edge counts

A family of four-sets with pairwise intersection at most two on at most five, six or seven points has at most one, three or seven members, respectively. For six points the missing pairs are disjoint; for seven the missing triples use distinct pairs. If there are fewer than four points, there is no member. Apply this to each color's choices of four neighbors in its piece and K.

Each set of b sites sends at most min(bj,b+2·binom(j,2)−t) contacts to j selected roots spanning t edges. Indeed x contacts cost at most 1+binom(x,2), and the total common-neighbor capacity of the root pairs is 2·binom(j,2)−t. This bounds from below the number of opposite-color edges l,h which must remain in each piece.

For l edges between classes of sizes p,n, the smallest possible sum of binom(d,2) over p integer degrees summing to l is attained by splitting as evenly as possible; denote it by F(p,l). The p vertices witness at most 2·binom(n,2) pairs, and vice versa. Moreover in C the p-by-n cross matrix B has ||B||≤3: its symmetric bipartite adjacency is entrywise bounded by the actual adjacency of C. Applying B and its transpose to the all-one vectors yields 2F(p,l)+l≤9n and 2F(n,l)+l≤9p. The routine edge_options enumerates exactly the edge counts not excluded by these necessary conditions.

## Signed cut sums and projection tests

Let β(W) be internal opposite-color edges minus internal same-color edges, and E(W) all internal edges. Summing opposite-minus-same degree on the roots gives signed cut 16+2q; summing on C∪D then gives β(C)+β(D)=2(m+M)−8−q. In particular the two pieces have in total
```
                    o=l+h−[2(m+M)−8−q] ≥ 0
```
same-color edges. The zero-sum vector M·1_C−m·1_D requires
```
              2[M² E(C)+m² E(D)] ≤ 3mM(m+M).
```
In particular the test holds with l,h replacing E(C),E(D).

For a further necessary principal test, compress 3I−A+J/9 to the four colored piece indicators (C+,C−,D+,D−), without normalizing them. Dropping all actual same-color edges only increases diagonal entries in this compression, so the result is still PSD. Before the rank-one update by t tᵀ/9, with t=(p,n,P,N), it is block diagonal with two-by-two blocks [[3p,−l],[−l,3n]] and [[3P,−h],[−h,3N]]. Their determinants are x=9pn−l² and y=9PN−h², and their update cofactors are u=pn(3(p+n)+2l) and v=PN(3(P+N)+2h). By the norm bound on B we have x≥0. The updated second block and full determinants require 9y+v≥0 and 9xy+uy+vx≥0; these polynomial formulas remain valid at zero determinant. These are the checks in signed_block_minor.

Split the o same-color edges as i on C and o−i on D. Then E(C)=l+i, E(D)=h+o−i, and 2E(C)≤3m. The incident signed root cuts are g0=4m−2β(C), h0=4M−2β(D). Let g,z count *all* edges from C,D to K. Their sum is 4r+4s−E(C)−E(D)−k, at most 56−2k. Each of g−g0 and z−h0 is an even nonnegative integer, twice its same-color edges. The root-pair bound gives g≤m+12−k, z≤M+12−k. Ordinary degree counting also gives g≤14m−2E(C), z≤14M−2E(D).

For every remaining choice, compress both exact PSD matrices at the start onto the unnormalized indicators of (C,D,K) of sizes a=(m,M,4). If B counts internal incidences (diagonal 2E(C),2E(D),2k; off diagonals 0,g,z), the required integer matrices are
```
        27·diag(a)−9B+a aᵀ,       44·diag(a)+11B−2a aᵀ .
```
The routine compressed_projectors tests all seven nonempty principal minors of each symmetric three-by-three matrix. No optimization, floating point or graph generation is used.

## Terminal case

Run `python3 verify.py` (or `python3 verify.py LO HI` for an inclusive range). It scans all sizes 1 through 49. After testing the possible splits and cuts, the only coarse tuple (r,kp,tp,tn,k,p,n,P,N,l,h) is
```
                          (12,2,1,1,2,5,5,5,5,15,15).
```
Here q=2 and o=0, so both blocks have only opposite-color edges. Their indicators' difference attains the upper zero-sum Rayleigh quotient 3, since they have ten sites and fifteen edges apiece. It is therefore a +3 eigenvector, forcing each block to be three-regular. In its 5-by-5 cross matrix each row misses a pair of columns, and the five missed pairs are distinct because identical misses give three common neighbors. Each column is missed twice, so these pairs are the edges of a 5-cycle. Two rows with consecutive missing pairs already have two common negative neighbors inside the block. Every row still needs an opposite neighbor among the two negative roots. Choosing one for each row would therefore properly two-color this odd cycle, which is impossible.

This excludes multiple non-singleton components and completes the proof. A four-set consisting of all neighbors of a degree-four site really does isolate it; the result does not rule out such a site or a candidate graph.

**Independent replay.** The standard-library verifier was run separately on the entire range 1–49, reproducing precisely the displayed tuple. SHA-256 of `verify.py`: `97d9ae2c85f1ddab9e1e6d8ab5225dafce9cd70d9acd6052b4c25b27ebaed808`. The terminal case is excluded analytically above, not represented as an empty checker output.
