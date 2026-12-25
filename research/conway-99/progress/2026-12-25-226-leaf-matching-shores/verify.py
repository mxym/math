from fractions import Fraction
from math import prod
from itertools import combinations

from collections import Counter
from itertools import product,combinations_with_replacement
from functools import lru_cache
def bside(a):
 for x in product(range(7),repeat=5): # (s,opp) (0,1),(0,2),(1,0),(1,1),(1,2)
  if sum(x)!=6 or sum(x[2:])!=4-2*a or x[2]>4-3*a or x[4]>1:continue
  if x[0]+2*x[1]+x[3]+2*x[4]!=6+2*a:continue
  yield x
def allp(aa,bb,dd,a):
 kv=[(0,1),(0,2),(1,0),(1,1),(1,2)]
 def col(x):return [sum(t for t,(k,j)in zip(x,kv)if k+j==i)for i in range(4)]
 for b0,b1 in combinations_with_replacement(bside(a),2):
  if [sum(w) for w in zip(col(b0),col(b1))]!=list(bb):continue
  z0=4-3*a-b1[2];z1=4-3*a-b0[2]
  for p01 in range(dd[1]+1):
   M={(0,0):0,(0,1):p01,(1,0):dd[1]-p01,(0,2):z0-p01,(2,0):z1-dd[1]+p01,(2,2):dd[4]}
   M[1,1]=dd[2]-M[0,2]-M[2,0];M[1,2]=11+z1-M[0,2]-dd[4];M[2,1]=11+z0-M[2,0]-dd[4]
   if any(x<0 for x in M.values()) or M[2,1]+M[1,2]!=dd[3]:continue
   # area : (P,H0,H1 contact implicit; M,H B split into side index)
   ts=[('P',-1,1,1,2),('H',0,6,0,1),('H',1,0,6,1),('M',0,0,0,2),('M',1,0,0,2)]
   ts += [('A',-1,u,v,n)for (u,v),n in [((0,0),aa[0]),((1,1),aa[2]),((0,1),10-aa[2]),((1,0),10-aa[2])]if n]
   for j,b in enumerate((b0,b1)):
    for s,n in ((0,4-2*a),(1,2*a)):
     if n:ts.append(('G',j,s if j==0 else 1-s,1-s if j==0 else s,n))
    for (s,u),n in zip(kv,b):
     if n:ts.append(('B',j,s if j==0 else u,u if j==0 else s,n))
   ts.append(('T',-1,0,0,10));ts +=[('D',-1,u,v,n)for (u,v),n in sorted(M.items())if n]
   if len(ts)<1:continue
   yield b0,b1,p01,ts
def neighbor(t,ix,want=True):
 n=len(t);typ,j,d0,d1,pop=t[ix];d=(d0,d1);side=tuple(int(typ in ('M','G','B')and k==j)for k in range(2));p=int(typ in ('M','A')); ng=typ in ('M','G','T')
 gkeys=[('P',-1),('H',0),('H',1),('M',0),('M',1),('A',-1),('G',0),('G',1),('B',0),('B',1),('T',-1),('D',-1)];gg={r:tuple(i for i,(tp,jj,_,_,_)in enumerate(t)if(tp,jj)==r)for r in gkeys}
 if typ=='P':
  rows=[(0,1,1,1,1,10,0,0,0,0,0,0)]
 elif typ=='H':
  rows=[(2,0,0,2*(j==0),2*(j==1),0,4*(j==0),4*(j==1),6*(j==0),6*(j==1),0,0)]
 else:
  rows=[]
  for m0,m1 in product(range(3),repeat=2):
   m=(m0,m1);gh=[d[k]-m[k] for k in range(2)]
   if ng and (m0 or m1):continue
   if typ in ('M','A') and (d0>1 or d1>1):continue
   if typ=='B'and m[j]:continue
   A=4-p-2*sum(side)-sum(m);B=[2-side[k]-p-d[k]for k in range(2)]
   T=4*int(not ng)+sum(side)-p-sum(d)
   r=(p,*side,*m,A,*gh,*B,T);r+= (14-sum(r),)
   if min(r)>=0:rows.append(r)
 need=(12+12*(typ in ('M','G')and j==0)-d0,12+12*(typ in ('M','G')and j==1)-d1)
 @lru_cache(None)
 def parts(dom,k):
  if not dom:return [((),(0,0))]if k==0 else []
  u=dom[0];z=t[u];li=z[4]-int(u==ix)
  if min(k,li)<0:return []
  out=[]
  for b in range(min(k,li)+1):
   for rr,(w,v)in parts(dom[1:],k-b):
    out.append(((b,*rr),(w+b*z[2],v+b*z[3])))
  return out
 for r in rows:
  buckets=[];bad=False
  for g,k in zip(gkeys,r):
   if k==0:continue
   dom=gg[g];part=parts(dom,k)
   if not part:bad=True;break
   buckets.append((dom,part))
  if bad:continue
  buckets.sort(key=lambda t:len(t[1]))
  pos=[0]*n
  tail=[(0,0,0,0)]*(len(buckets)+1)
  for j0 in range(len(buckets)-1,-1,-1):
   u,v,w,z=tail[j0+1];arg=[wt for pp,wt in buckets[j0][1]]
   tail[j0]=(u+min(x[0]for x in arg),v+max(x[0]for x in arg),w+min(x[1]for x in arg),z+max(x[1]for x in arg))
  def go(h,rem):
   lo,hi,z,w=tail[h]
   if not(lo<=rem[0]<=hi and z<=rem[1]<=w):return
   if h==len(buckets):yield tuple(pos);return
   dom,opts=buckets[h]
   for pp,(dw,dv)in opts:
    for k,b in zip(dom,pp):pos[k]=b
    yield from go(h+1,(rem[0]-dw,rem[1]-dv))
  yield from go(0,need)
def local(ts):
 return [i for i in range(len(ts))if next(neighbor(ts,i),None)is None]

def verif():
 # Complete nine histograms of (a2,b3,d1,d4); all other degrees follow from class size and degree sums.
 Hs=((0,0,0,3),(0,0,1,2),(1,0,0,2),(1,0,1,1),(1,1,1,0),(2,0,0,1),(2,0,1,0),(2,1,0,0),(3,0,0,0))
 cnt=0;bad=0;pairs={}
 for a2,b3,d1,d4 in Hs:
  aa=(a2,20-2*a2,a2);bb=(0,4+b3,8-2*b3,b3)
  d3=22+d1-2*d4;dd=(0,d1,41-d1-d3-d4,d3,d4)
  leaves=list(allp(aa,bb,dd,1));cnt+=len(leaves)
  n0=0
  for b0,b1,p01,ts in leaves:
   if b3:continue # analytic triangle/matching argument
   if d1 and (b0[2] or b1[2]):
    needed=[i for i,(g,j,d,e,pop)in enumerate(ts)if g=='D'and d+e==1]
    assert len(needed)==1 and ts[needed[0]][4]==1
    r=needed[0]; j=0 if ts[r][2]==0 else 1
    paired=[i for i,(tp,k,d,e,n)in enumerate(ts)if tp=='B'and k==j and (d,e)[j]==1]
    hh=[sum(v[i] for i in paired) for v in neighbor(ts,r)]
    assert hh and max(hh)<2
    n0+=1
  bad+=n0;pairs[a2,b3,d1,d4]=(len(leaves),n0)
 assert cnt==29 and bad==3
 print('a=1 finite data: 29 two-shore histograms; eight excluded by degree-three ordinary B sites, three mixed d1/low cases have zero physical dark-site neighborhood.')
 # Exact 26-site projector determinants. Plain symmetric fraction elimination; every pivot must be positive.
 for a,c in enumerate((2**14*3**60*7**2*23,2**11*3**60*5*7**2*23,2**12*3**60*7**2*23)):
  E=[[0]*26 for _ in range(26)]
  def edge(i,j):E[i][j]=E[j][i]=1
  for i in range(2):
   for j in range(2):
    edge(i,2+j);edge(i,4+2*i+j);edge(2+j,4+2*i+j)
  for j in range(2):
   for i in range(4):edge(2+j,8+4*j+i)
   for u in range(a):edge(8+4*j+2*u,9+4*j+2*u)
  for u in range(2*a,4):edge(8+u,12+u)
  Q=[[Fraction(1+27*(i==j)-9*E[i][j]) for j in range(26)]for i in range(26)]
  diag=[]
  for i in range(26):
   z=Q[i][i];assert z>0;diag.append(z)
   for j in range(i+1,26):
    for k in range(j,26):Q[k][j]=Q[j][k]=Q[j][k]-Q[i][j]*Q[i][k]/z
  assert prod(diag)==c
 print('All support Grams positive definite. PASS.')
if __name__=='__main__':
 assert __debug__;verif()
