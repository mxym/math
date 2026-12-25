"""Exact Conway rank-38 signed residue/real zonal kernel certificates. No LP solver."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json
from pathlib import Path

def dot(x,y):return sum(a*b for a,b in zip(x,y))
V=[x for x in product(range(7),repeat=6) if dot(x,x)%7==5]
def rels(x):
    y=tuple(-a%7 for a in x)
    return [7 if p==x else 8 if p==y else dot(p,x)%7 for p in V]
i=rels((1,2,0,0,0,0))
C=[Counter(zip(i,rels(V[i.index(k)]))) for k in range(9)]
val=[i.count(k)for k in range(9)]
assert val==[2450,2352,2400,2450,2450,2400,2352,1,1] and len(V)==16856
nums=[
[0,0,-48,(0,-49),(0,49),48,0,1,-1],
[0,49,-50,0,0,-50,49,1,1],
[0,49,50,0,0,-50,-49,1,-1],
[42,-56,-8,42,42,-8,-56,1,1],
[-98,0,48,0,0,48,0,1,1],
[0,-98,50,0,0,-50,98,1,-1],
[0,0,-48,(0,49),(0,-49),48,0,1,-1],
[98,0,48,-98,-98,48,0,1,1],val]
def mul(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scale(x,c):return x[0]*c,x[1]*c
def add(x,y):return x[0]+y[0],x[1]+y[1]
def lin(seq):
 out=(F(0),F(0))
 for p in seq:out=add(out,p)
 return out
PHI=[]
for row in nums:
    p=[scale(x if isinstance(x,tuple) else (x,0),F(1,v))for x,v in zip(row,val)]
    P=[lin(scale(mul(p[i],p[j]),n)for (i,j),n in c.items()) for c in C]
    a=P[7]
    assert a[0]>0 and a[1]==0 and P==[mul(a,x) for x in p] and p[7]==(1,0)
    PHI.append(p)
lo=F(14142135623730950488,10**19);hi=lo+F(1,10**19)
assert lo**2<2<hi**2
def upper(x):return x[0]+x[1]*(hi if x[1]>=0 else lo)
w=(1,1,-1,-1)
def solve(M,v):
 n=len(v); a=[list(row)+[F(y)] for row,y in zip(M,v)]
 for i in range(n):
  assert a[i][i]!=0
  t=a[i][i];a[i]=[x/t for x in a[i]]
  for j in range(n):
   if i!=j:
    t=a[j][i];a[j]=[v-t*z for v,z in zip(a[j],a[i])]
 return [row[-1] for row in a]
def gegen(j,t,dim=16):
 if not j:return F(1)
 u,v=F(1),t
 for k in range(1,j):u,v=v,((2*k+dim-2)*t*v-k*u)/(k+dim-2)
 return v
def oracle(bits):
 E=[(i,2+j) for i,j in product(range(2),repeat=2) if bits[2*i+j]=='1']
 M=[[F(27*(i==j)-9*int((i,j) in E or (j,i) in E)+1,63) for i in range(4)] for j in range(4)]
 R=19-dot(w,solve(M,w))
 L3=72+14*len(E)-sum(sum(i in e for e in E)**2 for i in range(4))
 ds=[]
 for d in range(18,50,2):
  if d==26: continue
  for v in product((-1,0,1),repeat=4):
   c=-sum(v);p=[2*w[i]-3*v[i]+sum(v[j] for j in range(4) if (i,j) in E or (j,i) in E) for i in range(4)]
   n=76-d+21*dot(v,v)-14*sum(v[i]*v[j] for i,j in E)+2*c*c-28*dot(w,v)
   if n<dot(p,p)+abs(11*c+sum(p)) or (c==0 and (0<n<14 or n in (16,26))):break
  else:ds.append(d)
 return R,L3,ds
EXPECTED=[[29,19,2],[116,53,4],[198,89,6],[234,113,7],[357,180,10],[584,287,23]]
bitsall=('0000','0001','0011','0110','0111','1111')
# All 16 cross adjacency graphs reduce under the two swaps of the sides and exchanging sides.
def canonical(m):
 return min(''.join(m[(2*(i^a)+(j^b)) if not t else 2*(j^b)+(i^a)] for i,j in product(range(2),repeat=2)) for a,b,t in product((0,1),repeat=3))
assert set(''.join(canonical(''.join(t))) for t in product('01',repeat=4))==set(bitsall)
dual=json.loads(Path(__file__).with_name('dual.json').read_text())
assert len(dual)==12 and set((a,b) for a,b,_ in dual)==set(product(bitsall,range(2)))
rows=0
for bits,no18,coeff in dual:
 R,L3,ds=oracle(bits); i=bitsall.index(bits); ds=[d for d in ds if not no18 or d!=18]
 cap=2 if bits=='0000' else int(F(14,1)/(14-R))
 assert cap==EXPECTED[i][2] and R<14
 used={(h,k):F(v,10**7) for h,k,v in coeff if h!='fee'}; fee=sum(F(v,10**7) for h,k,v in coeff if h=='fee')
 assert min(used.values())>0 and fee>=0
 for d in ds:
  j=(26-d//2)%7;js=[j]+([7] if j==5 and d>=28 else [])+([8] if j==2 and 76-d>=28 else [])
  for j in js:
   s=lin(scale(PHI[h][j],v*gegen(k,1-F(d,2)/R)) for (h,k),v in used.items())
   assert upper(s)-fee*int(2*d+min(ds)>L3)<=-1
   rows+=1
 tot=1+sum(used.values())+fee
 assert int(tot)==EXPECTED[i][no18]
 print(bits,'no18' if no18 else 'all distances',ds, 'R=',R,'triple<=',L3,'all bins<=',int(tot),'one directed bin<=',cap)
assert oracle('0000')[2]==[18,20,24,28,30]
print('PASS: six physical types, integer station tests, 12 exact joint prices,',rows,'finite/real off-diagonal rows.')
