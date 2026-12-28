from itertools import permutations
from collections import defaultdict,Counter
from base import get
from pathlib import Path
import sys
def permute(b):
 m,y,n,F=get(b);pair=[(0,1),(2,3),(0,3),(1,2)];objs=[]
 def key(s,order,cs):return tuple(3 if s==r else (y[r]>>s&1)for r in order)+tuple(F[j][s]for j in cs)
 oo=[0,1,2,3,8,9];cc=list(range(4));gs=defaultdict(list)
 for i in range(51):gs[key(i,oo,cc)].append(i)
 for d in range(4):
  for a in (-1,1):
   p=[(d+a*i)%4 for i in range(4)]
   for rev in (0,1):
    order=p+([9,8]if rev else[8,9]);cs=[next(j for j,x in enumerate(pair)if set(x)=={p[i]for i in h})for h in pair]
    gg=defaultdict(list)
    for i in range(51):gg[key(i,order,cs)].append(i)
    if set(gs)!=set(gg)or any(len(gs[t])!=len(gg[t])for t in gs):continue
    pp={v:u for z,W in gg.items()for v,u in zip(W,gs[z])};source=list(zip(range(51,55),m[4:]));last=list(source)
    if rev:last=[(y,x)for x,y in last]
    for perm in permutations(source):
     g=pp.copy();good=True
     for x,t in zip(last,perm):
      for v,u in zip(x,t):
       if key(v,order,cs)!=key(u,oo,cc):good=False
       g[v]=u
     if good:g[59]=59;objs.append(g)
 return objs
def signatures(b,src,mode):
 anchors=list(range(51,59))+list(range(4,8))+[10];anchors=anchors[:mode]
 pref='sb%d-6'%b;iv=iter(map(int,Path(pref+'.in').read_text().split()));ng=next(iv);nf=next(iv)
 for _ in range(ng+nf*(2+ng)):next(iv)
 groups={}
 for i in range(60):
  next(iv);next(iv);groups[i]=next(iv)
  for _ in range(2*ng):next(iv)
 raw=Path(pref+'.bin').read_bytes();opt=[[]for _ in range(60)]
 for j in range(0,len(raw),ng+1):opt[raw[j]].append(raw[j+1:j+ng+1])
 per=[]
 for p in permute(b):
  h={groups[i]:groups[p[i]]for i in range(60)};assert len(h)==ng and len(set(h.values()))==ng
  assert all(h[groups[i]]==groups[p[i]]for i in range(60))
  inv=sorted(range(ng),key=lambda j:h[j]);pp={p[x]:x for x in anchors}
  per.append([(pp[k],inv)for k in anchors])
 raw=Path(src).read_bytes();x=[raw[j:j+mode]for j in range(0,len(raw),mode)]
 out=defaultdict(list)
 for num,z in enumerate(x):
  ss=[]
  for gs in per:ss.append(b''.join(bytes(opt[i][z[anchors.index(i)]][k]for k in inv)for i,inv in gs))
  out[min(ss)].append(num)
 print(b,src,len(x),len(per),len(out),Counter(map(len,out.values())))
 with open(src+'.orbits','w')as f:
  for ls in out.values():print(*ls,file=f)
 return list(out.values())
if __name__=='__main__':
 for b in [0,16]:signatures(b,'fe%d.bin'%b,8)
