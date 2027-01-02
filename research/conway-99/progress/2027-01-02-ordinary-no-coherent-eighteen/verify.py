"""Zhang, Yongxian. From the original eighteen-family census to an exact contradiction."""
import argparse,sys,hashlib,subprocess,json,base64,zlib
from pathlib import Path
from collections import Counter
from itertools import product
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P));from geometry import *;from marked import fixed
a=argparse.ArgumentParser();a.add_argument('--full',type=Path,default=P.parent/'2027-01-02-ordinary-eighteen-full-cover');a.add_argument('--edge',type=Path,default=P.parent/'2027-01-02-ordinary-eighteen-edge-ledger');a=a.parse_args()
D=a.full.resolve();K=a.edge.resolve();assert __debug__
for d,h in ((D,'674516f5b49aa53427247d77f9e5c6c82f9e2c2b22cdebfc69e00e3e8a82801a'),(K,'3f80ef3830c3b77bfc740489ab4a36ebbd2fa257cf56a291da7e9fb9d071adea')):
 assert hashlib.sha256((d/'SEALED.sha256').read_bytes()).hexdigest()==h
 for line in(d/'SEALED.sha256').read_text().splitlines():
  h,f=line.split();assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
subprocess.run([sys.executable,'-IBu',str(D/'verify.py'),'--up',str(K)],check=True)
sys.path.insert(0,str(K));import model
load=lambda f:json.loads(f.read_text())
rows=[z for f in load(K/'root-prices.json')['shards']for z in load(K/f)if z['finish']is None];ful=[z for f in load(D/'index.json')for z in load(D/f)];assert len(rows)==len(ful)==42
prices={}
for nm in load(P/'index.json'):
 z=load(P/nm);assert not(prices.keys()&z.keys());prices.update(z)
def fetch(k):
 return json.loads(zlib.decompress(base64.b64decode(prices.pop(k),validate=True)))
c=Counter();minimum=10**100
def account(label,n,g):
 global minimum
 assert g>0;c[label]+=1;c['columns']+=n;minimum=min(minimum,g)
for i in (21,24,27,29,30):
 v=rows[i];k=tuple(v['k']);assert k==(1,15-k[2],k[2],0) and k[2] in range(5)
 orig=sorted({s[:6]for s in model.possible(*k)if s[0]<=6 and not s[6]});r={j for j,p in v['remove']};A=[s for j,s in enumerate(orig)if j not in r and s[0]]
 z=ful[i];assert tuple(z['k'])==k and z['cases'][0][0]==0;rm,fin,end=z['cases'][0][1];assert fin is None and end is None;r={j for j,p in rm};S=[s for j,s in enumerate(A)if j not in r];assert all(1<=s[0]<=5 for s in S)
 T,st,F,row,tar,tri=build(k,S);n=len(S);d=len(T);w=d+15
 def feat(j,sg):return tuple(int(S[j][:2]==(u,sg))for u in range(1,7))
 def parts(h,signs):
  by={sg:h[6*j:6*j+6]for j,sg in enumerate(signs)}
  live=[j for j,s in enumerate(S)if s[1]not in by or by[s[1]][s[0]-1]>0]
  z=[sum((feat(j,sg)for sg in signs),())for j in range(n)];return live,z
 def dem(j,H,z):
  return tuple(a-b for a,b in zip(T,st[j]))+tar(j)+tuple(a-b for a,b in zip(H,z[j]))
 def remove(live,H,z,r,g):
  live=live.copy()
  for j,p in r:
   assert j in live
   account('root-price',*check(p,(st[v]+row(j,v,h,l)+z[v]for v in live for h,l in F(j,v)),dem(j,H,z)));live.remove(j)
  if g is not None:account('site-price',*check(g,(st[j]+z[j]for j in live),T+H))
  return live
 singles={}
 for sg in(-1,1):
  Hs=list(hists((99+sg)//2));ss=fetch(f'{i}:s:{sg}');assert [tuple(h)for h,_,_ in ss]==Hs
  for H,r,g in ss:
   H=tuple(H);live,z=parts(H,[sg]);live=remove(live,H,z,r,g)
   if g is None:singles[sg,H]=set(live)
 c['one-shore census']+=len(list(hists(49)))+len(list(hists(50)))
 for neg,pos in product((h for sg,h in singles if sg==-1),(h for sg,h in singles if sg==1)):
  H=neg+pos;key=str(i)+'-'+'-'.join(map(str,H));live,z=parts(H,[-1,1]);live=[j for j in live if j in singles[-1,neg]&singles[1,pos]]
  r,g=fetch(key+':b');live=remove(live,H,z,r,g);c['joint shore census']+=1
  if g is not None:continue
  p=fetch(key+':j')
  if p is not None:
   o=d+len(live)*w;assert len(p)==o+12*(1+len(live)) and all(type(v)is int for v in p)
   pg=p[:d]+p[o:o+12];B={j:p[d+w*a:d+w*(a+1)]+p[o+12*(a+1):o+12*(a+2)]for a,j in enumerate(live)};gap=-dot(pg,T+H);assert gap>0;nr=0
   for a,j in enumerate(live):
    assert dot(pg,st[j]+z[j])>=dot(B[j],dem(j,H,z));nr+=1
    for b in live[:a+1]:
     for h,l in F(j,b):
      val=dot(B[j],st[b]+row(j,b,h,l)+z[b])
      if j!=b:val+=dot(B[b],st[j]+row(b,j,h,l)+z[j])
      assert val>=0;nr+=1
   account('joint census price',nr,gap);continue
  SS=[S[j]for j in live];orig=fetch(key+':x');dom=[tuple(tuple(x)for x in h)for h in orig]
  new=list(populations(k,SS,H));assert len(set(new))==len(new)==len(dom) and set(new)==set(dom)
  for ind,vals in enumerate(dom):
   pp,aux=fetch(key+':f:'+str(ind));ids=[j for j,no in vals];ns=[no for j,no in vals];notempty=[SS[j]for j in ids]
   tag,nr,g=fixed(k,notempty,ns,pp,aux);account(tag,nr,g)
 print('budget',k,'verified',dict(c),'minimum gap',minimum,flush=True)
assert not prices
assert(c['one-shore census'],c['joint census price'],c['fixed-pairs'],c['two-mark'],c['anchored'])==(275,125,127,5,5)
print('PASS: the five remaining budgets are impossible. In every SRG(99,14,1,2) a coherent ordinary family has at most seventeen axes.')
