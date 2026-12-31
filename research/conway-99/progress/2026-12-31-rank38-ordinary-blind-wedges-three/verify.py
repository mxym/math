#!/usr/bin/env python3
"""Native stand-alone from-zero interval audit. All UNKNOWN outcomes go on the worklist."""
from pathlib import Path
import sys,subprocess as sp,tempfile,os,argparse,hashlib,shutil
h=Path(__file__).resolve().parent;sys.path.insert(0,str(h))
import front
ap=argparse.ArgumentParser();ap.add_argument('--from-zero',action='store_true');ap.add_argument('--domain',type=Path);ap.add_argument('--deck',type=Path);ap.add_argument('--range',nargs=2,default=[0,129945],type=int);ap.add_argument('--no-pre',action='store_true');ap.add_argument('--no-price',action='store_true')
o=ap.parse_args();a,b=o.range;assert 0<=a<b<=129945
if not o.from_zero:p=o.domain.resolve();d=o.deck.resolve()
def runexe(k,args,data):return sp.run(['./'+k,*map(str,args)],input=''.join(data),text=True,check=True,stdout=sp.PIPE).stdout.splitlines()
with tempfile.TemporaryDirectory()as tmp:
 os.chdir(tmp)
 if o.from_zero:front.build();front.emit();p=Path('hub-seat-t0.in')
 else:shutil.copy(d,'blinddecks.dat')
 if o.from_zero: assert front.domainhash(p,129945)=='9b82f16c14ddc37b637453345ff13bca45c6c41fd584644ef8db3b6f570ee812'
 else: assert front.h(p)=='ffc968c2f363d7228baf970c0c4a3fe2a9620c2af39c807e63a4015f667313be'
 assert Path('blinddecks.dat').read_text().splitlines()[0]=='13568 19712 21248 27136 39424 42496 43264 54272 71 60 163 90 149 105 142 240'
 data=p.read_text().splitlines(keepends=True)[a:b]
 todo=list(range(len(data))); stats=[0,0,0];leaves=unknown=0
 if not o.no_pre:front.make('pre35')
 if not o.no_price:front.make('hubnewprice')
 front.make('board')
 for number,(prog,args,skip)in enumerate([('pre35',[],o.no_pre),('hubnewprice',[35],o.no_price),('board',[0],False)]):
  if skip:continue
  nxt=[]
  for start in range(0,len(todo),120):
   group=todo[start:start+120];res=runexe(prog,args,[data[i]for i in group]);assert len(res)==len(group)
   for j,(i,l)in enumerate(zip(group,res)):
    z=list(map(int,l.split()));d=list(map(int,data[i].split()))
    if number in (0,1):
     assert z[:3]==[j,d[0],d[2]] and len(z)==(4 if number==0 else 7)
     yes=z[3 if number==0 else 4]>0
    else:
     assert z[:10]==[d[0],d[2],*d[-8:]] and len(z)==24
     assert z[10]==sum(z[12:]) or (z[10]==-1 and z[11]==0)
     leaves+=max(0,z[10]);yes=z[11]==0
     if not yes:print('UNRESOLVED phase',a+i,'actual candidate seatings',z[11],flush=True);unknown+=z[11]
    if yes:stats[number]+=1
    else:nxt.append(i)
  todo=nxt;print('phase stage',number,'excluded',stats[number],'remain',len(todo),flush=True)
 print('interval',a,b,'total',b-a,'excluded',stats,'enumerated canonical S41',leaves,'unresolved phases',len(todo),'unresolved boards',unknown,flush=True)
 if todo:raise SystemExit(2)
 assert sum(stats)==b-a
 print('PASS entire indicated interval only',flush=True)
