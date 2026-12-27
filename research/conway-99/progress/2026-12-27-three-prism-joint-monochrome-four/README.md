# Three fixed complete prism axes: at most four jointly monochrome triangles

Zhang, Yongxian · 2026-12-27

**Theorem.** Fix any triangle P in a hypothetical SRG(99,14,1,2) and any three complete triangular-prism components of its wing. Over **all eight choices of signs together**, at most **four** remote triangles have all their vertices seeing the same face in each of the three components. If one cell contains two such triangles, there are exactly two in total. If the four smaller cells have size below six, there are at most two in total as well. Thus a configuration of three or four requires the sign-cell sizes six and nine, with no cell repeated. No rank, symmetry, saturation or remaining-wing layout hypothesis is used; the selected three prisms and Conway's graph are not themselves excluded.

We use the remote sign geometry from the [all-root three-axis bound five](../2026-12-27-three-prism-joint-monochrome-five/), which did not exclude all fifth triangles. Let H be the 8-regular graph on the 60 remote sites. Each site meets exactly one station of each complete prism and has exactly three H-neighbors of its own sign at each axis. Its pivot at an axis is the remote neighbor sharing its prism station (forced by the matching in its neighborhood). Pivots at different axes are distinct. For a jointly monochrome triangle T, each of its sites has exactly two same-cell triangle mates, one pivot into each of the three cells at sign distance two, and three neighbors in the antipodal cell. The nine last contacts over T are distinct. It has no other remote neighbors. The two-sign margins are all fifteen, so the eight sizes alternate d and 15−d on the cube; T occurs only on one parity of smaller cells, with 3≤d≤6 when any T exists. Each cell contains at most two disjoint whole triangles. If a cell is filled by two, d=6, and its pivot edges to each other small cell are a perfect matching (the six edges cannot share a recipient since the latter has a unique pivot at the agreeing axis).

### Integral residual on a common parity support

Let L denote the full adjacency matrix and put E_V=(3I−L)1_V+(1/3)1 for a graph triangle V. Then L E_V=−4E_V and
```
<E_V,E_W>/7 = 3|V∩W| − 1_Vᵗ L 1_W + 1 ,
```
from L²+L=12I+2J or from 3I−L+J/9=7 times the −4 orthogonal projector. In particular the diagonal in this rescaled inner product is four, and for disjoint triangles the term is one minus their number of joining edges.

Name the two faces F_i,G_i at the three axes and put D_i=E_Fi−E_Gi. In the rescaled product E_P and the three D_i are pairwise orthogonal with squared norms 4,12,12,12. A triangle T as above is anticomplete to P and joined by exactly one matching to each of its selected prism faces: its three sites cannot share a wing station since their internal edges already have their common neighbor in T. Put ε_i=+1 for selected F_i and −1 for G_i. Its products against E_P and D_i are 1 and −3 ε_i respectively. Twice the perpendicular residual is therefore
```
x_T = 2E_T − (1/2)E_P + (1/2) Σ_i ε_i D_i .
```
Write Ω_d for the eighteen unselected wing sites together with **all 4d small remote sites**. The coordinate table shows integrality:
* On P and the eighteen selected wing stations the residual is zero. At P the first two marks have entries 1/3,4/3 and the face differences vanish. On a selected prism D_i takes +2/−2 on its own F_i/G_i and vanishes on the other prisms; E_P=−2/3, and E_T=−2/3 or 1/3 according to whether T visits that face.
* On the eighteen other wing sites w it is 1−2c_T(w), with c_T the indicator of being met by T.
* At a remote y agreeing on k signs it is 2(3·1_T(y)−|N_H(y)∩T|)+2−k. Thus it is +1 on T and −1 on the other sites in its own cell; on the other small cells it is 1−2|N_H(y)∩T|. All other large cells vanish outside the antipode. On the antipode the nine distinct neighbors have value zero and its remaining 6−d sites have value +2.

Consequently every x_T is ±1 on exactly the **same** Ω_d, is even elsewhere, has squared norm (18+4d)+4(6−d)=42, and lies in the neutral −4 eigenspace. Half any sum or difference of two such residuals is integral. If T,U are in different small cells their signs agree once and disagree twice. Their projected pairing divided by seven is 1/4−3/4=−1/2; hence
```
<x_T,x_U> = 42−28 e,     e=number of T–U edges ∈ {0,1,2,3}.
```
All these edges are pivots through the one agreeing selected prism face F.

### Two joining edges can never occur

If e=2 then f=(x_T+x_U)/2 is an integral −4 eigenfield of squared norm 14. By the [all-rank Fano lemma](../2026-12-20-rank42-norm14-orthogonality.md), each of its signs occurs seven times; any two same-sign points have both their allowed common neighbors on the opposite shore. In particular a site outside the support cannot be adjacent to two positive points.

The two pivot edges use two different stations of F, because each triangle uses all three stations separately. Let p∈T,z∈U be the respective unmatched points. Both must meet the *same remaining third* station w of F. On p both residuals have value +1: it is in T and in the other small cell with no neighbor in U. The same reasoning gives +1 for both on z. Thus f(p)=f(z)=+1 while f(w)=0 and w is a common neighbor, impossible. This is a pointwise graph obstruction, not merely a formal rank test.

### A doubled cell consumes the whole supply

Suppose T0,T1 fill one small cell and another whole triangle U lies in a different one. Exactly three matching edges from U go into T0∪T1. The split cannot be 1+2 or 2+1 by the result above. In a 3+0 split the matched Ti and U both visit all three sites on the unique agreeing face F, and all three cross edges have their corresponding F stations as caps. The three parallel rows Ti,U,F thus form a 3-by-3 rook grid.

But P,T0,T1 are pairwise anticomplete and are each perfectly matched to each of the three faces selected by their full cell. These six triangles give an eighteen-site K3,3 core with three independently grid-completable pairs P–face already. The full 3+0 split supplies a *fourth* good pair Ti–F in this same core. This is ruled out by the [five-or-more exclusion](../2026-12-20-k33-four-grid-prisms/), [three four-good mask exclusions](../2026-12-20-k33-four-good-compatibility/), and [closure of the last four-good mask](../2026-12-20-k33-affine-terminal-complete/), together with the nonaffine coverage linked there. Hence once a cell doubles there is no other joint-monochrome triangle. Otherwise there is at most one triangle in each of four small cells. This proves the overall bound four.

### Smaller cells and the possible equality pattern

If d<6, every residual has +2 sites in its own antipode, disjoint across different small cells. Thus x_T cannot equal ±x_U for two distinct triangles. Cauchy equality in the pairing formula excludes e=0 and 3; the Fano obstruction excludes e=2. So every pair in a family of such triangles has e=1 and residual pairing 14. Three distinct T,U,V would give norm-14 integer fields (x_T−x_U)/2 and (x_T−x_V)/2 with mutual product (42−14−14+14)/4=7. This is forbidden by the same [all-rank norm-14 pair lemma](../2026-12-20-rank42-norm14-orthogonality.md). At most two triangles occur.

More generally, in d=6 no three different residual lines can occur either: between different lines only e=1 is possible, so the same product-seven contradiction applies. If two nonparallel lines occur, antipodal orientations cannot both occur on either line (their products against the other line could not both be +14). Thus either all residuals are parallel, or the actual residuals take just two values with product 14. This is necessary, not evidence of a realization. In particular at the four bound, all four different small cells are occupied, each by one triangle, with these restricted crossing patterns. Summing fixed triples at a root with g complete prisms gives Σ_T binom(m(T),3)≤4 binom(g,3), where m(T) is the number of axes on which the remote triangle T is monochrome.

The standard-library script checks cube sizes, residual entries, the permissible pair products, every two-pivot matching's unmatched face site, admissible doubled splits and the forbidden triple product. The geometric Fano and K3,3 theorems above supply the graph inputs.
