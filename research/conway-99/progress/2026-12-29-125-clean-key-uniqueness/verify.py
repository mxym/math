"""Build the complete finite cover from zero, with two exact independent rank methods."""
import os
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

src=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix='hoffman-clean-') as dd:
 d=Path(dd)
 def call(args,**kw):
  return subprocess.run(args,check=True,cwd=d,text=True,**kw)
 for f in ('canon36','capsjoin','rank52','independent52'):
  call([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(src/(f+'.cpp')),'-o',str(d/f)])
 call([sys.executable,'-B',str(src/'c0source.py'),'1','0'])
 count=0
 with (d/'single-21.txt').open('w') as out:
  for t,(f,n) in enumerate([('1-none',11),('0-cap',1),('0-cross',9)]):
   ll=(d/('mother-'+f+'.txt')).read_text().splitlines();assert len(ll)==n
   for l in ll:
    assert len(l.split())==20
    print(count,t,l,file=out);count+=1
 assert count==21
 with (d/'isomom.txt').open('w') as o:call([sys.executable,'-B',str(src/'isomom.py')],stdout=o)
 with (d/'single-21.txt').open() as s:
  rows=call([str(d/'canon36')],stdin=s,capture_output=True).stdout.splitlines()
 assert len(rows)==22 and rows[-1]=='orbits 40283'
 vv=[list(map(int,l.split())) for l in rows[:-1]]
 assert [r[0] for r in vv]==list(range(21))
 tot=[sum(c) for c in zip(*(r[1:] for r in vv))]
 assert tot==[63376,17627,39104,265802],tot
 print('36-vertex cover:',*tot,'records; 40283 relabeled representatives',flush=True)
 path=d/'capjoins.txt'
 with (d/'boards36.txt').open() as s,path.open('w') as o:call([str(d/'capsjoin')],stdin=s,stdout=o)
 bins=Counter();n=0;idx=0;loc=0
 with path.open() as s:
  for l in s:
   fields=l.split()
   if fields[0]=='B':
    loc+=1;n+=1;assert len(fields)==19 and int(fields[1])==idx and int(fields[2])==loc
   else:
    assert fields[0]=='C' and int(fields[1])==idx and (fields[2]=='live')==(loc!=0)
    bins[fields[2]]+=1;idx+=1;loc=0
 assert (idx,n,dict(bins))==(40283,93888,{'empty':3593,'quart':35506,'join':650,'live':534}), (idx,n,bins)
 print('52-vertex cover:',dict(sorted(bins.items())),n,flush=True)
 with path.open() as fi:
  rr=call([str(d/'rank52')],stdin=fi,capture_output=True)
 assert not rr.stdout.strip() and rr.stderr.strip()=='exact GF101 physical52: 93888 checked, 0 rank<=44: 46:2 47:927 48:92959',rr
 print(rr.stderr.strip(),flush=True)
 with path.open() as fi:rr=call([str(d/'independent52')],stdin=fi,capture_output=True)
 assert rr.stdout.strip()=='Independent full rows: 93888; GF2 42:4 44:2142 46:52842 48:38900; GF103 47:897 48:92991',rr
 print(rr.stdout.strip(),flush=True)
 print('PASS all clean pairs on the same marked matching key are excluded, including the Hoffman receipt')
