from itertools import product,combinations
from pathlib import Path
from collections import Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import model as z
from physical import physical
from orbit import gfor,orbit,pairs
p=Path(__file__).resolve().parent
def checkpr(S,pr):
 global colct,nprices
 g,e,D,Y,C=S;b,T=z.system(*S);v=[0]*len(b);assert type(pr)==list
 for k,w in pr:assert isinstance(w,int) and w and 0<=k<len(b) and not v[k];v[k]=w
 assert all(sum(w*v[k]for k,w in c)>=0 for c in T)
 assert sum(x*y for x,y in zip(v,b))<0
 nprices+=1;colct+=len(T)
def check(S,c):
 global nchecks
 nchecks+=1
 if S is None:assert c['type']=='shift' if 'type' in c else c['invalid']==1;return
 g,e,D,Y,C=S
 if 'empty' in c:assert any(not vs for vs in D.values());return
 if 'bound' in c:
  a,b=c['bound'];assert 0<=a<b<len(g)
  m=(1<<a)|(1<<b);v=2-(g[a]>>b&1)-(g[a]&g[b]).bit_count()
  lo=sum(e[r] for r,ms in D.items()if all(h&m==m for h in ms));hi=sum(e[r]for r,ms in D.items()if any(h&m==m for h in ms))
  assert not lo<=v<=hi;return
 if 'p' in c:checkpr(S,c['p']);return
 r=c['r'];assert r in D and len(c['children'])==len(D[r]) and e[r]>=1
 for y,t in zip(D[r],c['children']):check(z.promote(*S,r,y),t)
def arc(S,d):
 global narelim
 g,e,V,Y,C=S;st,h=d;assert st in ('joint','dead','open')
 for i,layer in enumerate(h):
  for k,ledger in layer.items():
   if k=='end':
    assert i==len(h)-1 and len(layer)==1 and st=='joint';check(S,ledger);return
   r=int(k);assert r in e
   got=set()
   for m,why in ledger:
    assert m in V[r] and m not in got;got.add(m);check(z.promote(*S,r,m),why);narelim+=1
   V[r]=[m for m in V[r]if m not in got]
   if not V[r]:
    assert i==len(h)-1 and k==list(layer)[-1] and st=='dead';return
 if st=='open':return S
 raise ValueError('not closed')
def phycheck(S,cert):
 global phnodes
 phnodes+=1;A=physical(S)
 if A is None:assert cert=={'phy':1};return
 S,forced=A
 if 'reduced' in cert:check(S,cert['reduced']);return
 if 'force' in cert:
  r,m,c=cert['force'];assert (r,m) in forced;phycheck(z.promote(*S,r,m),c);return
 r=cert['branch'];assert r in S[1] and S[1][r]>0 and len(S[2][r])==len(cert['children'])
 for m,c in zip(S[2][r],cert['children']):phycheck(z.promote(*S,r,m),c)
phnodes=0
import gzip,base64,hashlib
from roles import verify30
payload=gzip.decompress(base64.b64decode(''.join(q.read_text().strip()for q in sorted(p.glob('certificate-*.b64')))))
assert hashlib.sha256(payload).hexdigest()=='2ccfeae08724146303f7eb1cdcfdf14579df28ddd0d26988fb26b2cbc32ea4c9'
cases=json.loads(payload);partials=[];rnodes=0;rtested=0

nprices=colct=nchecks=narelim=0;cnt=Counter();op=Counter()
if '--domain' in sys.argv:
 allS=set();nr=0
 for L in product(*[(6,9)if(a-b)%6==3 else(1,2,4,8,6,9)for a,b in pairs]):
  g=gfor(L);nr+=1
  if all((g[a]&g[b]).bit_count()+(g[a]>>b&1)<=2 for a,b in combinations(range(18),2)):allS.add(L)
 union=set()
 for L,_,_ in cases:
  O=set(orbit(tuple(L)));assert not union&O;union|=O
 assert nr==373248 and union==allS
 print('DOMAIN',nr,len(allS),len(cases),flush=True)
for i,(L,k,v) in enumerate(cases):
 if len(sys.argv)>1 and sys.argv[1].isdigit() and i!=int(sys.argv[1]):continue
 m=sum(x.bit_count()==1 for x in L);cnt[k]+=1
 if k=='open':op[m]+=1;continue
 g=gfor(L);e,D,Y,C=z.ext(g);S=(g,e,D,Y,C)
 if k=='base':checkpr(S,v);continue
 good=z.narrow(*S)
 if not good:assert k=='tips' and v['bad'];continue
 if k in ('tips','name'):check(S,v)
 elif k=='arc':arc(S,v)
 elif k=='role':
  S=arc(S,v);assert S is not None;ok,nodes=verify30(S);rnodes+=nodes;rtested+=1
  if ok:partials.append(tuple(L))
  print('ROLE',i,tuple(L),nodes,ok,flush=True)
 elif k in ('physical','tworoot'):
  S=arc(S,v[0]); assert S is not None
  if k=='physical':phycheck(S,v[1])
  else:check(S,v[1])
 else:raise ValueError(k)
print('VERIFIED',dict(cnt),'open by partial',dict(op),'exact systems/columns/conditional checks/arc drops',nprices,colct,nchecks,narelim,'physical nodes',phnodes,flush=True)


if rtested==17:
 assert len(partials)==7
 for L in partials:assert [j for j,m in enumerate(L)if m.bit_count()==1]==[0,4]
 print('ALL role tables',rtested,'nodes',rnodes,'remaining full pair-class tests',len(partials))
