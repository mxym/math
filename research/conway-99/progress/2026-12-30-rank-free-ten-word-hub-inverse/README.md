# A pair of physical hubs determines a twelve-edge ten-word

Zhang, Yongxian

In any SRG(99,14,1,2), let a binary word mean the support O of a nonzero vector in ker(A mod 2). If |O|=10 and its induced graph has twelve edges, the two degree-four vertices determine O uniquely, at all ranks. Neither diagonal of a physical square that is a side of a triangular prism can be the pair of hubs. Thus the number of such **supports**, not of signed fields or marked squares, is at most
```
4158 - 2 S_prism <= 4158 - 2 ceil(3 Pi/2),
```
where Pi counts actual unordered induced triangular prisms and S_prism counts distinct physical squares belonging to one or more of them. The result does not require any 226 field.

**Input.** The [ten-word classification](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa) gives two nonadjacent hubs h,k of degree four in O. The eight other sites of O (arms) split into four neighbors of h only and four of k only. Besides their individual hub, each arm is adjacent to exactly its partner in a matching of the eight. Every site outside O sees zero or two sites of O.

Let p,q be the only common neighbors of h,k. Neither belongs to O and each already sees both hubs, so neither sees any arm. For a root r, its fourteen neighbors form seven disjoint edges, by lambda=1; call the partner map mate_r. In the twelve ordinary-or-leaf neighbors U=N(h) without p,q, the two leaves mate_h(p),mate_h(q) cannot be arms (they touch a cap). The analogous statement holds for V=N(k) without p,q. The two caps are nonadjacent: otherwise the edge pq has both h and k as common neighbors. In particular their two mates are distinct and really lie in each exclusive link. Each of U,V has ten eligible arm positions.

**Two forced arms on either shore.** Consider either leaf v=mate_k(p) or mate_k(q) in V. It is not in O. Since v is not adjacent to h, it has two neighbors in N(h), one of which is its cap. The other is a single element u of U: the other cap cannot be a neighbor of v, since the cap already is v's only mate in N(k). As v already sees k, sees no k-arm (its only neighbor in N(k) is the cap), and does not see h, evenness forces u to be an h-arm. If the two leaves give distinct u they force two arms. If they give the same u, its two neighbors in N(k) are precisely those two leaves, both forbidden as arms. Its unique partner arm must then be in N(h), hence it is mate_h(u). This again fixes two *distinct* eligible h-arms, independently of O. A forced but ineligible site instead certifies that no word exists. Interchanging h,k forces at least two k-arms as well.

**Uniqueness.** Two words for this fixed unordered pair of hubs share both hubs, two h-arms and two k-arms. Their symmetric difference is therefore a word of weight at most eight. For any word of positive weight n, with internal edge count e, its even local degrees d_x give
```
7 n = sum_x d_x/2 <= sum_x binom(d_x,2) = n(n-1)-e .
```
Thus a nonzero difference has weight at least eight; at equality all degrees into it are either zero or two. But to have weight eight the two h-arm sets and the two k-arm sets must each differ on four sites (their individual differences are at most four). The common hub h then sees four members of this octad, a contradiction.

In a given graph the candidate can even be reconstructed with at most 28 trials per nonedge: complete two forced h-arms to four from the ten eligible positions, giving at most binom(8,2) choices A. For each v in V its adjacency to k and not to h gives
```
1 + [mate_k(v) is a k-arm] + |N(v) intersect A| = 0 mod 2.
```
Run this on all ten eligible v: their k-mates are the same ten eligible positions. It determines the remaining side. Check the ten sites on the actual graph; a surviving support is unique by the preceding argument. No symmetry or selected labeling of the unknown graph is assumed.

**Prism debit.** For the square in cyclic order h,p,k,q let a,b,c,d be the triangle partners on hp,pk,kq,qh, respectively. All four are distinct: sharing one at two adjacent edges would contradict the matching in that corner's neighborhood; sharing one at opposite edges would give a third common neighbor of a diagonal. Only edges of the opposite-leaf forms ac or bd can run between a,d of U and b,c of V: the adjacent-leaf pairs ab and cd have a common corner where they already belong to different matching edges. If ac exists then the unique U-neighbor of the V-leaf c is the ineligible leaf a, and bd works identically. Either edge prohibits both diagonal hub pairs by rotation. These two edges are precisely the possible prism sides: e.g. ac joins the two edge-triangles hpa and kqc with three matching edges, forming an induced prism. Conversely, for either choice of the two square edges on the prism triangles, lambda=1 fixes the two omitted triangle partners, which must be adjacent. Every induced triangular prism supplies three side squares, with at most two prisms per square. Every one of the 4158 nonedges determines a unique induced square (its two common neighbors are nonadjacent), each such square has two diagonals, and every ten-word in this case has a unique hub pair. This proves the stated debit. An unordered binary support may not be counted as a single signed realization of a four-field sum.

Run `python3 -IB verify.py` for the small incidence calculations.
