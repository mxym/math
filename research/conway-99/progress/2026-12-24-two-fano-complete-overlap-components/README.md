# The complete overlap-one components at two eligible Fano lines

Zhang, Yongxian

In any common determinant-49 extension of a hypothetical SRG(99,14,1,2) with two distinct eligible Fano lines, form the graph on **all** eligible Hoffman 22-cocliques other than the four Fano endpoints, joining two when their intersection has size 1. Every connected component is an isolated vertex, one edge, a path on three vertices, or a 5-cycle. This theorem does not assume rank 42 or any selected colored support, and does not assert that these possibilities occur.

Use the physical geometry of the [two-Fano host bound](https://github.com/mxym/math/commit/3f68a97c5784724c8fcbcf5382cc3900bb18d228). Write $H_1,\ldots,H_4$ for the endpoint cocliques and let
$$b=(2\mathbf1-\sum_{i=1}^4 1_{H_i})/5.$$
Its values at the two blank sets and four corners, at the 20 exclusive sign sites, and at the 45 remaining sites are respectively $0,1/5,2/5$; hence $\sum b=22$ and $b^2=8$. Each nonendpoint $H$ intersects each of the four endpoints once, and has $b\cdot1_H=8$. Distinct nonendpoint hosts meet in 1 or 8. In particular 15 is impossible: the difference at intersection 15 is an eligible signed 014, whereas the two already eligible Fanos exhaust such lines, and each has exactly its original pair of endpoints (the shared 15 points are its blank set). Nonendpoints avoid both blank sets.

Write $D$ for the overlap-one adjacency and $u_H=(1_H-b)/\sqrt7$. These centered vectors are perpendicular to $b$ and have Gram $2I-D$.

## Reconstructing a genuine fifth host

Take any four distinct nonendpoints indexed by $J$, with exactly three overlap-one edges among them. Then
$$X=5b-\sum_{j\in J}1_{H_j}=b-\sqrt7\sum_{j\in J}u_{H_j}.$$
This is integral because $5b=2\mathbf1-\sum_{i=1}^4 1_{H_i}$. Its coordinate sum is $110-4\cdot22=22$; its squared norm is $8+7(2\cdot4-2\cdot3)=22$. Thus every coordinate is 0 or 1 since the nonnegative integers $X_x(X_x-1)$ sum to zero. It is a true eligible Hoffman indicator in the same extension: the expression uses only signed native endpoints, native nonendpoints and an integer constant (the standard charge fold), and its negative has charge 2 and cost 22. Equivalently $AX=4\mathbf1-4X$ also follows directly from the same integer combination, so the selected sites are independent. It vanishes on both blank sets, hence is a nonendpoint. Its exact intersections with any existing nonendpoint $H$ are
$$
X\cdot1_H=
\begin{cases}
8-7(2-\deg_J(H)),&H\in J,\\
8+7\deg_J(H),&H\notin J .
\end{cases}
$$

## From the fifth host to the complete list

A triangle in $D$ must be an entire component: its Rayleigh quotient is 2, the maximal possible eigenvalue by the Gram, and any edge out of the triangle would prevent its characteristic vector from being an eigenvector. A cycle component of any length $k$ satisfies $\sum_{\rm cycle}u_H=0$. At an exclusive site the identity $\sum_{\rm cycle}1_H=k b$ then gives $5\mid k$. In particular an entire triangle cannot occur.

The graph is thus triangle-free. At any vertex of degree at least three, that vertex and three of its neighbors induce a claw with three edges. The reconstructed $X$ above has intersection $8-7(2-3)=15$ with the center, impossible. Hence every component is a path or cycle. An induced five-vertex path is also impossible: its first four vertices induce exactly three edges, and the fifth, with exactly one neighbor among those four, has intersection $8+7=15$ with $X$. This rules out every path component of order at least five and every cycle of order at least six; the 4-cycle was ruled out by $5\mid k$.

Finally a four-vertex path cannot be a complete component. Its reconstructed $X$ meets its endpoints in 1 and its two inner hosts in 8, so is different from all four and joins both endpoints. Since the graph contains **all** nonendpoints this contradicts its being a four-vertex component. The only possibilities are therefore $A_1,A_2,A_3$ and the 5-cycle. In the last case the five indicators sum to $5b$, so together with the four endpoints they exactly doubly cover every physical vertex.

