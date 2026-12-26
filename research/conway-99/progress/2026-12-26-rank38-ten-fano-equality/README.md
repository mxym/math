# The ten-Fano equality catalogue for a marked native 123

Zhang, Yongxian

On rank 38 in the absence of a true 026, let an actual native unit 123 field Y meet ten ordinary unoriented Fano fields nonorthogonally. With their signs chosen so that Y·F=+7, all their cross products equal +2 or +4. This is the endpoint of the ten bound, not a new global existence result. The +4 graph is one of the first four graphs below; even forgetting the square class of the ambient space gives only five possible graphs.

## Coverage and normalization

Use the real support Gram and finite six-dimensional quadratic quotient established in the preceding ten-bound certificate (6b13cb1eddb4c822ad4ceae7d080ad32dc878d95): the unsigned Gram is 35 on the diagonal, −1 on +2 pairs, −10 on +4 pairs. Summing all entries bounds the number m of heavy (+4) pairs by floor(10·26/18)=14. The physical signed Gram divided by 2, modulo 7, has diagonal zero and light/heavy entries 1/2. It is realized in a nondegenerate 6-space of square determinant. No two different labels can give the same vector: self-product vanishes modulo 7 and cross products do not.

The light graph has at least 31 edges so contains a triangle (a triangle-free graph on ten vertices has at most 25 edges). Either fix four light anchors, or fix a light triangle and insist there is no light four-clique anywhere. For k=3 or 4 light anchors the Gram C=J−I is invertible, with C^{-1}=−I+J/(k−1). Write an outside vector as (a,z), its k products a in {1,2}^k and a residual vector in dimension 6−k. Orthogonalizing over F7 covers all residual forms by diagonal (1,…,1,lambda), lambda in {1,3}. Each outside point satisfies a^T C^{-1}a + z²=0; for k=3, at least one entry of a must be 2. Pairs are admitted only for total product 1 or 2. The checker exhausts increasing tuples, m≤14 and exact positive-semidefiniteness of the real support Gram. Its lower bound on future m sums only the least existing costs and omits future mutual pairs, so cannot discard a true clique. At k=3 it explicitly rejects any terminal containing a light 4-clique.

The six-space is square; for k=4, det(C)=−3=4 modulo 7 is square, so the actual residual plane is square. We include the extra nonsquare case as a cross-check. The k=3 branches have no feasible terminals even before checking real PSD. The dimension-four branches give 4,176 and 6 PSD terminals; their union has 343 distinct labelled binary heavy words. The final isomorphism step searches actual bijections and checks all pair entries (vertex invariants only prune the search). Exactly five classes remain with multiplicities 62, 96, 168, 16, 1 among these words. Only the last occurs in the nonsquare branch.

## Heavy graph representatives

Read each 45-character string in lower triangular order i=0,…,9, j=0,…,i−1. A 1 is the +4 pair, a 0 is the +2 pair.
```
000000000010001010010110000000101001101000100
000000000010001010010110000000101001000110010
000000000010001010010110000000101001100100101
000000000010001010010001010000011000111100000
000000000000001100000010000000100000000100000
```
The enumeration is a necessary catalogue, not a construction. Run `node verify.js` with standard Node.js.
Independent complete cold replay reproduced both empty triangle-anchor branches and all 343 distinct labelled words, with exact class sizes 62/96/168/16/1; the first four are the square residual types and the final is an enlarged nonsquare type.
