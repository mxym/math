# Excluding the codimension-one boundary for an angle-three-free 016 family

Zhang, Yongxian

In any fixed maximal marked extension of an SRG(99,14,1,2), **any eligible family of genuine unoriented 016 lines with no mutual absolute product three has at most 42 members.** At rank 42 this gives D≤42 for T=0, and D≤min(86,42+T) otherwise. The restored result uses the injective genuine-026 payment from the [previous bound of 43](https://github.com/mxym/math/commit/2d4a466954342d7a6515f76dd6a75c8745aa1794). At smaller ranks this is a bound for a *fixed* extension, not on their union. No whole rank or graph is excluded here.

## Rational projection on a line

Let E be the rational minus-four eigenspace in the 99 physical evaluation coordinates. Its Euclidean determinant square class is 1. Indeed take a rational basis of the [maximal marked lattice](../../maximal-marked-lattice) of dimension 44 and determinant 49. Its evaluations on the marks u_i are rational (3u_i belong to the lattice). Tightness makes their ordinary Gram seven times the lattice Gram; they span E, being 44 independent eigenfields. Equivalently use the root lattice of the graph, whose determinant is an even power of 7. The resulting Gram determinant 7^44·49 is a rational square, and square class is invariant under rational changes of basis.

Suppose 43 physical fields form such a family. Their 43×43 Gram is G=14I+Z C Zᵀ as in the previous bound, C constant on the four residue buckets. Enumerate every labelled quadruple of nonnegative multiplicities summing to 43 (15,180). The script computes all signed-permutation symmetries of C and explicitly tests membership before retaining one representative per orbit. Exactly 68 orbits have positive-semidefinite Gram; none is singular by checking all principal minors. They have a rational one-dimensional orthogonal complement in E.

Fix a rational nonzero vector w spanning this complement. Then det G·⟨w,w⟩ is a rational square by the determinant just proved. At a site p write t for its 43 signed evaluations. The residual projector diagonal is
```
r_p = 4/9 − tᵀG⁻¹t = w_p² / ⟨w,w⟩ .
```
Consequently r_p≥0 and det G·r_p is a rational square, including zero. This conclusion concerns a one-dimensional *complement*, not 43 independent coordinate sites.

## Enumerating all station words through their sufficient statistics

On the occupied buckets of sizes m_i>0 put Q=(C_I+14 diag(1/m_i))⁻¹. For a site let s_i be the signed sum of evaluations in bucket i, and h the total number of nonzero evaluations. Decomposing the row into bucket means and fluctuations gives
```
tᵀG⁻¹t=(h−Σs_i²/m_i)/14 + Σ Q_ij s_i s_j/(m_i m_j).
```
Every row therefore has |s_i|≤m_i, Σ|s_i|≤h≤Σ(m_i−((m_i−s_i) mod 2)), h≡Σs_i mod 2. The exact square test uses det G=14^(43−k) det(14I+C_I diag(m_i)) for k occupied classes; a perfect-square factor may be discarded. No estimates or coordinate interpolation are involved.

Every graph satisfies Σ_p 1=99, Σ_p h=688, and Σ_p s_i s_j=m_i(14+2m_i) for i=j, C_ij m_i m_j otherwise. Test these coordinates against the complete finite lists. Of the 68 positive-semidefinite patterns, 35 have no row; a further 30 are excluded by integer linear combinations of the displayed moments. Negating the entire local s does not change these statistics. Three patterns need a non-diagonal step: (a,b)=(25,18),(29,14),(34,9), all in one orthogonal pair of buckets.

## The non-diagonal compatibility condition

In each remaining population, exact enumeration finds a common positive integer N with every N·r_p an integer square (N=4032,1176,82656). Choose signs y_p so the residual projector is y_p y_q/N. This choice is valid simultaneously: the residual is rank one and N r_p=y_p². We allow every sign at every site, even if not realizable. Thus Σy=0, Σy²=N, and Σs y=Σt y=0, where s,t now denote the two signed bucket sums. Also Σs=Σt=Σst=0, since all fields are neutral and the two buckets are orthogonal. These are identities of actual fields, not assumptions on signs of their representatives.

For two sites p,q, multiply the projector equation by 14. Bucket Gram inverses are (I−J/(a+7))/14 and (I−J/(b+7))/14. The full-projector term 14P_pq=6δ_pq−2A_pq+2/9; the row scalar product and the first two terms are integers. This yields
```
2/9 + s_p s_q/(a+7) + t_p t_q/(b+7) − 14y_p y_q/N ∈ Z .
```
Build the simple graph on all signed station types (h,s,t,y), retaining an edge exactly when this condition holds; identical types are tested as compatible as well. The set of types present lies within one maximal clique. Enumerating these cliques and applying the exact moments (1,h,s,t,y,s²,t²,y²,st,sy,ty) yields:

| a,b | signed types | compatibility edges | maximal cliques | possible after moments |
|---|---:|---:|---:|---:|
| 25,18 | 58 | 332 | 10 | 0 |
| 29,14 | 188 | 2166 | 48 | 0 |
| 34,9 | 80 | 360 | 16 | 0 |

For each of 30+74 required separations, the included integer price vector has nonnegative product on **every** surviving station type and strictly negative product on the graph's forced total. The Python standard-library checker regenerates all local rows and all maximal cliques and checks each price; it does not call a numerical optimizer. Run `python3 -IB verify.py` next to `prices.json`.

Independent cold replay: 15,180 labelled charts, 68 PSD orbits all full rank; 35 empty, 30 single-station and 74 multi-station strict integer separations, all PASS. Exit status 0.
