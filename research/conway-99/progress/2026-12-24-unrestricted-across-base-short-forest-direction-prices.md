# Actual short direction reuse across the orientations of one base

Zhang, Yongxian

Keep the base (p,R) of the all-orientations short-337 forest. Use a Kruskal spanning forest in nondecreasing r on the graph of all real fields at that base, joining pairs r≤18 only. Fix an arbitrary orientation δ of a neutral line. Orient every possible edge of that line as (b,c) with b−c=δ; this introduces no multiplicity. Only when δ(p)=0 and δ restricted to N(p) consists of h≤4 fully opposed mate edges and zero elsewhere can it occur. For h≥1 each of those h distinct real opposite edges has triangle cap p. Their orientations determine both slot choices on those h axes. For a given δ and p there are at most C(7−h,4−h) possible bases R.

Suppose two different edges of the same direction have labels b,c and b',c'. Then g=b−b'=c−c', δ·g=0 by equal norms. Let t=r(b,b')=r(c,c'), r=r(b,c). Their b-side orientations Q_b,Q_b' differ in j of the 4−h other axes, since the signed near δ fixes the h changed axes. The projected edges are perpendicular because their h and j axes are disjoint. Thus the star residual vectors b−v_b,c−v_c,b'−v_b',c'−v_c' also form an orthogonal rectangle (a parallelogram whose adjacent edges are orthogonal) on the sphere of squared radius 31/2. Its diagonal b−c' has squared residual length 2(r+t)−7(h+j)/2. The parallelogram identity gives

    || b+c'−v_b−v_c' ||²=62+7(h+j)/2−2(r+t).

Put k=h+j. Sum the minimum squared distances of the fractional centers v_b+v_c' to arbitrary integers on their far seats. On RT, parents on unchanged axes contribute (±1/4)² in both orientations, and on changed axes (1/2)², for a total 3+9k/4. On RR, each pair of two unchanged axes contributes 1/2 (two half integers); each pair of one changed and one unchanged contributes 1/4 (four quarter discrepancies); pairs of two changed axes are integral. This gives (1/2)C(4−k,2)+k(4−k)/4=3−3k/4. TT costs zero. Consequently

    r+t≤28+h+j≤32.

Within a fixed slot pair j=0 this proves that for r≥10+h all repeats have t≤18, so they are in the same pair of original local ≤18 components on their respective sides. If first contracting all individual-slot ≤18 components, only one such edge can be needed between those two components (never add this to a possibly different all-orientations forest).

In the all-orientations Kruskal forest, any two chosen edges of a given actual direction must have t≥r: otherwise both b-side endpoints were already connected via their shorter edge, as were both c-side endpoints, so at most one δ-edge can be used. In particular **every actual direction with r=17 or 18 costs at most one edge per eligible (p,R)**. For r=16 one must have h+j≥4, hence h+j=4. If h<4, at most two edges are possible: their Q on the other 4−h axes must all be pairwise antipodal. Do not apply this reasoning verbatim to h=4 (where the Q is fixed).

A uniform auxiliary bound including h=4 follows by considering all k chosen edges of one direction. Their midpoints m=(b+c)/2−v_bar have ||m||²=19−r/2 and distinct midpoints have m·m'≤19−3r/2, because their squared half-distances are t≥r. For r≥13 the squared norm of their sum gives k≤floor(r/(3r/2−19)). In particular the entirely physical per-(p,R,direction) bounds for r=13,14,15,16,17,18 are 26,7,4,3,1,1. The r16 bound is 2 unless h=4; in all cases the 17/18 bounds do not depend on the availability of any other marking. These prices are only for actual eligible (p,R), not for every raw shell vector. No global contradiction is claimed.