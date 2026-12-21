# Equal-angle-16 triples attached to a fixed 335 in one extension

Zhang, Yongxian

Work on the last no121 six-type face at rank38. Restrict all fields in the theorem to one maximal marked extension H and one common closed-star seed (p,O). A triple of true337s with all three products 16 has product sum 48, so its common-star transform W=Σ b_i+τ is a true unit335, positive at p. Here τ=2+2d_p+D_{A+B}, where A is the four mates of O and B the remaining six seats. Use the established [common-star switches](2026-12-21-common-star-337-shell-switches.md) for the 335 transform and its Q=48 far-coordinate tiers.

**Results.** The equal-angle-16 triangles in this fixed-H seed are edge-disjoint. For a fixed true335 W, there are at most nine such triangles mapping to W in this seed and H (in a specified secondary-root subtype there are at most eight). These are common-extension, fixed-seed results, not graph-wide multiplicity caps.

## Interactions with one triple

For any exterior eligible 337 b of the same seed (meaning distinct from the three source fields), W·b≥6: there is one common positive p, the six common negative B seats, and at most one contrary far positive. The difference b−W is neutral, with p exterior and height four due to its opposite near signs on O and A. Thus its norm cannot be 14 or16 (their exterior heights are at most one or two) or the absent 18 shell. In particular W·b≤26. The common-star transform gives
```
           W·b = Σ_{i=1}^3 b_i·b − 50.
```
Write v for the common residual class of the three source fields in the anisotropic plane H⊥/H: their centered norm is five and physical product16 gives centered product 5, forcing identical classes. The constant in τ disappears on centering. Each centered station is the evaluation of a graph vector u_x and contributes zero residual class: 3u_x lies in the base lattice and 3 is invertible modulo seven. Thus W has residual 3v, with the centered coordinate inner products giving the residual products modulo seven. For an eligible outsider b put s=v·residue(b), giving W·b≡11+3s mod7. The possible s-values are 5,3,0,4,2 by the norm-five circle. The individual angles then have residues s+11 and the following bounds:
```
 s     individual candidate angles      surviving angle sums
 5             9,16,23                        62,69
 3             14,21                          56,63
 0             18                             none
 4             15,22,29                        59,66
 2             13,20,27                        60,67
```
For the angle lists, the same-seed minimum is nine: the far sum of two fields has squared norm 30+2q and integral coordinate sum −48, so x²≥−x at each coordinate gives 30+2q≥48. The missing shells and the established same-seed angle30 exclusion apply. To check the last column, use the interval 56..76 for the sum, its residue from W, and the forbidden values W·b=23,24 (which would give neutral norms 26,24). In particular, a same-residual outsider has at least two products 23 with the triangle and its other product at least 16. This rules out a second equal-angle-16 triangle on an edge; it also rules out an angle-9 neighbor at a vertex of this triangle within the same H and seed. No same-triangle assumptions are made outside the declared scope.

## Distinct preimages give mutually orthogonal planes

Fix W and set S=W−τ. Any two distinct preimage triples are disjoint. If they had a shared vertex, choose a new vertex from the second triple; its product with S is 37+2·16=69, but to the first triple its product sum is at most 16+23+23=62. In fact all their cross products are 23, since product with S is 69 and the same-residual list applies. The residual classes of all preimages agree because each is w/3 when w is the residual of W.

For any one preimage, the three real vectors b_i−S/3 form a regular simplex in a two-dimensional subspace: their squared norms are14 and off-diagonal products −7. Different preimages give orthogonal subspaces by the cross products 23 and ||S/3||²=23. These subspaces all lie in the real −4 eigenspace and vanish on the entire closed star. Their sum has an orthogonal projection P whose contribution from one triple has entries
```
 (P_triple)_{ab} = (3 Σ_i b_i(a)b_i(b) − S_a S_b)/63.
```
This is the simplex tight-frame identity (the two nonzero Gram eigenvalues are 21).

## Exact far projection and the cap

Let Θ be the ambient orthogonal projection onto the −4 space with closed-star coordinates zero. It is supported on the 84 far sites. The fourteen neighbors already span the root as well (the −4 row at p); their near Gram for 63 times the original eigenspace projection is Q_N=27I−9M+J, with M the matched-pair permutation matrix, and its inverse is (3I+M)/72−J/576. Each far site's Gram row to these seats is 1−9·1_{its two parents}. For two far sites a,b write ρ for the intersection size of their parent pairs and σ for the intersection of one parent pair with the matched mates of the other. Multiplication gives near contribution −5/4+(27ρ+9σ)/8 to the residualized 63-Gram. Subtraction yields
```
          Θ_ab = (24 δ_ab−8 A_ab+2−3ρ−σ)/56 .
```
In particular Θ_aa=5/14, consistently with the star rank14 and remaining dimension30. All these identities use the graph's adjacency matrix A, with unit real projections not Gram matrices scaled by seven.

At a far label having exactly one O parent, the sum S is −1 or −2 and only two values 0,−1 occur in each triple. Every plane therefore uses the diagonal weight 2/63 there. If m preimage triples coexist, Θ−P is positive semidefinite; its diagonal bound first gives m≤11. If m=11, each of these one-O labels has diagonal allowance only 1/2 in 63(Θ−P). Choose one O parent and use the three guaranteed B mate axes (the axes with no O seat) to choose one B seat per axis. These three seats are distinct, not mates, and not mated to the chosen O seat, so all three corresponding far labels exist and are one-O labels. For any pair of these labels ρ=1,σ=0, so 63 Θ_ab=−9/8−9A_ab. By positive semidefiniteness, 63 P_ab is an integer within 1/2 of this number, hence is exactly −1−9A_ab, congruent to 2 mod3. But the simplex formula modulo3 gives 63 P_ab≡−11 S_a S_b≡S_a S_b. All three pairs would have their S values opposite modulo three, impossible for three entries with only the values −1,−2. This excludes m=11, proving at most ten.

If some far site of aggregate S_x=−1 is a second positive root in one of the preimages, its values in that triple are (+1,−1,−1), so its contribution to 63 P_xx is eight instead of the lower bound two in any preimage. Thus 2m+6≤63·(5/14)=22.5 and m≤8. This conditional refinement and the preliminary ten bound both refer to the same fixed W, seed, H and equilateral angle-16 inputs.

There is also a special nine bound. Suppose some O seat has all its three OO labels of aggregate −3. Its nine one-O labels then all have aggregate −1, since the full O row has signed sum −18. In each preimage triple, these nine labels are partitioned into three packets of size three according to which of its fields makes them negative (each field has six negatives at that O seat, including the three OO labels). If m=10, the remaining diagonal allowance of 63(Θ−P) at these labels is 2.5. For pairs a,b in this nine-set let C_ab count how many triples place the pair in the same packet, so that 63P_ab=3 C_ab−10. Since the neighborhood of the O parent is a matching, some label in this odd nine-set is nonadjacent to all the others in the nine-set. Fix it as a. For an ordinary other label b, ρ=1,σ=0 and the allowance forces 3C_ab−10=−1, or C_ab=3. There is at most one b with σ=1 (the other parent is mated to the other parent of a); there the ambient value is −9/4 and the same allowance gives C_ab at least two. Thus the total co-packeting of a with the other eight labels is at least 7·3+2=23. In ten triples it must instead be exactly 20, two per triple. Hence m≤9 in this situation.

The near inverse and the far numerator above were also independently checked by exact integer multiplication on all 7,056 ordered pairs of exterior labels. This checks the matrix identities, not the realizability of a labeled graph.

## Full-row improvement: the general cap is nine

The following full-row argument rules out ten preimages, without the special all-negative-OO-row hypothesis. Continue with the same fixed W, seed, H and equal-angle-16 preimages. Let m=10 and set R=504(Θ−P), so R is positive semidefinite. Fix one O parent and consider the twelve far labels having this parent. Call a label inactive if S=−3, necessarily an OO label, and active otherwise. If z are inactive, the numbers of active S=−1 and S=−2 labels on the row are respectively 6+z and 6−2z, since the row has size twelve and its S-sum is −18. An inactive label is constant in every simplex. Consequently the R diagonal is 180 on inactive and 20 on active labels.

There are two distinct matchings to track. The twelve labels are the remaining neighbors of the O parent after removing p and its own mate, hence actual graph adjacency on these labels is a perfect matching. Independently, the twelve other parents are the six remaining full matched axes in N(p); pairing labels whose other parents are mates gives a second perfect matching, called the parent-mate pairing here. Every vector in the range of Θ vanishes on the original closed star and has eigenvalue −4, so its sum over this far row is zero. The same holds for every simplex. Thus R has zero row sum over these twelve columns, at each of their rows.

An actual edge between active and inactive labels would make its R-entry −81 or −90 (no simplex term reaches an inactive coordinate). Its magnitude exceeds √(20·180)=60. Thus the inactive set is paired internally by actual adjacency, so z is even, hence 0 or 2.

For two active labels, the residue of 63 P_ab modulo three is −10 S_aS_b, while 63 Θ_ab is −9/8−9A_ab, or −9/4−9A_ab for a parent-mate pair. By the diagonal bound |R_ab|≤20 the allowed entries of R are exactly the following short lists (an actual-edge term is an integer multiple of 9 in the 63 scale and does not change the lists):
```
                  ordinary pair        parent-mate pair
 same S-type          −1                  −10 or +14
 opposite type     +7 or −17                 −2
``
Call an opposite-type ordinary pair with entry −17 a low pair. If a label has two low partners, their mutual entry must be at least (2·17²)/20−20=8.9, by projecting their two vectors off the central label in a Gram representation. Thus those partners must be a same-type parent-mate pair with entry +14. In particular no label has three low partners.

For z=0 a row of an active label has five others of the same type and six of the opposite type. Ignoring the parent-mate correction and low pairs, its sum including the diagonal is 20−5+6·7=57. The parent mate changes this by +15 if it is same-type with entry +14, and by −9 in either other case. Each low pair reduces the sum by 24. A +14 parent mate would therefore need three low partners, impossible. Every label then needs exactly two low partners to sum to zero, which in turn require a +14 mate pair, a contradiction.

For z=2 there are eight S=−1 and two S=−2 labels. For any active label, the two inactive entries sum to −27 if it is parent-mated to one of them and to −18 otherwise; both sites are actual nonneighbors. For an S=−2 label the active baseline sum is 20−1+8·7=75. If its mate is inactive it needs exactly two low partners (75−27); if active it needs two when the mate correction is −9 (75−9−18), and three for the impossible +15 correction. For an S=−1 label the active baseline is 20−7+2·7=27. It needs no low partners if its mate is inactive or contributes correction −9, and exactly one if its mate contributes +15. Consequently the two S=−2 labels b,d each have two low partners (a,a′) and (c,c′), and these are distinct +14 parent-mate pairs of S=−1 labels. No label of either pair is low to the other central label.

In a Gram representation of R, the vectors U=a+a′+(17/10)b and V=c+c′+(17/10)d each have squared norm 51/5 (use diagonal20, mate entry14 and the two low entries −17). The four inter-pair S=−1 entries are all −1 because each parent mate is already inside its own pair. The four cross-centre entries are all +7, and the entry between b,d is at least −10. Hence
```
     U·V ≥ −4 + 4·7·(17/10) −10·(17/10)^2 = 147/10 > 51/5,
```
contrary to positive semidefiniteness. This rules out z=2 and completes the general nine bound. The earlier special eight bound (a secondary positive at aggregate S=−1) remains unchanged.
