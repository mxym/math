# At most one cross edge of disjoint primary triangles for opposite-alignment parallel marks

Assume two distinct true121 markings have disjoint primary triangles T=pqr and T′=PQR with negative caps r,R. Their two dark cycles share opposite host edges ab,ed with opposite relative signs. The argument uses only the local 121 shape and the SRG equations, not a rank or the absence of any other type. It does not exclude a pair with zero or one cross edge. See the cited [rank-free six-witness local theorem](https://github.com/mxym/math/blob/858e3c5b43a30b1bde78b431c5cec939b103e317/research/conway-99/progress/2026-12-20-cost21-six-exceptional-dark-witnesses.md).

No vertex can meet two points of a disjoint triangle (lambda=1). Every old active endpoint misses the other active endpoints: it sees no foreign dark, since the four shared darks miss both sets of roots and the two changing sites on the other mark see two shared old darks, so are not in an old active wing. Thus a cross edge must meet a cap, and two cross edges are necessarily p–R, P–r after relabelling. The r- and R-neighborhoods then intersect exactly in p and P by codegree two. Each cap is in an active wing of the other field, so touches exactly one of the other field's changing darks, not a shared dark. Reflect separately to make these contacts x positive in the old marking and X positive in the new. Label the shared sites by their two signs: a(++), b(−−), e(+−), d(−+). The old positives are a,e,x and old dark negatives b,d,y; in the new they are a,d,X vs b,e,Y. A changing site contacts just its two corresponding opposite-color shared darks, and is neutral in both orientations of the other field. A cross edge between changing sites forces each to see three darks of the other marking and therefore to be a passive W adjacent to its cap. Consequently only xX can be an extra edge. A three-shared site would be a same-sign W in both fields (if not in either cycle) and hence hit both caps. None of the changing points sees three shared darks, and p,P already exhaust the common-cap quota, so this cannot occur.

Add to the first fourteen vertices one auxiliary real vertex W: the extra common neighbor of b,d, other than old changing x. In the orientation reflecting the old field, b,d are positive. W is an ordinary zero witness. If passive, its third, opposite-color dark must see the remaining same-color dark y, hence must be a or e (x is antipodal to y); this would give three shared dark neighbors. W thus misses r and the remaining shared darks, and misses p,q by having two dark neighbors. It misses P,Q for the same reason. It misses R because R is an old active neighbor of x: in the reflected old field R is zero, adjacent to a positive primary endpoint. A neutral with two positive neighbors cannot have any nonnegative neighbor meeting the positive shore. The same fact forbids W adjacent to either new changing point, each of which is old-neutral and sees a shared reflected-old positive. W misses x because two different common neighbors of b,d are nonadjacent, and it misses y since no neutral sees three positives. These properties completely determine the induced graph on the 15 sites, except the one bit xX above. Their two original oriented field values are explicitly given in the checker; each foreign cap is negative in the other field because it is active and touches a positive dark.

**Exact finite contradiction.** Let each other site choose its 15-bit neighborhood mask. Discard a mask with three shared dark neighbors, or if it violates any already imposed common-neighbor ceiling (through the known core or through the outside row itself). In each field an active outside site sees just one dark and misses its cap; its value is minus its positive-dark neighbor count. A nonactive outside site's value is zero. No outside site sees over three darks or more than two of either sign; a witness with two same-sign darks is adjacent to its cap exactly when it sees three total. Apply the preceding two-positive equality in both orientations and both fields between this mask and each known core site. The remaining masks are a superset of all physical rows. Attach to each its constant 1, station incidences, unordered pair incidences, and station incidences times the mask's two field values. Their required totals are 99−15, remaining degrees, remaining pair codegrees, and each signed eigenrow residual −2−4f_i−sum of known neighbor values (similarly for the other field). The standalone standard-library program below exhausts both 15-bit models, retaining 358 and 257 masks. One common 23-term integral linear functional takes a nonnegative value on every mask but −1 on the required total. This contradiction does not rely on any numerical LP or integrality of multiplicities.

Independent replay: both exact 15-bit mask generators and the common 23-term integral certificate passed. Save the code block as `verify.py` and execute `python3 verify.py`.

```python
"""No two cross edges between disjoint primary triangles of reversed parallel 121s.
Standalone Python 3, all integer. See companion note for labels and hypotheses."""
from itertools import combinations
K=15
verts=tuple(range(K)); slots=list(combinations(verts,2))
# 0..7: a,b,e,d,x,y,X,Y; 8..13: p,q,r,P,Q,R; 14: same-negative W_bd.
weights={1:2,3:1,4:1,25:-2,28:-2,30:-1,43:-1,51:-1,52:-1,53:-1,59:-1,60:-1,61:-1,121:2,123:1,132:-1,133:-1,134:-2,136:2,139:1,144:-1,145:-1,146:-2}
def bits(m):return [int((m>>i)&1) for i in verts]
def dot(v):return sum(a*v[i] for i,a in weights.items())
def check(M):
 E=[(0,1),(2,3),(1,4),(3,4),(0,5),(2,5),(1,6),(2,6),(0,7),(3,7),
    (8,9),(8,10),(9,10),(11,12),(11,13),(12,13),
    (10,6),(13,4),(8,13),(11,10),(14,1),(14,3)]
 if M:E.append((4,6))
 A=[0]*K
 for i,j in E:A[i]|=1<<j;A[j]|=1<<i
 common=[2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count() for i,j in slots]
 assert min(common)>=0
 forbidden=[(1<<i)|(1<<j) for (i,j),r in zip(slots,common) if not r]
 f=[1,-1,1,-1,1,-1,0,0,1,1,-1,0,0,-1,0]
 g=[1,-1,-1,1,0,0,1,-1,0,0,-1,1,1,-1,0]
 rdf=[];data=[]
 for H,p,q,c,ds,ns in [(f,8,9,10,(0,2,4),(1,3,5)),(g,11,12,13,(0,3,6),(1,2,7))]:
  L=[3*(i in (p,q))-((A[p]>>i)&1)-((A[q]>>i)&1)-H[i] for i in verts]
  sub=[]
  for a in [H,L]:
   pos=sum(1<<i for i in verts if a[i]>0)
   high=sum(1<<i for i in verts if a[i]==0 and (pos&A[i]).bit_count()==2)
   hits=sum(1<<i for i in verts if a[i]>=0 and A[i]&pos)
   sub.append((pos,high,hits))
  data.append((p,q,c,sum(1<<i for i in ds),sum(1<<i for i in ns),sub))
  rdf.extend([-2-4*H[i]-sum(H[j] for j in verts if (A[i]>>j)&1) for i in verts])
 target=[99-K]+[14-u.bit_count() for u in A]+common+rdf
 assert dot(target)==-1
 mn=10**9;num=0
 for m in range(1<<K):
  if (m&15).bit_count()>2 or any((m&s)==s for s in forbidden):continue
  B=bits(m)
  if any((m&A[i]).bit_count()>2-B[i] for i in verts):continue
  fg=[]
  for p,q,c,S,N,sub in data:
   dp=(m&S).bit_count();dn=(m&N).bit_count();ac=B[p]+B[q]
   if dp>2 or dn>2 or dp+dn>3 or ac>1:break
   if ac and (dp+dn!=1 or B[c]):break
   if not ac and (dp==2 or dn==2) and bool(B[c])!=(dp+dn==3):break
   v=-ac*dp;fg.append(v)
   bad=False
   for va,(pos,high,hits) in zip((v,-ac-v),sub):
    dpos=(m&pos).bit_count()
    if (m&high) and va>=0 and dpos:bad=True
    if va==0 and dpos==2 and (m&hits):bad=True
   if bad:break
  else:
   row=[1]+B+[B[i]*B[j] for i,j in slots]+[v*b for v in fg for b in B]
   mn=min(mn,dot(row));num+=1
 assert (num,mn)==((358,0),(257,0))[M]
 print('cross-changing edge',M,'necessary columns',num,'min',mn,'target',dot(target))
if __name__=='__main__':
 check(0);check(1);print('PASS: the two-cross-edge branch cannot occur')

```
