from pathlib import Path
from collections import Counter
from itertools import combinations,permutations,product
import runpy, itertools as IT, hashlib, gzip, json, argparse, base64
root=Path(__file__).resolve().parent
templates=runpy.run_path(str(root/'templates.py'))
menus=runpy.run_path(str(root/'core.py'))['all8']()
s12=tuple(range(12));P12=list(combinations(s12,2))
def build(F,pi,m1,m2,angular=False):
 ns=len(F);x=sum(len(f)==2 for f in F)
 assert ns in (13,15) and x in (2,3) and x==len(pi)
 ls=[[tuple(f)+( (12-x+j,)if j<x else())for j,f in enumerate(F)], [tuple(f)+( (pi[j],)if j<x else())for j,f in enumerate(F)]]
 mates=[]; qs=[]
 for m in [m1,m2]:
  q=([(0,1),(2,3),(4,5)]+list(zip((6,7,8),m)) if ns==13 else [(0,3),(4,5),(6,7),(8,9)]+list(zip((1,2),m)));mt=dict(q)|{j:i for i,j in q};mates.append(mt);qs.append([(i,j)for i,j in P12 if mt[i]!=j])
 R={};opts=[];w0=set()
 for s in (0,1):
  for i,j in qs[s]:R['pair',s,i,j]=1
  for i in s12:
   R['one',s,i]=1
   for f in range(ns):R['field',s,i,f]=4*int(i in ls[s][f])-1-int(i in ls[1-s][f])+int(mates[s][i] in ls[s][f])
 for i in s12:
  for j in s12:R['uv',i,j]=2-int(i==j)-int(mates[0][i]==j)-int(mates[1][i]==j)
 Z=[list(menus[len(w)])for w in F]
 a0=[set.union(*(set(w[2])for w in l))for l in Z];ap=[set.union(*(set(w[0])for w in l))for l in Z];an=[{i>>3 for w in l for i in w[1]}for l in Z]
 for f in range(ns):
  R['z',f]=0;R['fmenu',f]=1
  for h in ap[f]:R['+',f,h]=0
  for h in an[f]:R['-',f,h]=0
  for p,n,z in Z[f]:
   k={('fmenu',f):1};k.update({('+',f,h):-c for h,c in Counter(p).items()});k.update({('-',f,h>>3):-c for h,c in Counter(n).items()});opts.append(k)
 if angular:
  for i,j in IT.combinations(range(len(F)),2):
   R['pairmenu',i,j]=1;R['contra',i,j]=0;R['contra',j,i]=0
   z=[(0,0),(1,1)] if set(F[i])&set(F[j]) else [(0,0),(1,0),(0,1),(1,1),(2,2)]
   for a,b in z:
    opts.append({('pairmenu',i,j):1,('contra',i,j):-a,('contra',j,i):-b})
 for size in (1,2):
  rs=[]
  for s in (0,1):
   ds=[(i,)for i in s12] if size==1 else qs[s]
   rs.append([(q,[sum(int(i in q)<<k for k,i in enumerate(blk))for blk in ls[s]])for q in ds])
  for u,uf in rs[0]:
   for v,vf in rs[1]:
    if any(R['uv',i,j]<=0 for i in u for j in v):continue
    pp=[f for f in range(ns)if vf[f]==0 and uf[f] in ap[f]];nn=[f for f in range(ns)if uf[f]==0 and vf[f] in an[f]]
    must={f for f in range(ns)if uf[f]|vf[f]<<3 not in a0[f]}
    if len(must)>2:continue
    for a in [-1]+pp:
     for b in [-1]+nn:
      if (a==b and a>=0) or must-{a,b}:continue
      q={('uv',i,j):1 for i in u for j in v}
      for s,t,g in [(0,u,1),(1,v,-1)]:
       q[('one',s,t[0])if size==1 else('pair',s,*t)]=1
       for i in t:
        if a>=0:q['field',s,i,a]=g
        if b>=0:q['field',s,i,b]=-g
      if angular and a>=0 and b>=0:q['contra',a,b]=1
      if a>=0:
       q['+',a,uf[a]]=1
       if size==1:q['z',a]=1
      if b>=0:
       q['-',b,vf[b]]=1
       if size==1:q['z',b]=-1
      opts.append(q)
 return R,opts

def alltemplates(n):
 if n==13:
  F=templates['thirteen']();V=range(9,12);P=[(10,11,9),(11,9,10)];orbits=templates['orbit13']();assert len(F)==2 and len(orbits)==30
 else:
  F=templates['fifteen']();V=range(10,12);P=[(11,10)];orbits=[[i]for i in range(8)];assert len(F)==2
 actual=list(product(range(2),P,permutations(V),permutations(V)))
 assert sorted(i for o in orbits for i in o)==list(range(len(actual)))
 return F,actual,orbits
def check(n,data,partial=False):
 F,cases,orbs=alltemplates(n);q=[];RHS=[];counts=Counter()
 for orbit in orbs:
  i=orbit[0]
  if str(i) not in data:
   assert partial,('missing',i);continue
  f,pi,l,r=cases[i];ang,rows=data[str(i)];u,z=build(F[f],pi,l,r,ang);price={tuple(k):v for k,v in rows}
  assert set(price)<=set(u) and all(type(v)==int for v in price.values());cost=sum(price.get(k,0)*v for k,v in u.items());assert cost<0,(i,cost)
  low=min(sum(price.get(k,0)*v for k,v in col.items())for col in z);assert low>=0,(i,low)
  print('profile',n,'template',i,'columns',len(z),'min column',low,'RHS',cost,flush=True)
  counts['templates']+=1;counts['literal']+=len(orbit);counts['columns']+=len(z);RHS.append(cost);q.append((i,len(z),cost,low))
 print('strict',n,dict(counts),'largest RHS',max(RHS,default=None),flush=True)
 return counts,q
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('profile',choices=[13,15],type=int);ap.add_argument('--allow-partial',action='store_true');ap.add_argument('--prices',type=Path);p=ap.parse_args();file=p.prices or root/('prices'+str(p.profile)+'.json.gz');
 if not file.exists() and p.prices is None:file=root/('prices'+str(p.profile)+'.b64')
 packed=file.read_bytes();packed=base64.b64decode(packed.strip(),validate=True)if file.suffix=='.b64' else packed;decoded=gzip.decompress(packed)
 if p.profile==13 and not p.allow_partial:assert hashlib.sha256(decoded).hexdigest()=='7f427dc9f202c1cb42f825f900e36962f318611a28a9b53db8c449fd71fdab98'
 data=json.loads(decoded);check(p.profile,data,p.allow_partial);print('PASS')
