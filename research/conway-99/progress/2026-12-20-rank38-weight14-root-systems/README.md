# A cap on the root systems of the rank-38 weight-14 layer

Zhang, Yongxian.

In a hypothetical rank-38 SRG(99,14,1,2) let C=im(Q mod 7), Q=27I−9A+J. Consider all signed, integral, true +3 eigenvectors u whose reduction belongs to C and whose squared norm is 14. By [the small-support theorem](https://github.com/mxym/math/commit/d7450fe19233e54159c320d515c654b435a03fe5), every nonzero weight-14 word has such a signed representative up to its scalar modulo seven, and all these u have seven +1's and seven −1's. We prove any irreducible component of the associated root system is A of rank at most 22 or D of rank at most 11. This neither forces a word to occur nor rules out the single-root case.

## Roots and physical points

Q annihilates the real +3 space, hence (u,v) is divisible by 7 for any two such vectors: reduce u in im Q and v in ker Q. After rescaling by 1/√7 the norm is 2 and inner products are integral; reflection in u sends v to v−(u,v)u/7, again integral, in the same real eigenspace, with reduction in C and squared norm 14. This finite, reduced, simply-laced root system in its real span has type ADE. The same argument works for any root subsystem spanned by a subset of its roots.

For a root subsystem with span W, put λ_x=√7·proj_W e_x for the 99 physical coordinates x. These form a tight frame:
   
    Σ_x λ_x=0,      Σ_x λ_x λ_xᵀ=7 I_W,      Σ_(y~x) λ_y=3λ_x.

Each λ_x pairs to 0 or ±1 with every root, so its dominant Weyl conjugate is a minuscule weight or zero. The full scaled +3 projector is Γ=A+4I−2J/11, with diagonal 42/11 and off-diagonal A_xy−2/11. The unused projections have Gram matrix Γ−[(λ_x,λ_y)] which is positive semidefinite. In particular ||λ_x||²≤42/11. For the standard minuscule classification see [Etingof, Lie Groups and Lie Algebras, Lecture 30](https://math.mit.edu/~etingof/lnlg.pdf#page=141). In E6 and E7 the norms squared of all nonzero minuscule weights are 4/3 and 3/2 (the diagonal of the inverse Cartan matrix at the minuscule nodes); the tight-frame traces 42 and 49 would require 63/2 and 98/3 nonzero points respectively. E8 has none. Thus no exceptional component occurs.

## Excluding a D12 subsystem

Realize the roots as ±e_i±e_j for 1≤i<j≤12. The point weight tests on these vectors show that every point is a zero, a signed vector site ±e_i, or a spin site ε/2 with ε∈{±1}^12. (All coordinates are simultaneously integral or half-integral; the root bounds force the indicated forms.) If t points are spin sites, the number v of vector sites at each coordinate is v=7−t/4. Let E have the t rows ε. Distinct coordinates are orthogonal on spin sites, so EᵀE=tI. The case t=0 is impossible: v=7 signed units could not have total zero at a coordinate. Otherwise 12≤t≤28 and 4 divides t.

At any spin site x, the unused vector has norm squared 9/11. For each other spin y of the same sign parity (parity of its count of minus signs), the signed dot product ε_x·ε_y is a multiple of four. Cauchy applied to the unused vectors forces this dot product to be either 4A_xy−4 (the unused inner product equals 9/11, i.e. the unused vectors coincide) or 4A_xy (unused inner product −2/11). Thus each parity splits into at most five classes of equal unused vector: six distinct such vectors would have a sum of negative squared norm. For opposite parities the dot product is 4A_xy±2, both possibilities having the same squared offset from 4A_xy.

Fix x, write q for the size of its parity class, m for its equal-vector subclass, and define B=Σ_(spin y~x)(ε_x·ε_y−2). Since Σ_y(ε_x·ε_y)²=12t and x contributes 144, the other offsets from 4A_xy contribute 16(m−1)+4(t−q) before edge corrections. On an edge, writing dot=4+c, its correction over c² is 8(dot−2). Therefore

    B=t+q/2−16−2m.

Let z be the number of zero neighbors of x and b the number of its vector neighbors whose sign disagrees with ε_x in the vector coordinate. Taking the dot product of Σ_(y~x) λ_y=3λ_x with 2ε_x, then subtracting twice the spin degree, gives the exact second accounting B=36−28+2z+4b. Thus 2m≤t+q/2−24. The sizes t≤16 are impossible; if t=20, q≤5 max m≤5(q/4−2) would give q≥40. If t=24, every x has z≤q/4−m, so all spin–zero edges number at most

    (q₀²+q₁²)/4−Σ m_j² ≤ (q₀²+q₁²)/20 ≤ 28.8,

because each parity has at most five classes. There are only twelve vector sites, able to supply at most 168 edges to spin sites. A set of s physical vertices has average internal degree at most 3+s/9 (subtract the constant part of its indicator and use the second eigenvalue 3). Thus the 24 spin sites supply at most 136 internal degree units, and 168+136+28<24·14.

For t=28 there are no vector sites, so the 28-site induced graph has 12 independent +3 eigenvectors supplied by E. The remaining 16 eigenvalues sum to −36; Cauchy on their squares shows 2e≥9·12+36²/16=189, contradicting 2e≤3·28+28²/9<172. This eliminates D12, and hence all D components of at least this rank by restriction.

## Excluding an A23 subsystem

Represent the roots as e_i−e_j on the sum-zero space in R^24. Every λ_x has the form s_x(1_(B_x)−k_x 1/24), s_x∈{±1}, k_x=|B_x|≤12, by complementing a block and reversing its sign if necessary. The bound k(24−k)/24≤42/11 implies k≤4. Let r_i be the number of blocks containing i and λ_ij the number containing both i and j. The root i−j has fourteen nonzero coordinates, independent of the local choices of s_x. Thus

    λ_ij=(r_i+r_j)/2−7,       Σ_{j≠i} λ_ij ≤ 3r_i.

All r_i have the same parity. In the odd case call r_i≥9 high; if there are h highs, (h−1)(r_i−5)/2≤3r_i for every high, hence h≤14. A label with r_i≤5 would force all 23 others high. The labels with r_i=7 occupy disjoint sets of physical sites. If any high exists it must meet each of these sets in (r_i−7)/2 sites, so there are at most nine such labels; 14+9<24. If all labels have r_i=7 their disjoint sets need 168 sites.

In the even case at most one label has r_i≤6, so at least h=23 labels have r_i≥8. Each such label satisfies (h−1)(r_i−6)/2≤3r_i, hence all have r_i=8. A low label, if present, must then have r_i=6 and intersects none of the highs. Every pair of high labels therefore appears together exactly once. On each high label i its eight blocks have total deficit Σ_(B∋i)(4−|B|)=24−(h−1)≤2. At least six are size four: there are q≥ceil(23·6/4)=35 four-block sites. Two distinct size-four blocks have intersection zero or one.

Each four-block unused norm squared is 16/33. Before accounting for the site signs, the projected inner product of two distinct four-block weights is −2/3 on disjoint blocks and +1/3 on meeting blocks. Cauchy for the residuals, compared against the two possible physical inner products −2/11 and 9/11, forces equal signs to be adjacent exactly when their blocks meet, and opposite signs exactly when they are disjoint. Thus the physical Seidel matrix on the q sites is a diagonal sign switching of the block-intersection Seidel S=J+7I−2NᵀN, where N is their label-by-block incidence matrix. For any real vector a,

    ||Na||² ≥ (Σ_i (Na)_i)²/24 = (2/3)(Σ a_i)²,

so S≼7I. Switching preserves this. The average physical degree on these q sites is therefore at least (q−8)/2. The graph's mixing upper bound is 3+q/9. Together they imply q≤18, a contradiction. No A23 subsystem, hence no component containing it, can occur.

These are bounds on the joint geometry of possible minimum supports, not a count of those supports and not a lower bound on their number.

## A numerical cap on the entire shell

In fact every such integral u is exactly 7P₊z for some z integral at seven. Its reduction belongs to im(7P₊ mod 7) since that image equals im(Q mod 7). After picking an initial lift z, the difference is 7t with t integral at seven; both terms are +3 fields, so t is a +3 field and adding t to z fixes the difference. For a simple-root basis u_i this gives the normalized Cartan matrix (u_i,u_j)/7 = z_iᵀ(7P₊)z_j. Its rank modulo seven is at most 38. For A_n the corresponding cost is n−[7 divides n+1] (the tridiagonal Cartan has determinant n+1 and a unit (n−1)-minor), and for D_n it is n (determinant 4). The costs of orthogonal components add. The total real rank is at most 54.

The elementary dynamic program in count_roots.py bounds the total root count by 840; at the level of these necessary inequalities only, 2A20 attains the number. Each projective code line of weight 14 supplies just one pair ± of these signed fields, and conversely. Therefore there are at most **420** projective lines of minimum weight and at most **2520** nonzero words of weight 14 in the rank-38 image. This is only an upper bound, including the possibility of zero such words.

**Update:** [Virtual Gram labels and the full-rank diagonal test](../2026-12-20-rank38-weight14-virtual-gram/README.md) improve these bounds to 750 signed roots, 375 projective lines and 2,250 words.
