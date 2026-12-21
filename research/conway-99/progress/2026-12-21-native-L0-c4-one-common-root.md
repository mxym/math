# An \(L=0\) native Hoffman four-cycle cannot have one common intersection point

Zhang, Yongxian

Work in a hypothetical SRG\((99,14,1,2)\) with the original-zero native class, and assume the [extra native \(339\) inventory](2026-12-21-native339-empty-Hoffman-four-six/README.md) is empty: \(L=C339-231-22C222=0\). Four actual native \(22\)-cocliques cannot have their intersection-one graph equal to \(C_4\) **with the same physical point on all four intersection-one edges**. No negative-triangle or no-\(026\) hypothesis is needed for this exclusion. A four-cycle with different intersection points is not excluded here.

Write \(C_1,C_2,C_3,C_4\) in cyclic order and suppose every consecutive pair meets in \(p\), while opposite pairs meet in eight. The opposite-pair cells
\[
A=(C_1\cap C_3)\setminus\{p\},\qquad B=(C_2\cap C_4)\setminus\{p\}
\]
have seven sites apiece; the four single-occupancy blocks have fourteen apiece. All other twenty-eight sites are outside the union. They are \(Y=N(p)\) of size fourteen and a far set \(V\) of size fourteen. Put \(X=\sum_{i=1}^4 1_{C_i}-\mathbf1\), native of charge one and cost \(51\), with values \(3\) at \(p\), \(1\) on \(A\cup B\), zero on the single-occupancy blocks, and \(-1\) outside.

First the bipartite graph \(A\)–\(B\) is a matching. Otherwise it contains a three-site path whose leaves are nonadjacent (they lie in one coclique). Adjoin \(p\) to this path to form \(T\); \(p\) misses all three sites. Now
\[
                         g=D1_T-X
\]
is native of charge three and norm \(39\): \(\|D1_T\|^2=116-14\cdot2=88\) and \(X\cdot D1_T=7\cdot6+2\cdot4=50\). On the two leaves \(g\) is \(+1\); these are nonadjacent, so this native \(339\) cannot be a literal triangle station or a Hoffman positive-double field. This contradicts \(L=0\). Write \(t\) for the number of matching edges.

For \(a\in A\), let \(d=d_B(a)\in\{0,1\}\). The Hoffman row (each outsider meets an actual \(22\)-coclique four times) gives \(4-d\) neighbors in each of the single-occupancy blocks of \(C_2,C_4\). It cannot meet \(p\), \(A\), or the other two single-occupancy blocks, and has exactly two neighbors in \(Y\) by its nonadjacency to \(p\). Hence \(a\) has \(4+d\) neighbors in \(V\). Over all \(A\), the two allowed single blocks, \(Y\), and \(V\) receive \(28-t,28-t,14,28+t\) contacts respectively. In each of the first two blocks the fourteen sites contribute at least \(14-t\) common-neighbor witnesses to pairs of \(A\). In \(V\) the minimum integer binomial moment is \(14+2t\); in \(Y\) it is zero. These four minima already sum to \(42=2\binom72\). Thus equality holds in all, and every site of \(Y\) sees exactly one \(A\) while the fourteen sites of \(V\) each see two or three \(A\), with exactly \(t\) seeing three. The same holds for \(B\).

Put \(u=\#\{v\in V:d_A(v)=d_B(v)=3\}\). Every common neighbor of a pair in \(A\times B\) is outside the coclique union, since every union site shares some coclique with at least one of the two points. By the SRG codegrees, the mixed moment is
\[
98-t=\sum_{y\in Y\cup V}d_A(y)d_B(y)=14+(56+4t+u).
\]
Thus \(5t+u=28\), with \(0\le u\le t\), giving \(t=5,u=3\). For \(v\in V\), the four Hoffman rows and its two \(Y\)-neighbors give
\[
d_V(v)=d_A(v)+d_B(v)-4.
\]
Indeed it has \(16-d_A(v)-d_B(v)\) neighbors in the four cocliques' union (no \(p\)-neighbor); outside the union two of its neighbors are in \(Y\). Therefore \(G[V]\) has three degree-two, four degree-one, and seven degree-zero sites, hence five edges.

Finally \(d_p-X\) is exactly \(1_V-1_{A\cup B}\), a true native \(028\). Its positive shore must have all components isolated vertices, isolated edges, or induced three-vertex paths, by [the established native \(028\) shape](2026-12-21-native028-positive-edge-high-shell-transport/README.md). Three degree-two sites would be the centers of three distinct paths and consume at least six edges. This contradicts the five-edge degree ledger and proves the exclusion.

