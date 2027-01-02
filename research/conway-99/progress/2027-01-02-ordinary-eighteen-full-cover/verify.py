"""Zhang, Yongxian. Exact checker for the coherent ordinary eighteen-family ledger."""
from pathlib import Path
from functools import lru_cache
import argparse,hashlib,json,sys,subprocess
P=Path(__file__).resolve().parent
a=argparse.ArgumentParser();a.add_argument('--up',type=Path,default=P.parent/'2027-01-02-ordinary-eighteen-edge-ledger')
D=a.parse_args().up.resolve();assert __debug__
assert hashlib.sha256((D/'SEALED.sha256').read_bytes()).hexdigest()=='3f80ef3830c3b77bfc740489ab4a36ebbd2fa257cf56a291da7e9fb9d071adea'
for line in (D/'SEALED.sha256').read_text().splitlines():
 h,f=line.split();assert hashlib.sha256((D/f).read_bytes()).hexdigest()==h
subprocess.run([sys.executable,'-IBu',str(D/'verify.py')],check=True)
sys.path.insert(0,str(D));import model
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def stat(s):return model.station(s)+(s[1]*s[0]**2,)
def target(k,E):return model.rooted(k,[],None)[1][:9]+(E,)+model.rooted(k,[],None)[1][10:]+(0,)
def demand(k,T,s):
 m,e,c,b,g,t=s;q=9-t
 return tuple(x-y for x,y in zip(T,stat(s),strict=True))+(14,14-2*t,-4*m,3*e*q+k[0],15*m,m*(m+14),50*m-m*m,-e*m,-q*m,4*m,m*(m-1)//2-c,b,g,-e*m*m,-e*m*m)
def flags(k,s,z):
 if s[0]==z[0] in(0,6):return
 for h,l in model.flags(*k,s,z):
  if s[1]!=z[1] or l<=1:yield h,l
def flag(s,z,h,l):
 n,f,aa,bb,gg,dp=z;e=s[1]
 return stat(z)+(h,h*e*f,h*e*f*n,h*f*(9-dp),l,l*l,l*n,l*f,l*(9-dp),h*l,h*l*(l-1)//2,h*(l-1)*(l-2)//2*bool(l),int(h and f!=e and not l),l*l*f,l*n*f)
def groups(mode,s):
 m,e,c,b,g,k=s
 return ((e,m),(e,m,k),(e,m,c,b),s,(e,),(e,k),((e,m) if m<=3 else(e,m,k,c)))[mode] if mode!=3 else(e,m,k,c,b,g)
def ip(p):assert all(type(x)is int for x in p)
def ledger(k,E,S,rec):
 T=target(k,E);d=len(T);live=list(range(len(S)));nr=nd=0;gap=10**60
 cut,final,word=rec
 for j,p in cut:
  ip(p);assert j in live;val=dot(p,demand(k,T,S[j]));assert val<0;gap=min(gap,-val)
  for b in live:
   for h,l in flags(k,S[j],S[b]):
    assert dot(p,flag(S[j],S[b],h,l))>=0;nr+=1
  live.remove(j)
 if final is not None:
  assert word is None;ip(final);val=dot(final,T);assert val<0;gap=min(gap,-val)
  for j in live:assert dot(final,stat(S[j]))>=0;nd+=1
  return len(cut),nr,nd,gap
 if word is None:
  assert E==0 and k[0]==1 and k[3]==0 and k[2]<=4 and all(1<=S[j][0]<=5 for j in live)
  return len(cut),nr,nd,gap
 mode,p=word;ip(p);q=d+15;G=sorted({groups(mode,S[j]) for j in live});assert len(p)==d+len(G)*q
 cap={g:p[d+q*i:d+q*(i+1)]for i,g in enumerate(G)}
 val=dot(T,p[:d]);assert val<0;gap=min(gap,-val)
 for idx,j in enumerate(live):
  x=S[j];px=cap[groups(mode,x)]
  assert dot(stat(x),p[:d])>=dot(demand(k,T,x),px);nd+=1
  for k0 in live[:idx+1]:
   y=S[k0];py=cap[groups(mode,y)]
   for h,l in flags(k,x,y):
    v=dot(px,flag(x,y,h,l))
    if j!=k0:v+=dot(py,flag(y,x,h,l))
    assert v>=0;nd+=1
 return len(cut),nr,nd,gap
src=json.loads((D/'root-prices.json').read_text());raw=[]
for f in src['shards']:raw+=json.loads((D/f).read_text())
base=[v for v in raw if v['finish']is None];assert len(base)==42
index=json.loads((P/'index.json').read_text());ALL=[]
for f in index:ALL.extend(json.loads((P/f).read_text()))
assert len(ALL)==42
nrec=0;res=[];excluded=[]
for i,z in enumerate(base):
 k=tuple(z['k']);S=sorted({s[:6] for s in model.possible(*k) if s[0]<=6 and not s[6]});omit={u for u,p in z['remove']};S=[s for j,s in enumerate(S)if j not in omit]
 src=ALL[i];assert tuple(src['k'])==k
 es=list(range(1+int(k[1]>=7)));assert es==[v[0]for v in src['cases']]
 for E,r in src['cases']:
  sel=[s for s in S if s[0] or E and s[1]==1];assert type(E)is int
  assert r is not None
  res.append(ledger(k,E,sel,r));nrec+=1
  if r[1] is not None or r[2] is not None:excluded.append((i,E))
print('budgets',len(base),'sign/empty subcases',nrec,'integer exclusions',len(excluded),'root eliminations',sum(x[0]for x in res),'root flags',sum(x[1]for x in res),'terminal columns',sum(x[2]for x in res),'minimum exact gap',min(x[3]for x in res),flush=True)
expected=[(i,e)for i,z in enumerate(base)for e in range(1+int(z['k'][1]>=7))];rem=[(i,e)for i,e in expected if(i,e)not in excluded];assert len(expected)==nrec==75 and len(excluded)==70 and rem==[(21,0),(24,0),(27,0),(29,0),(30,0)]
print('PASS: all 99 vertices are occupied (each 1..5), 50+49 sign classes, no triple edge, and at most 4 of 153 pairs meet on a nonedge. Five necessary budgets remain.')
