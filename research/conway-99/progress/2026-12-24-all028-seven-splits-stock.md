# Seven-split ceiling on all 028 lines; native and nonnative mixed stock

Zhang, Yongxian. Assume rank 38 and \(G_{016}=G_{026}=0\), with no restriction on 337. Every **actual unoriented** norm-28 axis (a sign is fixed when naming decompositions) admits at most seven unordered decompositions as a sum of two true 018s. For native axes this gives at most 21 actual mixed boxes; for nonnative axes the [finite angular spectrum](../2026-12-24-rank38-028-private-splits/README.md) gives at most **15** for at most seven splits, and at most 12 for at most six. The already-proved marked-Fano nonadjacent double case has at most six.

Consequently, for the **same actual boxes and doubled-station totals** as before,
\[
\begin{split}
T_0&\le(21/2)C_{028}, &D_0&\le126(C_{123}-99),\\
T_1&\le(15/2)(G_{028}-C_{028})-(63/2)G_{014},
&D_1&\le90(G_{123}-C_{123})-378G_{014}.
\end{split}
\]
These are supply bounds on the whole indicated face, not its exclusion.

## Unit axes, including the nonnative ones

The [native seven-split proof](https://github.com/mxym/math/commit/4f4bf5bb555ccd176158245655339577989f641e) only used native membership to discard *certain private four-site graphs* when the ownership translation has cost 14. Retain them all. With eight splits and no wedges the full pair-of-height-moments census has exactly the same six lower bounds for total private edges, **18,20,23,25,28,30** for \(e=0,\ldots,5\). The script below independently checks these six values using every bipartite four-site shape with degree and pair caps, not using original-014 absence. If there is a wedge then \(e\ge2\), and no removed pattern ever has cost 14: with \(p\) sites of the first private sign, \(\ell\le p(4-p)\), and \(70+14(e-\ell)-7|2p-4|>14\) even at \(e=1\). Hence the same 14 wedged eight-split profiles, and the [378-column, 866-case matching-shore proof](https://github.com/mxym/math/commit/4f4bf5bb555ccd176158245655339577989f641e), apply without a native prerequisite. The geometric shore-shape bounds and ownership/Gram/height identities concern the real signed-unit field and its genuine 018s, not the choice of residue. No assumption that all 014s are absent has been added.

## Nonunit axes and the double neighborhoods

By [the complete physical classification](https://github.com/mxym/math/commit/4fcf55ef73cd6fa732e84f6f970c8a6ab3c35529), a splittable nonunit ordinary axis has either one positive double \(p\) (choose the sign), or two adjacent opposite doubles \(p,q\). The only other case is the previously considered nonnative marked Fano with nonadjacent doubles, which already admits at most six. In the ordinary cases the positive singleton shore consists of a subset of the negatives of a true 123, so its number \(e\) of internal edges is at most two. This uses the true 123 description, valid in either residue class.

Suppose there are eight splits and let \(j=1,2\) be the number of doubles. There are \(28-4j\) singleton sites and \(4+j\) disjoint private zero sites per split. The positive/negative singleton shore sizes are \(11,13\) for \(j=1\) and \(10,10\) for \(j=2\). Mark in each shore those singletons adjacent to the opposite double. At \(j=1\) only the negative shore is marked, at eight sites; at \(j=2\) both shores are marked at six sites. A same-sign double cannot neighbor a singleton of its own sign and no double can neighbor a private site: that site belongs to both summands with opposite signs, while a double is common to both with the same sign. Every split has balanced ownership signs on each marked set, since the two summands need four opposite neighbors of the double (including the other common double if present).

Write \(d_N,d_P\) for the respective sums of **internal singleton degrees** over marked stations in their shores. At \(j=1\), \(p\) has a set of six reserved zero neighbors. Let the height \(k_z\) of a zero be its weighted neighbor count on either sign. Sum the two common neighbors of \(p\) and each of its eleven positive singletons. The eight marked negative sites account for \(16+d_N\), since each sees \(4+d-2\) positive singletons. The six reserved zeros contribute \(\sum(k_z-2)\). Hence their heights sum to \(18-d_N\).

At \(j=2\), \(p\) and \(q\) are adjacent, so their unique common neighbor must be zero. There are seven reserved zeros on each side, with precisely this one overlap. The ten positive singletons have twenty common-neighbor incidences with \(p\); \(q\) accounts for six, the six marked negatives for \(12+d_N\). Thus the seven heights sum to \(16-d_N\); the opposite side analogously gives \(16-d_P\). A reserved height is at least two. The script enumerates the common height once and six remaining heights on each side. In both cases neither reserved zeros nor unknown leftover zeros are treated as private.

With \(M=14-j,\ g=e+4[\,j=1\,]\), the negative shore has \(g\) internal edges. By the [private height identities](../2026-12-24-rank38-028-private-splits/README.md), the \(71+3j\) zeros have height sum \(10M-2(e+g)\) and second binomial sum \(M(M-7)+12-16[\,j=2\,]-e-8g-V\), where \(V\) is the total number of same-shore wedges. The height cap is \(\lfloor2M/5\rfloor\). A private station has height \(4-\deg_{\rm private}\); its private graph is bipartite with all pair codegrees at most two. Enumerate the eight private graphs by their two moments, residual zeros, the reserved constraints above, and every possible \(d_P,d_N,V\), retaining the minimum \(L=\sum\ell_i\) of true private edges in each profile. The only surviving edge-count regimes are \(j=1,e=0,V\le2\) or \(j=2,e=0,1,V=0\). In particular all shore graphs are unions of paths on at most four vertices: the shore is bipartite by alternation of any ownership row, degree three costs three wedges and a four-cycle costs four. A run of three marked sites along a path is impossible because neighbors of the same double induce a matching. The checker enumerates all remaining *marked* path components up to path reversal and component permutation.

## The final real energy price

Let \(a_i\) be the ownership signs on all singleton sites. Each real row is balanced (it owns half the singletons); it alternates on each internal path. Distinct row products are \(0,\pm4\) because the private sites are disjoint, and because the half-differences of real 018 decompositions have products \(0,\pm1\). For their two row Grams \(P,Q\), the full cross-site squared dot sum is \(\operatorname{tr}(PQ)\le((28-4j)^2\,8+16\cdot8\cdot7)/4\). The overall cross-site dot sum is nonpositive because the two shore sums in each row are opposite. The cross-site dot sum between any fixed representative vertex and the entire opposite marked set is zero, by the double-neighborhood balance proved above.

To obtain the necessary cross-edge signal, for a singleton with same-shore degree \(d\) let \(b\) be its opposite-double incidence and \(c\) the number of opposite singletons of *different* ownership adjacent to it. Its opposite-singleton degree is \(4+d-2b\). The station needs four opposite signs in its own 018, so the number of its private neighbors is \(c-d+b\). Sum this over the singletons and compare it to \(2(4(4+j)-2\ell_i)\) from the private graph. Writing \(Q_{\rm edge}\) for the number of real opposite-singleton edges and \(s\) for a single row, the resulting signed edge sum equals \(Q_{\rm edge}-8(4+j)+4\ell_i-2(e+g)+\sum b\). Here \((Q_{\rm edge},\sum b)=(44+2e,8)\) or \((28+2e,12)\), hence the eight-row cross-edge sum is respectively at least
\[
 (4-2e)8+4L\quad\hbox{or}\quad(-8-2e)8+4L .
\]

Each oriented component pair has a binary boundary matrix and an even representative dot \(w\in[-8,8]\). Price its signed boundary sum \(w\eta^TM\eta'\). Enforce the true component-pair counts and site degrees \(4+d-2b\), the extra common-neighbor caps (including the common double of any two marked sites on a shore), and the total, marked and square-dot bounds just proved. The number of neighbors in the marked opposite set is at most \(2-b\) at a singleton of the double's own sign: it is nonadjacent to that double, with the other double already covering one common neighbor when \(b=1\). Unmarked-opposite rows are omitted when that double does not exist. Every real coloring yields nonnegative cell multiplicities. The **23 integer price certificates** cover all 18 ordinary one-double, one zero-edge adjacent-double and four one-edge adjacent-double marked profiles. They are nonnegative on all 3,456 local columns in total and every required right-hand side is strictly negative (minimum strict integer margin 80). Reproduce with Python 3, no optimizer or external data.

## Stock normalizations

Let \(J=C_{123}-99,\ E=693\,\mathrm{atom770}\). The native singly/doubly occupied populations are \(6J-2E,E\), so the total doubled visits are at most \(21(6J-2E)+42E=126J\). There are exactly \(C_{028}/2\) unoriented native axes. For nonnative axes put \(J_1=G_{123}-C_{123}-7G_{014}\); the ordinary one-/adjacent-two-double counts obey \(H_1+2H_{2a}=6J_1\), and \(H_{2f}=21G_{014}/2\) counts the nonadjacent Fano class. The latter loses another three boxes from the normal 15. Thus \(T_1\le15(G_{028}-C_{028})/2-3H_{2f}\) and \(D_1\le15(6J_1)+24H_{2f}\), yielding the advertised bounds. The angular caps are per real unrooted axis; they are not per extension and do not count its two signs separately.


## Exact standard-library certificate

```python

from itertools import product,combinations,combinations_with_replacement,permutations
from collections import Counter
from fractions import Fraction as F
def shapes(ns,e,w,near,d):
 # graph path components only; sorted (d0,d1,..) bits indicate near-double votes on each site; paths length1..4
 ALL=[p for n in range(1,5)for p in product(range(2),repeat=n)if p<=p[::-1] and not any(p[i]==p[i+1]==p[i+2]==1 for i in range(n-2))]
 def go(at,z,k,ed,v,ne,de):
  if not k:
   if not(ed or v or ne or de): yield tuple(z)
   return
  for i in range(at,len(ALL)):
   p=ALL[i];l=len(p);u=l-1;t=max(l-2,0);a=sum(p);b=sum((int(j>0)+int(j<l-1))*x for j,x in enumerate(p))
   if l<=k and u<=ed and t<=v and a<=ne and b<=de:yield from go(i,z+[p],k-l,ed-u,v-t,ne-a,de-b)
 return list(go(0,[],ns,e,w,near,d))
def cols(P,N,n,j):
 cs=[Counter(P),Counter(N)];eq={};up={};col=[]
 def etas(p):return [(-1)**i for i in range(len(p))]
 for u in cs[0]:
  for v in cs[1]:
   a,b=len(u),len(v);eq['cells',u,v]=cs[0][u]*cs[1][v]
   for side,gg in enumerate([u,v]):
    for x,near in enumerate(gg):
     eq['deg',side,gg,x]=cs[side][gg]*(4+(x>0)+(x<len(gg)-1)-2*near)
     if (side==0 or j==2):up['nd',side,gg,x]=cs[side][gg]*(2-near) # nonadj p, one common opposite double if near
    for x,y in combinations(range(len(gg)),2):
     up['co',side,gg,x,y]=cs[side][gg]*(2-(y==x+1)-(y==x+2)-gg[x]*gg[y])
    for sign in [-1,1]:
     if (side==0 or j==2):up['null',side,gg,sign]=0
   for mask in range(1<<(a*b)):
    M=[[mask>>(i*b+k)&1 for k in range(b)]for i in range(a)]
    G=[[0]*(a+b)for i in range(a+b)]
    for i in range(a-1):G[i][i+1]=G[i+1][i]=1
    for i in range(b-1):G[a+i][a+i+1]=G[a+i+1][a+i]=1
    for i in range(a):
     for k in range(b):G[i][a+k]=G[a+k][i]=M[i][k]
    if any(sum(x*y for x,y in zip(G[i],G[k]))+(u[i]*u[k] if k<a else v[i-a]*v[k-a] if i>=a else 0)>2-G[i][k]for i,k in combinations(range(a+b),2)):continue
    s=sum((-1)**(i+k)*M[i][k]for i in range(a)for k in range(b))
    for w in range(-n,n+1,2):
     d={('cells',u,v):1,'cost':a*b*w*w,'total':(a%2)*(b%2)*w,'obj':s*w}
     for side,gg,oth,mm in [(0,u,v,M),(1,v,u,list(zip(*M)))]:
      for x in range(len(gg)):
       d['deg',side,gg,x]=sum(mm[x])
       if side==0 or j==2:
        d['nd',side,gg,x]=sum(i*z for i,z in zip(mm[x],oth))
      for x,y in combinations(range(len(gg)),2):d['co',side,gg,x,y]=sum(p*q for p,q in zip(mm[x],mm[y]))
      if side==0 or j==2:
       for sign in [-1,1]:d['null',side,gg,sign]=sign*w*sum(int(o)*(-1)**k for k,o in enumerate(oth))
     col.append(d)
 up['cost']=((28-4*j)**2*n+16*n*(n-1))//4;up['total']=0
 up['target']=0
 for d in col:d['target']=-d['obj']
 return col,eq,up
from itertools import combinations,product
from functools import lru_cache
@lru_cache(None)
def ps(n):
 v=set()
 for p in range(1,n):
  P=list(range(p));N=list(range(p,n));E=[(x,y)for x in P for y in N]
  for s in range(1<<len(E)):
   adj=[set()for _ in range(n)]
   for j,(x,y)in enumerate(E):
    if s>>j&1:adj[x].add(y);adj[y].add(x)
   if any(len(adj[i]&adj[j])>2 for i,j in combinations(range(n),2)):continue
   K=[4-len(a)for a in adj]
   if min(K)<0:continue
   v.add((sum(K),sum(x*(x-1)//2 for x in K)))
 return v
def powset(vals,n,ub):
 S={(0,0)}
 for _ in range(n):S={(a+c,b+d)for a,b in S for c,d in vals if a+c<=ub and b+d<=112}
 return S


def profiles(j,e,n):
 fixed=6 if j==1 else 13;hi=2*(14-j)//5
 t=powset(ps(4+j),n,140);z=powset([(k,k*(k-1)//2)for k in range(hi+1)],71+3*j-(4+j)*n-fixed,140)
 six=powset([(k,k*(k-1)//2)for k in range(2,hi+1)],6,140)
 M=14-j;g=e+4*(j==1);s=10*M-2*(e+g);u=M*(M-7)+12-16*(j==2)-e-8*g
 out={}
 for dp in ([0]if j==1 else range(2*e+1)):
  for dn in range(2*g+1):
   if j==1:f={(a,b)for a,b in six if a==18-dn}
   else:f={(a+c+k,b+d+k*(k-1)//2)for k in range(2,hi+1)for a,b in six if a==16-dp-k for c,d in six if c==16-dn-k}
   B={(a+c,b+d)for a,b in z for c,d in f}
   for v in range(e*(e-1)//2+g*(g-1)//2+1):
    vals=[(4*(4+j)*n-a)//2 for a,b in t if (s-a,u-v-b)in B]
    if vals:out[dp,dn,v]=min(vals)
 return out
def jobs():
 for j in [1,2]:
  for e in range(3):
   g=e+4*(j==1);n=8
   for (dp,dn,V),L in sorted(profiles(j,e,n).items()):
    # n=8 leaves only e=0 single-double or e=0/1 double-double.
    assert (j==1 and e==0 and V<=2) or (j==2 and e in(0,1) and V==0)
    np0=11 if j==1 else 10;nn0=13 if j==1 else 10
    for vp in range(V+1):
     for P in shapes(np0,e,vp,0 if j==1 else 6,dp):
      for N in shapes(nn0,g,V-vp,8 if j==1 else 6,dn):
       col,eq,up=cols(P,N,n,j);up['target']=-(((4 if j==1 else -8)-2*e)*n+4*L)
       yield (j,e,dp,dn,V,L,P,N),list(eq),list(up),[*eq.values(),*up.values()],col
def dot(x,y):return sum(a*b for a,b in zip(x,y))

prices=[[[1,16],[2,8],[4,8],[16,1],[17,2],[18,12]],[[1,16],[2,8],[4,8],[20,1],[21,2],[22,12]],[[0,8],[1,48],[2,-32],[6,-32],[9,4],[12,1],[13,6],[14,16]],[[1,16],[2,8],[4,8],[20,1],[21,2],[22,12]],[[0,8],[1,16],[4,32],[7,32],[9,16],[10,16],[12,4],[16,1],[17,6],[18,16]],[[0,8],[1,-16],[2,32],[4,64],[6,32],[7,64],[9,48],[10,48],[11,40],[13,-8],[16,4],[23,1],[24,6],[25,16]],[[0,8],[1,16],[4,32],[6,16],[7,16],[10,8],[11,40],[13,4],[19,1],[20,6],[21,16]],[[0,4],[1,24],[2,-4],[4,12],[12,-16],[14,16],[16,2],[23,1],[24,4],[25,14]],[[0,8],[1,48],[2,-32],[6,-32],[9,-40],[10,-8],[13,4],[19,1],[20,6],[21,16]],[[0,4],[1,36],[2,-16],[6,-20],[7,-4],[9,-12],[10,-12],[13,-4],[14,-32],[16,2],[23,1],[24,4],[25,14]],[[0,8],[1,32],[2,-16],[4,16],[12,4],[16,1],[17,6],[18,16]],[[0,8],[1,32],[2,-16],[4,16],[6,-16],[7,16],[12,4],[16,1],[17,6],[18,16]],[[0,8],[1,32],[2,-16],[4,16],[8,40],[9,-48],[10,-56],[11,-48],[13,4],[19,1],[20,6],[21,16]],[[0,8],[1,16],[4,32],[7,32],[9,16],[10,16],[12,-8],[13,24],[14,32],[16,4],[23,1],[24,6],[25,16]],[[0,4],[2,12],[4,24],[6,16],[7,16],[10,24],[13,2],[17,24],[19,1],[20,4],[21,12]],[[0,8],[1,32],[2,-16],[4,16],[8,32],[9,-40],[10,-56],[11,-40],[12,8],[14,4],[23,1],[24,6],[25,16]],[[1,24],[6,-8],[7,-8],[9,-16],[12,-16],[23,1],[24,2],[25,12]],[[0,4],[1,8],[2,12],[4,28],[7,16],[8,32],[10,2],[15,1],[16,4],[17,14]],[[0,56],[1,-96],[2,144],[3,24],[4,240],[5,24],[9,16],[12,16],[15,28],[20,7],[21,42],[22,96]],[[1,8],[2,16],[4,16],[6,8],[7,8],[9,8],[16,16],[39,1],[40,2],[41,12]],[[0,16],[1,48],[2,-32],[3,6],[5,24],[6,-24],[7,-24],[8,8],[9,72],[12,32],[13,32],[14,64],[16,48],[18,5],[21,4],[24,4],[32,4],[39,2],[40,12],[41,28]],[[0,16],[1,-32],[2,48],[3,8],[4,72],[5,32],[6,32],[7,64],[8,6],[12,24],[13,-24],[14,-24],[16,48],[18,4],[21,5],[24,4],[32,4],[39,2],[40,12],[41,28]],[[0,24],[1,-24],[2,56],[3,16],[4,80],[5,24],[6,80],[7,80],[8,16],[10,10],[12,24],[18,4],[21,4],[24,7],[39,3],[40,18],[41,44]]]
stats=Counter();total=0;minmargin=10**20
js=list(jobs());assert len(js)==len(prices)
for (ident,eq,up,rhs,cols0),sparse in zip(js,prices):
 keys=eq+up;r=[0]*len(keys)
 for i,u in sparse:r[i]=u
 assert min(r[len(eq):])>=0 and dot(r,rhs)<0
 assert all(sum(r[i]*col.get(keys[i],0) for i,u in sparse)>=0 for col in cols0)
 stats[ident[:2]]+=1;total+=len(cols0);minmargin=min(minmargin,-dot(r,rhs))
assert stats=={(1,0):18,(2,0):1,(2,1):4}
# No native-014 removal is needed even at e=0 for the eight-split unit results.
# ps(4) includes all degree<=4 bipartite four-sets incl. the two prior forbidden shapes.
for e,V,L in [(e,0,t) for e,t in enumerate([18,20,23,25,28,30])]:
 P=powset(ps(4),8,140-4*e);Z=powset([(k,k*(k-1)//2)for k in range(6)],39,140-4*e-8*min(k for k,l in ps(4)))
 assert (128-max(a for a,b in P if (140-4*e-a,98-9*e-V-b) in Z))//2==L
# If a shore is wedged then e>=2, where no private shape ever gives a norm-14 translated field.
for p in range(5):
 for ell in range(p*(4-p)+1):
  for e in range(1,6):
   assert 70+14*(e-ell)-7*abs(2*p-4)>14
print('PASS 23 real nonunit source configurations', sorted(stats.items()),'total columns',total,'smallest integer strict margin',minmargin)

```
