# Actual native and non-native 028 costs in a rank-38 024 splitting

Zhang, Yongxian. In rank 38, let a6 count the unoriented genuine 018 pairs with absolute inner product six; L24 the number of actual unoriented norm-24 axes; X the number of actual boxes of type (16,24,32). Let T0 and T1 count actual (20,24,28) boxes whose 028 axis is respectively original-native or not. With **no genuine 026** the following five inequalities hold. In each row read c(a6−X) ≤ z T0 + t T1 + m L24:

|c|z|t|m|
|--:|--:|--:|--:|
|4|2|1|30|
|9|3|1|90|
|9|9|4|45|
|15|12|5|90|
|5|4|0|60|

In particular the ninefold bound distinguishes a genuine native receipt from a genuine non-native one. The same proof with the prior full-palette defect payment replaces X by X+Y+8P, with Y and P as in the [weighted 024 cover](https://github.com/mxym/math/commit/c6c5562ef8daa00af96fcfecf1a3872af5a94a48). These are necessary conditions, not existence or nonexistence of the graph.

Fix each 024 axis Q with either orientation. Use the cited deletion theorem on its **actual** splittings Q/2±p, leaving a set of n midpoints: p²=12; distinct real products belong to {0,±2}; a set orientable with all real pair products −2 has size at most four. The summed losses are at most X. Write the finite Gram in the five-dimensional nondegenerate space Q-perpendicular over F7, using ordinary product divided by 12. A tangent pair means normalized finite product ±1 (as opposed to zero); it therefore has real absolute product 2. It gives a real box with axes Q and p±s, of types 24,20,28. There is a unique Q in such a box; the two other unoriented axes recover the unordered midpoint lines by their half-sum and half-difference. Consequently tangent pairs counted here never reuse a real box, even across axes Q.

Orient tangent p,s so that their **real** product is −2. Then the 028 is p−s. Its nativity is equivalent to p,s having equal residual vectors in the full nondegenerate six-space, by the rank-38 residue/native correspondence (see the [rooted 020 proof](https://github.com/mxym/math/commit/435a0c4a85d2580ff145b6b525787182d31f60ce)). If the residual lines coincide, their product and common norm force these exact signs (s=−p would give normalized product −1 instead of +1). Halves in midpoint definitions cause no ambiguity since 2 is invertible modulo seven; p−s is an integral neutral axis.

Use a nonsingular pivot of rank r in the span modulo its radical, as in the five-group proof. If a maximal family of signatures admits three signed consistent groups, partition all actual rows into those groups; there are at most twelve physical rows. With n=3h+d, 0≤d<3, there are at least 3 binom(h,2)+hd within-group pairs. They are all tangent, but no nativity assertion is needed: use the smaller of z,t for their price. For n=0..12 the five asserted integer inequalities follow directly.

The exact finite enumeration at ranks 1..5 has 1,1,6,45,2225 maximal families; respectively 0,0,0,9,751 enter the second branch (failure of the explicit three-group covering search also safely enters this branch). In each of the remaining 760 families, r is four or five. **Its physical span has zero radical.** Indeed in a nondegenerate ambient five-space, if the span has dimension s and restricted rank r, its radical of dimension s−r is contained in its perpendicular of dimension 5−s. Thus 2s−r≤5; when r=4 or 5, s=r. The pivot Gram signatures now distinguish full residual lines, not merely projected line labels.

Number these signatures with the actual pivot first. If multiplicity of signature i is m_i, the native tangent pairs number exactly Σ binom(m_i,2). The non-native pairs number exactly Σ m_i m_j over unordered distinct tangent signatures. These are **actual unordered pairs of midpoints**, so large multiplicities are retained. For every signed consistent subset of signatures its total multiplicity is at most four by the physical obstruction. The program enumerates m_i=0..4 (at least one on each chosen pivot) under all these conditions and checks all five inequalities for this family. Subsets inside any maximal signature family are allowed. Finally sum over Q and restore the deleted midpoints. No estimate equates physical axes with abstract projective directions.

Run `python3 -IB verify.py` with a C++17 compiler (`c++`) available. finite.py is the signed-basis and verified cover implementation from the cited prior package. Every orbit and all multiplicity searches are rebuilt from scratch; no float, optimizer, or stored catalogue is used. Compile without -DNDEBUG if manually invoking the C++ checker.
