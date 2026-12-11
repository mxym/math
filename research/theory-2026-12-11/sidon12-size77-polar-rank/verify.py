#!/usr/bin/env python3
"""Exact arithmetic and a finite hyperbolic-rank-two check; no third-party dependencies."""
from itertools import product, combinations
from math import prod
from collections import Counter
W=[[-11,-3,5,13],[-15,-7,1,9]]
def pexpr(w,i):
 p=[1]
 for j,v in enumerate(w):
  if j!=i:
   a=[0]*(len(p)+1)
   for k,x in enumerate(p):a[k]-=v*x;a[k+1]+=x
   p=a
 return p,prod(w[i]-v for j,v in enumerate(w) if j!=i)
L=[[pexpr(w,i) for i in range(4)] for w in W]
C=[[1-2*((x&y).bit_count()&1) for y in range(4)] for x in range(4)]
def F(u):return [sum(a*b for a,b in zip(u,m)) for m in C]
def ranks(z):
 z=min(z,1024-z)
 if z%8:return set()
 if z<256:return {0:{0},128:{3},192:{5},224:{6,7},240:{9}}.get(z,set())
 q={512}|{512-2**(9-s) for s in range(1,6)}
 return set(range(0 if z in q else 3,11))
def specific(row,ty,nf1,sz,eta,weak=False):
 w0=row[0]+row[2]; comp=w0>512; w=min(w0,1024-w0)
 poss=ranks(w)
 x1=row[0]*W[ty][0]+row[2]*W[ty][2]
 if comp:x1=nf1-x1
 support=4-sz if weak else min(4-sz,3 if eta==3 else (2 if eta else 1))
 for r,den,num in [(3,8,7-sz),(5,16,12-sz+2*support),(6,32,46-5*sz),(7,32,24-sz+6*support),(9,64,46-sz+14*support)]:
  if r in poss and w<256 and abs(den*x1-w*den*(nf1//1024))>1024*num:poss.remove(r)
 return poss
def solve(types):
 H=[1-2*t for t in types];H=F(H);assert all(x%2==0 for x in H)
 H=[x//2 for x in H]
 counts=Counter();samples={};weak_rows=[]
 for A in product(range(2),repeat=4):
  if sum(A)==4:continue
  g=[d and sum(A[x]&A[x^d] for x in range(4))//2 for d in range(4)]
  inT=[0]*4;used=[0]*4
  for u in combinations([x for x in range(4) if A[x]],3):
   x=u[0]^u[1]^u[2];inT[x]+=1;used[x]|=sum(1<<i for i in u)
  for E in [(0,*e) for e in product(range(2),repeat=3)]:
   if any(e<a for e,a in zip(E,g)):continue
   Af,Ef=F(A),F(E)
   ob=[E[x]-g[x] for x in range(4)];minT=[];maxT=[]
   for x in range(4):
    usedx=used[x]|sum(1<<i for i in range(4) if A[i] and ob[x^i])
    minT.append(inT[x]+sum(A[i]*ob[x^i] for i in range(4)))
    v=0 if A[x] else 24
    if not A[x] and E[x]:
     if g[x]:
      left=sum(1<<i for i in range(4) if A[i] and A[i^x])
      good=not bool(left&usedx) and (usedx|left)==sum(1<<i for i in range(4) if A[i])
     else:
      good=usedx==sum(1<<i for i in range(4) if A[i])
     if good:v=25
    maxT.append(v)
   n=1024
   for T in product(*(range(a,b+1) for a,b in zip(minT,maxT))):
    if not (A[0] or T[0]):continue
    if T[0]!=-52-27*A[0]+26*sum(H[i]*A[i] for i in range(4))+26*H[0]+sum(H[i]*(T[i]+E[i]) for i in range(4)):continue
    count4=[]
    for x in range(1,4):
     q=330-27*A[x]-27*E[x]-T[x]+26*(sum(H[i]*A[x^i] for i in range(4))+H[x])+sum(H[i]*(T[x^i]+E[x^i]) for i in range(4))
     lo=293 if not E[x] else 268
     hi=487 if not E[x] else 462
     if not lo<=q<=hi:break
     count4.append(q)
    else:
     Tf=F(T);v=[]
     for z in range(4):
      M=[n-(z==0),n*Af[z]-77*(z==0),n*(77+2*Ef[z])-77**2*(z==0),n*(229*Af[z]+6*Tf[z])-77**3*(z==0)]
      row=[]
      for l,d in L[types[z]]:
       x=sum(a*b for a,b in zip(l,M))
       if x%d or x//d<0:break
       row.append(x//d)
      if len(row)!=4 :break
      v.append(row)
     if len(v)==4:
      weak=set.intersection(*(specific(row,types[z],1024*Af[z],sum(A),sum(E),True) for z,row in enumerate(v)))
      if not weak: continue
      weak_rows.append((A,E,T,v,weak))
      strong=set.intersection(*(specific(row,types[z],1024*Af[z],sum(A),sum(E)) for z,row in enumerate(v)))
      if strong:
       k=(sum(A),A[0],T[0]);counts[k]+=1;samples.setdefault(k,(A,E,T,count4,v))
 assert len(weak_rows)==10
 for a,e,t,v,r in weak_rows:
  assert a==(0,0,0,0) and e==(0,1,1,0) and t[0]==6
  assert v[3]==[88,392,104,440] and r=={5}
 assert not counts,(counts,samples)
 print("Hyperbolic rank two: 10 weak-bound records, 0 actual-occupancy-bound records.")


def spectrum(palette, powers, totals):
 """Solve the small Vandermonde systems over the rationals."""
 from fractions import Fraction as Q
 M=[[Q(w**j) for w in palette]+[Q(t)] for j,t in zip(powers,totals)]
 for i in range(len(M)):
  q=next(j for j in range(i,len(M)) if M[j][i])
  M[q],M[i]=M[i],M[q]
  c=M[i][i];M[i]=[a/c for a in M[i]]
  for j in range(len(M)):
   if i!=j:
    c=M[j][i];M[j]=[a-c*b for a,b in zip(M[j],M[i])]
 result=[v[-1] for v in M]
 assert all(v>=0 and v.denominator==1 for v in result)
 return tuple(int(v) for v in result)

def check_small():
 off2=4096*77-77**2
 off4=4096*(3*77**2-2*77)-77**4
 assert (off2,off4,off4-81*off2)==(309463,37071727,12005224)
 assert prod(77-v for v in W[0])==32440320
 for a, rr in enumerate([(1400,308,1848,539),(1280,92,2128,595)]):
  assert spectrum(W[0],(0,1,2,4),(4095,4096*a-77,off2,off4))==rr
  assert sum(x*y**3 for x,y in zip(rr,W[0]))+77**3==4096*(229*a-6*25*a)
 bad=[]
 for a,b,e in product(range(2),repeat=3):
  for j in range(26*(1-b) if not b else 1):
   t=2*j-52-27*a+52*b+2*e
   if not 0<=t<=25*(1-a) or (not a and not t):continue
   T=3*j+278-2*a+77*b-23*e
   bad.append((a,b,e,j,t,T))
 assert bad==[(0,1,1,0,2,332)]
 P=spectrum(W[1],(0,1,2,4),(2048,-2048,2048*75,2048*(17633-908-24*332)))
 assert P==(212,868,188,780) and 512-(P[0]+P[2])==112
 assert (112 & 111)!=0
 e,a,t=(0,1,1,1),(0,1,1,0),(1,0,0,25)
 fa,fe,ft=F(a),F(e),F(t)
 rows=[spectrum(W[1],range(4),(1024,1024*fa[z],1024*(77+2*fe[z]),1024*(229*fa[z]+6*ft[z]))) for z in (1,2,3)]
 assert rows==[(102,366,114,442),(102,366,114,442),(114,490,86,334)]
 for row in rows:
  gap=256-(row[0]+row[2]);assert 0<gap<128 and gap&(gap-1)
 assert max(4+x-x*(x-1)//2-y-y*(y-1)//2 for x in range(5) for y in range(5))==5
 for r, cap in [(4,6),(6,9)]:
  d=1<<(r//2)
  assert max((d+1)*d//2+cap,d+1+(d+1)*d//2)<7*(d-1)
 print("Rank zero, elliptic rank two, radical bound and max-45 arithmetic: verified.")

if __name__=="__main__":
 check_small()
 solve([0,0,0,1])
