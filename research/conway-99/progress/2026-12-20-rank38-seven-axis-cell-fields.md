# A rootwise integer Gram test for Seidel rank 38, on all 21 nine-point cells

Zhang, Yongxian · 2026-12-20

Assume G is SRG(99,14,1,2). For the exclusions only, suppose its Seidel matrix J-I-2A has F7-rank 38 and use the [proved original norm-14 exclusion](https://github.com/mxym/math/pull/280). Put M=3I-A+J/9. The SRG identity gives M²=7M and M(A+4I)=0. For integral z with sum divisible by 9 the field Mz is integral; a field of squared Euclidean norm 14 would be primitive because no square divisor >1 divides 14. The rank-38 result prohibits such an original field. All tests below include zero vectors as allowed outcomes.

Fix any root x, and label its seven signed-neighbour pairs by the vertices of K7. For each axis edge e={i,j} let P_e be the four second-sphere sites with parents on these axes. Let C_e consist of x, both signed pairs on i,j and P_e (nine points), and write f_e=M1_(C_e). Let d_e=e_G(P_e), c_ef=e_G(P_e,P_f) for distinct cells. The following normalized even integral Gram matrix K=(<f_e,f_f>/7) is determined by the internal and pairwise edge counts of the twenty-one cells:

* K_ee=8-2d_e;
* K_ef=-c_ef when e and f share an axis;
* K_ef=4-c_ef when e and f are disjoint.

Indeed <f_e,f_f>/7=3|C_e∩C_f|+9-1_Ce^T A 1_Cf. On the diagonal the nine-set has 14+d_e internal edges. For adjacent index edges the common points form one triangle and the directed cross count includes its 6 directed edges, 4 edges from x to the remaining first-layer signs, 8 incidences between signed parents on the common axis and the far sites of the two cells, and c_ef further edges. For disjoint index edges the intersection is x and the fixed cross count is just the 8 root edges. The formulas follow.

For any integral assignment t to the 21 cells, t^T Kt is a nonnegative even integer, and at rank 38 it cannot be 2: the original field sum t_e f_e has squared norm 7 t^TKt and mass 9 sum t_e before projection. In particular, for any subset F with m edges and p disjoint unordered pairs of edges, put W_F=union_(e in F) P_e. Then

  4m+4p-e_G(W_F)=|sum_(e in F) f_e|²/14 is nonnegative, and cannot be 1 if the rank is 38.

For the three edges of a triangle of K7 this says every three-axis block of 12 far sites has at most 12 edges unconditionally, and never exactly 11 under rank 38. At 12 the field vanishes: its unprojected input has value 3 at x, 2 at the six signed parents, 1 at the twelve sites and 0 elsewhere. The identity Mz=0 then forces internal degree exactly 2 at each of the twelve sites; every mixed-axis far site touches this set once, and every far site on two other axes touches it three times. This does not claim that any individual block attains 12. For two disjoint index edges the signed difference yields 4-d_e-d_f+c_ef≥0, and ≠1 at rank 38; in particular two cells of d=2 cannot have exactly one crossing edge, and cells of degrees 2 and 1 cannot have zero crossing edges. For an overlapping pair the positive sum similarly prohibits c_ef=7-d_e-d_f at rank 38 (hence c_ef≠3 when both d=2).

For each i, sum_(e incident i)f_e=0. To see this, if u_i is the indicator of the two signed points on axis i, then sum_(e incident i)1_Ce=(A+4I)(e_x+u_i). These seven incidence relations are independent over the rationals (the unsigned incidence of K7 has rank seven), so the normalized positive lattice here has rank at most fourteen. A cut in a single complete star reproduces the known wing cut after contraction, rather than an independent exclusion; the triangle and disjoint-pair conditions do not need all cells to lie on one wing. All f_e vanish on x and the first sphere, including at the ten unselected signed points, which see only x in C_e.

As a consistency check put E0=sum_e d_e and E1=sum_(e,f adjacent) c_ef. The 24 far sites containing a fixed axis have two neighbours in that slice for every one of its 24 sites: for a site its own signed parent row contributes one mate in the row, and the opposite signed row contributes one other neighbour by mu=2 after accounting for the first-sphere matched pair. Summing yields 2E0+E1=168. Hence the sum of all 35 three-axis internal edge counts is exactly 5E0+E1=168+3E0. This alone does not exclude rank 38 or a full numerical interval. The practical gate tests all signed combinations rather than assuming an extremal triangle or an automorphism.

