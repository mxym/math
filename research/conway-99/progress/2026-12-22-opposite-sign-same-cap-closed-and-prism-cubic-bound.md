# Opposite-sign same-cap repetitions excluded; global prism cubic stock

Research progress, 2026-12-22. Zhang, Yongxian.

Two different primary triangles sharing the same negative cap cannot carry an opposite-sign repeated dark opposite-edge pair under the seven-family assumptions. This is distinct from the earlier same-relative-sign exclusion. Different caps are still open. Separately, a rank-independent projector cubic moment bounds the total actual triangular prisms in any candidate graph by1151 and doubly completed squares by1726. Along the low-angle final seven-family case this strengthens the minimum 020 count to1550 (not a contradiction). The geometric premises and exact small certificates were independently checked and reproduced.

# Opposite alignment: common-cap triple forbidden; necessary equality if it survives

This is a partial structural result, not an exclusion of all opposite-alignment parallels. Orient two marked dark cycles on physical edges ab and ed so both have a positive and b negative. In the first mark a,e,x are the positive darks and b,d,y are the negatives; b,d see x and a,e see y. In the second a,d,X are positive and b,e,Y are negative; b,e see X and a,d see Y. The four changing vertices x,y,X,Y are all distinct by the induced cycles. Each changing vertex is outside the other mark's active wings (it sees two of its darks, one of either color), and is neutral in both its orientations. A cross adjacency between old and new changing vertices makes each endpoint a three-dark W in the other field. Thus the changing cross edges form a matching. If the caps coincide, none are present, since each changing vertex of its own field misses its cap yet in the other would be passive at that cap.

The following constraints use the [six-witness theorem](https://github.com/mxym/math/blob/858e3c5b43a30b1bde78b431c5cec939b103e317/research/conway-99/progress/2026-12-20-cost21-six-exceptional-dark-witnesses.md). In particular any external W for a same-sign pair is neutral with two positives in one orientation, so all its nonnegative neighbors miss those positives. Both changing sites of the other marking are neutral there and see a shared positive in this orientation. Hence a W from either marking cannot touch either changing site of the other marking.

Among the four crossing pairs ae,bd,ad,be of shared darks, one prescribed changing connector lies on each, and its other common neighbor is an external W for a same-color pair in the one marking where that pair has equal signs. Such a witness, if passive, must see a *third shared* dark: by the published lemma its opposite dark must see the remaining same-color dark in its own cycle, which here is the changing dark; the other changing dark misses it as the antipodal vertex. More generally there is at most one site seeing three shared darks. Such a site must cap ab or ed. Two distinct caps seeing three would cover one column of crossing pairs (both a- and b-pairs to one of e,d) and one row (one of a,b to both e,d). The crossing pair in that row and column already has its changing connector, leaving at most one common neighbor for the two distinct caps, impossible. A single site cannot see four darks of a true 121.

**Distinct primary triangles with the same negative cap r.** Their primary edges p,q and u,v are different mate axes in its star. All eight darks are outside these two axes and miss r. If a site w sees three shared darks, relabel and reflect both fields as needed to obtain w adjacent to a,b,e. Here w is the old W for a,e and the new W for b,e; in both cases it sees an opposite dark so is passive, hence in N(r). For the old W the opposite b touches the remaining x and indicated a, not e: the two active parents of w see x and e. For the new W the opposite a touches the remaining Y and indicated b, not e: the two new active parents see Y and e. Thus in either mark one of these parents sees e, and the two must coincide because the edge w–e has only one cap. The common active parent is exterior to r; it already sees one old and one new active primary endpoint in N(r). Its adjacency to w is a third neighbor in N(r), impossible for an exterior vertex. All triples of shared darks are equivalent under swapping the physical edges, exchanging the two marks, and simultaneous reversal. This proves the claimed subcase exclusion without a solver.

**Consequences in the surviving equal-cap branch.** No passive point can see a crossing pair of shared darks, by the preceding results. All four crossing W's are therefore ordinary and exterior to r, and are distinct. At a, the three core neighbors b,y,Y, the two parents in N(r), the union of the old and new active parents (8−k_a), and the ordinary W's for ae and ad are all distinct. In particular these W's see two shared darks so are not active in either mark. Thus k_a≥1; similarly at b,d,e. Each of the four cross-primary root pairs already shares r, leaving precisely four common active sites in total (exterior to r and with r-labels one endpoint from each primary edge). Each common active site can touch one shared dark at most. Hence k_a=k_b=k_d=k_e=1, all four common active sites see one shared dark, and every displayed degree budget is an equality. The degree-14 neighborhood of each shared dark is exhausted. This also forces the caps of ab and ed to be in N(r): their caps are not core, not active, and cannot be the two crossing W's without being a forbidden 3-shared witness. Thus each shared dark's two r-parents are its common-edge cap and one additional private seat. These four private seats are all distinct, since a crossing pair cannot share an r-parent and ab or ed cannot have a second cap. Of the ten r-seats outside primary axes, these use two common and four private, leaving four seats initially blind to all shared darks.

Each field has four more W's involving exactly one shared and one changing dark. At a, for instance, the old W for a,x cannot coincide with the old W for ae; it cannot coincide with the new W for ad because the latter misses x. In the exact degree ledger it must be a new-only active parent or an r-parent. If passive it must see both old changed sites x,y: its third opposite dark cannot be shared, since that would put a crossing pair at an r-parent (the common-edge partner b is not even allowed because a,x already have b as their in-cycle witness). Likewise at every other shared dark. Since the two changed sites have distinct two-seat r-labels, they share at most one seat. Consequently at most one of each field's four changed-pair W's is passive and at least three are active in the other mark. These conditions are necessary only; the remaining equal-cap branch and different-cap configurations are unresolved.

**Four remaining shared-pair W's are independent in this branch.** Name them U_ae,U_bd (old witnesses) and U_ad,U_be (new). All four see precisely their two designated shared darks and none of the four changed darks. Their own changing darks are excluded by ordinariness and by neutrality with two positives, and the other mark's changing darks are excluded by the two-positive neighbor equality. Ws of different marks share a dark, so the high neutral W of one mark cannot touch the other W: it is neutral there and touches a positive in the appropriate orientation. It remains possible at this stage to have U_ae–U_bd and/or U_ad–U_be. The pure-integer standard-library replay conway99-121-opposite-cap-four-w-verify.py tests the three nonempty choices. The first eight sites are a,b,e,d,x,y,X,Y; sites 8,9 are the old primaries, 10 the common cap, 11,12 the new primaries, and 13–16 the Ws just listed. This completely determines the 17-site induced graph.

For every outside vertex its adjacency mask to these 17 sites is enumerated. Zero remaining codegree forbids pairs. No outside vertex sees three shared darks. Old/new active points see one dark, miss the root cap, and are occupied by the signed negative precisely for a positive dark contact. Outside the active wings and four darks all exterior coordinates of the two fields are zero. The ordinary/passive witness rule fixes adjacency to the cap whenever a mask sees two same-sign darks. Every neighbor of a neutral site seeing two positives either is negative or misses all positives; apply this on both ends of each indicated inner/outer edge and in both orientations of both fields, whose five positives are all named in the core. Sum the surviving columns against their nonnegative actual multiplicities: total 82 sites, all 17 degree totals, all 136 codegree totals, and 34 neighbor signed sums (the charge-one equation in either field). Each supplied integral functional is nonnegative on every column and negative on the required totals. The exact (column count, discrepancy, minimum column) triples are (510,−9,0),(510,−9,0),(478,−5,0). Hence the four Ws must have no mutual edge. This all-independent 17-site case has not been ruled out by this certificate.

## Completion of the equal-cap, opposite-sign case: four named common parents

Here the four crossing W's are independent by the preceding 17-site certificates. Write z_v for the unique common old/new active parent of each shared v∈{a,b,e,d}. The four z's are exactly the four r-exterior labels (old primary endpoint, new primary endpoint). Place them in the 2×2 grid with old primaries as row labels and new ones as columns. In the old field each new primary endpoint is neutral with no old positive neighbor. It must see two old-negative sites. One is the shared cap; the other is a common active site in its column (no old dark touches a new root). Thus each column has one old-positive dark label and one old-negative label at its z's. Similarly each row has one new-positive and one new-negative label. Independent interchanges of rows/columns place a in the first cell, giving exactly three orders of (a,b,e,d) over the four cells; the script enumerates all permutations.

At v, normalize both fields independently so v is positive. The common active z_v is negative in both. In the known degree-14 neighborhood of v, its mate cannot be negative in either (121 negatives independent). The only common neutral sites there are the two r-parents and the two crossing W's involving v. The r-parents cannot touch z_v: an exterior common active site has as its two r-parents the two primary endpoints of its grid cell and neither is a dark seat. Hence z_v is adjacent to exactly one of the two W's involving v. It cannot touch the other two W's, as they are ordinary witnesses and their active parents carry only labels on their same-sign triple, which in that mark consists of their two indicated shared darks plus that mark's changing dark. The four sites z may be adjacent to one another only if their labels have opposite signs in *both* fields: two negative active parents of one field or its reflection cannot be adjacent. The only candidate edges are z_a–z_b and z_e–z_d. Their actual presence is not presumed. The z's do not touch additional darks, extra primary endpoints, or the cap.

Thus 3 layouts ×16 choices of the assigned W ×4 choices of z-edges give 192 labelled 21-site templates. There are 37 orbits under the eight permutations of the four shared vertices which preserve the matching {ab,ed}. A permutation interchanges the old/new marks exactly when it exchanges their same-sign crossing matchings {ae,bd} and {ad,be}. Interchange the two grid dimensions in that case and complement the assigned-W bit. Re-normalize the first cell to a by swapping root endpoints within each axis. Individual signs may be reset by the mark's primary reflection. The program's function iso enumerates all such permutations and counts all 192 input templates. It does not assert any automorphism of a hypothetical graph, just a relabelling of marked assignments.

**Two additional named sites if needed.** Add the physical caps c_ab and c_ed. They are different, both lie in N(r), and each sees only its two named ends in the dark core: a third shared dark was ruled out; a changing dark adjacent to one of those ends would violate the matching in that end's neighborhood. Neither cap touches any crossing W: for each W use the corresponding field orientation with its same-sign pair positive; the common-edge cap is neutral and sees a positive endpoint, prohibited by the W equality. Neither is a neighbor of a z (its r-parents are already fixed) or a primary (its N(r) mate is not either of the marked axes). The sole possible unspecified adjacency is the edge between the two caps. This gives two completely prescribed 23-site subcharts for each remaining root template.

The self-contained standard-library program conway99-121-opposite-cap-21-23-verify.py regenerates all masks/quotas and uses no solver. Every outside mask obeys the preceding 17-site rules and the additional directly necessary bound |N_old(i)∩mask|≤2−[i∈mask] at every named site. The integer multiplicities sum to the exact outside population and reconstruct every named degree, named-pair codegree and charge-one neighbor sum. Of the 37 representative 21-site roots, 32 have a direct exact functional nonnegative on all columns and negative on the target (the same test as above). The other five give ten 23-site templates. One has a direct obstruction. For each other, an exact row combination with zero target and nonnegative integer columns removes every positive column. Six of the reduced systems cannot realize the target modulo two (the verifier computes its membership in the column span). In the remaining three, exact integral interval propagation and exhaustive bisection close the systems in at most seven tree nodes. A mask naming at least three core neighbors can be used at most once by the host codegree bound, one naming two at most twice, one naming just one at most fourteen, and a completely blank mask at most 76. No timeout or floating objective is interpreted as proof. The full pure-Python transcript is PASS: 32 direct roots, 1 direct child, 6 parity children, 3 finite integer children, maximum 7 nodes. It checks all four embedded certificate shards in one command; optional argument 0,1,2,3 verifies one shard after checking the relabelling coverage.

Together with the three-shared-site hand obstruction this eliminates the opposite-sign double use of the same physical opposite-edge pair whenever its two primary triangles are different and have a common negative cap. The opposite-sign case on different caps is not excluded here; neither is general branching in the opposite-edge graph.


## Standard-library verifier for 17-site four-W edge restriction

```python
# Python standard library. No solver, numerical tolerances, or external files.
from itertools import combinations
D_CERT = {"1":[0,0,0,0,0,0,0,0,0,0,0,7,0,0,0,0,0,0,5,0,0,3,3,3,3,0,0,-6,0,0,0,0,0,3,0,0,3,3,3,3,0,0,-6,0,0,0,0,3,0,5,3,3,3,3,0,0,-6,0,0,0,0,3,0,3,3,3,3,0,0,-6,0,0,0,0,0,3,1,2,2,0,0,-4,-3,-3,-1,0,2,2,2,2,1,1,-4,-3,-3,0,-1,2,2,1,-3,-3,-4,0,0,3,3,-1,0,-3,-3,-4,1,1,3,3,0,-1,0,0,4,4,0,0,-3,-3,0,4,4,0,0,-3,-3,0,0,-6,-6,-4,-4,0,-4,-4,0,0,-4,-4,0,0,5,3,3,3,3,1,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0],"2":[0,0,0,0,0,0,0,0,0,0,0,7,0,0,0,0,0,0,5,0,0,3,3,3,3,0,0,-6,0,0,0,3,0,0,0,0,3,3,3,3,0,0,-6,0,0,3,0,0,0,5,3,3,3,3,0,0,-6,0,0,0,3,0,0,3,3,3,3,0,0,-6,0,0,3,0,0,0,1,2,2,0,0,-4,-3,-3,-1,0,3,3,2,2,1,1,-4,-3,-3,0,-1,3,3,1,-3,-3,-4,0,0,2,2,-1,0,-3,-3,-4,1,1,2,2,0,-1,0,0,4,4,0,0,-4,-4,0,4,4,0,0,-4,-4,0,0,-4,-4,-6,-6,0,-3,-3,0,0,-3,-3,0,0,1,3,3,3,3,5,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0],"3":[0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,-1,0,0,0,0,0,0,0,0,0,1,0,1,0,0,-1,0,0,0,0,0,0,1,0,1,0,1,0,0,-1,0,0,0,0,0,0,0,1,0,1,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,1,0,0,-1,-1,-1,0,0,1,1,0,0,0,0,0,0,0,0,-1,0,-1,-1,-1,0,0,1,1,0,0,0,0,1,1,0,0,-1,-1,0,1,1,0,0,-1,-1,0,0,-1,-1,-1,-1,0,-1,-1,0,0,-1,-1,0,0,1,1,1,1,1,1,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0]}
def verify(WW):
    N=17; ids=range(N); pairs=list(combinations(ids,2))
    E=[(0,1),(2,3),(1,4),(3,4),(0,5),(2,5),(1,6),(2,6),(0,7),(3,7),(8,9),(8,10),(9,10),(11,12),(11,10),(12,10),(0,13),(2,13),(1,14),(3,14),(0,15),(3,15),(1,16),(2,16)]
    if WW&1:E.append((13,14))
    if WW&2:E.append((15,16))
    A=[0]*N
    for i,j in E:A[i]|=1<<j;A[j]|=1<<i
    f=[1,-1,1,-1,1,-1,0,0,1,1,-1,0,0,0,0,0,0]
    g=[1,-1,-1,1,0,0,1,-1,0,0,-1,1,1,0,0,0,0]
    residual=[2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count() for i,j in pairs]
    assert min(residual)>=0
    zero=[(1<<i)|(1<<j) for v,(i,j) in zip(residual,pairs) if v==0]
    def nb(F,i): return sum(F[j] for j in ids if A[i]>>j&1)
    rhs=[99-N]+[14-a.bit_count() for a in A]+residual+[-2-4*F[i]-nb(F,i) for F in [f,g] for i in ids]
    fs=[]
    for F,p,q,darkp,darkn in [(f,8,9,[0,2,4],[1,3,5]),(g,11,12,[0,3,6],[1,2,7])]:
        T=[3*((i==p)+(i==q))-((A[i]>>p)&1)-((A[i]>>q)&1)-F[i] for i in ids]
        fs.append((p,q,sum(1<<j for j in darkp),sum(1<<j for j in darkn),[(K,sum(1<<j for j in ids if K[j]>0)) for K in (F,T)]))
    Y=D_CERT[str(WW)]
    val=sum(x*y for x,y in zip(rhs,Y)); assert val<0
    count=0; minimum=None
    for m in range(1<<N):
        if (m&15).bit_count()>2 or any(m&t==t for t in zero):continue
        B=[m>>i&1 for i in ids]; Fvals=[];ok=True
        for p,q,P,Q,data in fs:
            a=(m&P).bit_count();d=(m&Q).bit_count();active=B[p]+B[q]
            if max(a,d)>2 or a+d>3 or active>1 or (active and (a+d!=1 or B[10])):ok=False;break
            if not active and max(a,d)==2 and B[10]!=int(a+d==3):ok=False;break
            v=-active*a;Fvals.append(v)
            for k,(K,pos) in enumerate(data):
                h=(v if not k else -active-v);pdeg=(m&pos).bit_count()
                for i in ids:
                    if not B[i]:continue
                    t=(A[i]&pos).bit_count()
                    if (K[i]==0 and t==2 and h>=0 and pdeg>0) or (h==0 and pdeg==2 and K[i]>=0 and t>0):ok=False;break
                if not ok:break
            if not ok:break
        if not ok:continue
        col=[1]+B+[B[i]*B[j] for i,j in pairs]+[v*b for v in Fvals for b in B]
        v=sum(x*y for x,y in zip(col,Y));assert v>=0
        minimum=v if minimum is None else min(minimum,v);count+=1
    print(WW,count,val,minimum)
    assert count=={1:510,2:510,3:478}[WW]
if __name__=='__main__':
    for mask in (1,2,3):verify(mask)

```

## Standard-library verifier for 21/23-site equal-cap opposite-sign nonextension

```python
"""Python standard library, exact arithmetic. Optional argv: verify one shard 0..3."""
import sys,itertools as it,base64,zlib,json
from collections import Counter
PROOFS=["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"]
E0=[(0,1),(2,3),(1,4),(3,4),(0,5),(2,5),(1,6),(2,6),(0,7),(3,7),(8,9),(8,10),(9,10),(11,12),(11,10),(12,10),(0,13),(2,13),(1,14),(3,14),(0,15),(3,15),(1,16),(2,16)]
Wof=[(13,15),(14,16),(13,16),(14,15)]
P={0,2};Q={0,3}
layouts=[l for l in it.permutations(range(4)) if sum(v in Q for v in l[:2])==sum(v in P for v in (l[0],l[2]))==1 and l[0]==0]
def iso(l,sg,mm):
 OUT=[]
 O={frozenset((0,2)),frozenset((1,3))};M={frozenset((0,1)),frozenset((2,3))};N={frozenset((0,3)),frozenset((1,2))}
 for perm in it.permutations(range(4)):
  def apply(G):return {frozenset(perm[v] for v in u) for u in G}
  if apply(M)!=M:continue
  flip=apply(O)==N
  L=[None]*4
  for cell,v in enumerate(l):
   dest=(cell%2)*2+cell//2 if flip else cell;L[dest]=perm[v]
  h=L.index(0);L=tuple(L[i^h] for i in range(4))
  sig=sum((((sg>>v)&1)^flip)<<perm[v] for v in range(4))
  edge=sum(((mm>>n)&1)<<(perm[2*n]//2) for n in range(2))
  OUT.append((L,sig,edge))
 return min(OUT)

def board(l,sg,mm,CM):
    N=21 if CM is None else 23; ids=range(N);pairs=list(it.combinations(ids,2)); bits=[1<<i for i in ids];E=E0[:]
    for cell,v in enumerate(l):E += [(17+v,8+cell//2),(17+v,11+cell%2),(17+v,v),(17+v,Wof[v][(sg>>v)&1])]
    if mm&1:E.append((17,18))
    if mm&2:E.append((19,20))
    if N==23:
        E.extend([(21,10),(21,0),(21,1),(22,10),(22,2),(22,3)])
        if CM:E.append((21,22))
    A=[0]*N
    for i,j in E:A[i]|=bits[j];A[j]|=bits[i]
    res=[2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count() for i,j in pairs];assert min(res)>=0
    F=[1,-1,1,-1,1,-1,0,0,1,1,-1,0,0,0,0,0,0]+[-int(i in P) for i in range(4)]+[0]*(N-21)
    G=[1,-1,-1,1,0,0,1,-1,0,0,-1,1,1,0,0,0,0]+[-int(i in Q) for i in range(4)]+[0]*(N-21)
    sums=lambda m,K:sum(K[j] for j in ids if m&bits[j])
    rhs=[99-N]+[14-z.bit_count() for z in A]+res+[-2-4*K[i]-sums(A[i],K) for K in (F,G) for i in ids]
    bad=[0]*N
    for u,(i,j) in zip(res,pairs):
        if u==0:bad[j]|=bits[i]
    masks=[0]
    for i in ids:masks += [m|bits[i] for m in masks if not m&bad[i]]
    cards=[]
    for p,q,K,SD,TD in [(8,9,F,(0,2,4),(1,3,5)),(11,12,G,(0,3,6),(1,2,7))]:
        KC=[3*((i==p)+(i==q))-((A[i]>>p)&1)-((A[i]>>q)&1)-K[i] for i in ids]
        data=[]
        for k in (K,KC):
            z=sum(bits[j] for j in ids if k[j]>0)
            high=sum(bits[j] for j in ids if not k[j] and (A[j]&z).bit_count()==2)
            hit=sum(bits[j] for j in ids if k[j]>=0 and A[j]&z)
            data.append((z,high,hit))
        cards.append((bits[p]|bits[q],sum(bits[i] for i in SD),sum(bits[i] for i in TD),data))
    # sparse signed column: two lists of +1/-1 rows for quick exact dot products.
    cols=[];ms=[];pairrow={(i,j):1+N+k for k,(i,j) in enumerate(pairs)}
    offset=1+N+len(pairs)
    for m in masks:
        if (m&15).bit_count()>2 or any((m&a).bit_count()>2-((m>>i)&1) for i,a in enumerate(A)):continue
        vs=[]
        for ac,SD,TD,C in cards:
            active=(m&ac).bit_count();a=(m&SD).bit_count();d=(m&TD).bit_count()
            if max(a,d)>2 or a+d>3 or active>1 or (active and (a+d!=1 or m&bits[10])):break
            if not active and max(a,d)==2 and bool(m&bits[10])!=(a+d==3):break
            v=-active*a
            good=True
            for h,(z,high,hit) in zip((v,-active-v),C):
                deg=(m&z).bit_count()
                if (m&high and h>=0 and deg>0) or (h==0 and deg==2 and m&hit):good=False;break
            if not good:break
            vs.append(v)
        if len(vs)!=2:continue
        ix=[i for i in ids if bits[i]&m]
        pos=[0]+[i+1 for i in ix]+[pairrow[k] for k in it.combinations(ix,2)]
        neg=[offset+n*N+i for n,v in enumerate(vs) if v for i in ix];assert all(v in (0,-1) for v in vs)
        cols.append((pos,neg));ms.append(m)
    return ms,cols,rhs

def integerclose(M,cols,y):
    rows=[[] for r in y];y=list(y)
    off=next((i for i in range(len(y)) if any(i in n for _,n in cols)),len(y))
    # Flip the signed-neighbor rows to nonnegative, even when a row lacks columns.
    N=23;off=1+N+N*(N-1)//2
    for i in range(off,len(y)):y[i]=-y[i]
    for j,(a,b) in enumerate(cols):
        for i in a+b:rows[i].append(j)
    cons={}
    for row,v in zip(rows,y):
        t=tuple(row)
        if t in cons and cons[t]!=v:return True,1
        cons[t]=v
    assert all(v>=0 for v in y)
    if cons.get((),0):return True,1
    Q=[(r,v) for r,v in cons.items() if r]
    lo=[0]*len(M);up=[1 if m.bit_count()>=3 else 2 if m.bit_count()==2 else 14 if m else 76 for m in M]
    nodes=0
    def rec(L,U):
        nonlocal nodes;nodes+=1;assert nodes<1000
        while True:
            cc=False
            for row,v in Q:
                l=sum(L[j] for j in row);u=sum(U[j] for j in row)
                if not l<=v<=u:return True
                for j in row:
                    a,b=L[j],U[j]
                    if a<b:
                        U[j]=min(b,v-l+a);L[j]=max(a,v-u+b)
                        if L[j]>U[j]:return True
                        cc|=(a!=L[j] or b!=U[j])
            if not cc:break
        if L==U:return False
        best=None;idx=None
        for row,v in Q:
            live=[j for j in row if U[j]>L[j]]
            if live:
                k=min(live,key=lambda j:U[j]-L[j]);l=sum(L[j] for j in row);u=sum(U[j] for j in row)
                h=(len(live),min(v-l,u-v),U[k]-L[k])
                if best is None or h<best:best=h;idx=k
        assert idx is not None
        mid=(L[idx]+U[idx])//2;a=L.copy();b=U.copy();b[idx]=mid
        if not rec(a,b):return False
        L[idx]=mid+1;return rec(L,U)
    return rec(lo,up),nodes

def chk(l,s,m,c,z,stats):
    M,D,y=board(l,s,m,c); Y=z.get('F',z.get('Z'));assert len(Y)==len(y)
    dot=sum(a*b for a,b in zip(Y,y));d=[sum(Y[i] for i in a)-sum(Y[i] for i in b) for a,b in D]
    assert min(d)>=0
    if 'F' in z:assert dot<0;stats['direct'+str(c is not None)]+=1;return
    assert dot==0;D0=[col for col,v in zip(D,d) if not v];M0=[m for m,v in zip(M,d) if not v]
    if z['q']=='2':
        bas={}
        for p,n in D0:
            u=sum(1<<i for i in p+n)
            while u and (k:=u.bit_length()-1) in bas:u^=bas[k]
            if u:bas[u.bit_length()-1]=u
        t=sum(1<<i for i,v in enumerate(y) if v%2)
        while t and (k:=t.bit_length()-1) in bas:t^=bas[k]
        assert t;stats['parity']+=1
    else:
        assertion,nodes=integerclose(M0,D0,y);assert assertion
        # Any ordering gives an exhaustive check; counts are not required to be invariant.
        stats['integer']+=1;stats['maxnodes']=max(nodes,stats['maxnodes'])
def main():
    docs={}
    for st in PROOFS:docs.update(json.loads(zlib.decompress(base64.b64decode(st))))
    keys=sorted({iso(l,s,m) for l in layouts for s in range(16) for m in range(4)})
    assert len(layouts)==3 and len(keys)==len(docs)==37
    st=Counter()
    for i,(l,s,m) in enumerate(keys):
        if len(sys.argv)>1 and i%4!=int(sys.argv[1]):continue
        z=docs[','.join(map(str,(*l,s,m)))]
        if 'F' in z:chk(l,s,m,None,z,st)
        else:
            assert set(z['children'])=={'0','1'}
            for k,v in z['children'].items():chk(l,s,m,int(k),v,st)
    print('PASS',dict(st))
if __name__=='__main__':main()

```

Independent exact replay output for the first: 510/−9/0, 510/−9/0, 478/−5/0. For the second: PASS {'integer': 3, 'maxnodes': 7, 'directFalse': 32, 'parity': 6, 'directTrue': 1}. No floating solver is needed.

# A 45-field alternating square lies in two triangular prisms

Only the low-angle alternative is assumed: orient all true 020 fields through a fixed physical alternating square Q consistently and suppose all their pairwise signed scalar products are at most 6. Both shores of each field must be independent (in particular, under no 228). At a corner p of Q, each field takes two of the ten private neighbors: its other two signed neighbors are already on Q, and the two triangle caps on the Q edges incident with p must be zero. Each private neighbor u occurs in at most nine fields, by the earlier five-site sum-of-squares bound. Hence 45 fields would saturate all ten slots at each corner.

Let the vertices of Q in cycle order be (p,x,q,y), with p,q positive. The private negative seat u at p is not adjacent to x,y or q. The two opposite caps of interest are the unique common neighbors of q,x and of q,y. Neither is another Q site, nor can either meet p: p and q already have x and y as their two common neighbors. Both caps are zero on every field. If u sees t≥1 of these caps, then its occupancy is at most 8 when t=1, and at most 6 when t=2.

**Short exact check.** Assume respectively m=9 or m=7 such fields and sum them to T. The fixed 5+t sites have values m(1,−1,1,−1,−1,0,…). Their induced graph comprises the square and p−u, together with for each marked cap exactly its edges to q, its square endpoint, and u. If both caps are present, they cannot be adjacent since their link at q matches the first with x and the second with y. At every outside site let S be its known-neighbor set and v=T(site), an integer in [−m,m]. Enforce degree, the unique edge common neighbor and both nonedge common neighbors after subtracting the known contributions, ∑T=0, and AT=−4T. A site seeing a permanently positive vertex has v≤0 and conversely. The portable verifier checks an integer lower bound on v² separately at every allowed (S,v) and then sums the exact row multipliers. For (m,t)=(9,1), 134 states give ||T||²≥618>612; for (7,2), 120 states give ≥394>392. Here the upper is 20m+6m(m−1). These smaller verification certificates discard the other square caps; retaining all of them gives stronger but unnecessary prices.

Finally p and the cap of xq have x as one common neighbor. Their other one is either (i) a private neighbor at p, or (ii) the cap of the opposite edge py. It cannot be another square site, and cannot be the px cap since their edges at x lie in distinct pairs in the link. Thus if its opposite cap is not adjacent, some private neighbor at p has occupancy at most eight. The same holds for the yq cap. A 45-field square must therefore have **both pairs of opposite edge caps adjacent**. Each opposite edge pair and its two caps form a triangular prism. In fact none of the 40 private corner-neighbor sites can then meet any of the four caps: the two incident caps are excluded by their corner link, and each far cap has exhausted its two common neighbors with that corner.

This forces no claim that such a doubly completed square, or a 45-field square, is impossible. The short calculation uses only the standard library: `python3 conway99-seven-020-square-45-prisms.py`.

```python
from itertools import combinations
def ck(m,t,u):
 ss=[1,-1,1,-1,-1]+[0]*t; n=len(ss);I=range(n);ps=list(combinations(I,2))
 es={(0,1),(1,2),(2,3),(0,3),(0,4)}|{tuple(sorted((i,5+j))) for j in range(t)for i in [2,[1,3][j],4]}
 A=[{j for j in I if tuple(sorted((i,j)))in es} for i in I]
 rem=[2-(j in A[i])-len(A[i]&A[j]) for i,j in ps]
 def enc(S,v):return [1,v]+sum(([int(i in S),v*(i in S)]for i in I),[])+[int(i in S and j in S)for i,j in ps]
 be=[99-n,-sum(ss)*m]+sum(([14-len(A[i]),m*(-4*ss[i]-sum(ss[j] for j in A[i]))]for i in I),[])+rem
 C=[];c=[]
 for mask in range(1<<n):
  S={j for j in I if mask>>j&1}
  if any(not k and i in S and j in S for k,(i,j)in zip(rem,ps))or any(len(S&a)>2-(i in S)for i,a in enumerate(A)):continue
  for v in range(-m,m+1):
   if any(v*ss[i]>0 for i in S):continue
   C.append(enc(S,v));c.append(v*v)
 dot=lambda a,b:sum(i*j for i,j in zip(a,b,strict=True));assert all(dot(u,row)<=w for row,w in zip(C,c));lo=dot(u,be)+5*m*m;up=20*m+6*m*(m-1);assert lo>up;print('PASS',m,t,len(C),lo,up)
ck(9,1,[0,-1,-2,-2,-2,4,-2,-2,-2,4,-6,6,0,2,4,0,4,8,0,0,0,0,0,4,8,0,-12,-4,-6]); ck(7,2,[0,-1,0,0,-2,4,-2,-2,-2,4,-2,4,0,2,0,2,2,0,2,2,0,0,0,0,0,0,-4,0,0,0,0,0,-4,0,-4,-4,0])

```

# Spectrum bound on doubly completed squares

This rank-free argument applies to every graph with parameters (99,14,1,2), even if there are no marked fields. It bounds the entire physical inventory of squares that could attain 45 in the companion low-angle 020 result.

There are 231 literal triangles. For a triangle T, all 36 of its external neighbors touch exactly one of its vertices: two touches would add a second common neighbor on an edge. They fall into three decks of twelve. Between two decks is a perfect matching, because a site in one deck and the other root are nonadjacent and already have their first common neighbor on T. In one deck there are six edges from the root link matching, each of whose unique triangles meets T. The 212 triangles disjoint from T (231−1−18) meet its three decks in j=0,1,2,3 points, equivalently the number of matching edges to T. Their first two binomial moments are 216 and 36: each external neighbor lies on six disjoint triangles (one of its seven meets T); all 36 cross-deck edges contribute once. Thus if p_T is the number with j=3, the counts are 32−p_T, 144+3p_T, 36−3p_T, p_T. The j=3 pairs are precisely triangular prisms.

Let E=(3I−A+J/9)/7 be the orthogonal projector onto the −4 eigenspace; this follows from A²=12I−A+2J. Put v_T=√7 E 1_T and w_x=√7 E e_x. Their Gram kernel is 3I−A+J/9. The inner products v_T·v_U are 4 for equality, 0 for intersecting triangles counting the four directed cross edges, and 1−j for disjoint triangles. If M=Σ_T v_T^{⊗3}, the elementary tensor dot identity gives ||M||² = Σ_T(60−6p_T). Bare positivity yields Σp_T≤2310.

We can improve it without further structural assumptions. Set X=Σ_x w_x^{⊗3}. The possible v_T·w_x are 4/3 inside T, −2/3 at the 36 near sites and 1/3 at the 60 far sites. Consequently M·X=−308. Since w_x·w_y is 28/9 at x=y, −8/9 on an edge and 1/9 otherwise, ||X||²=18172/9. Cauchy thus gives ||M||²≥2772/59, i.e. Σp_T≤135828/59. Each actual unordered prism counted twice: **at most 1,151 unordered triangular prisms in the whole graph**.

Each prism has exactly three lateral squares and specifies one completed pair of opposite caps for each, with multiplicities interpreted as (lateral square, choice of opposite edge pair). Conversely a square with its two caps on a nominated opposite edge pair adjacent reconstructs the two triangles uniquely. A square with both opposite cap pairs adjacent therefore spends two of these flags. The entire graph has at most floor(3·1151/2)=**1,726 doubly completed squares**.

Under the low-angle alternative of the last rank-38 seven face, every 45-field square has both completed cap pairs, while every square has at most 45 fields. There are 2,079 squares (99·84/4); hence the total 020-square incidences are at most 44·2079+1726 = 93,202. Each minimum 020 line contributes 15, each nonminimum at least 16; with at least 5,922 true unoriented lines, **at least 16·5922−93202 = 1,550 minimum lines** are required. This is not an exclusion of the low-angle case or of the full face.

```python
from fractions import Fraction as F
from math import floor
assert 231-19==212
for p in range(13):
 n=[32-p,144+3*p,36-3*p,p]
 assert sum(n)==212 and sum(j*x for j,x in enumerate(n))==216 and sum(j*(j-1)//2*x for j,x in enumerate(n))==36
 assert 64+sum((1-j)**3*x for j,x in enumerate(n))==60-6*p
mx=231*(3*F(4,3)**3+36*F(-2,3)**3+60*F(1,3)**3)
xx=99*(F(28,9)**3+14*F(-8,9)**3+84*F(1,9)**3)
assert mx==-308 and xx==F(18172,9) and mx**2/xx==F(2772,59)
p=(231*60-mx**2/xx)/6
assert p==F(135828,59)
pr=floor(p/2);q=3*pr//2;it=44*2079+q;mi=16*5922-it
assert (pr,q,it,mi)==(1151,1726,93202,1550)
print('PASS unordered prisms, doubly completed squares, incidence ceiling, minimum 020 floor:',pr,q,it,mi)

```

Independent exact replay: PASS 9 1 134 618 612; PASS 7 2 120 394 392; PASS unordered prisms, doubly completed squares, incidence ceiling, minimum 020 floor: 1151 1726 93202 1550. The global prism bound requires no finite-field rank, while the derived 1550 bound requires the low-angle alternative and previous terminal-palette 5922 count.
