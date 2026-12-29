"""Standalone signed integer verifier and normalized board generator."""
import itertools as it,json,sys
from pathlib import Path
from functools import lru_cache
E=list(it.combinations(range(5),2))
edges=[e for e in E for _ in range(1 if e==(0,1) or e[0]>=2 else 2)]
A=[2,1,0,0,0]+[sum(1<<i for i in e) for e in edges]
for j,e in enumerate(edges,5):
 for i in e:A[i]|=1<<j
pc=int.bit_count
P=list(it.combinations(range(21),2));Y=[1]*5+[-1]*16
def nbr(v,i):return sum(v[k] for k in range(21) if A[i]>>k&1)
def support(v):return sum(1<<i for i,x in enumerate(v) if x)
def fields(x):
 seen=set();perms=[p+q for p in it.permutations(range(2)) for q in it.permutations(range(2,5)) if (p+q)[x]==x]
 ax=[int(i==x)*3-(A[x]>>i&1)-Y[i] for i in range(21)]
 for m in range(32):
  if (m>>x)&1 or m&A[x]:continue
  v=[1 if x==i else -1 if A[x]>>i&1 else -(m>>i&1) for i in range(5)]
  g=[a-b for a,b in zip(ax,v)]
  if v[0]*v[1]==1 or g[0]*g[1]==1:continue
  avail=[e for e in E if x not in e]
  for cnt in it.product(*(range(1+edges.count(e))for e in avail)):
   counts=dict(zip(avail,cnt))
   f=v+[int(edges[:j].count(e)<counts.get(e,0)) for j,e in enumerate(edges)]
   g=[a-b for a,b in zip(ax,f)]
   if any(sum(h[i]*Y[i] for i in range(21))!=-6 for h in (f,g)):continue
   assert max(map(abs,g))<=1
   sig=min(tuple(h[i] for i in s)+tuple(sum(h[5+j] for j,e in enumerate(edges) if e==tuple(sorted((s[k],s[l]))))for k,l in E) for s in perms for h in (f,g))
   if sig not in seen:seen.add(sig);yield sig,f,g
@lru_cache(None)
def ext():
 bans=[(1<<i)|(1<<j) for i,j in P if pc(A[i]&A[j])>=2-(A[i]>>j&1)]
 ans=[]
 for k in range(4):
  for s in it.combinations(range(5),k):
   for t in it.combinations(range(5,21),k+2):
    U=s+t;w=sum(1<<i for i in U)
    if any(w&b==b for b in bans):continue
    if any(pc(w&a)>2-(w>>i&1) for i,a in enumerate(A)):continue
    pairs=[j+22 for j,(a,b) in enumerate(P)if w>>a&1 and w>>b&1];ans.append((w,U,pairs))
 return ans
def certify(x,sig,f,g,price):
 assert tuple(price[1])==sig
 blank=[0]*297;assert all(0<=j<len(blank) for j,c in price[2])
 for j,c in price[2]:assert not blank[j];blank[j]=c
 p=blank;yp=[h>0 for h in f];zp=[h>0 for h in g]; 
 rhs=[78]+[14-pc(a) for a in A]+[2-(A[i]>>j&1)-pc(A[i]&A[j]) for i,j in P]+[-sum(f),18-sum(h*h for h in f)]+[-4*h-nbr(f,i) for i,h in enumerate(f)]+[4*(h<0)+3*(h==0)-nbr(stat,i) for q,stat in [(f,yp),(g,zp)] for i,h in enumerate(q)]
 assert len(rhs)==297 and sum(a*b for a,b in zip(p,rhs))<0
 assert all(p[255+i]>=0 for i,h in enumerate(f+g) if not h)
 masks=[support(h) for h in (yp,[v<0 for v in f],zp,[v<0 for v in g])]
 ns=0
 for w,U,idx in ext():
  nums=[pc(w&b) for b in masks]
  c0=p[0]+sum(p[1+i] for i in U)+sum(p[i] for i in idx)
  c1=p[232]+sum(p[234+i] for i in U)
  c2=p[233];c3=sum(p[255+i] for i in U);c4=sum(p[276+i] for i in U)
  for z in (-1,0,1):
   t=-(w>>x&1)-z
   if abs(t)>1:continue
   cap=lambda j: 3 if j==0 else 4 if j<0 else 0
   if any(v>cap(d) for v,d in zip(nums,(z,-z,t,-t))):continue
   assert c0+c1*z+c2*z*z+c3*(z>0)+c4*(t>0)>=0
   ns+=1
 return ns
def main():
 data=json.loads(Path('core18.json').read_text());assert len(data)==26
 lines=[' '.join(map(str,d))for d in data]
 for x,sizes in ((0,(36,33,60925)),(2,(68,56,107483))):
  prices={i[0]:i for i in json.loads(Path(f'exact21-{x}.json').read_text())}
  cols=0;remain=[]
  for i,(sig,f,g) in enumerate(fields(x)):
   if i in prices:cols+=certify(x,sig,f,g,prices[i])
   else:remain.append(i)
   lines.append(' '.join(map(str,[x,i]+f)))
  assert (i+1,len(prices),cols)==sizes
  print('21-station certificates:',x,i+1,len(prices),cols,'remaining',remain)
 Path('embdata').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':main()
