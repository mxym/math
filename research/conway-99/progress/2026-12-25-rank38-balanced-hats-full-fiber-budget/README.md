# Balanced hats, no bad switch, and the full physical fiber above either (14,4) or (12,5)

Zhang, Yongxian

All four rank-38 entries. Here (t,z) means t pairwise-long (radius at least 19) genuine 337s at a single positive pair P, z of them bad. A (14,4) family has two bads missing each hat, and cannot share thirteen sources with another (14,4) while exchanging one bad. A (15,3) with all three bads missing the same hat is likewise impossible. These are necessary conditions, not closure of either entire size.

## Duplicate-source energy and a same-hat exchange

For the aggregate M of the t sources plus each of their bads a second time, both sizes have 18 formal labels. Let i,j be the missed-hat counts among those 18 including copies, d the number of doubled sources. The previously proved [unrestricted native floor 36 for 18 labels](https://github.com/mxym/math/commit/d845e985a457be92befd426165933189fe999fa9) applies to repeated **finite labels**. As in the [twelve/five proof](https://github.com/mxym/math/commit/c43dcdfddf0d7ea991f9714b3a390c99e7506e9f), let W' include any physical long lifts, using formal weight 2 for identical copies. Then W'≥36, and

    M²=18·18²+19·18+42d−2W';
    M·(D_P,D_h,D_j,1)=(26·18,7i−18,7j−18,−33·18).

The +42 per duplicated pair accounts for the true scalar product 37 instead of 16. If three of four bads miss h then (i,j,d)=(6,2,4). The field M−9D_P−3D_h−2D_j+3·1 has charge four and norm ≤36, below the integer floor 44 from its coordinate sum. Four at the same hat were already impossible by the [three-per-hat cap](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f). In a (15,3) with all three missing h, (6,0,3) gives M−8D_P−3D_h−D_j+4·1 of charge −2 and squared norm ≤26, below the charge-two floor 28.

It remains to control switches in a balanced (14,4). Its field Y=−M+9D_P+2D_H−4·1 has charge four, squared norm 136−2W'≤64, and on the four square sites (p,p',h,j) has values (1,1,−2,−2). For any integer x put T(x)=x(x+1)/2≥0. Hence Σ outside T(Y_s)≤(64−44)/2−4=6. Suppose that a second family differs only by exchanging one bad b for another b'. The hat is unchanged since both families have distribution 2+2. Thus Y'−Y=−2(b'−b). This difference has absolute value two on exactly 2r external sites, where r≥7 is the physical exchange radius; b and b' agree on the square. At every such site the two triangle numbers have sum at least one since the only zeros of T are −1 and 0. Both fields together have only 12 units outside, contradicting 2r≥14. No signed-unit claim on Y is needed.

## Short edges to a chosen witness, not hypothetical extra degrees

Fix one indicated witness in the **actual full fiber** at P, containing m sources, of which b are bad. Write N_P for its unordered short pairs, Nbb,P the bad–bad subset. An extra good has at least one short edge to the witness; otherwise it gives a forbidden [13/5](https://github.com/mxym/math/commit/b87a726a3fc8aec53b5f62eb712495c8f3557849) or [15/4](https://github.com/mxym/math/commit/9b4ca104df1882930b1df362ccd0730d7e6147c3). For an extra bad let u,v count its short edges to the original bads, goods respectively. If u=1 then v≥1 because replacing the unique short bad would contradict the above result or the [twelve/five no-switch theorem](https://github.com/mxym/math/commit/e79bf9b1311a01e8b939fa932442b9cb2f3fe820). If u=0, deleting its v short good neighbors gives an actual long family of size t+1−v with z+1 bads. Six bads permit size ≤8 and five permit ≤12. Thus v≥5 at (12,5), or v≥3 at (14,4). Altogether

|fixed witness|per extra bad|whole marked fiber|
|---|---|---|
|(12,5)|u+v≥2 and 4u+v≥5|N_P≥m+b−17 and N_P+3Nbb,P≥m+4b−32|
|(14,4)|u+v≥2 and 2u+v≥3|N_P≥m+b−18 and N_P+Nbb,P≥m+2b−22|

Indeed the edges charged run between the witness and a specific outside source, so none is shared by two extra sources. The cost 4u+v uses one unweighted N_P plus **three**, not four, extra copies of Nbb,P; similarly 2u+v uses one extra copy. Do not sum prices for multiple witnesses of the same full fiber. No positive lower bound on the number of eligible P is presumed.

Check: `python3 -I -B verify.py`.
