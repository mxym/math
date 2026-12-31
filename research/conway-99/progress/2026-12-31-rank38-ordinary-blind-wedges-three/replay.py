#!/usr/bin/env python3
"""Disjoint exact replay by differential method: route bytes only choose a test."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import subprocess as sp,tempfile,os,argparse,sys,base64,zlib
h=Path(__file__).resolve().parent;sys.path.insert(0,str(h))
import front,shards
ap=argparse.ArgumentParser()
ap.add_argument('--domain',type=Path,help='optional previously fully generated phase table, checked order-free by its entire hash')
ap.add_argument('--range',nargs=2,type=int,default=(0,129945),metavar=('A','B'),help='half-open interval in the sorted complete literal table')
ap.add_argument('--method',type=int,choices=range(4),help='check only phases assigned this method within the interval')
opt=ap.parse_args();lo,hi=opt.range;assert 0<=lo<hi<=129945
d=opt.domain and opt.domain.resolve()
with tempfile.TemporaryDirectory() as tmp:
 os.chdir(tmp)
 if d is None:front.build();front.emit();d=Path('hub-seat-t0.in')
 assert front.domainhash(d,129945)=='9b82f16c14ddc37b637453345ff13bca45c6c41fd584644ef8db3b6f570ee812'
 data=sorted(d.read_bytes().splitlines())
 # Only the physical F matrix (first line) is consulted by each terminal.
 Path('blinddecks.dat').write_text('13568 19712 21248 27136 39424 42496 43264 54272 71 60 163 90 149 105 142 240\n')
 C=zlib.decompress(base64.b85decode(b''.join((h/'routes.b85').read_bytes().split())))
 assert len(C)==129945 and set(C)=={0,1,2,3}
 totals,receipt=shards.verify(data,C)
 used=leaves=0
 for k,exe in enumerate(('pre35','hubfast','hubnewprice','board')):
  sub=[i for i in range(lo,hi) if C[i]==k and opt.method in (None,k)]
  if not sub:continue
  front.make(exe)
  args=[[[]],[[35],[45]],[[35],[45]],[[0]]][k]
  for start in range(0,len(sub),256):
   idx=sub[start:start+256]
   for par in args:
    if not idx:break
    out=sp.run(['./'+exe,*map(str,par)],input=b'\n'.join(data[i]for i in idx)+b'\n',stdout=sp.PIPE,check=True).stdout.splitlines()
    assert len(out)==len(idx);pending=[]
    for j,(i,row)in enumerate(zip(idx,out)):
     a=list(map(int,row.split()));p=list(map(int,data[i].split()))
     if k==3:
      assert len(a)==24 and a[:10]==[p[0],p[2],*p[-8:]]
      assert a[10]==sum(a[12:]) or (a[10]==-1 and a[11]==0)
      ok=a[11]==0;leaves+=max(a[10],0)
     else:
      assert len(a)==(4 if k==0 else 7) and a[:3]==[j,p[0],p[2]]
      ok=a[3 if k==0 else 4]>0
     if ok:used+=1
     else:pending.append(i)
    idx=pending
   if idx:raise RuntimeError(('unproved literal rows',k,idx))
  print('verified method',k,len(sub),'complete',flush=True)
 assert used==sum(opt.method in(None,C[i]) for i in range(lo,hi))
 if lo==0 and hi==len(C) and opt.method in (None,3):assert leaves==totals[4]
 if (lo%1000)==0 and (hi%1000==0 or hi==len(C)) and opt.method in (None,3):assert leaves==sum(int(l.split()[6]) for l in receipt if lo<=int(l.split()[0])<hi)
 print('PASS actual interval',lo,hi,'method',opt.method,'phases',used,'canonical 41-seatings',leaves,flush=True)
