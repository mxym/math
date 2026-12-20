# Binary rank split of the Fano triple geometry: defective rank gives a fourteen-site matching core

Research progress, 2026-12-20. Zhang, Yongxian.

Let A describe a hypothetical SRG(99,14,1,2) with an integral norm-14 (−4)-field, signed sets P,N, signed-antineighbor set Z of size 15, and unsigned Y of size 70. Set T_{zy}=1 for adjacency between Z and Y. Its 70 columns are DISTINCT 3-subsets: a duplicate would give three common Z neighbors to two different y. It is a 2-(15,3,2) design. The following gives a new rank-free (no assumption about rank over F7 of the global Seidel matrix) split of this conditional geometry. No assertion of nonexistence, no publication priority claim.

## Exact binary rank possibilities

If a nonzero u∈F₂¹⁵ annihilates T, every triple meets its support S in zero or two points. From any x∈S, all 14 triples containing x have one other S neighbor: by the pair multiplicity, 14=2(|S|−1), so |S|=8. Two independent annihilators would partition Z into four binary patterns. The constant weight 8 of either and their sum forces three nonzero pattern sizes all 4 and the joint zero pattern size 3. For a pair of these three zeros, its third vertex must again have zero pattern. There is only one remaining zero, and repeated triples are forbidden, contradicting multiplicity two for that pair. Hence rank_F2(T) is 14 or 15. In the rank-14 case the nonzero support S is unique.

## A second, rank-free local core when rank₂ T=14

Write Z1=S (8), Z0=Z−S (7). Every triple has 0 or 2 points in Z1; let the first kind form Y0, the second Y2. Pairing incidences gives |Y0|=14, |Y2|=56. The fourteen Y0 triples form a simple 2-(7,3,2) in Z0, with each z0 in six of them. Any one Y0 block meets three others in two points (each internal pair occurs once more), nine others in one point (total other-block incidences 3·5=15), and exactly one is disjoint. Thus its disjointness graph is a perfect matching, not necessarily its adjacency graph.

For K=A[Y,Y] and any z, KTᵀ=2J−Tᵀ by common-neighbor counting, since z only sees Y. Since Tᵀ1_Z0=1+2·1_Y0 and K1=9·1, this gives K1_Y0=2·1−1_Y0. Hence the actual graph on Y0 is ANOTHER perfect matching M; every Y2 has exactly two Y0 neighbors. Each of the fourteen signed fibers contains exactly two Y0, because the cubic diagram's 8 marked Z1 edges have 16 incidences, each hitting zero or two of its ten Y points. The positive/negative labels on Y0 therefore form a 2-regular bipartite multigraph on 7+7 vertices; label multiplicities cannot exceed 2−B(p,n).

Thus every y2 can be viewed as a labelled edge of an eight-regular multigraph H on the fourteen Y0 blocks. All entries are forced by the choice of M and signed labels: for i≠j,
 H_ij = 2−M_ij − |t_i∩t_j| − δ(p_i,p_j)−δ(n_i,n_j),
where t_i is the Z0 triple of i. Indeed the common neighbors already counted are M itself through the adjacency budget, shared Z, and shared signed sites; M gives no common neighbor within Y0. The rest must be Y2. The unique disjoint-block partner is the only possible double-edge partner; any negative H_ij excludes the data. Each H edge needs one color s∈Z0, namely its sole Z0 neighbor. Around each i the exact required color valencies are
 D_i(s)=2−1_{s∈t_i}−1_{s∈t_{M(i)}}.
Analogous P-label valencies along edges at i are 2−δ(p,p_i)−B(p,n_i)−δ(p,p_{M(i)}), and the same with signs reversed. These follow by exact old common-neighbor counts of i with a Z0/signed site. A Y2 edge joining i,j cannot have a color s in t_i∩t_j: that would give the adjacent pair s,y2 at least i,j as common neighbors. Each H edge must also carry a 2-subset of Z1. The eight edges incident to any i form a simple degree-two graph on Z1: for each z1, i and z1 are nonneighbors and have exactly two common Y2 neighbors; a repeated pair would itself give three common neighbors (two Z1 and i) to two Y2 sites. The same applies within every color s as z1 and s have exactly two common Y; again a repeated pair would violate common-neighbor capacity. Across all H edges every Z1 pair label has multiplicity two, on disjoint H edges with different Z0 colors. These are necessary global reductions in the rank₂ T=14 case, not a construction, nor constraints on the other possible binary rank 15.

## Exact 7-point subdesign and the 35-site regular inner core

A short exhaustive labelled enumeration of simple 2-(7,3,2) designs finds 120 labelled, a single S7-orbit of size 120 with stabilizer 42. A canonical lexicographic triple-mask in this enumerator is 2908840579, the sorted-labeled-output SHA256 is b66b9f7aa62b571c26eb446408dd4787ba58ded106f2faec6d619609394a114b. The check processes the first unfilled pair, choosing all the remaining blocks on it simultaneously; every target extends exactly one of those choices. The mask generator and orbit check are attached below.

Moreover W=P∪N∪Z0∪Y0, containing 35 sites, induces a 6-regular graph: each signed site has 4 opposed signed contacts plus its 2 Y0 contacts, each z0 sees 6 Y0, each y0 sees the two signed, three Z0 and its single Y0 mate. The remaining sites are the independent 8-set Z1 and 56 Y2, with no W−Z1 edges. Each y2 sees precisely 5 of W, 2 of Z1 and 7 other Y2. Each W vertex sees precisely 8 Y2, arranged as a 2-factor on the 8 sites of Z1; for a signed W point this follows by common-neighbor counts just as for Y0/Z0 (two Y2 sharing any two Z1 and that W point would have three common neighbors). Each unordered Z1 pair labels exactly two distinct Y2 sites. Thus this is a (35,56,8) equitable partition with quotient in that order [[6,8,0],[5,7,2],[0,14,0]], eigenvalues 14,3,−4. The 35-site graph's nonscalar eigenvalues must lie in [−4,3]. This last partition already follows for any independent size-8 S in the binary adjacency kernel of a Conway graph (degree and common-neighbor counts force every exterior vertex to see either zero or two in S); the further 7-point triple design, its perfect matching and Fano signed labels come from our norm-14 assumption. The equitable parameters (8,56,35), in that order, are already listed by [Benjamin Baker, *An Induced Subgraph Paradigm for Strongly Regular Graph Constructions*, §3.4, row 4](https://arxiv.org/html/2610.22299v1#S3.SS4). Our additional Fano-specific deductions are the binary-rank alternative and the structure of the seven-point subdesign, matching and signed fibers inside that parameter row.

```python
import itertools,collections,hashlib
P=list(itertools.combinations(range(7),2));T=list(itertools.combinations(range(7),3));ids=[[P.index(p)for p in itertools.combinations(t,2)]for t in T];ad=[[j for j,a in enumerate(ids)if i in a]for i in range(21)];ct=[0]*21;sol=[]
def dfs(k,sel):
 while k<21 and ct[k]==2:k+=1
 if k==21:sol.append(sel);return
 for add in itertools.combinations([j for j in ad[k]if not (sel>>j&1)and all(ct[i]<2 for i in ids[j])],2-ct[k]):
  s=sel
  for j in add:
   s|=1<<j
   for z in ids[j]:ct[z]+=1
  if max(ct)<=2:dfs(k+1,s)
  for j in add:
   for z in ids[j]:ct[z]-=1
dfs(0,0);sol.sort();print("labeled",len(sol),len(set(sol)),hashlib.sha256(b"".join(v.to_bytes(5,"little")for v in sol)).hexdigest())
rem=set(sol)
while rem:
 m=min(rem);tok=[t for j,t in enumerate(T)if m>>j&1];orb={sum(1<<T.index(tuple(sorted(pi[x]for x in t)))for t in tok)for pi in itertools.permutations(range(7))}
 assert orb<=rem;rem-=orb;print("type",m,len(orb),5040//len(orb),tok)

```


## Neighbor-label templates for the eight-site kernel support

This condition is valid for any independent eight-set (Z_1) in the binary adjacency kernel, and hence for the rank-14 Fano branch above. The 56 sites meeting (Z_1) each meet it in a pair, regarded as an edge label of (K_8); each label occurs twice. The two sites of one label are not adjacent and cannot have a common neighbor off (Z_1), since their two (Z_1) points already exhaust the common-neighbor quota.

Fix a site (y) of label ({s,t}). Its seven neighbors in (Y_2) have **distinct** pair labels. Those labels form a simple graph on (Z_1) with degree one at (s,t) and two everywhere else: the number of such labels containing (z) is the common-neighbor count of (y,z), respectively one or two. It does not contain the edge (st). It consists of an (s)-to-(t) path and disjoint cycles. The only possible path lengths (in edges) are 7, 4, 3, 2, with respective complements empty, a triangle, a 4-cycle or a 5-cycle. The numbers of labeled templates per specified (s,t) are (6!=720), (6cdot5cdot4=120), (6cdot5cdot3=90) and (6cdot12=72), totaling 1,002. This counts label graphs only, not realizations of the duplicate vertices. In particular the (Y_2) adjacency splits into a 2-factor on edges whose labels meet (one edge for each of (s,t) at (y)) and a 5-regular part on edges with disjoint labels. These are additional necessary restrictions, not an exclusion of the rank-14 branch.
