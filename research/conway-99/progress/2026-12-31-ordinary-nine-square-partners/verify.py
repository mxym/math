from pathlib import Path
import json,sys,subprocess,tempfile,hashlib
from itertools import combinations
from collections import Counter
P=Path(__file__).resolve().parent
ALL=(1<<16)-1
def ids(m):
 while m:
  b=m&-m;yield b.bit_length()-1;m-=b
def rows(s):
 out=[]
 for l in s.splitlines():
  if not l.startswith('DECKID '):continue
  _,id,*fs=l.split();vv=[]
  for f in fs:
   k,x=f.split(':');a,b,c,d=map(int,x.split(','));vv.append((int(k),a|b<<64,c|d<<64))
  out.append((int(id),vv))
 return out
def built(k):return A+data[k]
def prep(v,deck=1819):
 N=built(deck)
 for i in range(16):N[i]|=sum(1<<j for j in range(16,99)if N[j]>>i&1)
 dom0=[(i,(a,b))for i,a,b in v]
 def check(h,k):
  x,y=h;u,v=k
  for t in range(2):
   if t:u,v=v,u
   a=x&u;b=y&v;c=x&v;d=y&u;z=a|b;w=c|d
   if max(a.bit_count(),b.bit_count())<=1:continue
   if a.bit_count()>2 or b.bit_count()>2 or c.bit_count()>1 or d.bit_count()>1:return 0
   for i in ids(z):
    q=b if a>>i&1 else a
    if N[i]&w or q&(-1 if i<16 else ALL)&~N[i]:return 0
   for sa,A0,B0 in [(0,a,b),(1,b,a)]:
    if A0.bit_count()==2:
     e,g=ids(A0);needs=N[e]&N[g]
     if needs&ALL&~B0:return 0
     if needs&(x if sa==0 else y) or needs&(u if sa==0 else v):return 0
     if (B0|needs).bit_count()>2:return 0
  return 1
 def checkat(h,n,v):
  p,q=h;u=(N[n]&p).bit_count();w=(N[n]&q).bit_count();return u<=4 and w<=4 and not ((u and v==1)or(w and v==-1)or(v==0 and max(u,w)>2))
 dg=[]
 for i,(jj,h) in enumerate(dom0):
  group=[]
  for n in range(16,99):
   opts=[]
   for d in (0,1,-1):
    if (h[0]>>n&1 and d!=1)or(h[1]>>n&1 and d!=-1)or not checkat(h,n,d):continue
    hh=h[0]|(1<<n if d==1 else 0),h[1]|(1<<n if d==-1 else 0)
    if any(not check(k,hh)for j,(_,k)in enumerate(dom0)if j!=i):continue
    opts.append(d)
   group.append(opts)
  dg.append(group)
 return N,dom0,dg,check
def costs(N,P0,ds,i,yy):
 # Just the 16 edge rows and two color totals. Optimize each outer station independently.
 h=P0[i][1];g=[int(h[0]>>j&1)-int(h[1]>>j&1)for j in range(16)]
 rhs=[-4*g[k]-sum(g[j]for j in ids(N[k]&ALL)) for k in range(16)]+[8-g.count(1),8-g.count(-1)]
 goal=sum(x*y for x,y in zip(yy,rhs))
 signed=[]
 for k,opts in enumerate(ds[i],16):
  if not opts:return 1
  a=sum(yy[t]for t in ids(N[k]&ALL));b=yy[16];c=yy[17]
  signed.append(min(a*d+b*(d==1)+c*(d==-1)for d in opts))
 return sum(signed)-goal
with tempfile.TemporaryDirectory()as tmp:
 d=Path(tmp);subprocess.run([sys.executable,'-IB',str(P/'hosts.py'),str(d/'hosts')],check=True)
 s=(d/'hosts').read_text().splitlines();A=list(map(int,s[0].split()));assert int(s[1])==48 and int(s[50])==243
 data={}
 for l in s[51:]:
  k,*m=map(int,l.split());assert len(m)==83;data[k]=m
 subprocess.run(['c++','-std=c++17','-O2',str(P/'caps.cpp'),'-o',str(d/'caps')],check=True)
 with (d/'hosts').open()as f:z=subprocess.run([str(d/'caps'),'10'],stdin=f,check=True,stdout=subprocess.PIPE,text=True).stdout
 stats=[list(map(int,l.split()))for l in z.splitlines()if not l.startswith('DECKID ')]
 assert len(stats)==243 and all(i==t and k in data and n==136 for t,(i,k,n,a)in enumerate(stats))
 assert sum(x[-1]for x in stats)==8 and stats[-1]==[242,1819,136,8]
 rr=rows(z);cert=json.loads((P/'terminal.json').read_text());assert len(rr)==len(cert)==8
 for j,((k,bb),(id,ii,target,price))in enumerate(zip(rr,cert)):
  assert k==1819 and [t for t,_,_ in bb]==id and id[ii]==target
  N,P0,ds,_=prep(bb,k);gap=costs(N,P0,ds,ii,price);assert gap>0;print('terminal',j,'strict',gap,flush=True)
 print('PASS all 243 x 136, only eight propagated terminal groups; no ten adjacent-opposition partners.')
