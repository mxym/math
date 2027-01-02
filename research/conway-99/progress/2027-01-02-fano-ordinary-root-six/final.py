from pathlib import Path
from itertools import combinations,permutations,product
from collections import defaultdict,Counter
P=Path.cwd()
in0=Path.cwd()
F,D=[list(map(int,t.split()))for t in (in0/'perp4.in').read_text().splitlines()[:2]]
frm=list(map(int,(P/'macro.in').read_text().split()))
ng,nm,*tail=frm;groups={tuple(tail[i:i+3]):i//3 for i in range(0,3*ng,3)}
blocks=[tuple(tuple(w[i:i+5])for i in range(0,35,5))for s in (P/'fit.dat').read_text().splitlines() for _,*w in [list(map(int,s.split()))]]
counters=defaultdict(set);M1=defaultdict(set)
for b in blocks:
 for g,m,a,b,w in b:M1[g,a,b,w].add(m)
geo=F[:]+[0]*10
def edge(i,j):geo[i]|=1<<j;geo[j]|=1<<i
cids=defaultdict(list)
for j in range(7,14):
 nc=2-((F[0]>>j)&1)
 for _ in range(nc):
  t=14+sum(map(len,cids.values()));edge(0,t);edge(j,t);cids[j].append(t)
slots=[cids[i]for i in (10,12,13)]
edge(slots[0][0],slots[1][0]);edge(slots[0][1],slots[2][0]);edge(slots[1][1],slots[2][1])
assert all(sum((geo[i]>>j)&1 for j in range(24)if geo[0]>>j&1)==1 for i in range(1,24)if geo[0]>>i&1)
lim=tuple(2-((geo[i]>>j)&1)-(geo[i]&geo[j]).bit_count() for i,j in combinations(range(24),2))
assert min(lim)>=0
au=[]
for g in permutations(range(7)):
 if g[0]:continue
 ns=[sum(1<<g[i]for i in range(7)if F[j]>>i&1)for j in range(7,14)]
 if set(ns)==set(F[7:]):au.append(g+tuple(F.index(z)for z in ns))
def tcast(ft):
 g=[v if v>=0 else D[-v-1]for v in ft]
 pin={-v-1:i for i,v in enumerate(ft)if v<0}
 row=[tuple(i for i in range(14)if g[i]>>j&1)for j in range(16)]
 return row,pin
ts=set()
for s in (in0/'whole-ft.raw').read_text().splitlines():
 _,x,y,_,_,_,*u=map(int,s.split());ts.add((-1-x,-1-y,*u))
for s in (in0/'perp4.surv').read_text().splitlines():
 if s.startswith('BOARD'):ts.add(tuple(map(int,s.split()[4:])))
nt=0;ns0=0
for t in ts:
 r,pin=tcast(t)
 assert t[0]<0 and -1-t[0]<8 and t[1]<0 and -1-t[1]>=8
 for g in au:
  q=g[1];tg=groups[(q,14,14)if len(pin)==2 else(q,g[10],g[7])]
  gj=[[g[x]for x in row] for row in r]
  dmap={d:g[x]for d,x in pin.items()};port=defaultdict(list);others=[]
  a=b=w=0
  for d,zs in enumerate(gj):
   if d in dmap:continue
   if zs and zs[0]==0:port[zs[1]].append(d);continue
   others.append(d)
   if not zs:w+=1;continue
   i,j=zs;v=1<<(7*(i-1)+(j-7));b|=v&a;a|=v
  key=(tg,a,b,w)
  if key not in M1:continue
  for mm in M1[key]:
   opts=[]
   for j in cids:
    pst=[u for u in cids[j]if mm>>(u-14)&1]
    if len(port[j])!=len(pst):break
    opts.append([dict(zip(port[j],z))for z in permutations(pst)])
   else:
    for ds in product(*opts):
     mp=dmap.copy()
     for dd in ds:mp.update(dd)
     if any(((D[d]>>e)&1)!=((geo[mp[d]]>>mp[e])&1)for d,e in combinations(mp,2)):continue
     dx=[]
     for d in others:
      x=sum(1<<i for i in gj[d]);x|=sum(1<<v for e,v in mp.items()if D[d]>>e&1)
      dx.append(x)
     ns0+=1
     idx=(tg,mm,a,b,w)
     # actual local conditions beyond the already charged cells
     at=tuple(sum((u>>i)&(u>>j)&1 for u in dx)for i,j in combinations(range(24),2))
     if any(x>y for x,y in zip(at,lim)):continue
     counters[idx].add(at)
 nt+=1
print('rows',len(blocks),'unique anchors',len(M1),'panels',ns0,'contributions',sum(map(len,counters.values())),flush=True)
def fit(b):
 zs=sorted([counters[tuple(k)]for k in b],key=len)
 def go(i,s):
  if i==len(zs):return True
  for r in zs[i]:
   if all(x<=y for x,y in zip(r,s))and go(i+1,tuple(y-x for x,y in zip(r,s))):return True
  return False
 return go(0,lim)
res=Counter(fit(b) for b in blocks)
print('final',res,flush=True)
assert (len(blocks),len(M1),ns0,sum(map(len,counters.values())))==(136,134,1280,1085) and res=={False:136}
