# Fourteen switchable groups at one root are impossible in all of rank 38

Zhang, Yongxian

At any nonedge P of a hypothetical rank-38 Conway graph, among fourteen mutually cross-long groups of genuine co-positive 337s at most **thirteen** can have two members. No colors are assumed absent. In addition, if **eleven** of fifteen such groups double, the eleven moves require at least **six different genuine Fano lines** (previously two). These are statements about the exchanges at one actual root pair, not just the existence of a formal palette. No whole rank-38 entry is eliminated here.

Let B,N be the global genuine population and physical short-pair count, and let K26 count those roots whose complete short graph is eleven edges and four isolates. Then
~~~
                 N ≥ 2B−170,478,
           2N + K26 ≥ 3B−228,690,       6 K26 ≤ E7.
~~~
In any face with at most five genuine Fano lines (or with no 121), K26=0. The whole no-121 fourth subentry with the earlier B≥91,122 must therefore have **N≥22,338**. On the seven-color face, at most one Fano is possible and B≥96,443 (or ≥97,054 at S=1), giving **N≥30,320** (or **≥31,236**). E7 is actual co-positive radius-seven pairs, not all Fanos. These are lower demands, not upper supplies.

## A reusable finite six-space edge case

Let A_n be the minimum total least residue weight on n native labels whose weight-zero graph is K4-free. Its diagonal is 2 over F7, its rank at most six; repeats are allowed. Then
~~~
                 A13≥26, A14≥31, A15≥36, A16≥42, A17≥48.
~~~
For n=13, if W≤25 there are at least 78−25=53 zero edges. A tripartite zero graph with part sizes n_i starts from the block-diagonal Gram with blocks I+J (diagonal two, weight one within parts, zero across). Each extra unit above Σ binom(n_i,2) changes at most one symmetric pair and lowers rank by at most two. Checking the possible three sizes at W≤25 gives rank at least seven. This case does not assume completeness between parts.

If it is not tripartite, the [Kang–Pikhurko 2005, Theorems 1 and 4 and Section 2 construction](https://matstud.org.ua/texts/2005/24_1/24_1_012_020.pdf) give at most t_3(13)−floor(13/3)+1=53 edges. At equality, every nonzero weight is one. Their classification constructs every extremizer by modifying edges incident to a special y in a complete tripartite graph on n−1 vertices and adjoining a special x. Deleting **both x,y** leaves an induced complete tripartite graph on eleven vertices; empty parts do no harm. Its true principal Gram consists of I+J blocks, of rank n_i except for a loss of one at n_i≡6 mod7. On eleven total vertices at most one part can lose one: rank at least ten, impossible. This equality step is essential; the numerical extremal edge threshold alone does not imply tripartiteness. Now every deletion of one label remains K4-free, and each edge weight survives n−2 deletions. Hence A_n≥ceil(n A_(n−1)/(n−2)), proving the table.

## Correlated Fanos and the true common minimum corner

Use [the paired-sign/antipodal identity and the physical span budgets](https://github.com/mxym/math/commit/a7db5c0706f3b51e362a957f94e25112765e5841). Choose two endpoints per moving group so all cross-pair radii are long. A long within-group pair in the 14/14 case would split it into two singletons and leave 15 groups with thirteen doubles, already impossible. In the 15/11 case it gives 16 groups with ten doubles, likewise impossible. All actual switch radii r_i therefore lie in 7..18.

For an all-long minimum corner let w be its least sum of weights r−19. The true normalized V=4 mean W+Σr_i is at most 225 for fourteen groups, 226 for fifteen. Recall that correlating each disjoint matched pair of signs saves |h_ij|=|f_i·f_j| relative to 4 mean W, with f_i the actual difference. Different radius-seven switches have different, nonorthogonal Fano lines; their signed values have absolute magnitude one, two or four. A fully favorable triple of unit interactions saves three, and matched pairs outside it are still available.

With fourteen switches at w≥30 the remaining allowance for Σr_i plus savings is 105. A Fano-only matching already saves floor(a/2), a the Fano count. The only admissible radii are 13 sevens and one eight, or 14 sevens. In both cases the allowance is exhausted. As in the paired-sign proof, a Fano weight of magnitude ≥2 or a favorable unit triangle is impossible, since one can still match the others. Thus all the mixed Fano signs become constant off the diagonal after reorientation. Their Gram modulo seven is ±(J−I) up to signs and has rank >6. We have proved **w≤29**, without transferring any color restriction.

With eleven switches at fifteen groups containing at most five Fanos, suppose w≥35. The allowance for radii plus savings is 86. With a≤5 this excludes any non-Fano radius ≥12 (already 5·7+5·8+12=87). All non-Fano difference residues are nonisotropic. At most six differences can be mutually ordinary-orthogonal: among them at most one Fano could occur, and a nonzero isotropic vector cannot be orthogonal to five mutually orthogonal nonisotropic vectors in a nondegenerate six-space. A maximal nonzero-product matching on the eleven differences thus covers at least six vertices. Saving ≥3 requires a=5, six eights, and equality at cost 83+3. The three matched entries then have magnitude one, and every correlated corner attains W=35. The eight aggregate directions (five singles and three pairs after correlation) are pairwise orthogonal by mixed differences, exactly as in the previous proof. The sign which minimizes the mixed W term **maximizes** the ordinary inner product in each signed pair, since r−19=18−b·b'. Its merged direction has square 28+2, 30+2 or 32+2, all nonzero modulo seven. Among the remaining singles at most one Fano is possible by their orthogonality. At least seven of the eight aggregate directions are therefore nonisotropic and orthogonal, a contradiction. Hence **w≤34** whenever at most five Fanos are present.

The preceding A_n bounds show that both claimed minimum-corner domains contain four orthogonal anchors; thus the [full rank-38 four-/five-/six-anchor mother enumeration](https://github.com/mxym/math/commit/69fc4561e9a037571cdf180822ddddd2bd24cd19) covers them. This coverage is now independent of the early-edge assumptions of that counted application. There are 290 mothers at n=14,W≤29 and 346 at n=15,W≤34. The provided tables are the relevant rows of the same hashed original generators.

For every original position and every admissible replacement label, set l_i=W(single flip i)−w. Enumerate all square-four digits, enforce r_i−19 congruent to the native pair weight, l_i≥0, and the actual single-flip upper ceiling 50/51. A genuine radius seven may not stay at the identical oriented residue because original-native 014 is absent at rank 38. Allow all other physically lifted radii in 7..18, without further mark filters. From the exact independent-flip polynomial,
~~~
              V=4w+Σ(r_i+l_i)+W(all opposite)−w.
~~~
The final term is nonnegative. Charge at each slot its smallest possible r_i+l_i, then sum the k cheapest different slots on that very same mother. At n=14,k=14 the least bill is **242>225** across all 290 mothers; at n=15,k=11 it is **230>226** across all 346. Thus none of the tested families exists.

Finally peel vertices of short degree ≥2 to a matching with t components, k doubled. At t=14,15,16,17,18 use k≤13,11,7,4,1; for t≤13 use k≤t. Then 2t+k≤41 and 3t+k≤55 except (15,11), where 3t+k=56. Each reinstated vertex gives at least two pairs, clearing the unit exception in the second inequality. Only an original whole (15,11) matching pays K26; its different roots are disjoint for counting E7, with six genuinely different radius-seven exchanges per root. This proves the graphwide inequalities.

Run `python3 -I -B verify.py` with a C++17 compiler for the full integer replay. To regenerate every saved mother independently, append the earlier fourth-short-circle verify.py, full-fiber-price verify.py, broad-component-prices directory, original eight-for-eleven anchors.py, and the fifteen-source bad-slack verify.py from the cited commits, in that order. The checker compares their regenerated rows as actual digit multisets rather than reference counts.
