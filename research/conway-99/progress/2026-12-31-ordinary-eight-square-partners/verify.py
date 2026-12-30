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

import math,argparse
ap=argparse.ArgumentParser();ap.add_argument("--begin",type=int,default=0);ap.add_argument("--end",type=int,default=620);ap.add_argument("--prepare-only",action="store_true");opt=ap.parse_args();assert 0<=opt.begin<opt.end<=620
with tempfile.TemporaryDirectory()as tmp:
 d=Path(tmp);subprocess.run([sys.executable,'-IB',str(P/'hosts.py'),str(d/'sqcaps.dat')],check=True)
 s=(d/'sqcaps.dat').read_text().splitlines();A=list(map(int,s[0].split()));assert int(s[1])==48 and int(s[50])==243
 data={}
 for l in s[51:]:
  k,*m=map(int,l.split());assert len(m)==83;data[k]=m
 subprocess.run(['c++','-std=c++17','-O2',str(P/'caps.cpp'),'-o',str(d/'caps')],check=True)
 with (d/'sqcaps.dat').open()as f:z=subprocess.run([str(d/'caps'),'9'],stdin=f,check=True,stdout=subprocess.PIPE,text=True).stdout
 stats=[list(map(int,l.split()))for l in z.splitlines()if not l.startswith('DECKID ')]
 assert len(stats)==243 and all(i==t and k in data and n==1640 for t,(i,k,n,a)in enumerate(stats))
 assert sum(x[-1]for x in stats)==620 and sum(x[-1]>0 for x in stats)==96
 rr=rows(z);assert len(rr)==620 and len(set((k,tuple(x[0]for x in bb))for k,bb in rr))==620
 out=d/'selected';f=out.open('w');total=0;digest=hashlib.sha256()
 for j,(k,bb)in enumerate(rr):
  if not (opt.begin<=j<opt.end):continue
  _,_,ds,_=prep(bb,k);ordr=[]
  for (ix,_,_),opts in zip(bb,ds):
   dd=[sum(bit for bit,x in ((1,0),(2,1),(4,-1))if x in l)for l in opts];assert len(dd)==83
   size=0
   for flag in (2,4):
    force=dd.count(flag);may=sum(bool(x&flag)and x!=flag for x in dd);size+=math.comb(may,5-force)if 0<=5-force<=may else 0
   line=' '.join(map(str,[j,k,ix,*dd]))+'\n';ordr.append((size,line))
  for _,line in sorted(ordr):f.write(line);digest.update(line.encode());total+=1
 f.close();assert total==9*(opt.end-opt.begin)
 if (opt.begin,opt.end)==(0,620):assert digest.hexdigest()=='dde9184b27e19b8cc52c2323865ef351751062ac3460cd581ea365ab713c5207'
 print('sources',243,'x',1640,'->620/96; signed input range',opt.begin,opt.end,digest.hexdigest(),flush=True)
 if opt.prepare_only:sys.exit(0)
 subprocess.run(['c++','-std=c++17','-O2',str(P/'signed.cpp'),'-o',str(d/'signed')],check=True)
 with out.open()as f:r=subprocess.run([str(d/'signed'),'32000'],cwd=d,stdin=f,stdout=subprocess.PIPE,text=True,check=True).stdout
 assert r.splitlines()==['ROW %d 0'%j for j in range(opt.begin,opt.end)]
 if (opt.begin,opt.end)==(0,620):print('PASS: all 620 groups have no actual completion, maximum eight adjacent-opposition ordinary partners.')
 else:print('PASS strict subrange only',opt.begin,opt.end)

