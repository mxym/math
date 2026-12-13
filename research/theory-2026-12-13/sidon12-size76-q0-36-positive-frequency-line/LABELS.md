# Towards a positive line: the equalities and the four-dimensional label obstruction

Use the standing hypotheses and notation of [F, the forced-line result](https://github.com/mxym/math/blob/c887c4fd6198179625196a6ed18959d11a25ca22/research/theory-2026-12-13/sidon12-size76-q0-36-forced-frequency-line/PROOF.md). In particular the 76-point binary Sidon set in dimension twelve has width at most 45, nonzero sum g, ambient polar rank ten with q zero on its radical, and a 36+40 split with projected rank two on the 36-side. In F's eight-space Y, A consists of the thirty frequencies of magnitude twelve on that side; write ε_b=V(b)/12 for b in A. A line in A is a triple b,c,b+c, with sign the product of the three ε values. Positive and negative signs give cell sizes (18,6,6,6) and (12,12,12,0) respectively. In both cases the opposite four cells have size ten.

## 1. If every line is negative

For b in A, let R_b be the smaller 12-point block, cut out on the 36-side by χ_b=−ε_b, where χ_v(x)=(−1)^(v·x). Choose x₀ in R_b and put

    E_b = {v : χ_v is constant on R_b}.

This is the annihilator in the dual of Y of the span of R_b−x₀, and contains b. If v is outside {0,b}, the character sum on this block is

    (V(v)−ε_b V(v+b))/2.

For v in E_b outside {0,b} this equals 12χ_v(x₀); since both magnitudes are at most twelve, v and v+b belong to A and ε_v=χ_v(x₀), ε_{v+b}=χ_{v+b}(x₀). Thus on E_b without zero the sign is exactly the affine phase χ_v(x₀) except at b, where it is its negative. Every line there not through b is positive. Conversely a negative line through b gives two such constant characters: the other two smaller blocks are disjoint from R_b, since their intersections with it have sizes 3−3=0. The three blocks on a negative line partition the 36 points.

Assume from now on there are no positive lines. Then dim E_b≤2, since dimension three already admits a line missing b. Therefore b is either isolated (dim E_b=1) or belongs to just one negative line (dim E_b=2). Distinct negative lines in A are disjoint. For b on one of them, the affine span of R_b in Y has dimension six. Any other frequency outside that line gives a smaller block meeting each of the three blocks in either two or four points, by F §5's intersection formula and the lack of another line through any of the three vertices. The three intersections sum to twelve, so all three have size four. Equivalently an intersection of two would force the other two to sum to ten, impossible.

Write h_x for the number of X-planes through the lift of x, and H(b)=∑_{x∈R_b} h_x. The formula k_x=12−2h_x for the number of smaller blocks through x in F §5 used only the cubic convolution and F §3, not the absence of lines. Thus

    132−2H(b) = ∑_{x∈R_b}(k_x−1).

For a vertex on a negative line the right side is 27·4, hence H(b)=12. For an isolated b the proof for a single frequency in F §5 applies without changes: v,v+b cannot both be large for v outside {0,b}, and if d_b intersections have size two then the number of Y-planes inside R_b is d_b−3 and H(b)=d_b+8. This last number is even since an X-plane meets R_b evenly. Therefore d_b≥4 and H(b)≥12. As ∑ h_x=36,

    360 ≤ ∑_{b∈A} H(b) = 432−2∑ h_x² ≤ 360.

Hence h_x=1 at every x, and the nine X-planes are a partition. For a negative-line vertex b there is just one nonprincipal character on its affine seven-space with magnitude twelve (the pair of other vertices); there are none of magnitude eight, since all external blocks meet it in four points. The second and fourth moments in F §5, now with two copies of magnitude twelve including the principal one, give exactly three Y-planes in R_b: there are 78 frequencies of magnitude four and

    2·12⁴+78·4⁴ = 128·(3·12²−2·12+24·3).

## 2. When large characters factor through the labels

Use the ten physical lines, D and d=10−dim D of F §§6–7. Let H be the annihilator of D in the dual of X; here this letter is local and does not denote the original g-orthogonal space. Since D contains W this is also a space of characters on Y. Label the nine planes by their centers modulo D, with multiplicities n_z. For v in H other than zero,

    ∑ n_z χ_v(z) = V(v)/4 ∈ {−3,−1,1,3}.

If all magnitudes are one, F §§7–9 already give a contradiction: the partition, the disjoint directions, even code, center constraints, and identical label counts are the only hypotheses used there. This includes d=0. Otherwise write T=A∩H and t=|T|>0.

For b in T, R_b consists of three entire planes. The three labels of those planes affinely span a space of dimension at most two. Its annihilator in H is precisely E_b∩H; this follows since all characters of H are constant on every plane and all labels are their actual images in X/D. Consequently

    d = dim(E_b∩H) + (# distinct labels of these three planes) − 1 ≤ 4.    (1)

Here three distinct binary points are affinely independent. In particular every b in T is a negative-line vertex, since three entire planes would contradict the one Y-plane in an isolated block. The three projected planes inside R_b are all its Y-planes. Thus their direction spaces in Y are pairwise disjoint away from zero: a shared nonzero direction gives a pair from each of two different planes, making another Y-plane.

For d=4 equality in (1) shows that T is a union of disjoint negative lines. Choose one; the three groups of three planes on this line have distinct labels within each group by (1), and also across groups by their different character values on the line. Thus all nine labels are distinct. Parseval now gives

    16·9 = 81+15+8t,

so t=6. The two negative lines have independent two-dimensional spans in H. Each block of either line meets each block of the other in four points, hence in a single whole plane. The nine planes form a 3 by 3 grid. In label coordinates dual to the two spans, each label consists of its row value and its column value. The four labels on any rectangle therefore sum to zero.

## 3. The projected directions for d=4

Here D has dimension six and B=D/W has dimension four. Call the nine projected directions in B the grid lines; each has dimension two. Any two in a common row or column span B by the disjointness just proved. In the dual of B, a nonzero character annihilates at most one grid line per row, hence at most three in all. It annihilates an odd number: extend it to the dual of X, where it kills W, and use the even-weight relation of F §6. Each grid line has three nonzero annihilators. Therefore the fifteen nonzero dual points consist of six killing three lines each and nine killing one each, since 3·6+9=27. Each of the six triple incidences is a transversal, with one position in each row and column.

Any rectangle of four grid positions has original directions **not spanning D**. Otherwise, since its center sum lies in D, F (6) would fail. Choose a nonzero h in the dual of D annihilating its four original lines. The restriction h|W is nonzero since two positions of the rectangle are in one row and their projections span B. Denote by l the number of original grid directions killed by h. Extend h to the dual of X, then add all sixteen characters of H. For every extension the nontrivial W restriction makes the 36-spectrum zero or ±8. Dividing by four gives a signed sum over exactly l labels. These labels are distinct, hence the mean of the squared sum over H is l, by orthogonality. This proves l≤4. In particular h kills exactly the four indicated directions and cannot be the normal for two different rectangles.

Two positions in different rows and different columns have projected lines meeting in dimension at most one. If they coincided, their two original lines, disjoint and spanning dimension four, would span the entire preimage of that projected line in D, including W. This contradicts the normal for the rectangle containing both positions. Therefore each such pair has at most one common nonzero annihilator on B. The six transversals count 6·3=18 pairs, exactly all pairs of this kind. Each occurs once, so all six permutation transversals are present.

Index the three even and the three odd permutation transversals by their associated dual points U={u₁,u₂,u₃} and V={v₁,v₂,v₃} in the dual of B. Each grid position is uniquely the intersection of one even and one odd permutation, since their relative permutation is a transposition. Reindex the positions by (p,q), meaning that the projected line has annihilator span(u_p,v_q). In the new indexing, two different positions share p or q precisely when they were in different rows **and** different columns of the old grid. In particular the four positions of the old rectangle avoiding the old row and column of (p,q) are exactly

    (p,s) for s≠q  and  (r,q) for r≠p.                              (2)

The nine points u_p+v_q are precisely the nine single-incidence dual points, so all are different and none belongs to U or V. At least one of U,V is a projective line. Indeed, if u₁+u₂ is not u₃, it cannot be in V (that would put a cross sum in U) and can only be u₃+v_j among the cross sums. Thus u₁+u₂+u₃ is in V. If neither triple were a line, these cross-sum conditions would give

    u₁+u₂+u₃=v_j,       v₁+v₂+v₃=u_i.

Then the sum of the other two u's would equal the sum of the other two v's, repeating a cross sum. This is impossible. Swap the two families if necessary so that V is a line; no assumption that U is a line is needed.

## 4. An impossible common offset

The three u_p are in different nonzero cosets modulo the two-space spanned by V (otherwise a cross sum belongs to U). For each p let e_p be the unique nonzero vector of B annihilated by V and by u_p. The e_p are the three nonzero vectors in the annihilator of V, so e₁+e₂+e₃=0. At every (p,q) the projected line contains e_p. Fix a linear splitting of D over B. The original line at (p,q) contains a unique lift e_p+w_{pq} with w_{pq} in W. For a fixed p the three w_{pq} are distinct, by disjointness of the original lines. Put m_p=∑_q w_{pq} and λ_{pq}=w_{pq}+m_p. Across a row of the new indexing the λ values are the three distinct nonzero vectors of W: each is the sum of the two other distinct w values.

For (2) choose the normal h_{pq} in the dual of D as above, and write t_{pq}=h_{pq}|W. It is nonzero and annihilates λ_{pq}, being zero on both lifts with first index p and second index different from q. Thus in each fixed row p the t_{pq} run through the three distinct nonzero functionals on W. In fact each column q has a constant t_q: for p≠r and q≠s the normals h_{pq} and h_{rs} are different, and both vanish on the two positions (p,s),(r,q). Those positions are in a common old row or column, so their original lines together with W span D. The restrictions of the two normals to W therefore cannot agree. As every row has all three colors, the color in row r at q must be the one from row p at q.

For any p,q and the two remaining first indices r,s, the normal h_{pq} gives

    h_{pq}(e_p) = t_q(w_{pj}) = 1+t_q(m_p)      for either j≠q,
    h_{pq}(e_r) = t_q(w_{rq}) = t_q(m_r),
    h_{pq}(e_s) = t_q(w_{sq}) = t_q(m_s).

The first equation uses that λ_{pj} is nonzero and differs from λ_{pq}; the last two use constancy of t along the column. Adding yields

    t_q(m₁+m₂+m₃)=1     for every q.

This requires all three nonzero functionals on W to take value one on **the same vector**, although their sum is zero. Therefore d=4 is impossible.

This proves that, under the no-positive-line assumption, only d=1,2,3 with at least one magnitude-three nonprincipal label character can remain. Nothing here alone excludes those cases.
