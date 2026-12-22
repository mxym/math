# The last rank38 seven-palette cannot have every square low

**Theorem.** On the final exactly-seven selected-family palette 016,020,121,125,127,226,337 at rank 38, with no genuine selected 018,026,024,228,230, some physical alternating square carries two true 020 lines with aligned real product at least seven. This eliminates the entire universal low-angle alternative, not the palette or rank. The orientation of the two fields is chosen consistently on that square.

We use the independently verified N=G020/2≥5922, the physical true020 structure and the exact norm28 stock and nine-bag results of the companion notes (including 2026-12-22-low-angle-square45-and-opposite-double-stock516.md; nine-bag publication a82c7827e4965fce53606ea6e624949f7e9732f3). We do not assume minima, original-residue coincidences, an independent-sector positive stock, or a special endpoint. No global grid count is needed.

**Demand.** Suppose every physical square is low after consistent orientation. Each unordered true020 line has ten vertices on either sign, each shore independent and every occupied vertex has four neighbors on the other shore. It carries 15+b alternating squares, where b≥0 counts same-shore pairs with no common occupied opposite vertex, on either shore. Indeed the 45 pairs receive 10*6=60 common-neighbor incidences (each 0,1,2), giving exactly 15+b squares. Write N for the number of lines, and B0=Σ_f b(f). There are 2079 host squares. At square Q with m carriers, each corner has ten private sites; each carrier uses two, each site supports at most nine carriers. Thus at each corner there are at least (2m−80)_+ sites supporting nine. Each such nine-bag requires at least 9 opposite occurrences on **exact-product-six** pairs, where the weight is the number j of vertices on which those two fields have opposite nonzero entries. Sum over (Q,corner,private site); denote its exact-product-six opposite incidence count by H. Thus H≥36[2(15N+B0)−80*2079]=408240+1080(N−5922)+72 B0. It is permissible to include all nine-bag pairs, not only selected witnesses.

**Unoriented difference stocks.** Fix a charged pair of fields f,g at Q, oriented in the same way there. Its unimodular entries give w=f−g of neutral norm28, with j=1 or 2 double sites (two same-signed doubles are impossible: subtract their station sum, obtaining charge−2 at cost22 with a negative coordinate, or cost8 on an edge). U below is the WHOLE GRAPH genuine positive-charge-one norm23 count, not native; E is the number among these with a positive edge (each has at most one). G014 is the WHOLE oriented neutral norm14 count. There are at most S1=6U−2E physical **unoriented** single-double lines: give w its unique orientation +2 at t. Then y=d_t−w is true unit norm23, y(t)=+1, with t not on any positive edge (else w has a second double). There are 6−number of positive edge endpoints eligible choices on each y. For oppositely doubled lines, adjacent double sites give at most E different lines, nonadjacent at most 21 G014/2, by the established 516 note, including the two-to-one endpoint markings in the adjacent case. The 516 bound reads U+(21/2)G014≤516, since U=G123−99−7G014. It is an inequality about actual full populations, not just native C123. All the following decomposition counts are per **unoriented** w.

**Bounding repeated decompositions, including across different physical squares.** Fix one w, choose a double t and choose its sign such that w(t)=+2. For adjacent twins t′ is hence a −2. Write w=h+k for its physically distinct inverse carrier pairs, with h=f, k=−g after ordering/sign reversal as needed. Both h,k are true020s with h(t)=k(t)=+1, and h·k=−6. This is a bijection between the unordered pairs of lines whose difference up to sign equals the fixed w in their aligned orientation and a *subset* of the unordered decompositions w=h+k; pricing all such decompositions is safe. For fixed w,h the companion is unique. No decomposition is counted twice before we explicitly count its two fields.

The 14 neighbors of t form seven matched pairs. For a carrier h its four negative neighbors A of t are an independent four-subset, all other t-neighbors zero. The companion negative four-set is likewise independent. If t′ is absent or nonadjacent, w has exactly eight −1 neighbors at t and six zero (sum =−8). Their set O is partitioned into the four-set A and its complement in O. Up to matching symmetries this O has s=1,...,4 full matching pairs and 8−2s single ends. If t′ is adjacent, its neighbor value −2 forces t′ in BOTH four-sets. Its mate cannot be used. Among the remaining six matched pairs is an active set O of six −1 ends, with s=0,...,3 full pairs; each carrier chooses three besides t′, its companion the other three. We call the potential common t′ the 'both' set in the replay.

Each h supplies at least three ROOTED square keys at t. Its four negative neighbors receive 12 incidences with the other nine positives of h, since each has three other positive neighbors. Every such positive sees at most two of them, hence at least 3 positives see a pair {a,b}⊂A, forming a physical square. Distinct nonmate pairs {a,b} label distinct far vertices x: the two common neighbors of a,b are t and x, and x nonadjacent to t in the matched link. On all keys of h we have h(x)=+1 so w(x) is 0 or 1 (w has only the one positive double at t), and at most 11 keys of the entire dictionary have w(x)=1 (count the positive singles in w: eleven with just one double, ten with opposite doubles). For adjacent twins the checker uses the sharper ten.

For all h having one specified rooted key {a,b}, pair products h_i·h_j≤6 by the low-angle hypothesis applied at its own physical square, not necessarily the original charged square. If equal to six then h_i·(w−h_j)=14−6=8, since h_i·w=14. But two 020 fields of product eight differ by a neutral nonzero norm24. It must be a genuine unit024: shifting a double or larger entry at a station would yield abs charge-one norm≤19, against its known floor 21. Norm24 is excluded on this palette. Thus h_i·h_j≤5.

Set ξ_i=h_i−w/2 in the real graph eigenspace Af=−4f; it is perpendicular to w, norm squared 13 and pair products ≤−2. Therefore for m fields carrying the key, ||Σ ξ_i||²≤m(15−2m). The projector onto that eigenspace perpendicular to w is (3I−A+J/9)/7−ww^T/28. Restrict it to the 16 physical stations N(t),t,x, obtaining the Gram K in the replay. The only edges within N(t) are mates; x sees a,b and no other port. Thus K is completely specified by s, the two chosen ports and the value w(x). For each admissible choice of A of a key let d be the restriction of ξ: its 14 port values are −1_A−w/2, its root is zero, and the far value is 1−w(x)/2. The code gives z with Kz=mean(d) and verifies d·z=ρ>0 at EVERY possible d. The projection of the embedded z to this eigenspace has squared norm ρ. Cauchy gives ||Σξ_i||²≥m²ρ for actual fields (they do not have to be uniformly distributed among choices). Hence m≤floor(15/(2+ρ)). These are necessary conditions; we do not assume the compact neighborhoods or any 020 exist. Rational Gaussian elimination, including exact consistency and all choices, is in the verifier. The only orbit reduction groups two nonmate ports by sorted signatures (w_i,w_mate(i)); any two such pairs with the same signatures are permuted by matching-pair permutations/flips preserving the 'both' site and the active subset. To remove that optimization one may recompute for every unordered pair; the result is identical.

For a single or nonadjacent double, each available key has capacity ≤2 if w(x)=0, ≤3 if w(x)=1. There are at most 27 such keys. For adjacent twins the exact four histograms in the checker give total cap divided by six at most 9 (some special keys may support four fields). As both FIELDS of every inverse decomposition are distinct and give at least three keys per field, total inverse decompositions are at most 10 (single/nonadjacent) and 9 (adjacent). There is no orientation multiplier. For the nonadjacent twin we used the conservative 11 instead of 10 possible positive far singletons.

**Reusable square and private-site flags for one pair.** At product six with j opposite sites the shared equally signed set T has size 6+j. Its positive and negative shores are independent. Any charged square lies in T. A pair on the smaller shore determines at most one square by codegree≤2. Thus |T|=7 allows at most three squares, |T|=8 at most six. Each external vertex of T sees at most one corner of a fixed such square (it cannot hit same sign; both opposite corners have exhausted common neighbors). Each square therefore contributes at most |T|−4 possible corner/private keys per given pair. The maximum is 9 when j=1, 24 when j=2. This is about all possible keys, thus includes every nine-bag incidence. For |T|=8, the value 24 requires both shores of size four with all six pairs on one side having two common neighbors. If the other side contained a degree-four vertex, its other three degrees would be ≤2, contributing at most 6+3=9, not 12, pair incidences. Therefore all four other-side vertices have degree three, with distinct neighborhoods (codegree≤2), forcing the induced cube K4,4 less a perfect matching. A noncube pair then contributes ≤23 keys.

**Cube carriers spend defects.** A given 020 containing an alternating cube has exactly one outside negative neighbor for each of its four cube positives. These four neighbors are distinct because any two cube positives have both common neighbors inside the cube. Similarly exactly four outside positives touch a cube negative. Two of the ten positive vertices are therefore blind to all cube negatives. To have a common negative neighbor with a specified cube positive, such a blind positive must see *its* unique external negative neighbor. The two blind positives together have at most 4+2=6 hits on these four sites by host codegree. At least 8−6=2 distinct pairs (blind positive,cube positive) therefore have no common occupied negative, i.e. b≥2 on every cube carrier. This conclusion is intrinsic and needs no special core enumeration.

**Contradiction.** Single-double differences supply at most 10·9·(6U−2E) opposite occurrences. Adjacent doubles at most 9·24·2·E, and nonadjacent at most 10·24·2·(21G014/2). Each factor 2 here is the weight j, not another orientation. Altogether H≤540U+252E+5040G014≤408672−3276G014, as E≤U and U+10.5G014≤516. By the demand necessarily G014=0, N=5922 and B0≤6. Hence at most three distinct unoriented actual 020 lines could contain a cube. At most three unordered pairs of cube-containing lines can therefore have cubical T (each pair fixes T uniquely after compatible orientation; nonzero product six fixes relative signs). There are no nonadjacent double differences. For the rest of the at most 9E doubly paid physical pairs, replace 24 by 23. The at most three exceptions add at most 2·3. Thus H≤90(6U−2E)+46·9E+6≤(540+234)516+6=399390<408240, contradiction. If a pair could be charged multiple times for several squares, that is already included in the 9/23/24 bounds. This closes every low-angle possibility, not just the previously exhibited 20/35 simultaneous-minima subcase.

Standard-library certificate (standalone; no large external atlas needed beyond the previously verified bounds it invokes):

```python
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from functools import lru_cache

def solve(A,b):
    R=[list(a)+[y] for a,y in zip(A,b)]
    m=len(R); j=0; piv=[]
    for i in range(m):
        k=next((v for v in range(j,m) if R[v][i]),None)
        if k is None: continue
        R[j],R[k]=R[k],R[j]
        z=R[j][i];R[j]=[x/z for x in R[j]]
        for v in range(m):
            if v!=j and R[v][i]:
                z=R[v][i];R[v]=[x-z*y for x,y in zip(R[v],R[j])]
        piv.append(i);j+=1
    assert all(r[-1]==0 for r in R[j:])
    ans=[F(0)]*m
    for v,i in enumerate(piv): ans[i]=R[v][-1]
    assert [dot(row,ans) for row in A]==b
    return ans
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cost(occ,bo):
    counts=Counter();orbit={}
    for a,b in combinations(sorted(occ|bo),2):
        if (a^1)==b:continue
        choices=[s|bo for p in combinations(occ,4-len(bo)) for s in [set(p)] if {a,b}<=s|bo and all((i^1)not in s|bo for i in s|bo) and all((i^1)not in (occ-s)|bo for i in (occ-s)|bo)]
        if not choices:continue
        port=lambda i:2 if i in bo else int(i in occ)
        key=tuple(sorted((port(i),port(i^1))for i in (a,b)))
        if key not in orbit:
            ed={tuple(sorted(x))for x in [(i,i^1)for i in range(0,14,2)]+[(i,14) for i in range(14)]+[(a,15),(b,15)]}
            caps=[]
            for v in (0,1):
                w=[-port(i)for i in range(14)]+[2,v]
                K=[[(F(3*int(i==j)-int(tuple(sorted((i,j)))in ed))+F(1,9))/7-F(w[i]*w[j],28)for j in range(16)]for i in range(16)]
                D=[[F(-int(i in s))-F(w[i],2)for i in range(14)]+[0,1-F(v,2)] for s in choices]
                avg=[F(sum(x),len(D))for x in zip(*D)]
                z=solve(K,avg);rho=dot(avg,z)
                assert rho>0 and all(dot(d,z)==rho for d in D)
                caps.append(int(F(15)/(2+rho)))
            orbit[key]=tuple(caps)
        counts[orbit[key]]+=1
    slots=list(counts.elements());uplift=sorted((v-u for u,v in slots),reverse=True)
    limit=(sum(u for u,_ in slots)+sum(uplift[:10 if bo else 11]))//6
    return sorted(counts.items()),limit

single=[];adj=[]
for s in (1,2,3,4):
    occ=set(range(2*s))|{2*i for i in range(s,s+8-2*s)}
    hist,m=cost(occ,set());single.append(m);print('single/nonadj',s,hist,m)
for s in range(4):
    occ=set(range(2,2+2*s))|{2*i+2 for i in range(s,s+6-2*s)}
    hist,m=cost(occ,{0});adj.append(m);print('adjacent',s,hist,m)
assert single==[10,10,9,9] and adj==[9,9,8,8]
assert 36*(2*15*5922-80*2079)==408240
assert 792*516==408672 and 792*F(21,2)-5040==3276
assert 408672-1080<408240 and 408672-7*72<408240
assert 540*516+(46*9-180)*516+6==399390<408240
print('PASS: global low-angle alternative impossible in the last seven-family palette.')

```


Independent replay of the complete exact rational rooted-port proof succeeded: single/nonadjacent s=1,2,3,4 capacities 10,10,9,9; adjacent s=0,1,2,3 capacities 9,9,8,8. The local physical demand, full-shell stock scope, global decomposition multiplicity, weighted cross-square reuse and cube-deficit exceptional bound were also independently checked. The contradiction is 399,390 < 408,240 for the only remaining low-angle numerical corner. This rules out the **whole low-angle alternative** of this final palette; it does not rule out the high-angle alternative or the graph.
