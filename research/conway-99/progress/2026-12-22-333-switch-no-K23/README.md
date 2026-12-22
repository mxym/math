# Actual 333 triangle switches have no K₂,₃

**Zhang, Yongxian.** This holds in every hypothetical SRG(99,14,1,2), irrespective of rank, absent markings or scalar branch.

Let A be adjacency, d_x=(3Id−A)e_x, and D_X=(3Id−A)1_X. A 333 carrier is a 33-set with degrees 2 internally and 6 from outside. Join C,D when D is obtained by switching one triangle component L of C: D=1−C+D_L (indicators used throughout). For x on L, D_L(x)=1; on C outside L it is zero. Outside C each x sees at most one vertex of L, since the unique common neighbor of two adjacent vertices of L is the third one. Thus D is binary. Its charge is −9−(−3)+3=−3 (a charge q field satisfies Av=−4v−2q·1), hence a carrier. Its intersection with C is the triangle L, and switching L again returns C. If K is a different triangle of C, its neighbor and L's neighbor meet in 12, since
 (1−C+D_K)·(1−C+D_L)=66−36−36+18=12.
Here the stationary products are d_x·d_y=2−7A_xy off the diagonal and 23 on it; L,K are disjoint components of C. This proves simplicity and triangle-freeness of this switch graph (distinct from the coclique-pair carrier graph).

**Assume two distinct C,D have three different common switch neighbors S₁,S₂,S₃.** C,D meet in 12 by the preceding calculation applied to any S_i. For i=1,2,3 put L_i=C∩S_i and K_i=D∩S_i. These are disjoint triangle components of S_i (if equal C=D); L_i⊂C minus D, K_i⊂D minus C. All six triangles are disjoint. The common switch formula gives
 D_Ki−D_Li=D−C.
Thus for i≠j each point of L_i has exactly one neighbor in K_j, and conversely: the crossed triangles form a triangular prism. For i=j the two triangles have no edges between them.

For Ω outside C∪D (45 points) let B_i be the sites seeing L_i. By the switch equation these are precisely the sites in Ω seeing K_i, and each such contact with either triangle is unique. For the nine nonedges of L_i×K_i, each of the two common neighbors belongs to Ω (no point inside C outside L_i can hit L_i, likewise for D); they are all distinct. Thus |B_i|=18. For i≠j, the six nonedges in the prism L_i×K_j have both their common neighbors inside the prism. Its three crossed edges have no internal common neighbor, so each has one external hat in Ω. Hence |B_i∩B_j|=3. Inclusion-exclusion gives |B₁∪B₂∪B₃|=45+|B₁∩B₂∩B₃|. Therefore Ω is covered and there is no triple intersection. Let J be the nine sites covered twice.

Write S for the 18 sites in the six triangles, I=C∩D, and U=(C△D) minus S. In the five disjoint cells I,S,U,Ω minus J,J of sizes 12,18,24,36,9 the degrees into S are 0,4,3,2,4, respectively. This follows from the triangle components, crossed matchings, and the switch equation; specifically a site in C minus (D∪S) is not adjacent to an L_i and must see each K_i once. The analogous statement holds for D minus (C∪S). Set M=3Id−A+allOnes/9. From the degree table
  F=(C+D−M1_S)/2=1_{U∪J}.
The right side has size 33. Since M maps into the −4-eigenspace and C,D have charge −3, F is a 333 carrier. The six carrier indicators C,D,F,S₁,S₂,S₃ cover every site twice. More specifically, each vertex in B=S∪J (27 sites) belongs to exactly one of C,D,F (the rows); outside B each belongs to zero or two rows. To check this one needs only the definitions of C,D,F. Therefore every vertex has **even** degree into B: summing the three row-carrier adjacency equations gives 18−4m even at a site of row multiplicity m, while the left counts its neighbors in B once and other row neighbors twice.

For z∈J, summing its external degrees into C,D gives 12=2d_I(z)+d_U(z)+4. Its internal F-degree is exactly 2, so
 d_J(z)=2d_I(z)−6
is even and at most 2. For a site in I there are no contacts to S; hence d_J=d_B there is even. Summing I×J from J gives 27+e(J), which is even; hence e(J) is odd.

The final contradiction is an integer energy bound on the 27 mixed sites. Their internal edge count is 72+e(J): there are 18 triangle edges and 18 matching edges in S, and every hat in J sees four sites in S. The exact stationary squared norm for |B|=27 is
 ||M1_B||²=14(81−e(B))=126−14e(J).
Indeed M²=7M, whence ||M1_B||²=7(3·27−2e(B)+27²/9). Outside B, M1_B=3−d_B is odd on each of 72 sites; thus e(J)≤3. A simple graph with even degrees and an odd edge count ≤3 has exactly a triangle and six isolates on its nine vertices. So e(J)=3 and the norm is 84. At each of the six isolates in J, d_B=4 and M1_B=3+3−4=2, in addition to the 72 odd exterior entries. Hence that same squared norm is ≥72+6·4=96. Contradiction.

**Counting consequence.** The number W of switch edges equals half the total internal triangular components over all 333 carriers. Each carrier has at most 11 such components. In the rank38 station atlas, W=39732 a3953 (original non-isotropic shell: 1386 ordered physical triangles, divided by six endpoint permutations and two switch choices, times 344). Each edge joins opposite nonzero oriented residues on a single ray, since station sums and the constant are original; within a ray with a,b carriers on each side, let e be its switch count. As well as e≤min(ab,11a,11b), the new theorem gives
 Σ_{v on b side} binom(deg(v),2)≤2 binom(a,2)
and its transpose. For fixed e, the left side has minimum (b−r)binom(q,2)+r binom(q+1,2) at q=floor(e/b), r=e mod b. None of this is a complete exclusion of a scalar endpoint or of the 99-graph.
