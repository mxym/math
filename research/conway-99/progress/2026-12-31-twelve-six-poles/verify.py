"""An ordinary-integer, from-scratch coverage and short-field audit."""
from pathlib import Path
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
import json
pairs=[3,5,9,6,10,12]
def wing(i):
 allow=(15^(1<<((i+2)%4)));root=1<<i
 for n in (0,2,4,6):
  for O in combinations_with_replacement([0]+[b for b in pairs if b&allow==b],n):
   p=O.count(0);a=2+p-n//2
   if a<0:continue
   single=tuple((4 if j==i else 5 if allow>>j&1 else 0)-a*(allow>>j&1)-sum(w>>j&1 for w in O)for j in range(4))
   if min(single)<0:continue
   assert sum(single)+a+n==10 and p<=5
   yield (O,p,a,single)
W=[tuple(wing(i))for i in range(4)]
def canonical(C):
 S=tuple(row[0]for row in C)
 for a in range(4):
  for d in (-1,1):
   T=[None]*4
   for i,O in enumerate(S):T[(a+d*i)%4]=tuple(sorted(sum(1<<((a+d*j)%4)for j in range(4)if k>>j&1)for k in O))
   if tuple(T)<S:return False
 return True
def wings(pre,t,minus):
 if len(pre)==4:
  if not t and canonical(pre):yield pre
  return
 for w in W[len(pre)]:
  p=w[1];nz=len(w[0])-p
  if p<=t and nz<=minus and t-p<=5*(3-len(pre)):yield from wings(pre+(w,),t-p,minus-nz)
def overlap(C,i,bits):
 O,p,a,_=C[i];return (a if (bits>>(i+2)%4)&1==0 else 0)+sum(b&bits==bits for b in O)

import collections,itertools,functools,subprocess,tempfile,hashlib,sys
@functools.lru_cache(None)
def far(f,r):
 out=[]
 for miss in itertools.combinations_with_replacement(range(4),r):
  Z=[15^(1<<k)for k in miss]
  for mult in itertools.product(*(range(2-sum(k&b==b for k in Z))if b in(5,10)else range(4-sum(k&b==b for k in Z))for b in pairs)):
   if sum(mult)*2!=20-f-2*r:continue
   y=tuple(5-sum(k>>j&1 for k in Z)-sum(h for b,h in zip(pairs,mult)if b>>j&1)for j in range(4))
   assert sum(y)==f-r
   if min(y)>=0:out.append((mult,y,miss))
 return out
def gen(t):
 for C in wings((),t,12-t):
  f=12-sum(len(w[0])for w in C);assert f>=0
  for r in range(min(f,(20-2*t-f)//2)+1):
   for mult,y,miss in far(f,r):
    Z=tuple(15^(1<<k)for k in miss);ok=True
    for k,b in enumerate(pairs):
     farc=mult[k]+sum(m&b==b for m in Z);vw=[overlap(C,i,b)for i in range(4)if not (b>>((i+2)%4)&1)];assert len(vw)==2;a,d=vw
     if b in (5,10):ok &=3<=a+d+farc<=6
     else:ok &=abs(a-d)<=1 and a+d+farc<=10 and(farc<3 or min(a,d)>=3)
    if ok:yield C,mult,y,miss
def board(C,mult,y,miss):
 c=Counter()
 def add(s,n):
  assert n>=0
  if n:c[tuple(s)]+=n
 def role(i,m,n):add([-int(j==i)for j in range(4)]+[-(m>>j&1)for j in range(4)],n)
 for i in range(4):add([3 if i==j else -((i-j)%2)for j in range(4)]+[0 if i==j else -1 if (i-j)%4==2 else 1 for j in range(4)],1)
 for i in range(4):add([-int(j in(i,(i+1)%4))for j in range(4)]+[-1]*4,1)
 for i,(O,p,a,single)in enumerate(C):
  for b,n in collections.Counter(O).items():role(i,b,n)
  for j,n in enumerate(single):role(i,1<<j,n)
  role(i,15^(1<<((i+2)%4)),a)
 for b,n in zip(pairs,mult):role(-1,b,n)
 for d in miss:role(-1,15^(1<<d),1)
 for j,n in enumerate(y):role(-1,1<<j,n)
 role(-1,0,51-sum(mult)-len(miss)-sum(y));assert sum(c.values())==99
 return c
Q=(1,1,1,1,2,2,2,2)
def dot(a,b):return sum(i*j for i,j in zip(a,b))
def deny(q,n):
 q=abs(q);return n<11*q or (q==0 and (0<n<14 or n in(16,24,26)))or(q==1 and n<=21)or(q==2 and(n<=24 or n in(28,30)))
def fast(d,pool):
 rows=list(d);ns=list(d.values());fs=[]
 for co in pool:
  q=dot(Q,co);zs=[dot(s,co) for s in rows];n=sum(k*z*z for k,z in zip(ns,zs))
  if deny(q,n):return 'field'
  fs.append((q,n,zs))
 for q,n,zs in fs:
  for v in zs:
   for a in(-1,1):
    if deny(q+a,n+23+2*a*(7*v+2*q)):return 'one'
 return 'check'
def packet(d):
 N=list(d.values());S=list(d);assert sum(N)==99 and all(v>0 for v in N)
 G=[[sum(n*s[i]*s[j] for s,n in d.items())for j in range(8)]for i in range(8)]
 assert [sum(n*s[i]for s,n in d.items())for i in range(8)]==[-11*q for q in Q]
 assert [G[i][i] for i in range(8)]==[23]*4+[26]*4 and all(S[i][i]==3 for i in range(4))
 return ' '.join(map(str,[len(N),*(v for rr in G for v in rr),*(v for rr,n in d.items()for v in(n,*rr))]))
def main():
 here=Path(__file__).resolve().parent;third=here/'third.cc';assert hashlib.sha256(third.read_bytes()).hexdigest()=='f6afcc4edb2b989ae9812d7b345cf1652c1fde2cef23f93aeaeeed839525f5a7'
 t=6;pool=json.loads((here/'directions.json').read_text());assert all(len(c)==8 for c in pool)
 c=Counter();lines=[];roles=[];ids=[]
 for ix,(C,m,y,z) in enumerate(gen(t)):
  d=board(C,m,y,z);ws=[sum(s[4:])-sum(s[:4])for s in d];N=list(d.values())
  assert sum(n for n,w in zip(N,ws)if w==1)==t and sum(n for n,w in zip(N,ws)if w%2)==12 and sum(n for n,w in zip(N,ws)if w==-3)==len(z)
  r=fast(d,pool);c[len(z),sum(y)+len(z),r]+=1
  if r=='check':lines.append(packet(d));roles.append((len(z),sum(y)+len(z)));ids.append(ix)
 assert len(lines)==503 and sum(c.values())==5648
 with tempfile.TemporaryDirectory() as td:
  exe=Path(td)/'third';subprocess.run(['c++','-std=c++17','-O3',str(third),'-o',str(exe)],check=True)
  p=subprocess.run([str(exe)],input='\n'.join(lines)+'\n',text=True,capture_output=True,check=True);res=p.stdout.splitlines();assert len(res)==len(lines)
  if len(sys.argv)>1:Path(sys.argv[1]).write_text(''.join(json.dumps([i,row])+'\n'for i,row in zip(ids,res)))
 kill=Counter();live=[]
 for ix,k,v,packed in zip(ids,roles,res,lines):
  l=int(packed.split(maxsplit=1)[0])
  x=v.split();assert x==['NONE']or(len(x)==2 and x[0]=='EMPTY' and int(x[1])>0)or(len(x)==3 and x[0]=='LIVE' and int(x[1])>=0 and l>=8 and len(x[2])==l*(l+1)//2 and set(x[2])<=set('0123')),v
  kill[k[0],x[0]]+=1
  if x[0]=='LIVE':assert k[0]==0;live.append(ix)
 assert len(live)==80 and sum(v for (_,st),v in kill.items()if st=='NONE')==354 and sum(v for (_,st),v in kill.items()if st=='EMPTY')==69
 print('CHARTS',sorted(c.items()));print('THREE STATIONS',sorted(kill.items()),'TOTAL',sum(c.values()),'remaining',len(live))
 print('ZERO-POLE NECESSARY INDICES',*live)
if __name__=='__main__':main()
