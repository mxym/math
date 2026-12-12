#!/usr/bin/env python3
"""Exact B32 exclusion for restricted hyperbolic polar rank four (stdlib)."""
from itertools import product
import json
assert __debug__
CERT=json.loads('''{"0":[36864,[[3,768],[4,160],[9,1],[14,576],[19,9],[21,13824],[24,960],[29,6],[31,720],[33,192],[34,88],[39,1],[41,6480],[43,1728],[44,792],[49,9],[51,4320],[52,1152],[54,528],[59,6],[72,221184],[76,36864],[84,221184]]],"1":[36864,[[3,768],[4,160],[9,1],[14,576],[19,9],[21,13824],[24,960],[29,6],[32,768],[34,160],[39,1],[44,576],[49,9],[51,13824],[54,960],[59,6],[61,720],[63,192],[64,88],[69,1],[71,6480],[73,1728],[74,792],[79,9],[81,4320],[82,1152],[84,528],[89,6],[91,720],[92,192],[94,88],[99,1],[101,6480],[102,1728],[104,792],[109,9],[111,4320],[113,1152],[114,528],[119,6],[132,221184],[148,36864],[156,221184]]]}''')
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def rows(ell):
 r,kind,b0=4,'H',0
 assert ell in (0,1)
 B=1<<r;l0=B if kind=='R' else 0;l1=0 if ell==0 else B if ell==1 else 2*B
 d=max(r,l0.bit_length(),l1.bit_length())+1;S=1<<d;hb=S>>1;n=N//S
 def q(x):
  a=sum((x>>i&1)*(x>>(i+1)&1) for i in range(0,r,2))
  if kind=='E':a+=(x>>(r-2)&1)+(x>>(r-1)&1)
  return (a+bool(x&l0)+bool(x&hb)*(b0+bool(x&l1)))%2
 def classify(x):return x//B,(0 if not x&(B-1) else 1+q(x&(B-1)))
 O={z:[i for i in range(S) if classify(i)==z] for z in sorted(set(map(classify,range(S))))}
 G=list(O);rep={k:O[k][0] for k in G}
 T={k:[sum(sg(rep[k],j) for j in O[l]) for l in G] for k in G}
 V=[]
 for k in G:
  x=rep[k]
  for b in (([0,8,-8] if not q(x) else [4,-4,12,-12]) if not (x&hb) else ([6,-2,-10] if not q(x) else [-6,2,10])):
   V.append((k,b))
 J=len(V)+4*len(G);L=len(V);D=len(G)
 zero=[0]*J
 def ind(k,g):return L+g*D+G.index(k)
 m=[];rhs=[]
 def ub(a,b):m.append(a);rhs.append(b)
 def eq(a,b):ub(a,b);ub([-v for v in a],-b)
 for k in G:
  f=rep[k];eq([int(z==k) for z,b in V]+[0]*(4*D),n-int(f==0))
  for power in range(1,5):
   a=[b**power if z==k else 0 for z,b in V]+[0]*(4*D)
   for j,b in zip(G,T[k]):
    if power==1:a[ind(j,0)]=-n*b
    if power==2:a[ind(j,1)]=-2*n*b
    if power==3:a[ind(j,0)]=-94*n*b;a[ind(j,2)]=-6*n*b
    if power==4:a[ind(j,1)]=-368*n*b;a[ind(j,3)]=-24*n*b
   cons=32 if power==2 else 3008 if power==4 else 0
   eq(a,n*cons-(32**power if f==0 else 0))
 for k in G:
  z=rep[k]
  a=zero[:];a[ind(k,0)]=10;a[ind(k,2)]=1;ub(a,10)
  a=zero[:];a[ind(k,1)]=60;a[ind(k,3)]=6;ub(a,496)
  for t in (0,1):
   a=zero[:];a[ind(k,t)]=1;ub(a,0 if z==0 and t==1 else 1)
  if z==0:
   a=zero[:];a[ind(k,3)]=1;ub(a,0)
 return m,rhs,J
def orbit_certificate():
 q=lambda x: ((x&1)*(x>>1&1)+(x>>2&1)*(x>>3&1))&1
 G=[];P=[]
 for c in product(range(1,16),repeat=4):
  f=[0]*16
  for x in range(1,16):
   b=x&-x
   f[x]=f[x^b]^c[b.bit_length()-1]
  if len(set(f))!=16 or any(q(x)!=q(f[x]) for x in range(16)):continue
  G.append(f)
  p=[next(s for s in range(16) if all(sg(s,f[1<<i])==sg(y,1<<i) for i in range(4))) for y in range(16)]
  assert all(q(p[y])==q(y) and all(sg(p[y],f[x])==sg(y,x) for x in range(16)) for y in range(16))
  P.append(p)
 assert len(G)==len(P)==72
 for family in (G,P):
  for x in range(16):
   assert {f[x] for f in family}==({0} if x==0 else {y for y in range(1,16) if q(y)==q(x)})
if __name__=='__main__':
 orbit_certificate()
 for t in (0,1):
  M,b,J=rows(t);gap,C=CERT[str(t)]
  assert len(set(i for i,w in C))==len(C)
  col=[0]*J;rhs=0
  for i,w in C:
   assert 0<=i<len(b) and type(w) is int and w>0
   rhs+=w*b[i]
   for j,z in enumerate(M[i]):col[j]+=w*z
  assert min(col)>=0 and rhs==-gap<0
  print("B32 restricted hyperbolic rank4 ell",t,"orbits 72",len(C),"positive rows; exact strict gap",gap)
