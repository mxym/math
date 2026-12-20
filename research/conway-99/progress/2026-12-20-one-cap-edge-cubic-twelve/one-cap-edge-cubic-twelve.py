import itertools as it,sys
from collections import Counter
P4=list(it.permutations(range(4)));I4=tuple(range(4))
def actmat(rows,p,q):
 v=[0]*4
 for j in range(4):v[q[j]]=sum(1<<p[h]for h in range(4)if rows[j]>>h&1)
 return tuple(v)
def mats(ds):
 return it.product(*[[v for v in range(16) if v.bit_count()==x]for x in ds])
def edges(v):
 return set(tuple(sorted((a,b)))for a,b in v)
def stabil(m):
 ee=edges([(0,1)]+([(2,3)]if m==2 else []))
 return [p for p in P4 if edges((p[i],p[j]) for i,j in ee)==ee]
def cols(rows):
 return [sum((r>>i)&1 for r in rows) for i in range(4)]
def graph(ma,mb,ca,cb,ab):
 g=[set() for _ in range(12)]
 def add(i,j):g[i].add(j);g[j].add(i)
 for m,d in [(ma,0),(mb,4)]:
  add(d,d+1)
  if m==2:add(d+2,d+3)
 for c,r in enumerate(ca):
  for i in range(4):
   if r>>i&1:add(8+c,i)
   if cb[c]>>i&1:add(8+c,4+i)
 for b,r in enumerate(ab):
  for i in range(4):
   if r>>i&1:add(i,4+b)
 return g
def generate(ma,mb):
 a=stabil(ma);b=stabil(mb);ka=2+mb-ma;ds=[2]*ka+[1]*(4-ka);dt=[3-d for d in ds];q=[p for p in P4 if {p[i]for i in range(ka)}==set(range(ka))]
 for ca in mats(ds):
  va=cols(ca);ra=[3-(i<2 or ma==2)-va[i] for i in range(4)]
  if min(ra)<0:continue
  aa=[(s,t) for s,t in it.product(a,q)if actmat(ca,s,t)==ca]
  if any(actmat(ca,s,t)<ca for s,t in it.product(a,q)):continue
  qq=set(t for s,t in aa)
  for cb in mats(dt):
   vb=cols(cb);rb=[3-(i<2 or mb==2)-vb[i] for i in range(4)]
   if min(rb)<0:continue
   if any(actmat(cb,s,t)<cb for s,t in it.product(b,qq)):continue
   abact={(s,u)for s,t in aa for u in b if actmat(cb,u,t)==cb}
   for ab in mats(rb):
    if cols(ab)!=ra or any(actmat(ab,s,u)<ab for s,u in abact):continue
    g=graph(ma,mb,ca,cb,ab)
    if any((j in g[i])+len(g[i]&g[j])+(i//4==j//4)>2 for i in range(12) for j in range(i)):continue
    vis={0}
    for _ in range(12):vis|=set().union(*(g[x]for x in vis))
    if len(vis)<12:continue
    yield ma,mb,ca,cb,ab,g

def skel(g):
 return max(sum(w//4==1-v//4 for w in g[v])for v in range(8))<=1 and all(sum(w>=8 for w in g[v])in (1,2)for v in range(8))
def oldg(g):
 # 0..11 C; 12..17 prism in two triangular faces; 18..20 caps.
 G=[set()for _ in range(21)]
 def E(i,j):G[i].add(j);G[j].add(i)
 for i in range(12):
  for j in g[i]:E(i,j)
  E(i,18+i//4)
 for i in range(6):
  for j in range(i):
   if i//3==j//3 or i%3==j%3:E(12+i,12+j)
  E(12+i,18+i%3)
 E(18,19);return G
def wbase(G,g):
 tg=[[14-len(G[i])if i==j else 2-(j in G[i])-len(G[i]&G[j])for j in range(21)]for i in range(21)]
 if min(map(min,tg))<0:return
 # all M touching one cap enumerated; Y and X have one C_c and one other
 caps=[]
 for d in range(3):
  p=[x for x in range(12,18)if tg[18+d][x]]
  assert len(p)==(2,2,4)[d]
  c=[x for x in range(8,12)if tg[18+d][x]]
  h=[x for x in range(8)if tg[18+d][x]]
  assert len(p)==len(c)==len(h)
  menus=[]
  for pp in it.permutations(c):
   for qq in it.permutations(h):
    w=tuple((i,j,k,18+d)for i,j,k in zip(p,pp,qq))
    if all(all(tg[i][j] for i,j in it.combinations(s,2)) and all(len(G[t]&set(s))+(t in s)<=2 for t in range(21))for s in w):menus.append(w)
  caps.append(menus)
 return tg,caps


if __name__=="__main__":
 for m in (1,2):
  ctr=Counter()
  for *_,g in generate(m,m):
   if not skel(g):continue
   ctr['cores']+=1;z=wbase(oldg(g),g)
   if z and min(map(len,z[1]))>0:
    ctr['cap_menus']+=1
    ctr['upper_labeled_menus']+=__import__('math').prod(map(len,z[1]))
  print(m,dict(ctr))
