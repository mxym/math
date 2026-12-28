# A physical two-wing degree test deletes 2,497 formal edge profiles
Zhang, Yongxian

The [coupled fourth-branch inventory](https://github.com/mxym/math/commit/f0fc250be3cc8b68905e53d13e9a0a5a317ac965) gives an outer list of 18,645 edge profiles. The necessary test below removes exactly 2,497 entries of this list, including the formal extrema (r,x,n0..5)=(8,7,7/0/1/1/3/0), (13,3,3/0/1/1/4/3) and (17,1,1/0/0/0/5/6). The remaining 16,148 are **not** asserted real. On each retained profile the same test supplies a lower bound on actual triangular prisms using this edge as a rung. The test does not assume absence of 228 or 230.

## Physical edges, strips and three disjoint graphs

For a physical edge pt, its one common neighbor is z. The twelve exclusive neighbors U of p and twelve V of t are each partitioned into six adjacent pairs (the link of a vertex is seven disjoint edges; its pair t,z or p,z has been removed). The edges between U and V form a perfect matching: for u∈U the nonedge ut shares p and one further neighbor in V; z is unavailable as uz would give a second triangle through pz. Conversely similarly for v. Index both wings by these twelve matched strips. Each strip is a real square containing pt.

Let r count ordinary 016 sources on this edge, oriented positively at p and negatively at t. Their ipsilateral triples of wing neighbors are independent. Each source contains two or three of the twelve full strip labels (direct enumeration in the eight-by-eight ordinary core); x is the number using exactly two. Its block of two or three labels is a literal subset of a common 12-set. No two sources can use the same pair of strip labels: they would have at least three positive agreements. Let d_i be the number of source blocks using occupied label i, so 1≤d_i≤5 throughout the input atlas. Let m count occupied labels; n_k is the number among the twelve occurring k times.

On the *same m vertices*, form three simple graphs partitioning the complete graph:
1. H consists of the x two-element source blocks.
2. T consists of the edges of the r−x edge-disjoint triangles from three-element source blocks.
3. G consists of all unused co-label pairs, containing C(m,2)−3r+2x edges.

Set u_i=deg_H(i). Then deg_T(i)=2(d_i-u_i) and deg_G(i)=m-1-2d_i+u_i. Enumerate all integers u_i between max(0,2d_i-m+1,d_i−(r−x)) and min(x,d_i), with sum 2x; equal d_i can be ordered by u_i. Test *all three* degree sequences for simple-graph graphicality. This ignores compatibility between the three realizations and is therefore only a necessary test. In particular it cannot discard a real profile even when the three graphs are not uniquely determined.

## A prism price from the missing graph

Each of the two wing matchings restricts to a matching on the m occupied labels with at least h=max(0,m−6) edges. Both are contained in G: the two endpoints of an occupied co-label pair cannot be adjacent within either shore of the source realizing it. Therefore G has at least 2h nonisolated vertices. The union of the two matchings can contain at most floor(Σ_i min(2,deg_G(i))/2) edges. Its repeated edges, hence actual prisms with pt as a rung, number at least
```
max(0, 2h − floor(Σ_i min(2,deg_G(i))/2)).
```
Indeed a repeated edge ij makes the two physical triangles p,U_i,U_j and t,V_i,V_j with exactly the three rungs; distinct ij give distinct prisms. Take the minimum over retained u. Summed over actual physical edges, the resulting profile costs are at most three times the total number of triangular prisms. This does not replace a population count by hypothetical prisms.

Of the original 18,645 entries, the numbers with minimum guaranteed prism costs 0,1,2,3,4,5,6 are respectively 15,272,555,223,69,20,7,2; 2,497 fail. In particular the (13,3) all-nine-degree-four profile costs at least three prisms, the (15,2) profile with seven fours, three fives costs at least four, and the all-twelve-degree-five (20,0) profile costs six. These bounds refer to a physical edge, not distinct prisms across several edges.

Run `python3 -IBu verify.py` (standard library) to reconstruct the original 18,645 entries, enumerate the degree domains, and verify the digest of every forbidden entry or minimum certified cost. `python3 -IBu alternate.py` uses Havel–Hakimi in place of Erdős–Gallai. An early exit is permitted only after reaching 2h−|E(G)| or zero, a universal lower bound independent of u. Byte encoding (-1,0,…,6)↦(0,1,…,7), in the published row order, SHA-256 0a2d843113749c56e2ec90f557e701ff1670044d5bceed27167abd140c4c9519.
