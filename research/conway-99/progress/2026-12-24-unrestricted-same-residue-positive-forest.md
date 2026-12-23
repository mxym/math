# A high-edge residue in a 337 positive-pair tree forces real native unit 042

Zhang, Yongxian

Use the positive-pair graph and the actual rank-38, same-P **Kruskal** forests of a289a77d; take all edges of half-distance ≤16 before any of half-distance 17,18 (ties arbitrary). This ordering is essential. The corrected residue of a true 337 b is the class of b−3d_s in the original mod-7 six-space, independent of the selected site s; differences of site labels are radical. Its square is 5. A true unit same-P difference of cost 2r, r=17 or 18, has nonisotropic square 6 or 1 respectively. Label each selected high forest edge by the unoriented pair ±u of its nonzero actual residue (or equivalently the corresponding line with normalized norm fixed; when using the line alone note that short costs with different quadratic characters remain separated).

Fix such a color in a fixed P. It determines r, and the opposite endpoint residue incident to any already given residue v is unique: of v+u,v−u at most one has the same square as v because u²≠0. Thus a monochromatic component is bipartite with its two actual residue vectors constant on their respective parts. For any two vertices on the same part of a nontrivial component, the unique tree path between them uses only edges at half-distance r. Their actual half-distance must be at least r: a smaller-distance edge would already have connected them before a Kruskal tree path of that type was installed. Native same-residue differences have half-distance divisible by seven. If P is nonadjacent, the two true fields have at least six common negatives near each root and at most two double-counted common neighbors, so their half-distance is at most 25. Thus it equals 21, and since the positives coincide their literal difference is **true signed-unit native 042**. For adjacent P each root has at least nine common negatives among the thirteen possible near seats, and the two roots have one common neighbor, giving half-distance ≤18. Hence this case has no such same-part pair and its monochrome components are single edges.

At nonadjacent P a set of m=7 fields all at half-distance 21 is impossible. In the two shared hats, two private sets of twelve, and 71 far sites let d be the total negative appearances in hats. The four occupied masses are d,10m−d,10m−d,15m+d. If J(s,k) is the sum of squares minimized by distributing s integers over k sites, bounded below by equalization, then twice the sum of half-distances is ≤35m²−J(d,2)−2J(10m−d,12)−J(15m+d,71). Exact control:
```python
def J(s,k):
    u,v=divmod(s,k)
    return k*u*u+v*(2*u+1)
m=7
a=[(35*m*m-J(d,2)-2*J(10*m-d,12)-J(15*m+d,71))//2
   for d in range(2*m+1)]
assert max(a)==437 and a.index(max(a))==14
assert 21*m*(m-1)//2==441
```
Every part therefore has size at most six. A component with parts a,b spends C(a,2)+C(b,2) actual native 042 pairs, without repetition even across colors and components: identifying the same two original fields fixes P and the unique tree path, hence its color and component. The theorem concerns pairs, not distinct 042 directions.

There is also an estimate for high edges not connected by monochrome edges. Fix P and an unordered actual residue ENDPOINT pair {v,w} of a selected high edge; its difference fixes its high half-distance r. Contract in the original forest the connected components at half-distance ≤16. Among the vertices of residue v, one representative of each distinct contracted component has pairwise half-distance greater than 16, hence as above necessarily 21; the same holds on the w side. Each side of the resulting bipartite contracted incidence graph thus has at most six vertices at a nonadjacent P, or one at an adjacent P (only components with incident named high edges are needed). Its high edges remain acyclic and simple: contracting low subtrees of the single original forest leaves a forest; separating a contracted vertex into v- and w-copies, if both roles occur there, never creates a cycle. Hence the entire residue endpoint bin at one P has at most ELEVEN selected high edges (one if P is adjacent), even when they started in different monochromatic components. For any two such edges at least one pair of same-residue endpoints is in different low components and supplies a genuine native 042. That separately stated detection is not a nonreuse assertion across different residue endpoint bins.

Finally the original six-space has 16856 vectors of any given nonzero square value (direct six-variable count or the nonsingular minus-space formula). The r=17 and r=18 normalized unoriented residue classes together total 16856. At B=100000, the ≥23770 *selected* short edges of a289a77d, after L of smaller half-distance, therefore force at least 6914−L repeat entries in high residual classes, when positive. A repeated class need not give equal physical vectors, meet at P, or have the same endpoint residue pair. No assertion here charges that raw pigeonhole number to native 042 or the literal parallel-edge transverse forest.

The stated finite integer maxima or balanced pair totals were independently evaluated by direct arithmetic.
