# Cycle-space obstruction in every common-grid two-high-root model

Zhang, Yongxian · 2026-12-20

Let H be the common nine-point grid, X and Y its two high outside wings, five six-site prisms each, and G the three-edge-coloured cubic multigraph on the ten external triangles of the remaining wing Z. A low site is (v,h), the half-edge at v of physical colour h. Its two internal triangle neighbours are the other half-edges at v; its third neighbour is the other end of that edge. Every component g of G has even size k_g. Put c=#components and a=#components of order divisible by four. No symmetry of the 99-graph is assumed.

**Necessary condition.** In the binary cycle space of G modulo the two independent unions of pairs of full physical colour classes, there is a subspace of dimension at least (3+c−a)/2 with the following simultaneous property. For any basis cycle selections T_1,...,T_d of that subspace, assign a high point x its bit-vector f(x): its b-th bit is the parity of the number of its five low contacts whose undirected edges belong to T_b. There are vectors alpha_i in F2^d for the ten high prisms and beta_h for the three physical colours such that
```
f(x) = alpha_i + beta_h             (x in high prism i, of colour h).
```
The same beta applies to both high wings. Normalize beta_0=0, changing all alphas by the same constant if necessary. In each wing, the XOR of its five alphas equals beta_0+beta_1+beta_2. In particular, for each t, all high points with f(x)+beta_h=t cover every low station exactly m_t times and include exactly 2m_t high points of each physical colour, where m_t is the number of high prisms with alpha_i=t. This is a filter on complete physical contact assignments, not an exclusion of any cubic graph by itself.

For a connected cubic shell the cycles modulo the two fixed two-factors have dimension four, and at least two independent directions have this property. In the (2,2,2,4) case at least three independent cycle directions do. For (2,2,6) it is also at least three. All other surviving partitions (2,8),(4,6),(2,4,4) give at least two.

## Kernel calculation

Work in the residual binary model of the [two-parallel binary rank/components lemma](./2026-12-20-two-parallel-binary-rank-components.md). Its ambient bilinear form is nondegenerate, its full adjacency is a self-adjoint projection, and its image W has dimension 26−2c. The residual Z domain also has dimension 26−2c: remove its c component constants and two global colour differences by successive orthogonal isotropic quotients from 30 physical sites. In coordinates, a representative x is perpendicular to those c+2 vectors, and two such representatives differing by their span are identical. Its local Gram on Z is the compression of its cubic physical adjacency C. Thus a radical representative x is one with Cx a component constant plus global hue offsets.

Write s_v=sum_h x_(v,h). At an h-edge vw the physical adjacency gives
```
(Cx)_(v,h) = s_v + x_(v,h)+x_(w,h) .
```
Compare v and w: s_v=s_w, thus s_g is constant throughout component g. The XOR of the two endpoint bits is d_g+b_h, where b_h is a global hue offset. Column hue totals of x must be equal, by orthogonality to colour differences. These totals are sum_g (k_g/2)(d_g+b_h); since sum k_g/2=5 is odd, all b_h are equal and can be absorbed into d_g. Consequently the endpoint XOR is a single value d_g for the entire component. Summing all vertex equations in g shows (k_g/2)d_g=0: d_g can be nonzero only when 4 divides k_g. Conversely these conditions and the vertex sum condition are sufficient; the component total is k_g s_g=0 and all three hue totals agree.

For fixed s_g and an allowable d_g there are k_g/2+1 independent choices of x in that component: orient the edges once, choose one bit per edge, and impose the k_g vertex parities. The connected incidence matrix has rank k_g−1 and the only consistency condition is the preceding total parity. Summing over components, allowing all s_g and the a extra d_g, then dividing by c+2 gauge vectors gives
```
dim(radical of the Z Gram) = (5+c)+c+a −(c+2) = 3+c+a .
```
Its pure-cycle subspace (d_g=0 for every g) has dimension 3+c. In this subspace each component constant can be chosen to make s_g=0, giving one common bit at the endpoints of an undirected edge and even degrees at all vertices. The two remaining gauges are exactly the two independent unions of pairs of physical colours. This also identifies the dimension by the ordinary cycle count (15−10+c)−2=3+c.

Map Z into W by the full residual projection phi. If the local Gram rank is l and t=dim phi(radical), then dim phi(Z)=l+t, and phi(radical) is perpendicular to all of phi(Z). Consequently l+2t≤dim W=dim Z. It follows that at least half of its (3+c+a)-dimensional radical maps to zero. Intersecting this kernel with the pure cycles of codimension a gives dimension at least (3+c−a)/2. (The count is integral since sum k_g=10.)

## What mapping to zero means on the actual graph

For a pure cycle choose its representative b consisting of both half-edges of every selected edge, with even degree at each contracted vertex. Over F2, the full adjacency A sends b to a vector supported on X and Y: the Z coordinates vanish by the displayed adjacency formula, and the H coordinates vanish since each selected edge contributes two sites of its colour. On X and Y the entries of Ab are precisely the contact parity f. Being zero in the residual quotient means these entries are a sum of high prism constants and the respective global colour functions. Initially allow beta^X,beta^Y to differ.

Over F2 one has A²=A from the parameter identity. At any low station z, A(Ab)=Ab=0. The ten high neighbours of z include one per prism, and in each high group their physical colours have multiplicities one at the true hue of z and two at each other hue. Therefore beta^X_h+beta^Y_h is constant in h. Normalize the value of each beta at zero to zero; the two functions are then equal. At a high point of hue h, the three local neighbours see every local colour once and the five opposite high neighbours see physical hue h once and the other two twice. Equating A(Ab) with Ab now gives XOR_i alpha_i=sum_h beta_h in each group. All arguments apply coordinatewise to the cycle basis.

As a consequence, any partial candidate whose ten sets of high-site contact syndromes do not admit this common kernel is impossible before guessing its 25 matchings. No claim of infeasibility of the remaining shell types is implied.
