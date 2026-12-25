"""Exact integer cuts for physical co-positive 337 three-midpoints. No LP or external dependencies."""
from itertools import product,combinations,permutations,combinations_with_replacement
from math import comb
from pathlib import Path
import json
BASE=Path(__file__).resolve().parent
Z=list(product((-1,1),repeat=3));Y=[[j for j in range(8)if (i^j).bit_count()==2]for i in range(8)]
H=[a*b*c for a,b,c in Z];K=range(11);Q=list(combinations(K,2));T=list(combinations_with_replacement(K,2))
def canonical(n):
 return min(tuple(n[Z.index(tuple(s[i]*z[p[i]] for i in range(3)))]for z in Z) for p in permutations(range(3))for s in Z)
def domains(w):
 out=set()
 for mom in product((-2,2) if w==21 else (0,),repeat=3):
  for u in range(-2*w,2*w+1):
   nums=[2*w+sum(a*z[i]*z[j]for a,(i,j)in zip(mom,combinations(range(3),2)))+u*h for z,h in zip(Z,H)]
   if min(nums)>=0 and not any(x%8 for x in nums):out.add(canonical([x//8 for x in nums]))
 return out
def exterior(n):
 for a in product(*(range(min(i,7)+1)for i in n[:4])):
  h=sum(a)
  if h>7:continue
  U=a[0]+a[1]-a[2]-a[3];V=a[0]-a[1]+a[2]-a[3]
  for b0 in range(h+1):
   if (h-U)%2 or (h-V)%2:continue
   b1=(h-U)//2-b0;b2=(h-V)//2-b0
   s=a+(b0,b1,b2,h-b0-b1-b2)
   if all(0<=v<=p for v,p in zip(s,n)):yield s
def stations(w,n):
 N=n+(2,35-w,62-w)
 def ok(i,d):return all(0<=q<=m-(j==i)for j,(q,m)in enumerate(zip(d,N)))
 for i in range(8):
  for r,p in product(range(4),range(2)):
   v=[0]*8;v[7-i]=4-r
   for j in Y[i]:v[j]=r
   d=tuple(v)+(p,p+2-r,8-r-2*p)
   if ok(i,d):yield i,d,r
 for s in exterior(n):
  k=sum(s)//2
  for i in (8,9,10):
   for p in ((0,)if i==8 else (range(3)if i==9 else range(2))):
    d=s+((0,10-k,4-k)if i==8 else((p,2+p-k,12-2*p-k)if i==9 else(p,6+p-k,8-2*p-k)))
    if ok(i,d):yield i,d,0
def fp(i,d,r,last):
 f=[int(j==i)for j in K]+[(d[b]if i==a else -d[a]if i==b else 0)for a,b in Q]+[d[a]*(d[b]-(a==b))+(d[b]if i==a else 0)for a,b in T]
 return f+([r if i==0 else 0]if last else [])
def check_layer(w):
 data=json.loads((BASE/f'r11diagexact{w}.json').read_text());assert {tuple(n)for n,_,_ in data}==domains(w)
 got={};count=0
 for nn,v,cd in data:
  n=tuple(nn);N=n+(2,35-w,62-w)
  rhs=list(N)+[0]*len(Q)+[2*N[a]*(N[b]-(a==b))for a,b in T]
  if v:
   lo,hi=v
   keys=(set([str(lo-1)])if lo>0 else set())|({str(hi+1)}if hi<3*n[0]else set())
   assert set(cd)==keys;got[n]=v
  else:assert set(cd)=={'all'}
  for tt,dual in cd.items():
   ext=(tt!='all');BB=rhs+([int(tt)]if ext else []);assert len(BB)==len(dual)
   if ext:assert dual[-1]>0 if int(tt)<lo else dual[-1]<0
   sparse=[(i,x)for i,x in enumerate(dual)if x]
   assert sum(BB[i]*x for i,x in sparse)<0
   for i,d,r in stations(w,n):
    c=fp(i,d,r,ext);assert sum(c[j]*x for j,x in sparse)>=0
   count+=1
 print('w',w,'initial',len(data),'dual cuts',count,'projected intervals',got)
 return got
def vdot(x,y):return sum(a*b for a,b in zip(x,y))
def mark(n,t0,A,c,g,b,patch=0,npatch=0,rpatch=0,label=1):
 w=sum(n)//2;t=[t0 if h<0 else t0-4*(n[0]-n[7])for h in H]
 E=[[t[i]if j in Y[i]else 4*n[i]-t[i] if j==7-i else 0 for j in range(8)]for i in range(8)]
 assert all(E[i][j]==E[j][i]for i in range(8)for j in range(8))
 k=(A[0]*H[0])%4;assert all((a-k*h)%4==0 for a,h in zip(A,H)) and all((b-k)%2==0 for b in c) and (g-sum(c)+k)%4==0
 x=vdot(A,n);q=(x+6*g)//4;assert 4*q==x+6*g
 # Numerator square of 4v (before b and patches).
 N=2*x*x+21*sum(n[i]*A[i]**2 for i in range(8))-7*sum(E[i][j]*A[i]*A[j]for i in range(8)for j in range(8))
 CZ=[vdot(c,z)for z in Z]
 N+=sum(n[i]*(14*A[i]*CZ[i]+CZ[i]**2)for i in range(8))+10*g*x+(148-2*w)*g*g
 assert N%16==0;N//=16
 if npatch:
  i=label;val=npatch*(3*A[i]-4*A[7-i]+CZ[i]-g)+rpatch*(A[7-i]-sum(A[j]for j in Y[i]))
  assert val%4==0
  # npatch vertices of one bin: independent by the signed short leg shores.
  N+=2*npatch*npatch+21*npatch+patch*(14*(val//4)+4*q*npatch)
  q+=patch*npatch
 return q-9*b,N+99*b*b-22*q*b
def finalcuts():
 R20,R21,R22=[check_layer(w) for w in(20,21,22)]
 assert sorted(R20.values())==[[1,1],[4,6]] and sorted(R21.values())==[[1,1],[3,5],[4,7]] and sorted(R22.values())==[[0,0],[2,5]]
 R20={n:{t for t in range(lo,hi+1) if t!=1 and 4*n[0]-t<=15} for n,(lo,hi)in R20.items()}
 R21={n:{t for t in range(lo,hi+1)if t!=1}for n,(lo,hi)in R21.items()}
 n=tuple([4,6,6,5,6,5,5,5]);assert 5 in R21[n]
 assert mark(n,5,[1,3,3,1,3,1,1,3],[-1,-1,-1],2,3,-1,1,0)==(-3,31)
 assert mark(n,5,[1,-1,3,1,3,1,1,3],[-1,-1,3],2,2,1,1,3)==(2,30)
 assert mark(n,5,[1,3,3,1,3,1,1,3],[-1,-1,3],2,2,-1,3,3)==(4,40)
 # Size six/total nine: banning 0 and 3 forces exactly three degree-one sites.
 assert [p for p in combinations_with_replacement((1,2),6)if sum(p)==9]==[(1,1,1,2,2,2)]
 R21[n].remove(5)
 n=(4,7,7,4,7,4,4,7);assert R22[n]==[0,0]
 assert mark(n,0,[-4,-4,0,-4,4,4,4,4],[-24,-4,4],0,1)==(-2,28)
 R22={nt:set(range(lo,hi+1))for nt,(lo,hi)in R22.items()if nt!=n}
 final=[{n:sorted(t)for n,t in row.items()if t}for row in (R20,R21,R22)]
 assert list(map(lambda row:sum(map(len,row.values())),final))==[2,6,4]
 return final
if __name__=='__main__':
 print('necessary residual domain:',finalcuts())
 E=min(70*3,15*14);assert E==210
 dp=[0]
 for n in range(1,E+1):dp.append(max(comb(i,2)+dp[n-i]for i in range(1,min(n,6)+1)))
 assert dp[-1]==525
 print('Fano sources <=210, Fano rectangle total <=525; PASS')
