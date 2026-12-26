"""Exact audit of the fixed 359 Conway matrices; Python 3 + SymPy, no numerical solver."""
from hashlib import sha256
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt,ceil,floor
from pathlib import Path
import sys
from sympy import Matrix,eye,zeros,factorint
from sympy.matrices.normalforms import hermite_normal_form

def start(s):
 A=zeros(9,9);A[0,0]=99;k=0
 for i in range(1,9):
  A[0,i]=A[i,0]=-11;A[i,i]=23
  for j in range(1,i):A[i,j]=A[j,i]=7*int(s[k])-5;k+=1
 R=zeros(9,8);R[0,0]=1;R[1,0]=9
 for i in range(1,8):R[1,i]=-1;R[i+1,i]=1
 Q=R.T*A*R;I=Q.rref()[1];H=hermite_normal_form(Q.extract(I,range(8)))
 P=R.extract(range(9),I)*Q.extract(I,I).inv()*H
 G=P.T*A*P/7; b=A.row(1)*P/7
 assert all(x.q==1 for x in list(G)+list(b)) and all(G[i,i]%2==0 for i in range(G.rows))
 return G,b

def over(G,b):
 n=G.rows;det=G.det()
 for p,k in factorint(det).items():
  if k<2:continue
  p=int(p);M=[[int(x)%p for x in row]for row in G.col_join(b).tolist()];I=[];h=0
  for i in range(n):
   j=next((j for j in range(h,len(M))if M[j][i]),None)
   if j is None:continue
   I.append(i);M[h],M[j]=M[j],M[h];iv=pow(M[h][i],-1,p);M[h]=[x*iv%p for x in M[h]]
   for j in range(len(M)):
    if j!=h:M[j]=[(x-M[j][i]*y)%p for x,y in zip(M[j],M[h])]
   h+=1
  fr=[j for j in range(n)if j not in I]
  for fv in product(range(p),repeat=len(fr)):
   if not any(fv)or next(x for x in fv if x)!=1:continue
   w=[0]*n
   for j,c in zip(fr,fv):w[j]=c
   for j,i in enumerate(I):w[i]=-sum(M[j][k]*w[k]for k in fr)%p
   v=Matrix(w)
   if (v.T*G*v)[0]%(2*p*p):continue
   H=hermite_normal_form((p*eye(n)).row_join(v))/p
   assert abs(H.det())*p==1
   yield p,H.T*G*H,b*H

def shells(G,b):
 n=G.rows+1;Q=zeros(n,n);Q[0,0]=23;Q[0,1:]=7*b;Q[1:,0]=7*b.T;Q[1:,1:]=7*G
 assert all(x.q==1 for x in Q)
 Q=[list(map(int,row))for row in Q.tolist()];t=[1]+[0]*(n-1)
 def gs():
  u=[[F(int(i==j))for j in range(n)]for i in range(n)];d=[F(0)]*n
  for i in range(n):
   for j in range(i):u[i][j]=(Q[i][j]-sum(u[i][k]*u[j][k]*d[k]for k in range(j)))/d[j]
   d[i]=F(Q[i][i])-sum(u[i][k]**2*d[k]for k in range(i));assert d[i]>0
  return u,d
 # All changes are unimodular integer column operations. Reduction changes speed only.
 i=1;u,d=gs()
 while i<n:
  for j in range(i-1,-1,-1):
   h=round(u[i][j])
   if not h:continue
   a=Q[i][:];c=Q[j][:];di=a[i]-2*h*a[j]+h*h*c[j]
   for k in range(n):Q[i][k]=Q[k][i]=a[k]-h*c[k]
   Q[i][i]=di;t[i]-=h*t[j]
   for k in range(j+1):u[i][k]-=h*u[j][k]
  if d[i]>=(F(3,4)-u[i][i-1]**2)*d[i-1]:i+=1;continue
  Q[i],Q[i-1]=Q[i-1],Q[i]
  for j in range(n):Q[j][i],Q[j][i-1]=Q[j][i-1],Q[j][i]
  t[i],t[i-1]=t[i-1],t[i];u,d=gs();i=max(1,i-1)
 u,d=gs();v=[0]*n;ct=Counter()
 def count(i,left):
  if i<0:
   norm=42-left;assert norm.denominator==1;ct[sum(x*y for x,y in zip(t,v)),int(norm)]+=1;return
  q=sum((u[j][i]*v[j]for j in range(i+1,n)),F(0));a=q.numerator;c=q.denominator;s=left/d[i]
  rr=isqrt((s.numerator*c*c)//s.denominator)
  for h in range(ceil(F(-rr-a,c)),floor(F(rr-a,c))+1):
   v[i]=h;count(i-1,left-d[i]*(h+q)**2)
 count(n-1,F(42));return ct

def allowed(ct):
 return ct[1,23]==8 and all(n>=11*abs(t) and not(t==0 and n==14 or abs(t)==2 and n==22)for t,n in ct)
def main():
 inp=Path(sys.argv[1]).read_bytes();assert sha256(inp).hexdigest()=='b70f6ea780e00f2f756dee69fdf3f498224990f0cf6795a7660fa07094fbfdad'
 seen=Counter();ranges=[];bad=0;all5=[]
 for s in inp.decode().splitlines():
  G,b=start(s);ct=shells(G,b);assert allowed(ct)
  S=ct[0,28]//2,ct[0,42]//2,ct[2,36],ct[3,39];ranges.append(S);seen[G.rows,S[-1]]+=1
  if G.rows==5:all5.append((s.count('2'),s.count('1'),S))
  for p,H,h in over(G,b):
   assert not allowed(shells(H,h));bad+=1
 assert len(ranges)==359 and bad==837
 assert [min(x[i] for x in ranges) for i in range(4)]==[4,0,1,0]
 assert [max(x[i] for x in ranges) for i in range(4)]==[16,16,15,6]
 assert [sum(v for (r,k),v in seen.items()if k==j) for j in range(7)]==[249,57,21,16,11,2,3]
 assert sorted(all5)==[(14,4,(6,4,5,0)),(16,0,(7,0,6,0)),(17,4,(8,4,3,0)),(24,0,(12,0,1,0))]
 print('PASS 359 saturated graphs; all 837 nontrivial prime-line extensions forbidden. [028,042,236,339] componentwise maxima [16,16,15,6].')
if __name__=='__main__':main()
