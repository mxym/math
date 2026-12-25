# At most fourteen independent-intersection reflections per 339, and the exact mod-seven remote rank

Zhang, Yongxian

On the selected rank-42 determinant-49 face with the [actual pair spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd), fix an actual unit charge-three field h of square 39 with three independent positive points. **At most fourteen unordered pairs of genuine 333 marks T,U satisfy h=−1−t−u** (t=−1_T,u=−1_U). This result controls multiplicity, not just the number of possible fields. No such pair is assumed to exist. The remote-rank statement in Part 3 uses the p-rank definition, not the assumed existence of any splitting.

## 1. Fourteen dimensions after fixing the signs

Let B be the three positive coordinates, C the 36 negatives, Y=B∪C and Z the remaining sixty vertices. Every pair in the theorem comprises two sets B∪X and B∪(Z∖X) with |X|=30; its difference v has signs ±1 on Z, is zero on Y and is an eigenvector for −4. Hence all the v are orthogonal to the centered stations at Y: d_x·v=7v_x=0 there. The −4 eigenspace has dimension 44.

Write W_Y=27I−9A_Y+J, a positive rescaling of the centered station Gram. As W on the full graph is 63 times the orthogonal projector onto the −4 eigenspace, W_Y has spectrum in [0,63]. The eigenfield equation for h shows that each positive has ten neighbors in C and a negative of B-degree d has 2+d neighbors in C. Thus Y induces 81 edges, each positive has degree ten and each negative degree 2+2d within Y. Consequently sum(deg_Y²)≥804: the sum of the d is 30 and sum d²≥30. Let t_Y be the number of triangles in Y. Because every edge has exactly one common neighbor in the whole graph, t_Y≤81/3=27.

The first two traces of W_Y are 1092 and 42264. Expanding the cube gives
    tr(W_Y³)=39·27³+3·27²·39+81(39²+63·162)
                  +39³−27·39·162+243 Σdeg_Y²−729·6t_Y ≥ 1768824.
Indeed tr(J−9A_Y)², with the square inside the trace, is 39²+63·162; cyclicity of trace suffices for the cube. For 0≤x≤63, the polynomial 1−(1−x/34)²(1−x/63) vanishes at zero and is at most one. Summing over eigenvalues gives rank W_Y>29 by the displayed traces. Therefore the orthogonal space available to the real pair vectors has dimension at most fourteen.

## 2. Why fifteen pair vectors would be independent

Take different unordered pairs for one h. Write T=B∪X, S=B∪X' after orienting the pairs, and l=|T∩S|. The two possible intersections for T against the S pair sum to 36, hence both lie between 16 and 20, by the known maximum 20. The two sign vectors have product 4l−72. The two fields in any given pair have antipodal nonzero signed residues, since h has residue zero (9·39−11·3²=252) and so does the constant shift. Choose the orientation so that its sector is one of c,rc,r²c,r³c, with c a norm-five vector in F7², r the norm-one rotation represented by 2+2i. These four sectors represent the four antipodal pairs. The true distance relation l≡4+3c_T·c_S gives l−18≡3c_T·c_S. There is at most one representative in [−2,2]; the four-by-four value table for different pairs is
    K=[[1,2,0,−2],[2,1,2,0],[0,2,1,2],[−2,0,2,1]].
In particular for any fifteen pairs their sign-vector Gram is 56I+4F K Fᵀ, where F is the fifteen-by-four 0/1 sector-membership matrix. A diagonal entry is 60; the equal-sector off-diagonal is 4. Writing D=diag(m_0,…,m_3)=FᵀF, the determinant identity for I+AB and I+BA reduces nonsingularity to det(14I+D K)≠0. Across all C(18,3)=816 ordered nonnegative sector counts totalling fifteen, the minimum exact integer determinant is 38808. This contradicts the fourteen-dimensional containment above and proves the bound.

In the [unique-extra-123 412 endpoint](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc) write E3 for the total unordered intersection-three pairs of real marks, U=Σ_T τ(T) for the total triangle components, F for the number of low marks containing the unique QQ edge, b_x for the unordered field-realized remote splittings at x and σ for the QQ tip flag. The complete classification of non-independent triples and the true inventory identity in that source now give
    E3 ≤ (U+F)/2 + 14·(2Σ_x b_x−37−σ).
This is necessary; no positive lower bound for the independent-pair term and no complete contradiction are claimed.

## 3. The exact p-rank remaining at any single remote graph

Use the remote matrices of the same source: N=N(x) with matching M, R with 84 vertices, B the 14×84 incidence, K_R the R-adjacency. Over F7, BBᵀ=11I+J−M is invertible (its integral determinant is 24·10⁶·12⁷). Therefore the full vector space is a direct sum of the 70-dimensional remote ker B and the 29-dimensional invariant space with coordinates (t,y,Bᵀz), t scalar and y,z in F7¹⁴. On ker B the rank matrix 3I−A+4J acts as 3I−K_R because 1_R=Bᵀ1_N/2. On the second space A acts by
    (1ᵀy, t1+My+(11I+J−M)z, y+(J−I−M)z),
with the third entry in z-coordinates. The all-ones operator is the outer product (1,1_N,1_N/2)(1,1_Nᵀ,12·1_Nᵀ). Direct elimination over F7 gives rank fourteen on this fixed 29-space. Hence the restriction of 3I−K_R to ker B has rank **exactly 28** at graph p-rank 42 (indeed r−14 in general). Its square vanishes in characteristic seven, by the RR block of A²=12I−A+2J. In particular this is a 28-dimensional totally isotropic image inside the 70-dimensional space. A full ±1 eigenvector being in the kernel alone does not prove it is in the image.

## 4. The quarter-center belongs to the same physical extension

With the previously established fourfold station incidence at N=412 write f=34·1−Σ_T 1_T/4. This is an integer vector of charge three satisfying Af=−4f−6·1. The selected charged-field system is closed under integer combinations and constant-one shifts. Both 4f=136·1+Σt and 7f=Σ_x f_x d_x−6·1 belong to it, hence so does f=2(4f)−7f. The signed sectors of the 333s occur in equal antipodal pairs of populations, so c_f=0. Thus if ||f||²=39, it is one of the true 339 fields, not just an abstract vector with that numerical cost. For every actual field g of charge a,
    Σ_T g·t = 4g·f+1496a.
This does not assert that the minimum possible norm is achieved.

Run python3 -I -B verify.py. Only exact integer/fraction arithmetic is used.
