# No exterior A3 in a 444: at most twelve coherent 024 lines

Zhang, Yongxian

Fix a genuine 444 with 55-point complement B in any hypothetical SRG(99,14,1,2). No three integral neutral fields supported in B have Gram matrix 12 times the Cartan matrix of A3. In particular **any set of exterior 024 lines with all pairwise absolute products zero or twelve has size at most 12**, or at most 10 if the exterior dimension is at most seven. There is no modular rank or palette assumption. This does not rule out one A2 or bound the number of lines with other angles.

The idea is to use all four A2 subsystems in the same three-dimensional model. They impose different decompositions into the same physical classes. No computation with the as-yet unresolved single A2 case is assumed.

## Seven weight lines

Identify the A3 model with D3 in orthonormal coordinates. The roots are ±e_i±e_j, i≠j; for example e₂−e₃, e₁−e₂, e₂+e₃ form a simple system in path order. As in the [exterior D4 proof](../2026-12-31-444-exterior-no-d4/), identify the simple roots isometrically with the given fields divided by √12. The other roots scale to integer combinations of these actual fields. Every scaled root is signed-unit and has independent shores by [exterior geometry](../2026-12-31-444-exterior-short-lattice/). Write w_x for √12 times the projection of the coordinate at x, pulled back to the model. Then
~~~
 sum_{x in B} w_x w_xᵀ = 12 I₃,          sum_{y adjacent to x} w_y = −4w_x.
~~~
All weights outside B are zero. Each site in B has six neighbors there, and each site outside B has ten.

The signed-unit evaluation condition w_i±w_j in {−1,0,1} permits only zero, ±e_i and triples of signed halves. Let S_i denote the sites on the ith standard line, and H_j the sites on one of the four half lines, identifying opposite signs. By the diagonal frame equations the three standard lines have the same population m. The off-diagonal equations force equal populations on the four half lines: their vectors of three pairwise coordinate products, multiplied by four, have Gram diagonal 3 and off-diagonal −1, whose nullspace is the all-ones line. Thus each H_j has size 12−m. In B there are 7+m zero sites.

If m=0 then twice the first coordinate is a signed eigenvector on exactly 48 sites. Its support and B have indicators annihilated by adjacency modulo two. Their difference has weight seven, impossible since the fourteen neighbors of a marked point must meet a second marked point and each other marked point can cover at most two. So m>0.

## Four decompositions with the same edge counts

For each half line, take the roots perpendicular to it: up to sign these form an A2 triple. Its three twelve-site groups are each a union of one S_i and one H_j, omitting just the chosen half line. Indeed grouping weights by the supports of their three evaluations gives three distinct patterns with exactly two nonzero entries. Over the four choices, each of the twelve pairs (S_i,H_j) occurs exactly once. This can be checked just on the seven representative vectors.

Use the [two-profile theorem](../2026-12-31-444-exterior-a2-profiles/). In each group ten sites have three internal neighbors and one neighbor in each of the other groups. The other two have four internal neighbors and no other group neighbor. Consequently **every S_i ∪ H_j induces 19 edges**. Outside the three groups in B, the neighbor counts into those groups are a permutation of (0,0,0), (2,0,0) or (1,1,1); exactly one site has the first pattern and six have the last.

In each of the seven individual classes, edges can only join opposite weights, by independence of signed shores. The same reason prohibits edges between different standard lines: choose a root taking value +1 on both. For any contact between a standard and a half weight, the signs on that standard coordinate must be opposite, by choosing a root seeing both.

At a standard site with c neighbors of the opposite weight, the coordinate equation therefore requires 8−2c half neighbors. In particular 2≤c≤4. Write E_i and F_j for the internal edge counts of S_i and H_j, and R_ij for the number between them. We have
~~~
 E_i + F_j + R_ij = 19,       sum_j R_ij = 8m−4E_i.
~~~
Summing over j in the first identity and substituting gives **Σ F_j=76−8m**.

## The half sites

At a half site in H_j, let c be its degree inside H_j, and v_i its neighbors in S_i. In the decomposition joining those two classes, c+v_i is 3 or 4. If it is 4 then v_l=0 for all l≠i, since that site is inactive. Hence c≥2: c≤1 would require at least six standard neighbors besides c, with c+3(3−c)>6. For c=2 all v_i equal one. For c=3 there is at most one standard neighbor. For c=4 the site sees no standard and no different half line: for any two half lines a decomposition includes both as parts of different groups.

The four possible rows are as follows:
~~~
 c    standard neighbors    other half neighbors    zero neighbors in B
 2            3                       0                       1
 3            1                       1                       1
 3            0                       3                       0
 4            0                       0                       2
~~~
For c=2 the two opposite and three standard weights already sum to −4w_x, leaving one zero. For c=3 the missing vector is −w_x. With one standard neighbor the residual has half-odd coordinates, requiring one other half among the last two sites. With no standard, one half alone would have to be the same line's opposite, already counted, so three are needed. The last row was just proved.

## Excluding the populations

Each occupied class has at least two sites of each sign since the internal minimum degree is two. Five sites are impossible: the larger side would give three common neighbors to the two opposite sites. Four give a full square. Six give at most seven edges: for sides 3+3, eight edges force two vertices to have all three opposite neighbors, and sides 2+4 are impossible. Hence m=4,6,8,12 are the only cases to test.

* **m=12** makes Σ F_j negative. **m=8** gives Σ F_j=12, but four classes of size four give 16.
* **m=6** requires Σ F_j=28, so each F_j=7. The sides are 3+3; four sites have degree two and two have degree three. At most 4·3+2=14 contacts to standard sites are possible from this half class, while Σ_i R_ij≥3(19−7−7)=15.
* **m=4.** Each standard site has precisely two opposite neighbors. Its four remaining neighbors in B are half sites and it sees each half class once, because c=2 at the standard site and each of its groups has minimum degree three. Thus E_i=4, R_ij=4 and F_j=11. In the four rows of the half-site table let a,b,c,d denote their populations in any given H_j. They sum to eight, with internal degree sum 22 and 12 contacts to standard sites. Thus a=d+2 and a+b+2d=8. Each H_j sends eight edges to zero sites, 32 edges altogether. Also at least two of its sites are of the first row.

There are eleven zero sites in this last case. They have no standard neighbors. If a zero site sees b_j sites in H_j, deleting any one entry of the four-tuple b must give one of the three allowed outside patterns. Thus it sees either no half site, two in one class, or one in each class. In the two-neighbor case it is the common blind point of the decomposition omitting that class. There are at most four such sites. Every four-neighbor zero site has pattern (1,1,1) in every decomposition. But in each decomposition at least two sites of the omitted half class already have pattern (1,1,1), by the first row of the table. There are only six in total. Thus at most four zero sites have four neighbors in the half classes. This accounts for at most 2·4+4·4=24 edges, fewer than 32. The last case is impossible.

Finally the scaled integer span of any such coherent family gives a simply laced root system as in the [exterior E6 proof](../2026-12-31-444-exterior-no-e6/). Every connected simply laced component of rank at least three contains an A3 path, so only A1 and A2 components remain. Their line counts are one and three respectively. The [exterior dimension bound](../2026-12-31-444-exterior-eight/) gives 12 at dimension eight, or 10 at dimension seven.

Run `python3 -IB verify.py` to check the small finite tables and the numerical inequalities. The proof needs no search over graphs.
