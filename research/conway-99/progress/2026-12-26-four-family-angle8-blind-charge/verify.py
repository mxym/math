"""Exact all-column checks, only standard-library arithmetic."""
import sys,json
from pathlib import Path
from collections import Counter
from itertools import combinations
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from invoice import test
N=[1]*8+[5]*4+[52,9,9,1]; U=[1]*4+[-1]*4+[1,0,-1,0]+[0]*4;V=[1]*4+[-1]*4+[0,1,0,-1]+[0]*4;F=[u-v for u,v in zip(U,V)]
def gen(m,e):
 D=[[0]*8 for _ in range(8)]
 for i,j in [(0,k)for k in range(4,8)]+[(k,4)for k in range(4)]+[(k,k+4)for k in range(1,1+m)]:D[i][j]=D[j][i]=1
 nx=D[0]+[0]*4+[0,1,0,1];ny=D[4]+[0]*4+[0,0,1,1]
 rows=[]
 for i in range(16):
  for s in range(256):
   C=[s>>k&1 for k in range(8)];dot=lambda v,w:sum(a*b for a,b in zip(v,w))
   if i<8 and C!=D[i]:continue
   if i>=8 and (C[0]!=nx[i]or C[4]!=ny[i]or any(C[k]+dot(C,D[k])>2 for k in range(8)) or any(C[j] and C[k] and D[j][k]+dot(D[j],D[k])>=2 for j,k in combinations(range(8),2))):continue
   p,n=sum(C[:4]),sum(C[4:])
   for a in ([0]if U[i]>0 else [4]if U[i]<0 else range(4)):
    for b in ([0]if V[i]>0 else [4]if V[i]<0 else range(4)):
     X=[a-p,b-p,a+4*U[i]-n,b+4*V[i]-n]
     if any(not 0<=x<=5-int(i==8+j) for j,x in enumerate(X)):continue
     hp,hn=X[0]+X[3],X[1]+X[2];d=hp if F[i]>0 else hn if F[i]<0 else 0
     if F[i] and (d>e or abs(hp-hn)!=4) or not F[i] and (hp!=hn or hp>4):continue
     k=14-sum(C)-sum(X);w=(14 if i==0 else 2-nx[i])-n;v=(14 if i==4 else 2-ny[i])-p
     for both in range(2-(i==15)):
      x,y=w-both,v-both;zz=k-x-y-both
      if not(0<=x<=9-(i==13) and 0<=y<=9-(i==14) and 0<=zz<=52-(i==12)):continue
      L=C+X+[zz,x,y,both];I=[int(j==i)for j in range(16)];r=I.copy()
      for j in range(16):
       for h in range(j):r.append(I[j]*L[h]-I[h]*L[j])
      for j in range(16):
       for h in range(j,16):r.append(L[j]*L[h]+I[j]*L[h])
      r.extend([int(F[i]==s)*d for s in (1,-1)])
      r.extend([int(U[i]==0 and a==3),int(V[i]==0 and b==3),int(F[i]==0 and hp==0)])
      rows.append(r)
 rhs=N+[0]*120+[2*N[i]*N[j]+(12*N[i]if i==j else 0)for i in range(16)for j in range(i,16)]+[2*e,2*e,1,1,9-5*e]
 return rows,rhs
def main():
 z=json.loads((P/'prices.json').read_text());assert set(z)=={str((m,e,-1))for m in range(3)for e in (0,1)}
 num=0
 for m in range(3):
  for e in (0,1):
   rows,b=gen(m,e);p,claimed=z[str((m,e,-1))]
   assert len(set(i for i,_ in p))==len(p) and all(0<=i<len(b) and type(a)==int and(i<len(b)-3 or a>=0)for i,a in p)
   def val(s):return sum(s[i]*a for i,a in p)
   assert val(b)==claimed<0 and all(len(r)==len(b)and val(r)>=0 for r in rows);num+=len(rows)
   print('m/e',m,e,len(rows),'columns, strict RHS',claimed)
 a=test(0);b=test(1)
 assert [v[1]for v in a]==[1,3,4,5,6,7,8,9] and [v[1]for v in b]==[1,2,2]
 assert [v[2][0]for v in a]==[2,6,8,10,13,16,19,20] and [v[2][0]for v in b]==[2,4,4]
 print('PASS',num,'irrelevant-truncation-free signed columns; blind edges <=9/2, double-slot per 020 <=20/4')
if __name__=='__main__':main()
