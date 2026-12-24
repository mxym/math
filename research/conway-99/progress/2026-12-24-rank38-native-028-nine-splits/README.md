# A unit native 028 has at most nine real 018 decompositions

Zhang, Yongxian. In rank 38 assume $G_{016}=G_{026}=0$, with no condition on 337. For any **unoriented** signed-unit native norm-28 axis $h$, the number of unordered decompositions of a fixed choice of its sign into genuine 018s is at most **nine**, so it pays at most **36** actual mixed boxes. If either shore has a three-vertex path or at least four internal edges, the bounds are eight and 28; if either shore has two three-vertex paths, they are seven and 21. The first bound improves the old 15/105 cap in the middle edge range; even the earlier edge-free 12/66 cap improves.

Each true box has one 028 axis. In terms of the [native 123 correction](https://github.com/mxym/math/commit/9eb84701ce5a0a7a3fd6a5c73997fb08d7b1612a), the complete native supply therefore obeys
\[
T_0\le36H_0+28H_1+36H_2
      =18C_{028}-48(C_{123}-99)+16(693\,\mathrm{atom770}).
\]
The nonnative supply is bounded separately by $20(G_{028}-C_{028})/2$. These counts do not exclude the entire mixed face.

## Real ownership words and their source energy

Use a family of $n$ different decompositions and the balanced ownership vectors $a_i\in\{\pm1\}^{28}$ on the support of $h$ from [the ownership lift](https://github.com/mxym/math/commit/e0e74ea64ba9b02890d3a09455cf58e1a56cd83f). They are zero elsewhere. Let $e$ be the common internal edge count of a shore, and $\ell_i$ the number of edges on its private four stations. The previous argument gives $a_i^TAa_i=48-8e+8\ell_i$. The half-differences $g_i=(x_i-y_i)/2$ have disjoint private sets, and their pairwise products for $i\ne j$ are $0,\pm1$. Since $a_i=2h g_i$ coordinatewise on the 28 singleton stations, $a_i\cdot a_j=4g_i\cdot g_j=0,\pm4$. No statistical independence is assumed.

For the lower bounds on $L=\sum_i\ell_i$ we use the preceding exact integer test. For each choice of private sign classes enumerate bipartite graphs on four labeled vertices, assign heights $4-d$, and remove shapes whose ownership lift gives native cost 14. The height totals over the 71 zeros are $140-4e$ and $98-9e-V$ (second binomial moment), where $V$ is the total number of three-site paths on both shores. The $n$ groups are disjoint. Allow arbitrary heights $0,\dots,5$ on the leftover $71-4n$ zeros. Maximize the sum of first moments of the private groups under both equalities; it is $16n-2L$. In particular for $n=10$ and $e=0,\dots,5$ the minimal costs over different $V$ start at $26,28,31,33,36,38$, respectively. The verifier uses the exact cost at every $V$, not only its minimum. A ten-element subfamily suffices to exclude all larger families.

## Compress the two shores, retaining the physical incidence constraints

Each shore is a disjoint union of singletons, single edges and three-site paths. If $v$ is its number of three-site paths, there are $14-2e+v,\ e-2v,\ v$ components of sizes 1,2,3. Every $a_i$ alternates on each component: a same-shore adjacent pair must belong to different summands. Use its unit alternating vector $\eta/\sqrt w$ as basis at a component of size $w$ ($\eta=(+), (+,-)$ or $(+,-,+)$). In these orthonormal bases let $C$ be the compressed opposite-shore adjacency matrix. A cell between components of sizes $a,b$ with binary edge block $M$ contributes
\[
 C_{AB}={s\over\sqrt{ab}},\qquad s=\eta_A^TM\eta_B.
\]
Write $\mu_P,\mu_N$ for the projections of the constant vectors on the two shores into these bases. Their component entries are $(\sum\eta)/\sqrt w$; their respective squared norms are $14-2e+4v_P/3$ and $14-2e+4v_N/3$.

For a nonnegative rational $k$ set $C'=C-k\mu_P\mu_N^T$. Its exact squared Frobenius norm is the sum of cell prices
\[
 {s^2-2ks(\sum\eta_A)(\sum\eta_B)\over ab}
\]
plus $k^2\|\mu_P\|^2\|\mu_N\|^2$. For every component-size pair enumerate all nonempty binary $M$ and retain only those whose induced local graph (including the two component paths) respects the common-neighbor bound $2-A_{ij}$ for every pair. Such a test cannot discard a real cell. Each admissible pattern has nonnegative multiplicity. For each component type and each vertex role (singleton, endpoint or middle), its number of opposite-shore neighbors summed over all cells is the exact sum of $4+d$ for that role. For each size pair the number of nonempty cells is at most the product of the component counts. Finally, every pair of sites of one component can have at most **one** common opposite neighbor: each adjacent pair already has cap one; the two nonadjacent endpoints of a three-site path already have its middle as one common neighbor. Sum these upper bounds separately by component type and internal vertex distance on both shores. The supplied rational multipliers price every local pattern individually against these identities and capacities. They give an upper bound $Z$ for $\|C'\|_F^2$. No realizability of an optimal cell array is required.

## A parity-sensitive inequality for the words

Let $S=\sum_i a_i a_i^T/28$ in the same orthonormal component bases. Then $\operatorname{tr}(S^2)\le n+n(n-1)/49$. A diagonal entry at a size-$w$ component is $nw/28$. Write $m_2=\sum w^2=28+4e+2V$. In each same-shore off-diagonal entry the sign-word inner product is an integer of parity $n$, multiplied by $\sqrt{w_Aw_B}/28$.

* For odd $n$, summing the ordered same-shore off-diagonal squares gives at least $(392-m_2)/784$.
* For $n=10$, divide a shore's components into two classes by the parity of the number of minus signs in its $n$-word. Two members of the same class have even Hamming distance, hence absolute inner product at least two. The two class weights sum to 14, so their squared weights sum to at least 98. The ordered same-shore off-diagonal squares on both shores are thus at least $4(196-m_2)/784$.
* For $n=8$ use the safe bound zero.

After removing the diagonal squares and this off-diagonal quantity, we obtain $2\|S_{PN}\|_F^2\le V_{\max}$, where
\[
 V_{\max}=n+{n(n-1)\over49}-
 {n^2m_2+\begin{cases}4(196-m_2)& n=10,\\392-m_2&n=9,\\0&n=8\end{cases}\over784}.
\]

Inside the two shores the total contribution to $\operatorname{tr}(AS)$ is exactly $-4en/28$ (the $2e$ same-shore edges are all crossed). Therefore
\[
 2\langle C,S_{PN}\rangle=((48-4e)n+8L)/28.
\]
The ownership words have opposite sums on their two shores, since they are globally balanced. It follows that $\langle\mu_P\mu_N^T,S_{PN}\rangle$ is nonpositive: it is minus the sum of their squared shore sums divided by 28. Thus $2\langle C,S_{PN}\rangle\le2\langle C',S_{PN}\rangle$. Cauchy--Schwarz gives the necessary comparison
\[
 \left({(48-4e)n+8L\over28}\right)^2\le 2 Z V_{\max}.
\]
The left expression before squaring is positive throughout this test.

## Exact exhaustion and scope

For $0\le e\le5$ and $0\le v_P\le v_N\le\lfloor e/2\rfloor$ there are 20 unordered profiles. At $n=10$, all 20 give a strictly positive gap in the wrong direction (smallest $544/49$). At $n=9$, all 16 profiles having $e\ge4$ or $v_N\ge1$ give a strict gap. At $n=8$, all six profiles having $v_N=2$ do. The supplied Python verifier has no dependencies; it regenerates the four-site graphs, $1\times1$ through $3\times3$ physical cells, all exact price rows and each final squared gap. It does not invoke a numerical solver. The caps need not be sharp, and improving an upper bound on the supply of boxes is not the same as exhausting every global rank-38 candidate.