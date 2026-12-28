from pathlib import Path
from collections import Counter
from functools import lru_cache
import itertools as IT, runpy, subprocess, tempfile, base64, gzip, hashlib, json
D=Path(__file__).resolve().parent
boards=runpy.run_path(str(D/'boards.py'))['boards']
menus=runpy.run_path(str(D/'core.py'))['all8']()
s12=tuple(range(12));P12=list(IT.combinations(s12,2))
@lru_cache(None)
def rooted_gram(F,clean):
 allowed=(0,) if clean==1 else None
 with tempfile.TemporaryDirectory() as tmp:
  exe=str(Path(tmp)/'rank')
  subprocess.run(['c++','-std=c++17','-O2',str(D/'rank.cpp'),'-o',exe],check=True)
  line=' '.join(map(str,(len(F),*(sum(1<<j for j in t)for t in F))))+'\n'
  A=subprocess.run([exe,'0' if clean==1 else '2'],input=line,text=True,stdout=subprocess.PIPE,check=True)
 rows=[tuple(map(int,z.split()))for z in A.stdout.splitlines()]
 assert len(rows)==len(set(rows)) and len(rows)==(95 if clean==1 else 334)
 assert all(sr==-1 and n==g.count(5) and len(g)==9 for sr,n,*g in rows)
 return tuple(r[2:]for r in rows if clean<=2 or r[1]<=clean-2)
def build(F,pi,m1,m2,clean):
 ls=[[tuple(f)+( (8+j,)if j<2 else())for j,f in enumerate(F)], [tuple(f)+( (pi[j],)if j<2 else())for j,f in enumerate(F)]]
 mates=[]; qs=[]
 for m in [m1,m2]:
  q=[(0,1),(2,3)]+list(zip((4,5,6,7),m));mt=dict(q)|{j:i for i,j in q};mates.append(mt);qs.append([(i,j)for i,j in P12 if mt[i]!=j])
 R={};opts=[];w0=set()
 for s in (0,1):
  for i,j in qs[s]:R['pair',s,i,j]=1
  for i in s12:
   R['one',s,i]=1
   for f in range(10):R['field',s,i,f]=4*int(i in ls[s][f])-1-int(i in ls[1-s][f])+int(mates[s][i] in ls[s][f])
 for i in s12:
  for j in s12:R['uv',i,j]=2-int(i==j)-int(mates[0][i]==j)-int(mates[1][i]==j)
 Z=[list(menus[len(w)])for w in F]
 a0=[set.union(*(set(w[2])for w in l))for l in Z];ap=[set.union(*(set(w[0])for w in l))for l in Z];an=[{i>>3 for w in l for i in w[1]}for l in Z]
 for f in range(10):
  R['z',f]=0;R['fmenu',f]=1
  for h in ap[f]:R['+',f,h]=0
  for h in an[f]:R['-',f,h]=0
  for p,n,z in Z[f]:
   k={('fmenu',f):1};k.update({('+',f,h):-c for h,c in Counter(p).items()});k.update({('-',f,h>>3):-c for h,c in Counter(n).items()});opts.append(k)
 for i,j in IT.combinations(range(len(F)),2):
  R['pairmenu',i,j]=1;R['contra',i,j]=0;R['contra',j,i]=0
  z=[(0,0),(1,1)] if set(F[i])&set(F[j]) else [(0,0),(1,0),(0,1),(1,1),(2,2)]
  for a,b in z:
   opts.append({('pairmenu',i,j):1,('contra',i,j):-a,('contra',j,i):-b})
 if clean:
  R['fullgram',]=1
  ss=[(i,j)for i,j in IT.combinations(range(10),2)if not set(F[i])&set(F[j])]
  for i,j in IT.combinations(range(10),2):R['m',i,j]=0
  for g in rooted_gram(F,clean):
   q={('fullgram',):1};q.update({('m',*p):(-2 if v==5 else v)-2 for p,v in zip(ss,g)});opts.append(q)
 for size in (1,2):
  rs=[]
  for s in (0,1):
   ds=[(i,)for i in s12] if size==1 else qs[s]
   rs.append([(q,[sum(int(i in q)<<k for k,i in enumerate(blk))for blk in ls[s]])for q in ds])
  for u,uf in rs[0]:
   for v,vf in rs[1]:
    if any(R['uv',i,j]<=0 for i in u for j in v):continue
    pp=[f for f in range(10)if vf[f]==0 and uf[f] in ap[f]];nn=[f for f in range(10)if uf[f]==0 and vf[f] in an[f]]
    must={f for f in range(10)if uf[f]|vf[f]<<3 not in a0[f]}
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
      if a>=0 and b>=0:
       q['contra',a,b]=1
       if clean:q['m',*sorted((a,b))]=1
      if a>=0:
       q['+',a,uf[a]]=1
       if size==1:q['z',a]=1
      if b>=0:
       q['-',b,vf[b]]=1
       if size==1:q['z',b]=-1
      opts.append(q)
 return R,opts
def check(dat):
 F,keys,rs=boards();assert len(keys)==448 and len(rs)==25 and len(F)==10 and len(set(F))==10
 assert set(dat)==set(str(i)for i,_ in rs)
 total=0;worst=None
 for i,s in rs:
  mode,vals=dat[str(i)];assert mode==1
  R,C=build(F,*keys[i],mode);p={tuple(k):v for k,v in vals}
  assert len(p)==len(vals) and set(p)<=set(R) and all(type(x)==int for x in p.values())
  cost=sum(p.get(a,0)*b for a,b in R.items());assert cost<0
  floor=min(sum(p.get(a,0)*b for a,b in c.items())for c in C);assert floor>=0
  total+=len(C);worst=cost if worst is None else max(worst,cost)
  print(i,s,len(C),floor,cost,flush=True)
 print('25 representatives, 448 physical panels,',total,'columns; minimum strict gap',-worst)
if __name__=='__main__':
 pieces=sorted(D.glob('prices10-*.b64'));assert pieces
 raw=gzip.decompress(base64.b64decode(b''.join(p.read_bytes().strip()for p in pieces),validate=True))
 assert hashlib.sha256(raw).hexdigest()==(D/'prices.sha256').read_text().strip()
 check(json.loads(raw));print('PASS',flush=True)
