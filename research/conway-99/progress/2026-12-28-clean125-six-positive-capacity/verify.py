from itertools import product, permutations, combinations
from math import comb
def aggregate(m):
 rows=[];Aub=[];cost=[];tags=[]
 for h in range(4):
  for t in (0,1):
   if t and h:continue
   for g in range(min(m-t,14-h)+1):
    if h==3 and g:continue
    for n in range(m-t+1):
     if h==0 and n:continue
     for k in range(max(0,g+n-(m-t)),min(g,n)+1):
      if (h==1 and k!=n)or(h==0 and k):continue
      anchor=t-n
      rows.append([1,h,comb(h,2),anchor,h*anchor,t,g,h*g,k,(n if h==3 else k if h==2 else 0),2*comb(g,2)+t*g,g*n-t*g])
      Aub.append([comb(n,2),5*(g-k)*n+6*comb(n,2)])
      cost.append((33*anchor-m*(3-10*h))**2)
      tags.append((h,t,g,n,k))

 return tags,list(zip(*rows)),[93,84,30,-17*m,-36*m,m,14*m,12*m,6*m,6*m,4*comb(m,2),2*m*m+4*m],list(zip(*Aub)),[9*comb(m,2),54*comb(m,2)]

def graphs(m):
 pairs=list(combinations(range(m),2));pp=[tuple(pairs.index(tuple(sorted((p[i],p[j]))))for i,j in pairs)for p in permutations(range(m))];seen=set();out=[]
 for mask in range(1<<len(pairs)):
  if mask in seen:continue
  orb={sum(((mask>>i)&1)<<j for i,j in enumerate(p))for p in pp};seen|=orb
  G=[0]*m
  for k,(i,j)in enumerate(pairs):
   if mask>>k&1:G[i]|=1<<j;G[j]|=1<<i
  if all((G[i]&G[j]).bit_count()<=2-(G[i]>>j&1) for i,j in pairs):out.append(G)
 return out
def build(G):
 m=len(G);ij=list(combinations(range(m),2));jj=list((i,j)for i in range(m)for j in range(m));data=[]
 for h in range(4):
  for g in range(1<<m):
   if h==3 and g:continue
   if any((g&gi).bit_count()>2-(g>>i&1)for i,gi in enumerate(G)):continue
   if any((g>>i)&(g>>j)&1 and (G[i]&G[j]).bit_count()>=2-(G[i]>>j&1)for i,j in ij):continue
   for n in range(1<<m):
    if (h==0 and n)or(h==1 and n&~g):continue
    data.append((h,g,n))
 A=[];r=[];B=[];v=[];req=[]
 def eq(fun,val):A.append([fun(*q)for q in data]);r.append(val)
 def ub(fun,val):B.append([fun(*q)for q in data]);v.append(val)
 eq(lambda h,g,n:1,93-m);eq(lambda h,g,n:h,84);eq(lambda h,g,n:comb(h,2),30)
 for i in range(m):
  eq(lambda h,g,n:g>>i&1,14-G[i].bit_count())
  eq(lambda h,g,n:(g>>i&1)*h,12)
  eq(lambda h,g,n:n>>i&1,18)
  eq(lambda h,g,n:(n>>i&1)*h,36)
  ub(lambda h,g,n:-(n>>i&1)*(h==3),-3)
  eq(lambda h,g,n:(n>>i&1)*(h+(g>>i&1)==3),6)
 for i,j in ij:
  eq(lambda h,g,n:(g>>i)&(g>>j)&1,2-(G[i]>>j&1)-(G[i]&G[j]).bit_count())
 for i,j in jj:
  eq(lambda h,g,n:(g>>i)&(n>>j)&1,6 if i==j else 2+(G[i]>>j&1))
  if i!=j:
   ed=G[i]>>j&1;q,t=(5,3)if ed else(2,1)
   ub(lambda h,g,n:q*((g>>i)&(~n>>i)&(n>>j)&1)+t*((n>>i)&(n>>j)&1),9*t)
 return data,A,r,B,v

from collections import Counter
from pathlib import Path
import json
def four(m,dat,A,b,B,v):
 for part in combinations(range(m+4),4):
  a=[part[i]-(part[i-1]+1 if i else 0)for i in range(4)]
  if a!=sorted(a)or sum(a)>m:continue
  if sum(a)<m and sum(x>0 for x in a)>2:continue
  cuts=[];lo=0
  for q in a:cuts.append(((1<<q)-1)<<lo);lo+=q
  needed=Counter(((1<<m)-1)^x for x in cuts)
  keep=[]
  for j,(h,g,n)in enumerate(dat):
   if n and g&~n:continue
   if h==3 and n not in needed:continue
   if h==2 and g and n and n!=g and n^g not in cuts:continue
   keep.append(j)
  aa=A+[[int(h==3 and n==k)for h,g,n in dat]for k in needed];bb=B+[[-int(n>>i&n>>j&1)for h,g,n in dat]for i,j in combinations(range(m),2)]+[[-comb(n.bit_count(),2)for h,g,n in dat]]
  yield 'omit'+''.join(map(str,a)),[[row[j]for j in keep]for row in aa],b+list(needed.values()),[[row[j]for j in keep]for row in bb],v+[-8]*comb(m,2)+[-89]
def replay():
 prices=json.loads(Path(__file__).with_name('prices.json').read_text());seen=set()
 def verify(n,A,b,B,v):
  raw,rhs=prices[n];w=dict(raw);rows=A+B;targets=b+v;eq=len(b)
  assert all(j<eq or z>=0 for j,z in w.items())
  assert sum(targets[j]*z for j,z in w.items())==rhs<0
  assert all(sum(row[k]*w[j]for j,row in enumerate(rows)if j in w)>=0 for k in range(len(rows[0])))
  seen.add(n)
 _,A,b,B,v=aggregate(6);verify('six',A,b,B,v)
 for m in (3,5):
  for j,G in enumerate(graphs(m)):
   if m==3 and max(x.bit_count()for x in G)<=1:continue
   t,A,b,B,v=build(G)
   if m==3:verify('three'+str(j),A,b,B,v);continue
   if j:verify('G'+str(j),A,b,B,v);continue
   verify('manyH',A,b,B+[[-int(h==3)for h,g,n in t]],v+[-5])
   verify('lowC',A,b,B+[[comb(n.bit_count(),2)for h,g,n in t]],v+[88])
   for nm,A1,b1,B1,v1 in four(m,t,A,b,B,v):verify(nm,A1,b1,B1,v1)
 assert seen==set(prices) and len(seen)==40
 assert 2*comb(5,2)+comb(3,2)+comb(2,2)>2*comb(5,2)
 assert (16-13)*comb(2,2)+13*comb(3,2)==42>4*comb(5,2)
 print('PASS',len(seen),'strict integer prices; negative-matching cap five, clean cap four; extras form a matching.')
if __name__=='__main__':replay()
