# Two eligible Fano lines allow at most nineteen eligible Hoffman 22-cocliques

Zhang, Yongxian

In any common determinant-49 extension of a hypothetical SRG(99,14,1,2) that contains **two distinct eligible Fano lines**, the number $M$ of eligible Hoffman 22-cocliques is at most **19**. More precisely $M\le16+c$, where $c\le3$ is the number of components on the two blank fifteen-sets. If any eligible 33-set has intersection 12 with all four Fano endpoints, then $M\le15+c\le18$. There is no rank, selected colored support, or full-symmetry assumption. This does not exclude two Fanos or the graph.

Use the notation and established physical geometry of the [two-Fano cap](../2026-12-22-two-fano-hoffman-cap/README.md). There are four endpoint cocliques, two per Fano; every other eligible coclique avoids $W=W_1\cup W_2$ and meets each of the four signed shores once. Nonendpoint pairs intersect in 1 or 8 (the 15-intersection would produce a third eligible Fano). The two physical Fano vectors $r_1,r_2$ are orthogonal of squared norm 14. The union $W$ is bipartite cubic, and its components have side-size partition $15,5+10$ or $5+5+5$ by the [33-set and cubic-component geometry](https://github.com/mxym/math/commit/af14dd40d9c10e8eccccbd094fb7e452bb317cab) (only $c\le3$ is needed for the numerical cap).

## Which components can be singular?

As in the earlier cap, project out the physical stations $\Pi e_x$ for $x\in W$ and the two Fano vectors from $E_{-4}$, where $\Pi=(3I-A+J/9)/7$. The remainder has dimension $d=11+c$. Put
$$
b=(A1_W-3\,1_W)/15.
$$
For a nonendpoint coclique $H$ the projected field is exactly $w_H=b-1_H$. Indeed before projection it is $-1_H+(2/9)\mathbf1$; on $W$ its coordinates are all $2/9$. The station Gram on $W$ has constant eigenvalue $10/21$, giving the projection $(7/15)\Pi1_W$. Subtraction gives the formula, and the projections on $r_1,r_2$ vanish. Thus $m=M-4$ vectors $w_H/\sqrt7$ have Gram $2I-D$, where $D$ is the adjacency of the overlap-1 graph. This positive semidefinite Gram has nullity one or zero on each connected component by Perron--Frobenius. In the singular case its nullspace has a strictly positive primitive integer vector $u$ (integer matrix with one-dimensional rational kernel, and positive Perron vector). Write $h=\sum_Hu_H$. The vector relation is the physical identity
$$
 h^{-1}\sum_H u_H\,1_H=b .
$$
The four intersections of the two fields' signed shores are called corners and the 20 points in one signed support only are exclusive sites. The values of $b$ on $W$, the four corners, the 20 exclusive sites, and the 45 remaining points are respectively $0,0,1/5,2/5$. Indeed the corresponding $A1_W$ values are $3,0,3,6$. Thus every host of a singular component avoids every corner. Also $5\mid h$ by evaluation on any exclusive site. A singular component has rank at least 4: on at most four vertices the only connected graphs of spectral radius exactly 2 are $C_3,C_4$ (a proper connected supergraph of a cycle has larger radius; trees of this size have radius $<2$). They have primitive constant weights and masses 3 and 4, respectively.

For a genuine 33-set $T$, let $d_i$ be its intersections with the four endpoints. The formula for $b$ is also $b=(2\mathbf1-\sum_{i=1}^4 1_{H_i})/5$, by checking the same four cells. Consequently $b^t1_T=(66-\sum_i d_i)/5$. If all four $d_i=12$, this is $18/5<5$, whereas every actual host has intersection 5 or 12 with $T$. No singular component can then exist and $m\le d$.

## Four actual corner roots

Let $\eta_x$ be the projection of $\Pi e_x$ to the above $d$-space, for each corner. The Gram of the four $\sqrt7\eta_x$ is
$$
G=3I-A_{\rm cor}-(r_1r_1^t+r_2r_2^t)_{\rm cor}/2 .
$$
In fact, on $W$ every corner station has constant coordinates $1/63$, since it has no neighbors in $W$. The constant part of the $W$-station Gram subtracts $30(1/63)^2/(10/21)=1/63$ in every entry of the unscaled Gram, cancelling the $J/63$ term. Subtracting the two mutually orthogonal Fano directions now gives the displayed formula. Corner pairs sharing a sign cannot be adjacent. Split the corners into the two opposite pairs $\{++,--\}$ and $\{+-,-+\}$. In this order $G$ is block diagonal; both blocks have diagonal 2 and off-diagonal $1-e$ where $e\in\{0,1\}$ is the actual within-pair adjacency. In particular $G$ is positive definite. Inner products of these corner vectors with the scaled host vectors $w_H/\sqrt7$ are exactly $-1_{x\in H}$.

Every singular component is orthogonal to the four independent corner vectors, so all of their ranks together are at most $d-4\le10$. Since each has rank at least four, at most two components are singular. This gives the preliminary bound $m\le d+2$.

## The equality $m=d+2$ is impossible

At that endpoint exactly two components are singular and all the host vectors span the full $d$-space. Both singular components avoid the corners, so the four corner vectors lie in the span of the remaining positive-definite components, of total rank at most $d-8\le6$.

For a finite component with Gram $C=2I-D$, let $q_x$ denote the column of its host membership indicators at corner $x$. The contribution of that component to $\langle\sqrt7\eta_x,\sqrt7\eta_y\rangle$ is $q_x^t C^{-1}q_y$. Every entry of $C^{-1}$ is strictly positive because the connected nonnegative matrix $D$ has spectral radius $<2$ and $C^{-1}=\frac12\sum_{k\ge0}(D/2)^k$. Hence any component touched by one of the first opposite pair cannot be touched by the other pair: all cross products must be zero.

Each pair of corners requires at least four dimensions of finite components. Otherwise these components have total rank at most three. The only connected positive-definite possibilities on one, two or three simple vertices are $A_1,A_2,A_3$ (an edge or a length-two path; a triangle is singular). Padding to rank three with isolated unused nodes, the possibilities are $3A_1,A_1+A_2,A_3$. For $3A_1$ a zero-one vector has dual square at most $3/2$. For $A_1+A_2$, the only way to obtain dual square 2 is zero on $A_1$ and $(1,1)$ on $A_2$. For $A_3$, the inverse Cartan matrix has rows $(3,2,1)/4,(2,4,2)/4,(1,2,3)/4$; only $(1,0,1)$ gives dual square 2. Thus in rank at most three there is at most one corner vector of the required dual square. But the two corner vectors in an opposite pair have square 2 and mutual product 0 or 1, so are distinct. The two disjoint families of components must therefore consume at least $4+4=8$ dimensions, not at most six. This contradiction proves $m\le d+1$ and $M\le16+c\le19$.

A useful additional consequence of the same physical identity: if a singular component is the 5-cycle, its five primitive weights are all one. Those five 22-cocliques and the four old endpoints form a nine-member double cover of the entire vertex set. Every graph vertex then corresponds to exactly two labels in that cover; adjacent vertices have disjoint labels. This is a necessary reduction in that case, not an exclusion.


The finite low-rank weight check was independently recomputed on all eight binary vectors for each rank-three Gram: zero, one and one vectors of dual square two, respectively. The remaining steps are exact physical projection and positive-definite Gram arguments.
