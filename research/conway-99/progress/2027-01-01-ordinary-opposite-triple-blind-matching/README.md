# The two blind endpoints are both spent by an opposite ordinary triple

Zhang, Yongxian

In a putative rank-38 SRG(99,14,1,2), let P₃ count the unordered nonedges carrying three opposite ordinary 016 axes. Fix an orientation of each genuine 018 line B. The triples which pay B have **pairwise disjoint physical endpoint sets**, regardless of which end is positive. Thus a single B pays at most floor(z₀(B)/2) nonedges, where z₀ counts its blind vertices. In particular
~~~
P₃ ≤ Σ_B floor(z₀(B)/2) ≤ 4N−2E₁₈.
~~~
Here N is the number of unoriented genuine 018 axes and E₁₈ is the sum of the internal edge number e of one shore per axis. No short-field absence is assumed. This does not rule out a single triple.

## The known inverse and normalization

Use the [all-palette opposite triple](../2027-01-01-ordinary-opposite-triples-all-palettes/README.md), [same-shore rule](../2026-12-28-rank38-ordinary-016-cap142/README.md) and [blind-root inverse](../2026-12-28-no026-opposite-pencil-018-blind-roots/README.md). On a charged nonedge (x,y) direct and sign its three genuine ordinary fields so
~~~
 f₁+f₂+f₃ = B+d_x−d_y,   f_i(x)=1,   f_i(y)=−1,   f_i·B=6,
~~~
where d_v=(3I−A)e_v. Reversing B reverses both the fields and the pair. The three sources have pairwise product +2: apart from the two roots their supports are disjoint. The four negative neighbors of x in each source partition the twelve neighbors of x not common with y, and likewise the four positive neighbors of y partition its twelve exclusive neighbors. The further three positive and three negative points of each source agree in sign with B and partition its two nine-site shores. Both roots are blind to B. A source and the oriented B determine the pencil, and the earlier inverse prohibits two different pencils using the same positive root. Reversing B also prohibits two using the same negative root. The remaining possibility is opposite-role reuse.

## A single endpoint cannot be reused with the other sign

Suppose the two directed nonedges are (x,y) and (z,x). If z=y they have the same unordered nonedge and its already determined three unoriented sources. The two opposite normalizations give opposite B, not the same nonzero oriented B. Hence y and z are distinct. Both are nonneighbors of x. Denote the first three fields as above; **reverse the signs** of the second three, calling them h_j, so h_j(x)=1, h_j(z)=−1, and
~~~
 Σ_j h_j = −B+d_x−d_z.
~~~
An h_j cannot equal an f_i since their products with B are −6 and +6.

Write l_ij for the number of shared negative tips at x of f_i and h_j. It is 0, 1 or 2. In fact these tips are their *only* shared negatives: on the support of B the signs of the two families are opposite, and their other negatives are y and z, both distinct and nonadjacent to x. Their shared positives always include x. Any additional shared positive requires the same two negative common neighbors of x and that point in both sources, by the rank-38 same-shore rule. Conversely two common negative tips force their two common positive neighbors, one of them x. Different ordinary lines cannot share three positive points or three negative points. Therefore the exact number of same-sign sites in the pair is
~~~
 1+l_ij+[l_ij=2].
~~~
The extra common positive in a double cell lies in N(y)∩N(z): outside B and x, all positive sites of f_i neighbor y, and all positive sites of h_j neighbor z. Each such common-neighbor site can serve at most one cell, since the sources within either pencil are disjoint away from its two roots.

Let e=[y adjacent to z] and b_i=[f_i(z)=1]. As z is outside B and not adjacent to x, f_i(z) cannot be negative. Exactly one f_i contains z positively if e=1, and none if e=0. Likewise exactly e of the h_j contain y positively. For a fixed i, count all *opposite*-sign agreements of f_i against the three h_j with multiplicity. Its six points on B give six, each seen by one h_j. At y the total is e, and at z it is 3b_i. There are no others: the non-root positives of either source outside B cannot be negative x-tips of the other since each positive shore, containing x, is independent. Thus this total is 6+e+3b_i. On the other hand f_i·d_v=7f_i(v), so f_i·Σh_j=1−7b_i. Subtracting the opposite count from the same-sign count gives the exact row balance
~~~
 Σ_j (l_ij+[l_ij=2]) = 4+e−4b_i.
~~~

If e=1, the row with b_i=1 has right side one. But of its four tips at least two belong to the twelve tips occupied by the h_j, so already Σl_ij≥2. If e=0, every row sums to four using three weights from {0,1,3}; the only multiset is {0,1,3}. Thus there are three double cells, each requiring its own common neighbor of the nonadjacent y,z. There are only two. This exhausts opposite-role reuse.

Finally the earlier blind-root estimate gives z₀(B)≤9−5e_B, so e_B is 0 or 1 and the corresponding floor is at most 4 or 2. No oriented factor of two is applied to the physical nonedge count: one orientation of B was selected throughout.

Run `python3 -IB verify.py` for the two row exclusions and integer rounding. No packages or outside input.
