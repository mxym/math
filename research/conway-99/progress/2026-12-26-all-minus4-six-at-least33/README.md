# Six independent real minus-four fields require at least 33 vertices

Zhang, Yongxian

In any SRG(99,14,1,2), six independent real −4 eigenvectors cannot share a support of 32 sites. The [unrestricted Hankel bounds](https://github.com/mxym/math/commit/bd1df341a5f7c5cffc498367d474ea1e97b13651) already exclude ≤31 and allow at most two triangles at 32. This proof eliminates the entire 32-site domain. As a byproduct its new common test also gives short alternative proofs of [the four-dimensional 27-site floor](https://github.com/mxym/math/commit/d3c153b6cfb74ad68fc2e8114bb1b3a7ec4b213f) and [the five-dimensional 30-site floor](https://github.com/mxym/math/commit/55c7677524bc62f5bef8b308ecb34d1217e03152) without enumeration of millions of parity blocks. All statements are independent of modular rank, native extension, station price and graph symmetry.

## A simultaneous integer four-walk test

Use B for the n-site induced adjacency, C for the opposite adjacency on b=99−n sites and X for the n-by-b incidence across the cut. Let s=2e=1ᵀB1, d=B1, M=dᵀd, w=dᵀBd and v=||Bd||². On the other shore write subscript b. The known triangle/four-cycle counts, degree sums and squares translate from one shore to the other by the [two-shore formulas](https://github.com/mxym/math/commit/d3c153b6cfb74ad68fc2e8114bb1b3a7ec4b213f). In particular tr B³=6t and tr B⁴=2M−s+8c for internal triangles t and four-cycles c. Start with both-shore full trace and principal Perron resolvent tests of that work, using outward integer bins at scales 1,8,64,2048. What follows couples both shores' actual *walks* as well as their traces.

Put P=I−J/n and B0=PBP on the (n−1)-dimensional zero-sum space. All its eigenvalues lie in [−4,3] by restriction of the full adjacency quadratic form. All truly supported −4 and +3 fields are perpendicular to constants and remain eigenfields after this compression. If the inspected shore supports k genuine independent −4 fields, the opposite supports at least 44−n such fields and 54−n+k genuine +3 fields, as in [the earlier cut argument](https://github.com/mxym/math/commit/55c7677524bc62f5bef8b308ecb34d1217e03152). Write s_j for the four power traces of nB0. Directly expanding the rank-one subtraction gives
```
s_1=−s
s_2=n²s−2nM+s²
s_3=6n³t−3n²w+3nsM−s³
s_4=n⁴(2M−s+8c)−4n³v+4n²sw+2n²M²−4ns²M+s⁴.
```
Subtract the specified roots −4n and 3n to give residual moments S_j, j=0…4. The residual monomial Gram (S_{i+j})_{i,j=0,1,2} is positive semidefinite. The same holds for the 2-by-2 monomial Grams weighted by the polynomials 3n−x, 4n+x, and (3n−x)(4n+x). For fixed w these give exact linear interval bounds on S_4, hence v. The code uses the Schur-complement form of the 3-by-3 condition and outward integer divisions; singular denominators are safely relaxed.

There is another restriction unrelated to trace rounding. For z=d−(s/n)1 let V=M−s²/n, α=w−2sM/n+s³/n² and β=v−2sw/n+s²M/n². These are ||z||², zᵀBz, and ||Bz||². Since z⊥1 and 1ᵀBz=V, the spectrum of B0 gives
```
−4V≤α≤3V;
V²/n+α²/V ≤ β ≤ V²/n+12V−α     (V>0).
```
Use the elementary Cauchy lower bound and the nonnegative polynomial (3−x)(x+4) for the upper. The first bound provides a short *complete* scan of w (w is even).

Most importantly, w_b and v_b cannot be chosen independently of w,v. Block expansion of A²+A−12I=2J gives BX+XC=2J−X and XXᵀ=12I−B−B²+2J. Write p=2n−14, q=2b−14. Since X d_b=q1−13d+Bd and Xᵀd=p1−13d_b+Cd_b, comparing dᵀX d_b and then ||Xᵀd||² yields
```
w_b=w+qs−p s_b+13(M_b−M),
v+v_b=12M−w+2s²−p²b−169M_b+26w_b+26p s_b−2pM_b.
```
Thus for every w there is a single compatible w_b. Intersect the two integer intervals for v and the required v_b. Retain the true parity v≡M modulo two (a sum of integer squares is congruent to its sum).

## The parity cut is a sum of actual two-edge paths

In any induced site graph B, let R consist of its **nonadjacent** pairs with exactly one common B-neighbor. Each such pair has a unique two-edge path inside B. Then the cut between vertices of odd and even B-degree is the symmetric difference over F₂ of these |R| length-two paths. In particular its size is at most 2|R|.

To see this, put D=diag(deg mod 2), and let T be precisely the B-edges belonging to an internal triangle. B²=D+T+R over F₂, because a B-edge has at most one common neighbor and a nonedge at most two. On an edge xy, the commutator of B and T vanishes: either xy has no common neighbor or its unique tip contributes both other edges of the same triangle, cancelling. The commutator of B with D has value deg(x)+deg(y) on this edge. Finally each R-pair contributes exactly its two unique-path edges to the edge restriction of BR+RB. This proves the identity for all triangle counts.

There are r=(M−s)/2−3t−4c such pairs: subtract the three wedges on each triangle and the four wedges on each four-cycle. A vertex of degree d_i is itself center for at least binom(d_i,2)−t_i−(n−1−d_i) of them, where t_i counts the triangles through i. Indeed among its neighbor pairs only the t_i adjacent ones are not nonedges, and any with a second common neighbor use **different** remote sites (a remote site has at most two common neighbors with the center). This yields the inexpensive necessary bound
```
r ≥ Σ_i max(0,binom(d_i+1,2)−n+1) −3t .
```

For each admissible (s,M,t,c) enumerate every integer degree histogram from 0 to 14. For efficiency write d_i=6+u_i; sum u_i and sum u_i(u_i−1) are fixed; only u=0,1 have zero second cost, so after the other small multiplicities are chosen those two are determined uniquely. Let the two parity classes have sizes o,b'=n−o, degree sums s_o,s_e and cut size k₀. For each integer k₀≤2r their inner edge counts are (s_o−k₀)/2,(s_e−k₀)/2. Impose simple graph bounds and Mantel plus t (one may remove at most one edge per original triangle). If both classes exist the cut must be nonempty: B is connected, since the support is of minimal prospective size, every active connected component has a −4 eigenvector and hence a Perron root ≥4, and at most one eigenvalue of B can exceed three. The full quadratic forms 3I−B+J/9 and 4I+B−2J/11 are positive semidefinite even before taking the centered subspace. Test their two-by-two compressions to the two class indicators. For example the first scaled matrix has diagonals 27o+o²−9(s_o−k₀), 27b'+b'²−9(s_e−k₀) and entry ob'−9k₀. The second is from the full least projection 4I+A−2J/11=7P_(+3). All steps are necessary conditions on one actual induced graph, not independent trial graph models.

## All surviving possibilities

| dimension and size | internal triangles | old two-shore/Perron rows | after both-walk test | after degree/cut test |
|---|---:|---:|---:|---:|
|4 on 26|0|19|2|0|
|4 on 26|1|0|0|0|
|5 on 29|0|5|1|0|
|6 on 32|0|76|33|1|
|6 on 32|1|19|5|0|
|6 on 32|2|2|0|0|

For 26 and 29 use the previously established maximum triangle counts of one and zero, respectively, from the Hankel theorem. The only 32-site row is e=102,M=1324,c=138,r=8 with eight vertices of degree five, four of degree six, and twenty of degree seven. The parity cut has exactly 16 edges. The four even sites have total degree 24, hence induce exactly four edges; as the graph is triangle-free they form a four-cycle. Each outside vertex can touch at most one of them. Touching consecutive corners gives a triangle; opposite corners already have their two common neighbors inside the cycle. Thus all 16 cut edges have distinct odd endpoints.

Equality k₀=2r in the symmetric-difference inequality means that every unique path of an R-pair consists of two cut edges without repeats. No path is centered outside the four even sites, since that would require an outside common neighbor of two of them. All eight R-pairs therefore join the sixteen **distinct** odd endpoints in a matching. There are no triangles, so over F₂ the matrix B²=D+R has eight nilpotent two-by-two blocks I+swap, four zero-degree-parity singleton blocks, and twelve degree-parity-one singleton blocks equal to I. Since B commutes with B², a block from any identity singleton to the nilpotent part is zero (its intertwining equation iterated twice proves it). The same holds to the four zero singletons. The twelve vertices in the I part are disconnected from all other sites, a contradiction.

Accordingly every six-dimensional real −4 family is supported on **at least 33** vertices; no existence at 33 is asserted. On the selected N412 face this means, e.g., that the [physical price 212, radial price 170, at-most-32-site case](https://github.com/mxym/math/commit/33b34b6a09ec2ba053653aa906b2e8046defbf6f) has at most five real defect modes. This is not an exclusion of the whole 212 price.

Run `python3 -I -B verify.py` (standard library only).
Independent cold replay produced exactly the six table rows, including 32-site triangle-zero 76→33→1, triangle-one 19→5→0, triangle-two 2→0. Earlier support floors also replayed as zero. Exit status 0.
