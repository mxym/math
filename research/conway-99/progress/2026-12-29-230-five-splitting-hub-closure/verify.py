from itertools import combinations,product
from math import comb,gcd,lcm
from fractions import Fraction
from collections import Counter
from pathlib import Path
import sys
# Fiber hub: center +++++, 2 sites per single minus i.  Odd vertices on the hub all z=-1.
I=tuple(range(5))
hub=[(1,)*5]+[tuple(1-2*(i==j) for j in I) for i in I for h in range(2)]
def aninv(K):
 n=len(K);A=[[Fraction(x) for x in row]+[Fraction(i==j) for j in range(n)]for i,row in enumerate(K)]
 for i in range(n):
  assert A[i][i]>0
  A[i]=[x/A[i][i]for x in A[i]]
  for j in range(n):
   if i!=j:
    v=A[j][i]
    A[j]=[a-v*b for a,b in zip(A[j],A[i])]
 A=[a[n:]for a in A];d=lcm(*(v.denominator for row in A for v in row))
 return [[int(d*v)for v in row]for row in A],d
K=[[5588*(27*(i==j)+1)-8001*sum(a*b for a,b in zip(x,y))-77*25 for j,y in enumerate(hub)]for i,x in enumerate(hub)]
P=[[44*(i==j)-2 for j in range(11)]for i in range(11)]
def norm(v,model):
 A,d=model
 return sum(x*sum(y*b for y,b in zip(v,a))for x,a in zip(v,A))
maps=(aninv(K),aninv(P))
def quad(z,x,mask):
 v=[5588*(1-9*a)-8001*sum(b*c for b,c in zip(x,h))-77*(-5)*(9*z+4)for a,h in zip(mask,hub)]
 if norm(v,maps[0])>maps[0][1]*(5588*28-8001*sum(b*b for b in x)-77*(9*z+4)**2):return False
 w=[11*a-2 for a in mask]
 return norm(w,maps[1])<=maps[1][1]*42
G=[(3,2,(0,)*5),(7,-2,(0,)*5),(43,0,(0,)*5),(5,0,(2,0,0,0,0)),(5,0,(-2,0,0,0,0)),(20,-1,(-1,)*3+(1,)*2),(5,-1,(-1,)*4+(1,))]
rhs=tuple(n for n,z,x in G)+(14,140,-4,-40,-20,40,-160,20,10,80,5,10,40,60)
def cols():
 counts=Counter();out=set()
 for ti,(n,z,x) in enumerate(G):
  for b in range(2):
   for arm in product(range(3),repeat=5):
    m=(b,)+tuple(e for a in arm for e in((a>=1),(a>=2)))
    if sum(m)>7:continue
    if any(sum(m[j] for j,h in enumerate(hub) if h[i]+s*h[k]==x[i]+s*x[k])>1 for i,k in combinations(I,2) for s in [-1,1] if abs(x[i]+s*x[k])==2):continue # external site in actual 022 shore
    J=[(sum(x)-x[i])//2 for i in I];r=[b+v for v in arm];f=[a+t for a,t in zip(J,r)]
    if any(v not in (-1,0,1,2) or (j==1 and t) for v,j,t in zip(f,J,r)):continue
    if not quad(z,x,m):continue
    a=sum(arm)
    by02=by11=by20=0
    for j,(h,v) in enumerate(zip(hub,m)):
     if not v:continue
     for i,k in combinations(I,2):
      if h[i]*x[i]+h[k]*x[k]!=2:continue
      if j==0:by02+=1
      elif (j-1)//2 in (i,k):by11+=1
      else:by20+=1
    feat=tuple(int(j==ti) for j in range(7))+(b,a,b*z,a*z,b*sum(x),sum(a*v for a,v in zip(arm,x)),sum(a*(sum(x)-v)for a,v in zip(arm,x)),b*a,sum(t==2 for t in arm),sum(arm[i]*arm[j]for i,j in combinations(I,2)),sum(t in (-1,2)for t in f),by02,by11,by20)
    out.add(feat);counts[ti]+=1
 return sorted(out),counts
if __name__=='__main__':
 C,q=cols();print('by physical type',q,'distinct columns',len(C))
 from ast import literal_eval
 v=literal_eval(Path(__file__).with_name('price.txt').read_text())
 assert len(v)==len(rhs) and min(v[-3:])>=0
 p=[sum(a*b for a,b in zip(c,v))for c in C]
 t=sum(a*b for a,b in zip(rhs,v))
 print(len(v),min(p),t);assert min(p)>=0>t
