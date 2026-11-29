# The quadratic four-slice part of the eight-variable bent graph

Every eight-variable bent function that has a bent four-decomposition with **quadratic** constituents belongs to the connected component of the quadratic bent functions in the full minimum-distance graph. A path can be taken through bent four-decompositions in the **same** four slices. Intermediate constituents need not stay quadratic. The result includes functions outside the completed Maiorana–McFarland class, so it does not follow from known connectivity inside that class.

We prove a reduction to four graphs on six-dimensional alternating forms and give a finite exact verifier for those graphs. No connectivity of the whole eight-variable graph is claimed.

## 1. Four slices and synchronized switches

Use \(X=\mathbb F_2^6\), \(Y=\mathbb F_2^2\) and write a function on \(X\oplus Y\) as four constituents \(g_y\) on \(X\). An arbitrary given affine four-decomposition can be put in this form by an affine change of coordinates, which preserves bentness and adjacency. For bent \(g_y\), write \(q_y=g_y^*\) for the dual, with \(\widehat{(-1)^{g_y}}(a)=8(-1)^{q_y(a)}\). Walsh transform first in \(X\) then \(Y\) shows that the four-slice function \(f\) is bent exactly when
\[
                            \sum_{y\in Y} q_y(a)=1
                         \quad\text{for every }a\in X^* .             \tag{1}
\]
In fact the four signs indexed by \(Y\) must be a two-variable bent truth table, which means odd parity. This is the usual bent four-concatenation criterion; see [Polujan–Pasalic–Zhang–Kudin](https://arxiv.org/abs/2404.16220).

For a bent constituent \(q\) and an affine three-flat \(E\) on which \(q\) is affine, the switched \(q+1_E\) is bent by the minimum-switch theorem (Carlet, as in [Kolomeec, Proposition 1](https://eprint.iacr.org/2015/1203.pdf)). Its dual differs from \(q^*\) on a three-flat of direction \(L^\perp\), where \(L\) is the direction of \(E\). Indeed the Walsh sum restricted to \(E\) is zero unless the frequency restricts to the affine slope on \(L\), when it is \(\pm8\). Both full Walsh transforms have magnitude \(8\), and the switch subtracts twice that restricted sum. Exactly the frequencies in the affine slope coset change sign, as claimed.

Suppose two dual constituents \(q_i,q_j\) are affine on the **same** three-flat \(E\). Switch both on \(E\). This preserves (1) and changes the two primal constituents on parallel three-flats (their offsets can differ). Their union across the two selected \(Y\)-slices is an affine four-flat in \(X\oplus Y\): add the vector joining the two coset representatives, whose nonzero \(Y\)-coordinate is independent of the common three-dimensional direction. Thus this synchronized operation is one minimum-distance step of size \(16\) in the full eight-variable graph.

## 2. Moves on quadratic polar forms

A six-variable quadratic is bent if and only if its alternating polar form is nonsingular. Its dual is also quadratic, with inverse polar form. For the latter claim, completing the square in the Walsh sum gives
\(q^*(u)=q(A^{-1}u)+q(0)+q^*(0)\) for polar matrix \(A\). This explains the inverse polar matrix and also how linear parts transform.

Let \(A_i,A_j\) be the polar forms of two currently quadratic dual constituents. If a three-space \(L\) is isotropic for both, they are affine on each \(L\)-coset. Choose independent linear forms \(u,v\in L^\perp\). The support of the quadratic \(u(a)v(a)\) is an affine four-flat, a disjoint union of **two** three-flats with direction \(L\). Apply the synchronized step of §1 on the two flats in turn. The second restrictions are unchanged by the first switch because their supports are disjoint. The resulting pair is again quadratic, with both polar matrices increased by
\[
                                   H=u\wedge v.
\]
Here \(u\wedge v\) has value \(u(x)v(z)+v(x)u(z)\). The other dual constituents are unchanged. Each such pair move uses two actual minimum-distance steps, and it preserves (1), including its affine and constant parts. No restriction on those lower-degree parts is required in finding an \(L\).

Fix the alternating sum \(B=A_i+A_j\). Define a graph \(\mathcal G_B\) whose vertices are alternating \(6\times6\) binary matrices \(A\) with both \(A,A+B\) nonsingular. Put an edge from \(A\) to \(A+H\) for every choice above: a three-space \(L\) isotropic for \(A,B\), and \(H=u\wedge v\) with \(u,v\in L^\perp\) independent. The \(A+H\) and \(A+B+H\) forms are automatically nonsingular: in a basis with \(L\) as one half, adding \(H\) changes only the other half's diagonal block and not the invertible cross block. In any case all graph steps can be independently checked from their witnesses. A path in \(\mathcal G_B\) is a sequence of available moves on the two selected dual constituents, leaving their sum function unchanged.

The polynomial
\[
                         P_A(t)=\operatorname{Pf}(A+tB)\in\mathbb F_2[t]
                         \tag{2}
\]
is constant along each edge. In the basis with \(L\) first, every term in the Pfaffian must match its three vertices with the other three, since the \(L\) block is zero for both \(A,B\). Thus the Pfaffian is the determinant of the cross block, which is unchanged. Change of basis does not affect it because all invertible binary matrices have determinant one.

## 3. Exact six-dimensional calculation

Up to one change of basis it suffices to use \(B\) of rank \(0,2,4,6\) in standard form with the corresponding number of upper-diagonal pairs \((1,2),(3,4),(5,6)\). The exact component counts are:
\[
\begin{array}{c|r|l}
 \operatorname{rank}B & \#\text{vertices} & \text{component sizes}\\\hline
 0&13888&13888\\
 2&6720&6720\\
 4&5952&3072,\ 2880\\
 6&5760&2880,\ 2880 .
\end{array}
\tag{3}
\]
In the last two rows the two components are exactly the fibers of (2). At rank four its possibilities are \(1\) and \(1+t+t^2\); at rank six they are \(1+t+t^3\) and \(1+t^2+t^3\). To see the list, (2) has constant term \(1\) and value \(1\) at \(t=1\), and degree at most half the rank of \(B\), by taking \(B\) in its standard form and counting its possible matched pairs. At rank six the leading coefficient is \(1\). Thus the coefficient of \(t^2\) distinguishes the two possible polynomials. At rank six exchanging the orientation of the pair, \(A\mapsto A+B\), replaces \(t\) by \(t+1\) and interchanges them.

Here is the finite certificate procedure for (3), implemented in the companion verifier. Number the 15 upper entries \((i,j)\), \(i<j\), lexicographically for \(i,j\in\{0,\ldots,5\}\), and represent an alternating form by the mask whose bit positions are those entries. Enumerate all \(2^{15}\) masks, checking nonsingularity by binary elimination (also confirmed by the parity of the 15 perfect matchings for the Pfaffian). Enumerate three-spaces as the distinct seven-element nonzero spans of triples; this produces \(1395\) spaces. For each such space \(L=\langle l_1,l_2,l_3\rangle\), the test that \(A|_L=B|_L=0\) is just the three pairings on this basis. Compute the seven distinct nonzero \(\{u\wedge v:u,v\in L^\perp\}\). For each valid \(A\) satisfying the three pairings, union \(A\) with \(A+H\) for those masks \(H\). Each union used to join two different pieces is rechecked directly by its basis, its \(u,v\), and its two nonsingular endpoints. At the end the number of pieces and the \(t^2\) label (computed by exact three-term products in the matching formula) give (3). This procedure uses only explicit finite binary arithmetic; it is not a random graph test.

One cross-component fixture is used in rank four. For \(B=513\), the sum of the first two standard matched pairs in the mask convention, take \(A=1104\) and \(C=16423\). Both pairs \((A,A+B)\) and \((C,C+B)\) are nonsingular, their two \(t^2\) labels are different, and \(A+C=17527\) is nonsingular. All these statements are verified by the same arithmetic.

## 4. Connecting a four-decomposition

Assume the starting four dual constituents are quadratic and all four are bent. Let their polar masks be \(A_1,A_2,A_3,A_4\). By (1) their sum is zero. Pair the first two and the last two; they have the same sum \(B\).

* If \(\operatorname{rank}B=0,2\), the pairs can be aligned by moving one to the other in the single component (3).
* If \(\operatorname{rank}B=6\), the two endpoints of the fixed pair have opposite \(t^2\) labels. The moving pair can therefore be aligned with the fixed one in some orientation: choose the target endpoint in its component.
* If \(\operatorname{rank}B=4\) and the labels match, align directly. If they differ, first put \(B\) in its standard form by a common change of basis on \(X^*\), preserving the available moves. In each component separately move the two pairs to \((A,A+B)\) and \((C,C+B)\) of the fixture in §3, with \(A,C\) assigned according to the two labels. Now pair across instead. Their new common sum \(A+C\) has rank six. Use the second case to align them.

After such alignment the four forms consist of two repeated pairs, not necessarily all equal. Applying the rank-zero graph to one repeated pair makes all four equal. Each operation has been realized through actual switches while keeping the original four-slice bent decomposition, and it ends with quadratic constituents, possibly with altered affine terms.

When all dual polar matrices equal \(A\), the four primal polar matrices are also all equal, to \(A^{-1}\). By the completing-square relation, their linear coefficients are the dual linear coefficients transformed by the common inverse; their sum is zero by (1). Each coefficient is therefore an affine function of the two slice bits (a Boolean function of two variables is affine precisely when its four values have even parity). The four constant terms are an arbitrary two-variable Boolean function, of degree at most two. Hence the final whole function is quadratic. All quadratic bent functions are in the single component of the completed Maiorana–McFarland class, by [Kolomeec, Theorem 3](https://eprint.iacr.org/2015/1203.pdf). This proves the claimed placement in the full graph.

## 5. A certified example outside the completed class

Use the four dual quadratic ANF's with upper masks
\[
                    (4408,\ 3896,\ 31454,\ 25822)
\]
in the same convention, and add constant \(1\) only to the last. Their polar matrices are nonsingular and the masks sum to zero, so the primal concatenation defined by these duals is bent by (1). The checker uses its actual Walsh truth tables, verifies degree four, and rules out a four-dimensional \(\mathcal M\)-subspace. For this last check use Dillon's criterion, recalled in [Pasalic–Polujan–Kudin–Zhang](https://arxiv.org/abs/2304.13432): such a subspace is exactly what is required for membership in the completed class. Form the relation on nonzero \(a,b\in\mathbb F_2^8\) for which \(D_aD_b f\) is identically zero. Search independent sets of four generators that satisfy it pairwise. It is enough to test the generators since \(D_{a+b}=D_a+D_b+D_aD_b\) and the differences commute, so the property extends to their span. The checker visits all admissible partial generator lists and finds no rank-four list.

The checker also follows a concrete labeled matrix path from this example to all four equal forms, replaying its synchronized switches on the complete truth tables. It verifies bentness and distance \(16\) at each step, and verifies a quadratic final whole function. Thus the placement is not a consequence of being inside the already known connected construction class.

Existing bent four-decompositions and their use in constructing examples outside the completed class are the precedents cited above. The new claim is the connectivity of this **quadratic-constituent** part to the quadratic component, with certified pencil components. It does not assert that all eight-variable bent functions admit this decomposition, that all bent four-decompositions can be reduced in the same manner, or that the full minimum-distance graph is connected. It concerns mathematical truth tables, not any encryption implementation.
