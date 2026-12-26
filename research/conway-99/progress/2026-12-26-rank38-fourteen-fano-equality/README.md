# The fourteen-Fano endpoint has only two signed Gram patterns

Zhang, Yongxian

Assume rank 38, no true 026, and fourteen actual unoriented Fano fields. No other colour assumption is used. Up to permuting axes and reversing individual signs, only two half-Gram matrices survive. In the first case the 14 fields contain only two sign-coherent seven-subsets and no larger one. In the second case they contain three sign-coherent eight-subsets and no larger one. Consequently every native unit 123 meets at most eight of the fourteen nonorthogonally (at most seven in the first case).

## The finite coverage

Use the two physical Gram matrices and mod-seven quadratic representation in [the fourteen bound](https://github.com/mxym/math/commit/04ec3bc94cb23aaf316c0e86c58b8cae981f118c). The number m of heavy (absolute inner product 4) pairs is at most floor(14·22/18)=17. If the light graph had no clique of size five, Turán's theorem applied to parts 4,4,3,3 would require at least 18 heavy pairs. Thus we may use five pairwise light anchors. Independent sign choices normalize the first row positive. Enumerating all 64 sign words and all 120 permutations gives the seven switching classes 0,1,3,7,12,13,63. In the nonsingular rank-five case enumerate a one-dimensional complement of the correct determinant. For type 13 choose a nondegenerate four-subset and split the fifth residual into zero and nonzero isotropic cases in the hyperbolic plane; the two isotropic lines and all nonzero vectors on them are conjugate under the plane isometries. Outside fields have a nonzero product with each anchor, their first product may be taken positive, and their actual half-products are uniquely read from ±1 and ±2 modulo seven. The code enumerates all tuples within the heavy budget and checks positive semidefiniteness of both exact ordinary real Gram matrices, as in the preceding certificate.

## Results and sign-coherent subfamilies

In anchor order the numbers passing both real Gram checks are 170,104,33,99,4,0,15,120. Of 545 terminals, 462 have m=14 and two maximal-size seven-subsets, and 83 have m=12 and three maximal-size eight-subsets. No terminal has any other type. A subset of fields is sign-coherent if one can orient all pair products to be positive. After fixing its least indexed field a, this is equivalent to the product of the three signs at (a,i,j) being positive for every other two fields in the subset. This gives the exact clique search in the verifier. All fields paying a given native true 123 form such a subset, by the signed-pair argument of [the ten bound](https://github.com/mxym/math/commit/6b13cb1eddb4c822ad4ceae7d080ad32dc878d95). The reported numbers count maximal-size subfamilies, not maximal-by-inclusion subfamilies.

For reproducibility the 322 different labelled words are further classified by explicit signed permutation. Fix one root on the input, try each rooted representative, normalize root row signs positive and seek an exact edge-preserving permutation. This gives respectively 276 and 46 distinct words in two switching classes. The representative words below read i=0,…,13, j<i; a,b,c,d mean actual half-products +1,−1,+2,−2, diagonal 7.

```
aaaaaaaaaaaaaabaaaabdaaabcdaaaabcadbaaacbbccaaaacbcbacbaacbbaabbbbacabbaabbbbacaabbaabbbbaa
aaaaaaaaaaaaaabaaacbbaabdaacaacabbaaaadbaaaacacaabbababacbbbbaaaadcaaabbabababcabbbbaaaabad
```
Run `node verify.js` (standard Node.js). This is a necessary classification. Neither formal board is a construction of a candidate graph.
Independent cold replay reproduced all eight anchor tables, the exact 462/83 terminal split, and the two switched isomorphism classes among 322 distinct words. This proof constrains physical fourteen-line configurations and does not construct one.
