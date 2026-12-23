# A sharp nine-field bag yields a marked ordinary 448; at most three bags per field

Zhang, Yongxian

In the rank-38 terminal seven-family face, fix the rooted five sites p,c,q,d,t with signs +,-,+,-,-, inducing the square p-c-q-d and edge p-t. Consider only a whole bag of exactly nine genuine 020 lines oriented to those signs whose existing local integer tariff W is 9. Write S for their ordinary sum and m for the triangle cap of pt. Define the physical field
\[
Y=S-D_p+2D_c-2D_q+2D_d+3D_t .
\]
It has charge 4, norm 48, t as its only +1, m as its only −2 and no other nonunit coordinate. The unique negative neighbor of m is p, the common triangle cap of m,t. The sites c,d are two of the mates in N(p) of its three private negative neighbors. Consequently each specific Y can pay for at most three such whole bags, without independently choosing the old positive corner or any decomposition of S.

Here are all the prerequisites and the checks. Write the mask on p,c,q,d,t in binary with p least significant. The 23-row sharp dual of the public nine-bag tariff gives equality on every exterior column, and the refined equality proof gives S squared = 604 and O=17; see conway99-nine-bag-equality-low-pair-price.md and its stdlib checker. At the five marked sites the values of Y are respectively (−1,0,−1,0,+1). For the full list of exterior tight masks the new coordinate equals S(x) minus the sum of the coefficients (−1,2,−2,2,3) on adjacent marked sites. Possible coordinates by mask:

    0: {−1,0}; 1: {−1,0}; 2: {−1,0}; 3: {−1};
    4: {−1,0}; 6: {0}; 8: {−1,0}; 9: {−1};
    12: {0}; 16: {−1,0}; 17: {−2};
    18: {−1}; 20: {−1}; 24: {−1}.

Masks 22 and 28 have no tight column. Mask 17, containing exactly p and t, is the unique triangle cap m; that cap cannot see c,d (it is paired with t inside N(p)), or q (the two p,q common neighbors are c,d). The caps of pc and pd analogously have masks 3 and 9: neither sees q because c,d exhaust p,q codegree, nor the other negative neighbor or t by the matching in N(p). These caps are distinct and negative in Y. Y is a literal integer station shift, and its charge is 4. Its single positive and single negative double give norm plus coordinate sum equal 4, hence its norm is 48. At m, the charge-4 field equation (A+4I)Y=−8 gives zero neighbor sum. Its neighbor t is its only positive, hence exactly one neighbor is negative, namely p. At p the neighbor sum is −4; the fixed m,t contribute −2,+1, so exactly three other private neighbors are negative. Given Y, read t,m from their coordinates and p from the adjacent negative (or as the cap). Choose an unordered pair of the three private negative p-neighbors. Their partners in the seven-edge matching N(p) must be c,d. The other common neighbor of c,d besides p then recovers q. This is the whole physical flag, so one Y has at most C(3,2)=3 sharp whole bags. The selected negative pair must lie in distinct mate classes, but allowing all three choices is safe.

If U_* is the number of actual charge-4 fields with this specified double, positive, and common-triangle negative, then the number of sharp whole bags is at most 3U_*. It is also at most (L5+2P4)/4 by the separate low-pair ticket argument; only the *minimum* of the two ceilings is payable, they are not additive. All other bags of size m pay W≥10(m−8) (including sizes below 8 trivially). Thus W≥453600+1200(N20−5922)+80B−min(3U_*, (L5+2P4)/4). No small global U_* is presumed, and this is not a graph exclusion.

Independent exact integer replay: the companion standard-library JavaScript independently regenerates the 133 admissible columns, all tight-mask coordinate sets, five marked values, and charge 4. The physical triangle recovery and three-choice inverse are proved above. The minimum of the two ceilings is essential.
