"""Exact integer checker. E and E*E variables are only bounded 0..1 in this relaxation."""
import struct,json,sys
from itertools import combinations,combinations_with_replacement
from pathlib import Path
def check(G,words,C,c,ban):
 n=len(G);pairs=list(combinations_with_replacement(range(n),2));N=len(pairs)
 ix={p:i+1 for i,p in enumerate(pairs)}
 q={(a,b):14-G[a].bit_count()if a==b else 2-((G[a]>>b)&1)-(G[a]&G[b]).bit_count()for a,b in pairs}
 b=[99-n]+[q[p]for p in pairs];y=dict(c[1]);z=dict(c[2]);assert all(0<=h<=N for h in y)and all(v>=0 for v in z.values())
 needed=sum(v*b[k]for k,v in y.items());ubtotal=0
 for m in words:
  bits=[a for a in range(n)if m>>a&1];v=y.get(0,0)+sum(y.get(ix[p],0)for p in combinations_with_replacement(bits,2))
  ub=1 if len(bits)>=3 else 99-n;ubtotal+=max(0,v)*ub
 edge=[];cost=[];loc={}
 for a,b0 in combinations(range(21,n),2):
  if (a,b0)in ban or G[a]>>b0&1 or not q[a,b0]:continue
  if any(((G[a]>>i)&1)and not q[tuple(sorted((i,b0)))] or ((G[b0]>>i)&1)and not q[tuple(sorted((i,a)))] for i in range(n)if i not in(a,b0)):continue
  loc[a,b0]=len(edge);edge.append((a,b0))
  t=y.get(ix[a,a],0)+y.get(ix[b0,b0],0)+y.get(ix[a,b0],0)
  for i in range(n):
   if i not in(a,b0):t+=((G[a]>>i)&1)*y.get(ix[tuple(sorted((i,b0)))],0)+((G[b0]>>i)&1)*y.get(ix[tuple(sorted((i,a)))],0)
  cost.append(t)
 row=0
 for a,b0 in combinations(range(21,n),2):
  for h in range(21,n):
   i,j=tuple(sorted([a,h])),tuple(sorted([b0,h]))
   if i not in loc or j not in loc:continue
   t=y.get(ix[a,b0],0)
   z1,z2,z3=[z.get(row+d,0)for d in range(3)];row+=3
   cost[loc[i]]+=z1-z3;cost[loc[j]]+=z2-z3;t+=z3-z1-z2;needed-=z3;ubtotal+=max(0,t)
 for h in range(3):
  p=sum(1<<i for i in range(21)if C[i]//2!=h)
  D={i for i in range(n) if not((p>>i)&1)and (G[i]&p).bit_count()==4}
  old=sum((G[a]>>b0)&1 for a,b0 in combinations(D,2));v=z.get(row,0);row+=1;needed-=(3-old)*v
  for j,(a,b0)in enumerate(edge):
   if a in D and b0 in D:cost[j]-=v
 tri={}
 for j,m in enumerate(words):
  for t in combinations([u for u in range(n)if m>>u&1],3):
   a,b,k=t
   if min(q[a,b],q[a,k],q[b,k])>=2:tri.setdefault(t,[]).append(j)
 ubcorr=[0]*len(words)
 for t,js in sorted(tri.items()):
  if len(js)<=1:continue
  v=z.get(row,0);row+=1;needed-=v
  if v:
   for j in js:ubcorr[j]+=v
 # Account for the triple upper rows by modifying word coefficients, keep zero-priced triples harmless.
 for j,v in enumerate(ubcorr):
  if not v:continue
  m=words[j];bits=[i for i in range(n)if m>>i&1];t=y.get(0,0)+sum(y.get(ix[p],0)for p in combinations_with_replacement(bits,2));u=1 if len(bits)>=3 else 99-n
  ubtotal+=u*(max(0,t-v)-max(0,t))
 assert all(0<=h<row for h in z)
 gap=needed-ubtotal-sum(map(lambda x:max(0,x),cost));assert gap>0 and gap==c[3],(gap,c[3])
 return gap

def filterw(g,m):
 n=len(g);ban=[0]*n
 for i in range(n):
  for j in range(n):
   z=(14-g[i].bit_count())if i==j else 2-((g[i]>>j)&1)-(g[i]&g[j]).bit_count()
   if z<0:return None
   if not z:ban[i]|=1<<j
 return [a for a in m if all((g[i]&a).bit_count()+((a>>i)&1)<=2 and (not(a>>i&1)or not(a&ban[i]))for i in range(n))]
def drive(ix,j,mode):
 key='triple' if mode=='edge' else 'anchor-wide'
 seq=json.loads(Path(f'double14-A2{key}-{ix}-{j}.json').read_text());C=list(map(int,next(t for t in open('double14-A2forms.tsv')if int(t.split()[0])==ix).split()[1:22]));roots={}
 with open(f'double14-A2Dwide-{ix}.bin','rb')as f:
  while 1:
   h=f.read(16)
   if not h:break
   i,k,n,l=struct.unpack('=4i',h);g=list(struct.unpack(f'={n}Q',f.read(8*n)));w=list(struct.unpack(f'={l}Q',f.read(8*l)))
   if i==j:break
  else:assert False
 assert h and i==j;n0=n
 if mode=='edge':
  keys={tuple(tuple(v)for v in row[0]):row[1:]for row in seq}
 else:keys={tuple(row[0]):row[1:]for row in seq}
 assert len(keys)==len(seq);hit=set();marg=[];branches=0
 def rec(g,w,ban,path):
  nonlocal branches
  w=filterw(g,w);r=keys.get(path);n=len(g)
  if r:
   hit.add(path)
   if r[0]=='phys':assert w is None or not w;return
   if r[0]=='empty':
    if mode=='edge':assert not w;return
    a,b=r[1:];m=(1<<a)|(1<<b);t=2-((g[a]>>b)&1)-(g[a]&g[b]).bit_count();assert sum(1 if z.bit_count()>=3 else 99-n for z in w if z&m==m)<t;return
   if r[0]=='double':
    assert any(sum((g[a]>>b)&1 for a,b in combinations([z for z in range(n)if not(P>>z&1)and(g[z]&P).bit_count()==4],2))>3 for P in [sum(1<<v for v in range(21)if C[v]//2!=h)for h in range(3)]);return
   if r[0]=='cert':
    if mode=='word':bb={(a,b)for a,b in combinations(range(21,n),2)if b>=n0}
    else:bb=ban
    marg.append(check(g,w,C,[0,*r[1:]],bb));return
  assert w is not None and len(w);branches+=1
  if mode=='edge':
   assert r is None;choices={p[len(path)][:2]for p in keys if len(p)>len(path)and p[:len(path)]==path};assert len(choices)==1;a,b=choices.pop()
   assert 21<=a<b<n and(a,b)not in ban and not(g[a]>>b&1)
   g1=g.copy();g1[a]|=1<<b;g1[b]|=1<<a;rec(g1,w,ban,path+((a,b,1),));rec(g,w,ban|{(a,b)},path+((a,b,0),))
  else:
   assert r and r[0]=='branch';a,b=r[1:];assert a!=b and all(0<=k<21 or n0<=k<n for k in(a,b));t=2-((g[a]>>b)&1)-(g[a]&g[b]).bit_count();assert t>0;m=(1<<a)|(1<<b)
   for z in w:
    if z&m!=m:continue
    h=[x|(((z>>i)&1)<<n)for i,x in enumerate(g)]+[z]
    v=[u for u in w if (u&z).bit_count()<=2]+[u|(1<<n)for u in w if (u&z).bit_count()<=1];rec(h,v,ban,path+(z,))
 rec(g,w,set(),());assert hit==set(keys)
 return branches,len(marg),min(marg),sum(marg)
if __name__=='__main__':
 for mode,j in [('edge',10),('word',95)]:print(1,j,mode,drive(1,j,mode),flush=True)
