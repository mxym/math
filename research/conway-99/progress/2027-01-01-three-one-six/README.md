# Three positive pins and one independent negative pin: at most six 018 lines

Zhang, Yongxian

Let p,u₁,u₂,u₃ be four independent vertices of an SRG(99,14,1,2). At most **six** genuine neutral 018 lines can be oriented to take −1 at p and +1 at each uᵢ. No rank or missing-shell condition is used. This is not a claim of attainability; a 2+2 sign pattern is a different problem.

Suppose m=7 distinct oriented fields f are selected and write G=Σf. From the [signed 018 second moment](../2027-01-01-018-second-moment-mixed-pins/),
~~~
G² ≤ 8m²+10m+4⌊m/2⌋ = 474.
~~~
For completeness, with D=3I−A and s taking the designated signs on the four pins, z=Ds−f−g satisfies Σ z(z+1)=2(f·g)−6; the three positive pins already spend six. Hence f·g≥6 and no two fields have opposite signs at a common site by the [actual support theorem](../2026-12-25-all-rank-018-slot-and-support/). Each has independent 9+9 shores of mutual degree four. Its positives are the three positive pins, four neighbours of p and **two other** sites. These last two avoid every pin and are private: the [mixed independent quintet theorem](../2027-01-01-signed-independent-quintets/) prevents another field using either one with the same sign. The same theorem allows at most one negative occurrence at an unpinned site avoiding all four pins.

The fourteen neighbours of p (tips) are seven mate pairs. Each nonmate tip pair y labels exactly one of the 84 far sites: two nonadjacent tips have p and one further common neighbour; the pair is the full set of p-neighbours of that site. The three far positive pins therefore have distinct pair labels R₁,R₂,R₃. Permute the seven mate pairs, flip them individually and permute the three far pins. The checker enumerates the occupancies of each mate-pair side by three-bit incidence masks. The two side masks are disjoint and each bit occurs exactly twice overall. Ordering the two sides and the seven pairs, and then taking the least of the six bit permutations, gives 19 distinct profiles. The stabilizer weights are checked to sum to C(84,3)=95,284.

The induced graph on the 18 core sites p, its tips and the three positive pins is specified in each profile. A tip i has G(i)=cᵢ in 0..m, and cᵢ=0 when it touches a positive pin. The total of the cᵢ is 4m. For each of the other 81 named far sites y={i,j}, guess its neighbour set Q among the three positive pins, with h=|Q|. Its full core mask is exactly the two tips and those h pins. Require core codegrees not to overrun 12I+2J−A₀−A₀², and each new-to-core codegree to be at most 2 minus adjacency. The core neighbours of the new site must induce maximum degree at most one. Enforce the full residual degree and codegree of each core pair with a positive pin; entries involving only old tips or p are already determined by the physical far labels.

At y let d=G(y). If h>0 it can only be nonpositive, as no positive shore contains an edge. If h=0 then d∈{−1,0,1} by quintet uniqueness and sign consistency. The 81 far labels outside the designated pins carry exactly 2m positive and 8m negative occurrences. At tip i the eigen-equation is
~~~
Σ_{y ∋ i} d_y + 4cᵢ + c_mate(i) = m(1−#positive pins adjacent to i).
~~~
Here and below y ranges over the 81 other far sites. At each positive pin its two adjacent tips have c=0, so the sum of its neighbouring d_y is −4m. The squares of the tip values and 81 far values together are at most 474−4m².

**The two-private-positive budget.** Let r=max(0,−d) be the actual number of negative occurrences at y={i,j}. For each owner, at most h of its four positive neighbours are the positive pins, and at most two are its two private positives. It must select at least (2−h)₊ of the tips i,j. If v is the number of these two tips that avoid the three positive pins, this requires v≥2−h for r>0 and the row (2−h)₊r≤cᵢ+cⱼ. If h+v=2, all r owners must use both their private positives at y. When h=1, any owner not using both private positives must select **both** tips. Those two tips and the three positive pins are an independent positive quintet if such an owner exists, so at most two owners can do this. In consequence when h+v≠2 and h=1 at least max(0,r−2) owners use both private positives; otherwise we may charge zero. Summing these disjoint charges over y gives at most 2m: the two private positives of a given field have at most two common neighbours in the entire graph.

For each profile the program constructs columns for one choice of cᵢ at each tip, and for every allowed choice (Q,d) at each of the 81 named sites. They encode the counts, core rows, eigen-equations, square bound and budgets above. The supplied integer prices are nonnegative on all column scores and on the multipliers for upper bounds, yet have strictly negative value on the required right-hand sides. No numerical solver is needed in the replay.

    python3 -IB verify.py

The 19 exact prices check 80,795 columns using 643 nonzero integer coefficients. The smallest contradiction is 2.
