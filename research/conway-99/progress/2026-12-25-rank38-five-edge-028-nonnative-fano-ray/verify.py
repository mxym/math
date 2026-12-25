from fractions import Fraction
from itertools import combinations,product
from pathlib import Path
from collections import Counter
import json,graphs as G
from exact import det
def geometry(R):
 e=lambda i,j:R[G.idx[tuple(sorted((i,j)))]] if i!=j else 0
 if any(sorted((e(i,j),e(i,k),e(j,k)))==[7,8,10]for i,j,k in combinations(range(5),3)):return 0
 if any(e(i,j)==e(k,l)==10 and all(e(a,b)==8 for a in(i,j)for b in(k,l))for (i,j),(k,l)in combinations(G.P,2)if len({i,j,k,l})==4):return 0
 def principal(A,k):return [det([[A[i][j]for j in p]for i in p])for p in combinations(range(5),k)]
 H=[[4402-587*e(i,j)for j in range(5)]for i in range(5)]
 if any(min(principal(H,k))<0 for k in range(1,6)):return 1
 V=[[5-e(i,j)for j in range(5)]for i in range(5)]
 if det(V)%7 or {d%7 for d in principal(V,4)}&{1,2,4}:return 2
 return 3
def raw():
 return [r for r in G.grams()[0] if geometry(r)==3]
def enter():
 return [(j,n0,n4) for j in(0,1) for n4 in range(2) for n0 in range(5-3*n4)if (j,n0,n4)!=(0,0,0)]
def rows(case,R):
 j,n0,n4=case;r=R[j];assert all(t<=11 for t in r);n3=4-n0-3*n4;nt=[n0,22-2*n0+n3+2*n4,0,n3,n4];nt[2]=71-sum(nt);cols=[]
 for t,s,u in product(range(5),repeat=3):
  if max(s,u)>t or not nt[t]:continue
  for sign,mask in product((-1,1),range(32)):
   if sign<0 and not mask:continue
   c=[sign*int(mask>>i&1)for i in range(5)];x=[k+t-2 for k in c]
   if max(x)>1 or min(x)<-1 or (max(c)>0 and s+u):continue
   col=[int(t==a)for a in range(5)]+[s,u,t*s,t*u,s*u]
   for v,w in zip(c,x):col.extend((int(v==1),int(v==-1),int(w==1),int(w==-1),s*(v==-1),u*(v==-1)))
   for i,k in G.P:col.extend((c[i]*c[k],x[i]*x[k]))
   cols.append(col+[s*s,u*u,int(x[0]==x[1]==1)])
 rhs=nt+[40,40,80,80,32]+[8,5,2,21,8,8]*5+sum(([13-t,23-t]for t in r),[])+[52,52,1]
 return cols,rhs
def check():
 allR=G.grams()[0];g=Counter(geometry(r)for r in allR);assert len(allR)==854 and g=={0:602,1:115,2:129,3:8};R=raw();elim=[]
 for r in R:
  M=lambda i,k:r[G.idx[tuple(sorted((i,k)))]] if i!=k else 0
  short=any(2*(sum(M(a,b) for a in(i,j)for b in(k,l))-M(i,j)-M(k,l))in(18,24)for (i,j),(k,l)in combinations(G.P,2)if len({i,j,k,l})==4)
  multi=any(M(i,j)==14 and sum(M(i,k)==M(j,k)==8 for k in range(5))>=3 for i,j in G.P)
  elim.append((short,multi))
 assert [i for i,v in enumerate(elim) if v==(False,False)]==[0,1]
 assert set(i for i,v in enumerate(elim)if v[0])=={2,3,4,6,7}
 assert elim[5][1]
 p=json.loads(Path(__file__).with_name('prices.json').read_text());assert len(p)==len(enter())==13;count=0
 for k,y in zip(enter(),p):
  arr,b=rows(k,R);assert len(y)==len(b)==63 and min(y[-3:])>=0 and all(type(i)is int for i in y)
  assert sum(v*q for v,q in zip(y,b))<0 and all(sum(v*q for v,q in zip(y,z))>=0 for z in arr);count+=len(arr)
 r=R[0];assert r==(8,8,10,10,10,10,10,10,10,7)
 A=[[5-(r[G.idx[tuple(sorted((i,j)))]]if i!=j else 0)for j in range(5)]for i in range(5)]
 assert all((A[i][3]-A[i][4])%7==0 for i in range(5)) and det([row[:4]for row in A[:4]])%7==5
 print('PASS: 854 angular boards; 252 after short obstructions, 137 after real PSD, 8 in the nonnative quotient; 5 forbidden short fields, 1 repeated 028 splitting, 13 strict station prices/',count,'columns. Unique remaining five-record angle table, n0=n4=0, requires the actual Fano residue ray.')
if __name__=='__main__':check()
