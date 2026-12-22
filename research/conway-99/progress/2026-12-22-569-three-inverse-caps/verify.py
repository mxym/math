#!/usr/bin/env python3
"""No input. Strict rational Farkas checks in union-of-three physical Hoffman frames."""
from itertools import product,combinations,combinations_with_replacement
from functools import cache
from math import comb
from collections import defaultdict
from fractions import Fraction as F
CERT={"21":[175,-7420,[30,30,30,30,30,30,30,30,30,30,30,30,-15000,-2387,-31759,0,-31612,0,0,-31955,0,0,0,36047,3368,2822,3366,2667,0,2377,822,0,0,0,0,0,0,0,0,0,0,-10992,0,-761,0,0,0,0,0,0,0,0,0,0,0,-10535,0,0,0,0,0,0,0,0,10299,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4756,-5220,2786,0,2856,65,2094,3035,466,1973,1970,2290,2918,-913,0,-905,0,-804,-728,0,-181,-135,-286,0,-1605,-80,710,0,0,898,0,-2399,-2695,26072,538,-4391,-657,0,-5221,0,0,0,172,-1648,0,0,722,-2434,0,-2616,25811,-693,33,-5366,0,0,82,0,-1734,0,0,0,0,301,-1986,0,0,-1252,24207,0,0,1732,0,0,0,0,0,0]],"00":[185,-8356,[24,24,24,24,24,24,24,24,24,24,24,0,0,0,3674,1933,0,1017,-1859,-2113,0,2158,0,0,0,0,0,0,0,3025,0,1164,0,-932,0,-1403,-1824,0,1347,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,660,0,373,-1099,-1655,-1077,-407,0,-196,0,2485,-23,-359,246,1175,1404,0,372,1165,-366,-3238,-146,-393,-133,262,-211,170,542,61,-328,0,103,0,1360,1480,-306,0,0,0,1972,0,-174,0,1976,0,0,0,0,0,0,-1638,0,0,1975,0,0,0,0,-559,-63,0,-321,-2050,0,758,0]],"01":[191,-9025,[5,5,5,5,5,5,5,5,5,5,5,-10718,0,153,2670,551,0,1509,0,0,0,1685,0,0,0,0,0,0,0,2577,0,199,0,-542,0,-1021,-160,0,1415,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,552,0,354,-548,-1318,-296,-839,-137,-239,88,2487,0,-353,305,1460,718,741,0,1116,-633,-3333,-137,23,0,207,0,47,339,-90,-456,0,0,0,0,679,0,0,0,0,41,0,0,0,1447,0,0,0,1307,0,0,-1429,0,0,0,307,0,0,279,-501,-631,0,-680,-2610,0,618,0]]}
def verify(p,nn0):
 K=5+p
 sz={}
 for m in range(8):
  if m==0:sz.update({(m,-1):12+p,(m,1):2-p,(m,0):45})
  if m.bit_count()==1:sz.update({(m,-1):7-p,(m,0):p})
  if m.bit_count()==2:sz[m,-1]=4
  if m==7:sz.update({(m,-2):K,(m,-1):2-p})
 sz={k:v for k,v in sz.items()if v}
 cs=list(sz);nt=len(cs);nm=[sum(sz[v]for v in sz if v[0]==a)for a in range(8)]
 @cache
 def splits(nn,idx,ct):
  if not idx:return [()] if nn==0 else []
  i=idx[0]
  return [(j,)+tt for j in range(min(nn,sz[cs[i]]-(ct==i))+1)for tt in splits(nn-j,idx[1:],ct)]
 ids=[tuple(i for i,k in enumerate(cs)if k[0]==a)for a in range(8)]
 allmod=[]
 for ii,(mask,w)in enumerate(cs):
  z=[];abs3=7^mask
  def gen(a,deg,ds,k):
   if a==8:
    if deg!=0 or any(ds):return
    t=k[7]
    if mask==0:
     d=[k[7]+k[m] for m in (3,5,6)]
     if any(r not in(2,3)for r in d):return
     if t==0 and not nn0:return
    if mask.bit_count()==1 and k[7^mask] not in (2,3):return
    spl=[splits(k[a],ids[a],ii)for a in range(8)]
    for ss in product(*spl):
     L=[0]*nt
     for a in range(8):
      for j,ls in zip(ids[a],ss[a]):L[j]=ls
     if sum(cs[j][1]*v for j,v in enumerate(L))!=-10-4*w:continue
     ok=1
     for i in [1,2,4]:
      b=w+bool(i&mask)
      pn=sum(v for j,v in enumerate(L)if cs[j][1]+bool(cs[j][0]&i)==1)
      if (b==1 and pn)or(b!=-1 and pn>=2):ok=0
     if not ok:continue
     z.append(L)
    return
   bound=min([deg,nm[a]-(a==mask)]+[ds[j]for j in range(3)if(a>>j)&1]) if not(a&mask)else 0
   for x in range(bound+1):
    gen(a+1,deg-x,tuple(ds[j]-x*((a>>j)&1)for j in range(3)),k+[x])
  gen(0,14,tuple(0 if mask&(1<<j)else 4 for j in range(3)),[])
  allmod+= [(ii,L)for L in z]
 
 rows=defaultdict(dict);rhs={}
 for a in range(nt):rhs['n',a]=sz[cs[a]]
 rhs['n0']=nn0
 for a,b in combinations(range(nt),2):rhs['d',a,b]=0
 for a,b in combinations_with_replacement(range(nt),2):rhs['w',a,b]=2*(sz[cs[a]]*sz[cs[b]] if a!=b else comb(sz[cs[a]],2))
 for j,(ii,L)in enumerate(allmod):
  rows['n',ii][j]=1
  if cs[ii][0]==0 and sum(t for (m,w),t in zip(cs,L)if m==7)==0:rows['n0'][j]=1
  for a,b in combinations(range(nt),2):
   q=(L[b] if ii==a else -L[a]if ii==b else 0)
   if q:rows['d',a,b][j]=q
  for a,b in combinations_with_replacement(range(nt),2):
   # Sum_v(x_a*x_b + adjacency_{ab})=2ab; a=b similarly with half degrees
   q=L[a]*L[b]+(L[b]if ii==a else 0) if a!=b else comb(L[a],2)+(F(L[a],2) if ii==a else 0)
   if q:rows['w',a,b][j]=q
 
 names=list(rhs); n,price,dual=CERT[str(p)+str(nn0)]
 assert n==len(allmod) and len(dual)==len(names)
 for j in range(n):assert sum(a*rows[k].get(j,0)for k,a in zip(names,dual))>=0
 actual=sum(a*rhs[k]for k,a in zip(names,dual));assert actual==price<0
 print(p,nn0,n,actual,'PASS')
for zz in CERT: verify(*map(int,zz))
