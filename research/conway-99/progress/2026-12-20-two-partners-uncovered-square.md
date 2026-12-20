# Two balanced partners of a six-cycle force an uncovered square within those twelve vertices

Research progress, 2026-12-20. Zhang, Yongxian.

Let V be a six-cycle of a hypothetical SRG(99,14,1,2). A balanced partner is a disjoint triangle meeting every ring vertex in one edge and meeting the ring twice at each of its own vertices. If V has two balanced partners, then at least one four-cycle **inside the same twelve-point core** cannot be contained in any triangular prism of the full graph. Equivalently, under complete square coverage every six-cycle has at most one balanced partner. This does not assert existence of such a core in every 99-graph or nonexistence of the graph.

By the [three-partner theorem](2026-12-20-six-cycle-three-partners.md) the ring is induced and its two partners are disjoint, anticomplete triangles. The core is four-regular. Each partner partitions the six cycle sites into a matching. The five possibilities are below, with sites labeled 0,...,5 in cycle order; endpoints of each matching edge are written consecutively. Sites 6,7,8 are the first triangle's vertices in the order of the listed three pairs, and 9,10,11 similarly for the second.

| case | first matching | second matching | labeled contact banks | number of core squares | minimum directly un-coverable |
|---|---|---|---:|---:|---:|
| I | 01,23,45 | 03,14,25 | 18 | 9 | 2 |
| II | 01,23,45 | 05,12,34 | 9 | 6 | 6 |
| III | 01,25,34 | 03,12,45 | 13 | 8 | 8 |
| IV | 01,25,34 | 03,14,25 | 11 | 11 | 4 |
| V | 03,14,25 | 03,14,25 | 3 | 15 | 0 at this first stage |

The [four-regular twelve-point lemma](2026-12-20-four-regular-twelve-empties.md) determines the complete outside contact multiplicities from either three empty words or two empties and a single triple. The first verifier checks every labeled triple with positive pair quotas and no overused common-neighbor counts (no orbit quotient needed within each core). Every core-edge has a unique cap, known exactly from the core and contact list. A square can be in a prism only if its two opposite caps are adjacent for at least one of its two orientations. Test a proposed link by inserting it into the partial graph consisting of all core edges and all core-to-outside contacts, with no unknown outside edges present. Reject it if it is already known absent or if a pair now has more than 2−1_adj common neighbors. These are monotone rejections: no completion repairs them. The verifier outputs the individual squares for each labeled triple.

For example a candidate witness set in case I is (0,5,8,6), (1,2,7,6), (3,4,8,7), of which always at least two are uncovered (any fixed two contain one). For II, one fixed witness is (0,1,10,9); in III the same labels give a fixed witness; in IV use (0,5,7,6). The table counts are lower bounds in the whole graph, not just missing current cap edges.

## Double antipodal case: twelve side faces already suffice

Write v_i=i, a_i=6+i mod 3 and b_i=9+i mod 3 (the offsets are applied after taking the residue), and denote the two partner triangles by A,B. In each of the three contact banks (all empty, or the triple 024 or 135), the cap of v_i a_i is a distinct exterior vertex r_i with its entire core word {v_i,a_i}; the cap of v_i b_i similarly is s_i with {v_i,b_i}. The first verifier checks square choices: if the square v_i,v_(i+1),a_(i+1),a_i is covered, its only possible orientation forces r_i adjacent r_(i+1). The corresponding b-square forces s_i adjacent s_(i+1). Thus covering all twelve side faces forces two six-cycles R,S. We do not need coverage of the three remaining four-cycles involving both A and B.

No chord or additional V−R link is optional here. Relative to root triangle A the twelve wing sites v_i,r_i already have their three wing neighbors: the mate v_i r_i in their own wing and the preceding and following vertices of their respective rings in the other two wings. For root B apply the same fact to v_i,s_i. All other first-core adjacencies of r_i,s_i are known from the stated words. Only the R-to-S edges are unknown on this 24-site set.

Use the marked sums u_X as in the three-partner theorem. Put k=|E(R,S)|. We have ||u_A−u_B||²=6, ||u_R−u_S||²=12+2k and (u_A−u_B,u_R−u_S)=−12. Indeed (u_A,u_R)=(u_B,u_S)=−4 while the opposite pairings are 2. Cauchy gives k≥6. On the full 24-site set H there are 60+k edges: 24 in the original core, 24 listed contacts, 12 ring edges and k cross edges. Thus ||u_H||²=72−2(60+k)+64=16−2k. Its evaluations are 2/3 modulo one, so 7||u_H||²≥22 and k≤6. Equality in Cauchy gives 2u_A−2u_B+u_R−u_S=0. At r_i its evaluation is −2+1+deg_S(r_i), and likewise the other way round; hence the k=6 cross edges are a perfect matching.

Write the matching r_i s_(p(i)). Of the 720 permutations only 20 respect the internal common-neighbor upper bound, falling into six classes under simultaneous dihedral conjugation and p↦p⁻¹ (interchanging A and B). No automorphism of the full graph is needed for these local relabelings. Index H by v=0..5, a=6..8, b=9..11, r=12..17, s=18..23. For each representative let D be its exact adjacency and K=12I+2J−D−D². Any outside H-contact word w satisfies:

* If i,j∈w are distinct, K_ij≥1, and at every H site i, 1_{i∈w}+|N_D(i)∩w|≤2.
* 2|w∩A|−2|w∩B|+|w∩R|−|w∩S|=0, by the zero mark above.
* |w|≤5. For f=G1_H the norm is 28 and the rounding excess ∑(f+1/3)(f−2/3)=6. Off H, f=8/3−|w|; already |w|=6 costs twelve and larger sizes cost more. The empty word is included.

The second verifier enumerates *all* these words and applies a fixed integer certificate for each of the six representatives. A certificate is a constant plus a weighted sum of indicators 1_{i,j∈w}; repeated i=j is the singleton indicator. Its value is ≤0 for every locally allowed word. But summed over 75 outside points it equals the constant times 75 plus the same weighted sum of the known K_ij, giving a positive integer. The results in representative order are:

| permutation | orbit size | all allowed words incl. empty | highest local value | forced total |
|---|---:|---:|---:|---:|
| 234501 | 2 | 246 | 0 | 24 |
| 240513 | 3 | 302 | 0 | 12 |
| 245013 | 6 | 192 | 0 | 1 |
| 245103 | 6 | 263 | 0 | 24 |
| 254103 | 2 | 333 | 0 | 6 |
| 345012 | 1 | 132 | 0 | 1 |

Every matching is excluded, so at least one of the twelve specified side faces at the original V-core is actually uncovered. The certificate needs only Python's standard library and no optimizer. We have not proved that this particular 12-square witness family is inclusion-minimal for case V.

## Reproduce

Save the following two files under their headings and run each using Python 3. They require no external package, solver or data file.

### `partner-core-squares.py`

```python
from itertools import combinations,combinations_with_replacement
from collections import Counter
def match(u):
 if not u:yield ();return
 for i,x in enumerate(u[1:],1):
  for m in match(u[1:i]+u[i+1:]):yield ((u[0],x),)+m
ms=list(match(tuple(range(6))))
def canonical(B):
 return min(tuple(sorted(tuple(sorted(tuple(sorted(((r+sg*i)%6,(r+sg*j)%6)))for i,j in M))for M in B))for r in range(6)for sg in (-1,1))
def adj(B):
 n=6+3*len(B);N=[set()for _ in range(n)]
 def edge(i,j):N[i].add(j);N[j].add(i)
 for i in range(6):edge(i,(i+1)%6)
 for k,M in enumerate(B):
  for i,j in combinations(range(6+3*k,9+3*k),2):edge(i,j)
  for l,(i,j)in enumerate(M):edge(6+3*k+l,i);edge(6+3*k+l,j)
 return N

def make_bank(N, e):
    n=len(N); q=lambda i,j:12*(i==j)+2-int(j in N[i])-len(N[i]&N[j])
    w=Counter(e)
    for i,j in combinations(range(n),2):
        w[i,j]=q(i,j)-sum(i in t and j in t for t in e)
    for i in range(n):
        w[i,]=q(i,i)-sum(k for t,k in w.items() if len(t)==2 and i in t)-sum(i in t for t in e)
    if min(w.values())<0: return
    Y=[t for t,k in sorted(w.items()) for _ in range(k)]
    assert len(Y)==99-n
    N=[z.copy() for z in N]+[set(t) for t in Y]
    for p,t in enumerate(Y,n):
        for i in t:N[i].add(p)
    return N,Y
def triangles_through_squares(B, detail=False):
    D=adj(B); n=len(D); V=range(n)
    def pot(t):return all(int(i in t)+len(D[i].intersection(t))<=2 for i in V) and all(
        int(j in D[i])+len(D[i]&D[j])<=1 for i,j in combinations(t,2))
    possible=[()]+[t for t in combinations(V,3) if pot(t)]
    lo=999
    for t in possible:
        e=((),(),t)
        N,Y=make_bank(D,e)
        def maybe(a,b):
            if b in N[a]:return True
            if a==b or min(a,b)<n or len(N[a]&N[b])>=2:return False
            for u,v in ((a,b),(b,a)):
                for z in N[u]:
                    if len(N[z]&N[v])+int(v in N[z])>=2:return False
            return True
        def wd(a,b):
            if a<n or b<n:return None
            return tuple(sorted((Y[a-n],Y[b-n])))
        uncovered=[]; clauses=[]
        for cell in combinations(V,4):
            if not all(len(D[i].intersection(cell))==2 for i in cell):continue
            a=cell[0];c=next(i for i in cell if i!=a and i not in D[a]);b,d=[i for i in cell if i not in (a,c)]
            cap=[]
            for u,v in ((a,b),(b,c),(c,d),(d,a)):
                common=N[u]&N[v];assert len(common)==1;cap.append(next(iter(common)))
            choices=[(cap[0],cap[2]),(cap[1],cap[3])];opts=[p for p in choices if maybe(*p)]
            if not opts:uncovered.append((a,b,c,d))
            clauses.append(tuple(sorted(wd(*p)for p in opts)) if all(wd(*p) is not None for p in opts) else None)
        if B[0]==B[1]:
            # Each of the 15 squares forces the displayed ring edges or an opposite cross link.
            def R(i):return (i,6+i%3)
            def S(i):return (i,9+i%3)
            def edge(a,b):return tuple(sorted((a,b)))
            need=[(edge(T(i),T((i+1)%6)),) for T in (R,S)for i in range(6)]
            need += [tuple(sorted((edge(R(i),S(i+3)),edge(S(i),R(i+3)))))for i in range(3)]
            assert sorted(clauses)==sorted(need)
        if detail:print('triple',t or '-', 'uncovered squares',uncovered)
        lo=min(lo,len(uncovered))
    return len(possible),lo
result=[]
for B in combinations_with_replacement(ms,2):
    if canonical(B)!=B:continue
    N=adj(B)
    if any((j in N[i])+len(N[i]&N[j])>2 for i,j in combinations(range(len(N)),2)):continue
    c,m=triangles_through_squares(B,True)
    result.append(m)
    print('END CASE',B,'labeled banks',c,'min uncovered by the first test',m)
assert result==[2,6,8,4,0],result
```

### `double-antipodal-24-certificate.py`

```python
"""Check the 12-face certificate for the last double-antipodal case; pure Python."""
from collections import Counter
from itertools import permutations, combinations
# Sparse signed weights [i,j,weight], with [-1,-1,weight] a constant per outside site.
CERT = {'234501': [[0, 0, 2], [0, 1, -2], [0, 2, -2], [0, 4, -2], [0, 5, -2], [0, 14, 1], [0, 16, -1], [0, 20, -1], [0, 22, 1], [1, 1, 2], [1, 2, -2], [1, 3, -2], [1, 5, -2], [1, 15, 1], [1, 17, -1], [1, 21, -1], [1, 23, 1], [2, 2, 2], [2, 3, -2], [2, 4, -2], [2, 12, -1], [2, 16, 1], [2, 18, 1], [2, 22, -1], [3, 3, 2], [3, 4, -2], [3, 5, -2], [3, 13, -1], [3, 17, 1], [3, 19, 1], [3, 23, -1], [4, 4, 2], [4, 5, -2], [4, 12, 1], [4, 14, -1], [4, 18, -1], [4, 20, 1], [5, 5, 2], [5, 13, 1], [5, 15, -1], [5, 19, -1], [5, 21, 1], [6, 6, 2], [7, 7, 2], [8, 8, 2], [12, 12, 1], [12, 18, -1], [12, 20, -3], [12, 22, 1], [13, 13, 1], [13, 19, -1], [13, 21, -3], [13, 23, 1], [14, 14, 1], [14, 18, 1], [14, 20, -1], [14, 22, -3], [15, 15, 1], [15, 19, 1], [15, 21, -1], [15, 23, -3], [16, 16, 1], [16, 18, -3], [16, 20, 1], [16, 22, -1], [17, 17, 1], [17, 19, -3], [17, 21, 1], [17, 23, -1], [-1, -1, -2]], '240513': [[0, 0, 2], [0, 1, -2], [0, 2, -2], [0, 4, -2], [0, 5, -2], [0, 14, -2], [0, 20, -2], [1, 1, 2], [1, 2, -2], [1, 3, -2], [1, 5, -2], [1, 15, 2], [1, 17, 2], [2, 2, 2], [2, 3, -2], [2, 4, -2], [2, 12, -2], [2, 18, -2], [3, 3, 2], [3, 4, -2], [3, 5, -2], [3, 17, -2], [3, 23, -2], [4, 4, 2], [4, 5, -2], [4, 18, 2], [4, 20, 2], [5, 5, 2], [5, 15, -2], [5, 21, -2], [6, 6, 1], [7, 7, 1], [8, 8, 1], [9, 9, 1], [10, 10, 1], [11, 11, 1], [12, 14, 1], [12, 15, 1], [12, 17, 1], [12, 18, -2], [12, 19, -1], [12, 20, -2], [12, 22, 1], [12, 23, 2], [13, 13, 1], [13, 16, -1], [13, 18, -1], [13, 19, -2], [13, 20, -1], [13, 21, 1], [13, 23, 1], [14, 15, 1], [14, 17, 1], [14, 18, -2], [14, 19, -1], [14, 20, -2], [14, 21, 2], [14, 22, 1], [15, 17, 1], [15, 19, 1], [15, 20, 2], [15, 21, -2], [15, 22, -1], [15, 23, -2], [16, 16, 1], [16, 18, 1], [16, 20, 1], [16, 21, -1], [16, 22, -2], [16, 23, -1], [17, 18, 2], [17, 19, 1], [17, 21, -2], [17, 22, -1], [17, 23, -2], [18, 20, 1], [18, 21, 1], [18, 23, 1], [19, 19, 1], [19, 22, -1], [20, 21, 1], [20, 23, 1], [21, 23, 1], [22, 22, 1], [-1, -1, -2]], '245013': [[2, 16, 1], [16, 22, -1]], '245103': [[0, 0, 5], [0, 1, -5], [0, 2, -5], [0, 4, -5], [0, 5, -5], [0, 15, -8], [0, 16, -5], [0, 21, -4], [0, 22, 5], [1, 1, 5], [1, 2, -5], [1, 3, -5], [1, 5, -5], [1, 16, -1], [1, 17, 1], [1, 23, -1], [2, 2, 5], [2, 3, -5], [2, 4, -5], [2, 16, 1], [2, 17, -1], [2, 22, -1], [3, 3, 5], [3, 4, -5], [3, 5, -5], [3, 12, -8], [3, 17, -5], [3, 18, -4], [3, 23, 5], [4, 4, 5], [4, 5, -5], [4, 14, -2], [4, 20, 2], [5, 5, 5], [5, 13, -2], [5, 19, 2], [6, 6, 4], [7, 7, 4], [8, 8, 4], [9, 9, 1], [10, 10, 1], [11, 11, 1], [12, 12, 1], [12, 15, 2], [12, 16, 1], [12, 17, 1], [12, 18, -1], [12, 19, -1], [12, 20, -3], [12, 22, -1], [12, 23, 1], [13, 13, 3], [13, 14, -2], [13, 16, -1], [13, 17, -1], [13, 18, 1], [13, 19, -3], [13, 20, -1], [13, 21, -1], [13, 22, 1], [14, 14, 3], [14, 16, -1], [14, 17, -1], [14, 18, -1], [14, 19, -1], [14, 20, -3], [14, 21, 1], [14, 23, 1], [15, 15, 1], [15, 16, 1], [15, 17, 1], [15, 19, -3], [15, 20, -1], [15, 21, -1], [15, 22, 1], [15, 23, -1], [16, 16, 2], [16, 18, -3], [16, 20, 3], [16, 21, -1], [16, 22, -3], [16, 23, -1], [17, 17, 2], [17, 18, -1], [17, 19, 3], [17, 21, -3], [17, 22, -1], [17, 23, -3], [18, 19, 1], [18, 20, 1], [18, 21, 1], [19, 20, 1], [19, 21, 1], [20, 21, 1], [22, 22, 1], [22, 23, -1], [23, 23, 1], [-1, -1, -5]], '254103': [[0, 0, 2], [0, 1, -2], [0, 2, -2], [0, 4, -2], [0, 5, -2], [0, 14, 2], [0, 20, -2], [1, 1, 2], [1, 2, -2], [1, 3, -2], [1, 5, -2], [1, 17, 2], [1, 23, -2], [2, 2, 2], [2, 3, -2], [2, 4, -2], [2, 12, -2], [2, 18, 2], [3, 3, 2], [3, 4, -2], [3, 5, -2], [3, 17, -2], [3, 23, 2], [4, 4, 2], [4, 5, -2], [4, 14, -2], [4, 20, 2], [5, 5, 2], [5, 15, 2], [5, 21, -2], [6, 18, 1], [6, 19, 1], [6, 20, 1], [6, 21, 1], [6, 22, 1], [6, 23, 1], [7, 18, 1], [7, 19, 1], [7, 20, 1], [7, 21, 1], [7, 22, 1], [7, 23, 1], [8, 18, 1], [8, 19, 1], [8, 20, 1], [8, 21, 1], [8, 22, 1], [8, 23, 1], [9, 9, 2], [10, 10, 2], [11, 11, 2], [12, 20, -2], [12, 22, 2], [12, 23, -2], [13, 20, -2], [13, 21, 2], [13, 23, -2], [14, 18, 2], [14, 21, -2], [14, 22, -2], [15, 19, -2], [15, 20, -2], [15, 23, 2], [16, 18, -2], [16, 20, 2], [17, 18, -2], [17, 19, 2], [17, 21, -2], [17, 22, -2], [-1, -1, -2]], '345012': [[2, 16, 1], [16, 22, -1]]}
def core(p):
    N=[set() for _ in range(24)]
    def edge(i,j):N[i].add(j);N[j].add(i)
    for start in (0,12,18):
        for i in range(6):edge(start+i,start+(i+1)%6)
    for start in (6,9):
        for i,j in combinations(range(start,start+3),2):edge(i,j)
    for i in range(6):
        for t,k in ((6,12),(9,18)):
            edge(i,t+i%3);edge(i,k+i);edge(t+i%3,k+i)
        edge(12+i,18+p[i])
    return N
def canon(p):
    orb=[]
    for a in (p,tuple(p.index(i)for i in range(6))):
        for rev in (-1,1):
            for r in range(6):
                f=lambda t:(r+rev*t)%6
                b=[-1]*6
                for i in range(6):b[f(i)]=f(a[i])
                orb.append(tuple(b))
    return min(orb)
hist=Counter()
for p in permutations(range(6)):
    N=core(p)
    if any(int(j in N[i])+len(N[i]&N[j])>2 for i,j in combinations(range(24),2)):continue
    hist[canon(p)]+=1
assert sum(hist.values())==20 and len(hist)==len(CERT)==6
for p,orbit in sorted(hist.items()):
    N=core(p); V=range(24)
    q=lambda i,j:12*int(i==j)+2-int(j in N[i])-len(N[i]&N[j])
    cert=CERT[''.join(map(str,p))]
    quota=sum(c*(75 if i<0 else q(i,j))for i,j,c in cert)
    assert quota>0
    ns=0;mx=None
    for d in range(6):
        for w in combinations(V,d):
            if any(q(i,j)<=0 for i,j in combinations(w,2)):continue
            S=set(w)
            if any(int(i in S)+len(S&N[i])>2 for i in V):continue
            if 2*sum(6<=i<9 for i in w)-2*sum(9<=i<12 for i in w)+sum(12<=i<18 for i in w)-sum(18<=i for i in w):continue
            value=sum(c for i,j,c in cert if i<0 or (i in S and j in S))
            ns+=1;mx=value if mx is None else max(mx,value)
    assert mx<=0
    print(p,'orbit',orbit,'allowed words incl empty',ns,'max local score',mx,'required global score',quota)
```
