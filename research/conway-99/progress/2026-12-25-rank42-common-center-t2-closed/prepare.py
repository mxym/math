"""Reconstruct all (2,2,0,0,0) templates from the two public pinned board files."""
import hashlib
from itertools import combinations,permutations,product
from pathlib import Path
I0='e1cf53c4c5aee4070642ecb77ebad759d277c51661a007b22410c0550baa7482'
I1='e306f4096ca9bbc8aedca7fc68054c6162c98079baf6b24862884d3c3faa8801'
def read(p,h):
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==h
 return [list(map(int,l.split()))for l in b.splitlines()]
def mat(k,d,part):
 c=part[k];rows=[0]*22
 for i,j in [(0,1),(2,3),(11,12),(13,14)]:
  rows[i]|=1<<j;rows[j]|=1<<i
 for r in range(11):
  for j in range(11):
   b=((c[j]>>r)if r<4 else(c[11+r-4]>>j)if j<4 else(d[r-4]>>(j-4)))&1
   if b:rows[r]|=1<<(j+11);rows[j+11]|=1<<r
 return rows
def relabel(rows,order):
 return [sum(((rows[i]>>j)&1)<<k for k,j in enumerate(order))for i in order]
def generate(i,fl,C):
 for a0,a1,iso in product(range(2),range(2,4),range(4,11)):
  A=(a0,a1,iso);am=sum(1<<r for r in A)
  if any((C[j]&am).bit_count()!=1 for j in range(11,15)):continue
  if C[11]&am==C[12]&am or C[13]&am==C[14]&am:continue
  X=tuple(t for t in range(11)if t not in A)
  for y in range(15,22):
   if (C[y]&am).bit_count()!=1:continue
   # Both positive matching ends in X are actual y-neighbors (H' double at y).
   if any(not(C[y]>>u&1)for u in X if u<4):continue
   B=tuple(b for b in range(15,22)if b!=y);bm=sum(1<<r for r in B)
   height=[(C[u]&bm).bit_count()for u in X]
   if min(height)<1 or max(height)>2 or sum(height)!=15:continue
   if any(h<(C[u]&am).bit_count()for u,h in zip(X,height)):continue
   opts=[]
   for a in permutations(A):
    masks=[sum(((C[r]>>j)&1)<<k for k,j in enumerate(a))for r in B]
    pp=sorted(range(6),key=masks.__getitem__)
    opts.append(((0,*sorted(masks)),a,tuple(B[j]for j in pp)))
   sig,a,b=min(opts);order=(*a,*b,*X,11,12,13,14,y)
   yield (i,fl,sig,relabel(C,order))
def isos(sig):
 bm=sig[1:];out=[]
 for a in permutations(range(3)):
  nb=[sum(((v>>i)&1)<<j for j,i in enumerate(a))for v in bm]
  if sorted(nb)!=list(bm):continue
  groups=[[i+3 for i,x in enumerate(nb)if x==v]for v in sorted(set(bm))]
  for bs in product(*(permutations(g)for g in groups)):out.append((*a,*(i for g in bs for i in g)))
 return sorted(set(out))
def prepare(inp,out,old):
 raw=read(inp/'block22.in',I0);assert raw[0]==[147]
 part={i:c for i,*c in raw[1:]};bs=read(inp/'boards.txt',I1);assert len(bs)==5196
 old=set(map(int,old.read_text().split()));assert len(old)==759 and min(old)>=0 and max(old)<5196
 R=[]
 for i,(k,*bits)in enumerate(bs):
  if i in old:continue
  M=mat(k,bits,part);F=relabel(M,(*range(11,22),*range(11)))
  for fl,C in enumerate((M,F)):R.extend(generate(i,fl,C))
 shapes=sorted({sig for _,_,sig,_ in R});smap={v:i for i,v in enumerate(shapes)}
 with out.open('w')as f:
  print(len(shapes),file=f)
  for i,s in enumerate(shapes):
   pp=isos(s);print(i,len(pp),*(j for p in pp for j in p),file=f)
  print(len(R),file=f)
  for j,(i,fl,s,m)in enumerate(R):print(j,i,fl,smap[s],2,0,0,0,*m,file=f)
 return len(R),len(shapes)
