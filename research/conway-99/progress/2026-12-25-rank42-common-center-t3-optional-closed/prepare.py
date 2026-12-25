'''Exactly reconstruct the surviving single-axis templates from the published complete 5196-board table.'''
import hashlib,sys
from pathlib import Path
from itertools import combinations,product,permutations
from collections import Counter
I0='e1cf53c4c5aee4070642ecb77ebad759d277c51661a007b22410c0550baa7482'
I1='e306f4096ca9bbc8aedca7fc68054c6162c98079baf6b24862884d3c3faa8801'
IE='9c477550f0bceabd3f42b401bbe9ad8b2ef78ebecf5368ff3b9561e8a310982c'
SH=[(0,3,5,5,6,6),(1,2,4,5,6,7),(1,3,5,5,6,6)]
def read(p,h):
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==h
 return [list(map(int,s.split()))for s in b.splitlines()]
def mat(k,d,part):
 c=part[k];M=[0]*22
 for i,j in [(0,1),(2,3),(11,12),(13,14)]:M[i]|=1<<j;M[j]|=1<<i
 for i,j in product(range(11),repeat=2):
  b=((c[j]>>i)if i<4 else(c[11+i-4]>>j)if j<4 else(d[i-4]>>(j-4)))&1
  if b:M[i]|=1<<(11+j);M[11+j]|=1<<i
 return M
def relabel(M,order):return [sum(((M[i]>>u)&1)<<j for j,u in enumerate(order))for i in order]
def isos(shape):
 out=[]
 for a in ((0,1,2),(1,0,2)):
  nb=[sum((mask>>v&1)<<j for j,v in enumerate(a))for mask in shape]
  if sorted(nb)!=list(shape):continue
  groups=[[i+3 for i,t in enumerate(nb)if t==v]for v in sorted(set(shape))]
  for blocks in product(*(permutations(g)for g in groups)):out.append((*a,*(v for group in blocks for v in group)))
 return sorted(set(out))
def generate(C):
 for side,shift in product(range(2),range(2)):
  p=2*side;r=p+1;c=2-2*side+shift;mate=c^1;am=(1<<p)|(1<<r)|(1<<c)
  if any((C[s]&am).bit_count()!=1 for s in range(11,15)) or C[11]&am==C[12]&am or C[13]&am==C[14]&am:continue
  X=[u for u in range(11)if not am>>u&1]
  for y in range(15,22):
   if C[y]>>c&1 or not C[y]>>mate&1:continue
   nh=(C[y]&am).bit_count()
   if nh>1:continue
   opt=1-nh;B=[u for u in range(15,22)if u!=y];bm=sum(1<<u for u in B)
   aorders=[]
   for a in ((p,r,c),(r,p,c)):
    masks=[sum((C[v]>>u&1)<<j for j,u in enumerate(a))for v in B];order=sorted(range(6),key=masks.__getitem__)
    aorders.append((tuple(sorted(masks)),a,tuple(B[j]for j in order)))
   s,a,b=min(aorders)
   if s not in SH or opt!=int(s==SH[-1]):continue
   cap=0;ok=False
   for j in (range(8)if opt else(-1,)):
    if j>=0 and(X[j]<4 or not C[y]>>X[j]&1):continue
    h=[(C[u]&bm).bit_count()+int(k==j)for k,u in enumerate(X)]
    if min(h)<1 or max(h)>2 or sum(h)!=14 or any(v<(C[u]&am).bit_count()for u,v in zip(X,h)):continue
    ok=True
    if j>=0:cap|=1<<j
   if ok:yield s,opt,cap,relabel(C,(*a,*b,*X,11,12,13,14,y))
def build(inp,old,out):
 raw=read(inp/'block22.in',I0);assert raw[0]==[147];P={i:c for i,*c in raw[1:]};boards=read(inp/'boards.txt',I1);assert len(boards)==5196
 assert hashlib.sha256(old.read_bytes()).hexdigest()==IE;bad=set(map(int,old.read_text().split()));assert len(bad)==759
 R=[]
 for idx,(k,*bits)in enumerate(boards):
  if idx in bad:continue
  M=mat(k,bits,P)
  for f,C in enumerate((M,relabel(M,(*range(11,22),*range(11))))):
   for s,t,cap,g in generate(C):R.append((idx,f,s,t,cap,g))
 with out.open('w')as fp:
  print(len(SH),file=fp)
  for i,s in enumerate(SH):
   pp=isos(s);print(i,len(pp),*(v for p in pp for v in p),file=fp)
  print(len(R),file=fp)
  for j,(idx,fl,s,t,c,g)in enumerate(R):print(j,idx,fl,SH.index(s),3,t,t,c,*g,file=fp)
 print('single templates:',Counter(s for _,_,s,_,_,_ in R));return R
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
