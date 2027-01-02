# In rank 42 there are at most 37 ordinary fields

Zhang, Yongxian. For a strongly regular graph with parameters (99,14,1,2) of Seidel rank 42, any palette, the number of ordinary 016 axes up to sign is at most 37. This is not a nonexistence result for rank 42. We test a putative family of exactly 38, so no assumption that the chosen family is exhaustive is needed.

## Two actual buckets

By [the heavy-bucket theorem](../2027-01-02-rank42-ordinary-heavy-bank/README.md), a collection of 38 must be heavy-free and contained in two perpendicular buckets of coherently oriented real +2 fields. The same paper proves a coherent bucket has size at most 22. Thus in descending order the sizes a,b can only be (19,19),(20,18),(21,17),(22,16). The last case is checked directly as well. In each bucket the signs at each site agree: the absolute value of the signed bucket sum is its exact occupancy. The [all-rank no-light paper](../2027-01-02-all-rank-ordinary-no-light-pair/README.md) proves the total occupancy at a site of a heavy-free family is at most twelve.

Let V have the 38 oriented field columns, and S,T their respective bucket sums. The Gram matrix consists of two blocks 14I+2J and zero off-block; the inverse of its first block is (I−J/(a+7))/14, similarly for b. Let A denote adjacency, Q=27I−9A+J, so Q/63 is the projector onto the minus-four space. The matrix
~~~
Z = 126D (Q/63 − V(VᵀV)⁻¹Vᵀ),      D=(a+7)(b+7)
~~~
is positive semidefinite. Write A₁=a+7, A₂=b+7. A site with signed bucket sums r,t has
~~~
z(r,t)=(56−9(|r|+|t|))D+9(A₂r²+A₁t²) ≥ 0.
~~~
These facts give the initial finite list of site types (u,v) in absolute value.

## One actual anchor, including the through-anchor fields

Reserve a site x of absolute type (u,v), reversing entire buckets as necessary to make their entries at x positive. Zero entries of course need no normalization. Let I,J denote the oriented sums of just the u and v selected fields that contain x. At another site y write (r,t,i,j)=(S,T,I,J) at y, and h=A(x,y). The signs of i and j agree with r and t respectively when nonzero. In bucket one the exact intersection count |i| between the two sets of labels has lower bound max(0,|r|+u−a), upper bound min(|r|,u); likewise for |j|.

The following are physical restrictions valid for *every* such pair of sites.

* If r≥0 then i counts sources having x,y on the same positive shore. At an edge this is impossible. At a nonedge at most two fields can use the same positive pair unless a heavy square exists, by the all-rank private-diagonal theorem. If i and j were both positive the two source axes in perpendicular buckets would share that diagonal; they would either be heavy or have precisely the two common sites, giving absolute product two. Neither is possible.
* If r<0, the bucket-one sources containing x,y share only these two sites pairwise: their mutual product is +2 with no opposing contacts. Their four negative tips at x are therefore disjoint if y is not adjacent to x. This gives |i|≤3 in that case. For an edge xy their three remaining tips are disjoint on the twelve sites apart from y and its mate, giving |i|≤4. The identical restrictions apply in the other bucket. Moreover on an edge |i|+|j|≤4: all these three-tip sets are disjoint even between the buckets, since two shared negative tips including y use x as a common positive neighbour and would force a heavy square.
* The row dot product of V at x,y is exactly i+j. Consequently the two-site principal minor of Z requires
~~~
[(2−18h−9(i+j))D+9(A₂ur+A₁vt)]² ≤ z(u,v)z(r,t).
~~~

For clarity the anchor itself is not enumerated by these distinct-site conditions. Its known contribution (u,v,u,v,0) is subtracted from the 99-site demand.

## Integer moment verification

Write w=(r,t,i,j). The row for y is
~~~
1, |r|+|t|, |r|, |i|, |j|, h;
w;
the ten products w_k w_l in lexicographic order k≤l;
h w.
~~~
The sums of the first six over all 99 sites are 99,16(a+b),16a,16u,16v,14. All four signed sums vanish. The ten quadratic sums are the entries of the Gram of S,T,I,J: each bucket is perpendicular to the other; S²=2a(a+7), I²=2u(u+7), S·I=2u(a+7), with the analogous b,v entries. Finally the four sums over neighbours are −4(u,v,u,v) since these are minus-four eigenfields. These 24 demands are exact for each physical anchor. No extra sign agreement between different buckets is assumed.

For each listed impossible anchor the integer price is nonnegative on every enumerated row but strictly negative on the demand left after subtracting x once. In the last price per population the five coordinates are 1,u,v,u²,v²; their full-graph demand is 99,16a,16b,2a(a+7),2b(b+7). Its nonnegativity on all remaining site types and strict negativity on that demand exclude the population. This uses no rank cutoff or volume test for the residual: only its two-site positivity.

Run `python3 -IB verify.py` (standard library, no solver). The supplied integer prices are checked from the finite physical domain in model.py; they are not accepted as numerical LP status.
