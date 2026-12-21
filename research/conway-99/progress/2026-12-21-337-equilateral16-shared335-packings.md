# Equal-angle-16 triples attached to a fixed 335 in one extension

Zhang, Yongxian

Work on the last no121 six-type face at rank38. Restrict all fields in the theorem to one maximal marked extension H and one common closed-star seed (p,O). A triple of true337s with all three products 16 has product sum 48, so its common-star transform W=Σ b_i+τ is a true unit335, positive at p. Here τ=2+2d_p+D_{A+B}, where A is the four mates of O and B the remaining six seats. Use the established [common-star switches](2026-12-21-common-star-337-shell-switches.md) for the 335 transform and its Q=48 far-coordinate tiers.

**Results.** The equal-angle-16 triangles in this fixed-H seed are edge-disjoint. For a fixed true335 W, there are at most ten such triangles mapping to W in this seed and H (in a specified secondary-root subtype there are at most eight). These are common-extension, fixed-seed results, not graph-wide multiplicity caps.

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

If some far site of aggregate S_x=−1 is a second positive root in one of the preimages, its values in that triple are (+1,−1,−1), so its contribution to 63 P_xx is eight instead of the lower bound two in any preimage. Thus 2m+6≤63·(5/14)=22.5 and m≤8. This conditional refinement and the ten bound both refer to the same fixed W, seed, H and equilateral angle-16 inputs.

There is also a special nine bound. Suppose some O seat has all its three OO labels of aggregate −3. Its nine one-O labels then all have aggregate −1, since the full O row has signed sum −18. In each preimage triple, these nine labels are partitioned into three packets of size three according to which of its fields makes them negative (each field has six negatives at that O seat, including the three OO labels). If m=10, the remaining diagonal allowance of 63(Θ−P) at these labels is 2.5. For pairs a,b in this nine-set let C_ab count how many triples place the pair in the same packet, so that 63P_ab=3 C_ab−10. Since the neighborhood of the O parent is a matching, some label in this odd nine-set is nonadjacent to all the others in the nine-set. Fix it as a. For an ordinary other label b, ρ=1,σ=0 and the allowance forces 3C_ab−10=−1, or C_ab=3. There is at most one b with σ=1 (the other parent is mated to the other parent of a); there the ambient value is −9/4 and the same allowance gives C_ab at least two. Thus the total co-packeting of a with the other eight labels is at least 7·3+2=23. In ten triples it must instead be exactly 20, two per triple. Hence m≤9 in this situation.

The near inverse and the far numerator above were also independently checked by exact integer multiplication on all 7,056 ordered pairs of exterior labels. This checks the matrix identities, not the realizability of a labeled graph.
