"""Regenerate the exact six-space frame census and all surviving integral real Grams."""
from pathlib import Path
import sys,itertools,json,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from finite import *
from fractions import Fraction as F
S={0,1,2,3,4,7,-1,-2,-3,-4,-7}
sg=(1,-1);W=list(product(range(7),sg));D=[[inside(i,e,j,f)for j,f in W]for i,e in W]
pairs=list(combinations(range(7),2));places=list(product(pairs,pairs,(-1,1)))
def det(A):
 if not A:return 1
 H=[list(z) for z in A];d=1;sgn=1
 for j in range(len(H)-1):
  i=next((i for i in range(j,len(H))if H[i][j]),None)
  if i is None:return 0
  if i!=j:H[j],H[i]=H[i],H[j];sgn=-sgn
  k=H[j][j]
  for i in range(j+1,len(H)):
   for l in range(j+1,len(H)):H[i][l]=(H[i][l]*k-H[i][j]*H[j][l])//d
  d=k
 return sgn*H[-1][-1]
def ints(M):
 n=len(M);A=[[F(x)for x in y]+[F(j==k)for k in range(n)]for j,y in enumerate(M)]
 for k in range(n):
  d=A[k][k];assert d>0;A[k]=[v/d for v in A[k]]
  for j in range(n):
   if j!=k:A[j]=[x-A[j][k]*y for x,y in zip(A[j],A[k])]
 sc=math.lcm(*(z.denominator for row in A for z in row[n:]));return sc,[[int(sc*z)for z in row[n:]]for row in A]
def dt(v,w):return sum(x*y for x,y in zip(v,w))
def mv(M,v):return tuple(dt(r,v)for r in M)
@lru_cache(None)
def tr(x,y,z):
 return all(n==0 or n>=14 and n not in (16,20,24)for n in [54+2*(e*x+f*y+e*f*z)for e,f in product(sg,repeat=2)])
def orbit_keys():
 P=[]
 for p in permutations(range(7)):
  sign=[1]+[K[0][i]//K[p[0]][p[i]]for i in range(1,7)]
  if all(K[i][j]==sign[i]*sign[j]*K[p[i]][p[j]]for i,j in pairs):P.append(p)
 assert len(P)==12
 orb={e:min(tuple(sorted(p[j]for j in e))for p in P)for e in pairs}
 return [tuple(sorted([orb[e],orb[f]]))for e,f,b in places]
def gen():
 keys=orbit_keys();picked={k:keys.index(k)for k in keys}
 assert len(picked)==10
 sc,inv8=ints([[22]+[0]*7]+[[0]+[2*v for v in r]for r in K]);assert sc==1591744
 zlive=Counter();pre=Counter();post=Counter();out=[]
 # Enumerate all residual five-column frames for each marked class. Known sign permutations, exchange and beta switch carry the other placements.
 for k,idx in sorted(picked.items(),key=lambda q:q[1]):
  (a,b),(c,d),be=places[idx];t=SG(K[a][b]);r=SG(K[c][d]);J=[j for j in range(7)if j not in(c,d)];B=[K[i][a]-t*K[i][b]for i in range(7)]
  sets=[check(a,b,c,d,be,j)[1] for j in J];p=[K[c][j]-r*K[d][j]for j in J]
  def collect(v):
   q=len(v)
   if q==5:yield v;return
   for l,x in sets[q]:
    if all((dot(x,[u[i]for i in P])+p[q]*p[h]*pow(44,-1,7)-K[J[q]][J[h]])%7==0 for h,(u,y)in enumerate(v)):
     yield from collect(v+[(l,x)])
  frames=list(collect([]));pre[idx]=len(frames)
  if frames:zlive[idx]=keys.count(k)
  @lru_cache(None)
  def col(k,l):
   j=J[k];pj=p[k];h=be*(K[c][j]+r*K[d][j]);opts=[]
   for i in range(7):
    cand=(h,)if i==a else(t*h,)if i==b else tuple(w for w in range(-28,29)if (w-2*l[i])%7==0)
    opts.append([w for w in cand if all(n%4==0 and n//4 in S for n in (z*pj+e*B[i]+e*z*w for e,z in product(sg,repeat=2)))])
   rec=[]
   for w in product(*opts):
    X=[[(z*pj+e*B[i]+e*z*w[i])//4 for i,e in W]for z in sg]
    if not all(tr(D[u][v],y[u],y[v])for y in X for u,v in combinations(range(14),2)):continue
    v=(pj,*w);u=mv(inv8,v);m=50*sc-dt(u,v)
    if m>=0:rec.append((w,X,v,u,m))
   return rec
  actual=set()
  for fr in frames:
   menus=[col(i,fr[i][0])for i in range(5)]
   order=sorted(range(5),key=lambda j:len(menus[j]))
   def lift(sel,ma):
    ix=len(sel)
    if ix==5:
     actual.add(tuple(sorted((J[k],Y[0])for k,Y in sel)));return
    k=order[ix]
    for Y in menus[k]:
     w,X,v,u,m=Y;profits=[];ok=True
     for l,(ww,V,s,uu,n)in sel:
      h=2*K[J[k]][J[l]]*sc-dt(u,s);profits.append(h)
      if h*h>m*n or not all(tr(inside(J[k],e,J[l],f),X[i][z],V[j][z])for i,e in enumerate(sg)for j,f in enumerate(sg)for z in range(14)):
       ok=False;break
     if not ok:continue
     h=[q+[v]for q,v in zip(ma,profits)]+[profits+[m]]
     if det(h)<0:continue
     lift(sel+[(k,Y)],h)
   lift([],[])
  post[idx]=len(actual);out.extend([([a,b,c,d,be,[[j,list(w)]for j,w in R]])for R in sorted(actual)])
 assert zlive=={12:144,264:72} and {i:v for i,v in pre.items()if v}=={12:10,264:25}
 assert {i:v for i,v in post.items()if v}=={12:8,264:14}
 print('PASS: 882 marked placements, ten symmetry representatives, 144*10+72*25=3240 finite frames; 8+14 exact surviving real lifts',flush=True)
 return out
if __name__=='__main__':gen()
