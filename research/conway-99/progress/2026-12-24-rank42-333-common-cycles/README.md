# Common cycles of two equitable 33-sets on the rank-42 three-type face

Zhang, Yongxian

Assume rank 42 and selected unit support contained in `{026,228,230}`. The previously established full-shell normalization on this selected face rules out raw 016,018,020,024,121,125,127,226,337 as well as universally forbidden 224; equivalently these raw absences may be imposed explicitly. This does not conflate empty unit stocks with empty raw stocks. Nothing here assumes that a Fano exists. A true positive 333 field is `t = −1_T`, where T is a 33-set inducing disjoint cycles: inside T every vertex has two neighbors in T, outside it every vertex has six. Different marks need not have the same cycle type.

* A cycle of length **six or more** is a component of at most **one** true mark.
* A fixed physical cycle of length four or five is a component of at most **two** true marks. When two share it, they intersect in exactly 17 or 20 vertices.
* An actual path with eleven vertices (ten edges) cannot occur in two true marks. A path with ten vertices occurs in at most two, and any two such marks intersect in 20 vertices.
* If two distinct marks intersect in four or five vertices, those shared vertices form an **independent** set.

These are restrictions on the same actual graph, not bounds on the number of abstract cycle types. They do not exclude the whole face.

## A field from any shared subset

The [distance spectrum and raw-shell certificate](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd) gives the complete **necessary** set of intersection sizes
`J = {3,4,5,6,9,10,11,12,13,16,17,18,19,20}`.
It also records the absent raw shells, as opposed to unit counts alone. For any vertices let `d_x = 3 e_x − 1_N(x)`. These true charge-one fields have pair products 23 on the diagonal, −5 on edges and 2 on distinct nonedges. The scalar product with t is −1 at a vertex of T and 6 otherwise.

Write t and u for two different 333 fields, with `t·u = j`. For a common subset X of size l inducing e edges, let D be the sum of its d_x. Thus
```
charge(D) = l,     D·t = D·u = −l,     D·D = 21l − 14e + 2l².
```
For integers i,m,n use the actual field `g = iD + mt + nu`. If a is its charge and v its squared norm, then
```
a = il + 3(m+n),
v = i²(21l−14e+2l²) + 33(m²+n²) + 2mnj − 2il(m+n).
```
Adding q times the constant-one vector changes the charge and norm to `a−9q, v−22aq+99q²`; take q to place the charge in [−4,4]. Coordinates remain genuine integers. A single forbidden pair of charge and norm is enough for each rejection. No lattice optimization or assertion of sufficiency is needed.

For an entire common cycle, e=l. The following is the complete list not rejected by the displayed test. Length exceeding j is physically impossible before the test.

| common size j | possible common cycle lengths not yet rejected |
|---|---|
| 3, 10, 16, 18, 19 | 3 |
| 4, 5, 6, 9, 11, 12, 13 | none |
| 17, 20 | 3, 4, 5 |

In particular all lengths at least six are ruled out. For a path on l consecutive vertices of a cycle, e=l−1 unless the endpoints themselves close that cycle. Testing (l,e)=(10,9) leaves only j=20, and (11,10) leaves none; the closing-cycle cases of these lengths were already rejected. For the final independent-set statement there is a short hand proof: if xy is a shared edge, adding the constant-one vector to `d_x+d_y+t+u` gives charge −1 and norm 17+2j, which is 25 or 27, both absent.

## Why just two marks may use a short cycle

Each true 333 has a signed residue c on the eight points with squared norm 5 in the anisotropic plane over F7. For a second residue d the same source gives `j ≡ 3c·d+4 (mod 7)`. The label graph allowing j=17 or 20 has no loops or triangles: the j=20 edges form an eight-cycle, while j=17 adds the four antipodal edges. This is checked explicitly on all eight labels in the code. Three marks sharing a given four- or five-cycle would give a triangle of such labels. For the ten-vertex path the permitted label graph is even smaller.

## A related cut inequality for every single mark

For arbitrary P contained in T and B contained in its complement, with `|P|=s, |B|=s+7`, let E be the sum of their two induced edge counts minus the number of edges between P and B. Then **E ≤ s+12**. In fact take α=1_P−1_B and the actual field
`v = 2t + Σ α_x d_x`.
Its charge is −1 and its squared norm is `209+14s−14E`: use total α=−7, squared coefficient sum 2s+7, and `t·Σα_xd_x=−7s−42`. The norm is 13 modulo 14. It cannot be 13 or smaller (charge-one minimum), nor 27 (the missing raw 127); hence it is at least 41. The earlier low-Fano-square obstruction was one instance of this graph-wide inequality for the selected face.

Run the accompanying `python -I verify.py` in the standard library. The included finite set of coefficient choices is not asserted exhaustive; it supplies an explicit contradiction for every entry declared impossible.
