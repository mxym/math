# Two tight co-positive 337 fibers: an actual opposite-diagonal 226 and orthogonal native difference lines

Zhang, Yongxian

With rank 38 and no genuine unit 026, take a set of m actual 337 fields on the same positive pair P. Use the weighted short count Q and native weight W from the [short-circle theorem](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109). The implication below concerns very low short weight, not arbitrary fibers of size 19 or 21.

* For m=19 and Q=1 there are exactly six mutually orthogonal norm-five residues, with same-oriented multiplicities 3,3,3,3,3,4. For m=21 and Q=4 the multiplicities must instead be 3,3,3,4,4,4. In either case all exchanges are 19 between groups and 21 within groups apart from the short edges specified below. In particular **there is no radius-25 edge** in either tight family.
* On any m=21, Q=4 family there is a genuine 226 whose positive set is exactly the pair H of common neighbors of P. Its two common neighbors P are both negative. If the family is the **entire** fiber on P, charging this 226 is injective across different positive pairs: its positives recover H, and H has just P as its two common neighbors. There is no such uniqueness for different 21-subsets in the same larger fiber.
* All four short units in this 21-family come from four disjoint weight-one edges (radius 12 or 14), not two doubly weighted edges. There are at least 23 distinct genuine *native* 042 difference lines in this family. If true 024 is also absent (in particular on the residual seven-marker palette), all four short edges are native unit 028; the four actual lines are mutually orthogonal, are perpendicular to that actual 226, and each is perpendicular to the other nineteen 337 fields outside its own edge. Two of the seven possible ways to place this matching among the three- and four-groups are impossible by the full real-coordinate Gram test below. The five survivors have not been excluded.
* For m=19, Q=1 there is exactly one short edge of weight one and at least twenty distinct genuine native 042 lines. Without genuine 024 the short edge is again a native unit 028.
* More generally on the whole no-true-026 entry, any m=24 or m=25 family needs respectively Q≥11 or Q≥13. None of these statements excludes an entire rank or an entire entry branch.

## Strengthening the native anchor comparison

As in the predecessor, W=L+7Q where L is the sum of r−19 over all pairs. The four physical blocks give upper L=36,26,1,−8 for m=19,21,24,25 respectively. Keep its k≤3 and k=4 bounds, k the maximum orthogonal family size. At k=5, a remaining nonduplicate with weight sum three to the five anchors is necessarily a single 3 with residual ±3, or three 1s with residual ±1. It has nonzero product with **every** weight-two two-anchor outsider C: in the first case the overlap contribution 0 or 3 cannot cancel a residual product ±2; in the second, 0,1,2 cannot cancel ±3. Thus each H pays, beyond the old lower anchor cost of three, either at least one additional unit at the anchors or at least one unit per C. Counting just one extra if C is nonempty is already enough, provided this combined margin is discarded on any replacement of the corresponding H–C costs by an induced Turán bound.

For k=6, collect both signs of every chosen anchor line and let n_i≥1 be their total multiplicities. A line with p copies of one sign and q of the opposite pays $2\binom{n_i}{2}+3pq$. For an off-axis field, use the absolute representatives $0,1,2,3$ of its six digits (sign immaterial), with square sum 4 modulo 7 and at least two nonzero digits. Its actual cost to the axis fields is at least the minimum dot product of these absolute digits against the n_i, pairing larger digits with smaller n_i. With h off-axis fields add $T_6(h)$ for their mutual weights. Enumerate all sorted occupancies; this does not ban opposite copies in advance. For the proposed tight m=19,21 only the stated occupancy survives, with h=0. Its baseline costs are 42 and 54 respectively. Even one opposite copy would overspend, since a mixed-sign line wastes at least $3(n_i-1)$. For m=24 with Q≤10, or m=25 with Q≤12, no occupancy survives. The verification prints all four size comparisons; combined with the predecessor these yield the advertised bounds.

In the two tight sizes, a short pair within a line can have radius 7 or 14; across lines it can have radius 12. All other pairs have radius 21 or 19, respectively. At m=19 total Q=1 removes radius 7. At m=21 the remaining ambiguity is resolved by a physical field.

## The opposite-diagonal field

Write $D=3I-A$, and $D_X=D{\bf1}_X$. The two hats H are negative in every field b by no true 026. Set $C=9D_P+D_H-5{\bf1}$ and $g=C-\sum b_i$. In a tight 21-family W=54 and L=26. The dot products are $D_P^2=D_H^2=50$, $D_P D_H=-20$, $b_i D_P=26$, $b_i D_H=-2$. Using $\|\sum b_i\|^2=37m^2-2(19\binom m2+L)$ gives $\|g\|^2=26$. It has charge +2, coordinates −1 on P and +1 on H. No borrowed shell-existence hypothesis is needed: $\sum_x g_x(g_x+1)=26-22=4$, already spent at the two positive hats. All other coordinates are zero or −1. Thus g is an actual signed-unit 226. Also L reaches its four-block integer upper bound, so for each of the four exterior blocks its negative column counts differ by at most one. None is zero or 21: the square P∪H is exactly the set of vertices where all 21 source fields agree.

For field i let $q_i$ be the incident short weight; let n be its native multiplicity. Its product with g is exactly the row sum $\sum_{j\ne i}(r_{ij}-19)=2(n-1)-7q_i$. Because the two positive sets P,H are opposite and negative in the other field, this is $-4+K_i$ where $K_i\ge0$ is common negative support. Thus $q_i\le1$. The four short edges form a matching and no radius-7 edge occurs. Matched fields have $K_i=1$ in a three-group and 3 in a four-group; unmatched fields give 8 and 10, respectively.

Consequently for a short native 028 difference in the additional no-024 sector, the number of g-negative points in its positive shore equals that in its negative shore, and is at most $K_i=1$ or 3. The radius-14 matched endpoints have the same scalar product with g and equal scalar products with all nineteen other fields. This proves all perpendicularity claims. Within the 21-family there are 27 same-residue pairs, at most four short. At m=19 the number is 21, at most one short. Radius-21 same-residue differences are signed unit, of square 42, and genuinely native.

Distinct difference lines here are not a multiplicity convention. For any real coefficients x of sum zero, the squared norm of $\sum x_i b_i$ is
$$
21\sum x_i^2-2\sum_G(\sum_{i\in G}x_i)^2
        +14\sum_{\{i,j\}\text{ short}}x_i x_j .
$$
The same formula works for a radius-12 cross edge (its deficit from the corresponding high radius is again seven). The group squares term costs at most $8\sum x_i^2$ and the matching at most $7\sum x_i^2$, proving strict affine independence. In particular no two unordered pairs give the same signed difference line within one family. Axes have **not** been proved unique across distinct P.

## Real corner Gram deletes two matching placements

Under additional no true 024 assume m=21,Q=4. The four short edges are all internal. Project each $b_i$ onto the actual three-dimensional space spanned by $D_P,D_H,{\bf1}$. All projections are the same vector $(28D_P+2D_H-15{\bf1})/65$ of square $1219/65$. The residual Gram is $A-(49/65){\bf1}{\bf1}^{\mathsf T}$ where
$$
 A=21I+7M-2\operatorname{diag}(J_{n_1},\ldots,J_{n_6}),
$$
and M is the matching adjacency. If a group of size n has e matched edges, put $z=2e/28+(n-2e)/21$. The block of $21I+7M$ has total inverse entry sum z. After subtracting $2J_n$ the block is still positive definite ($2z<1$), and its inverse has sum $z/(1-2z)$. Thus positivity of the residual requires $\sum z/(1-2z)\le65/49$. For the seven sorted distributions on the three groups of size three followed by the three of size four, two fail: (0,1,1;0,0,2) gives slack −69/50960 and (1,1,1;0,0,1) gives −155/20384. This is a strict exact obstruction in the actual graph coordinates. Passing the other five tests is not existence.

A local corollary for the actual radius-25 inventory: in an m=21 family, if E25 is its actual number of radius-25 pairs, then E25≤10(Q−4); in an m=19 family E25≤8(Q−1). Indeed at the tight minimum there are none; otherwise $6E25\le W\le L_{\max}+7Q$ because every radius-25 pair has weight six. Averaging the appropriate inequality over fixed-size subsets extends it without multiplying an axis by the number of its occurrences: for n≥21, $Q\ge E25/10+4\binom n2/\binom{21}2$; for n≥19, $Q\ge E25/8+\binom n2/\binom{19}2$. These bounds couple real short and 25-pair usage, but do not force a 25-pair to exist.

Reproduce with Python 3 standard library; the predecessor's verifier is pinned by SHA-256:

~~~
python -I verify.py /path/to/short-circle/verify.py
~~~
