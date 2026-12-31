#!/usr/bin/env python3
"""Rebuild the eleven blind P4+P3 hosts and both loads of a putative high Y."""
from pathlib import Path
from hashlib import sha256
import argparse,sys,os,tempfile,subprocess as sp
h=Path(__file__).resolve().parent
def run(*s,**kw): return sp.run(list(map(str,s)),check=True,**kw)
def checksum(p):return sha256(Path(p).read_bytes()).hexdigest()
def rs(p):return [tuple(map(int,l.split())) for l in open(p)]
ap=argparse.ArgumentParser()
ap.add_argument('--role',choices=['leaf','four'],help='independent branch replay')
ap.add_argument('--front-only',action='store_true')
opt=ap.parse_args()
with tempfile.TemporaryDirectory() as z:
 os.chdir(z)
 def mk(n):run('g++','-O3','-std=c++17',h/(n+'.cpp'),'-o',n)
 def execute(n,f,out):
  with open(f)as r,open(out,'w')as w:run('./'+n,stdin=r,stdout=w)
 mk('blind')
 run(sys.executable,'-IB',h/'decks.py')
 with open('raw','w')as w:run('./blind',input='7 10 17 96 1 2 4 4\n',text=True,stdout=w)
 assert sum(1 for _ in open('raw'))==166184
 run(sys.executable,'-IB',h/'can.py','p','raw','blindp7.can')
 assert checksum('blindp7.can')=='89af620958d1fb25a870349e3ffab6221f3ad34cef3d1443555e6d30046afd66'
 assert len(rs('blindp7.can'))==41410
 for tr,nam,n1,n2,h1,h2 in [
  ('leaf','',39371,12174,'6d2eb147cdbb2760689286146f07948e8d6b0cd2682ee14fac690c5031ac3b8f','10672b0e19bb78524ace0e115cfd48ffdb6ae345728018b248d75f7ae087285c'),
  ('four','Four',7478,8707,'a6f45c0fe378c47a231bf81ddc8edbfec4e1166bf28bba8499a34ba96a42fa53','0caa597796890bb2d1f256c99204d323088829eeb0e7db391dfe66223b3a7517')]:
  if opt.role not in (None,tr):continue
  for n,f,out,count,key in [('pathHigh'+nam,'blindp7.can','roles',n1,h1),('pathC8'+nam,'roles','core',n2,h2)]:
   mk(n);execute(n,f,out);rr=rs(out);actual=sha256(b'\n'.join(' '.join(map(str,k)).encode()for k in sorted(rr))+b'\n').hexdigest();print('exact physical-set SHA',tr,out,len(rr),len(set(rr)),actual,flush=True);assert len(rr)==len(set(rr))==count and actual==key
  print('PASS physical front',tr,n1,n2,flush=True)
  if opt.front_only:continue
  mk('pathReal'+nam);execute('pathReal'+nam,'core','end')
  results=rs('end');cores=rs('core')
  assert [r[0]for r in results]==list(range(n2))
  assert all(len(r)==17 and r[1]==cores[i][0] and r[3]==sum(r[5:]) and r[4]==r[5] for i,r in enumerate(results))
  receipt=sha256(b'\n'.join(' '.join(map(str,k+row[2:])).encode()for k,row in sorted(zip(cores,results)))+b'\n').hexdigest()
  assert receipt==('9a6cec10f77d7ba32318e816a71e2d2df31751c9f2e5ae6fee64b1c2e2e231f7' if tr=='leaf' else '6afbf469cab6a9cf176c9aa8b9344d7c9652ad511ca501d007db6eeca160ad09')
  failed=[r[0] for r in results if r[4]]
  pins=sum(r[2]for r in results);graphs=sum(r[3]for r in results)
  print('real boards',tr,pins,graphs,'owners sent onward',len(failed),flush=True)
  if tr=='leaf':assert (pins,graphs,sum(r[4] for r in results),len(failed))==(65424114,1072549,21,14)
  if tr=='four':assert (pins,graphs,len(failed))==(3301818,69222,0)
  if failed:
   assert tr=='leaf'
   with open('remain','w')as w:
    for i in failed: print(*cores[i],file=w)
   mk('pathReal19');execute('pathReal19','remain','final');aa=rs('final');assert len(aa)==len(failed)
   for j,(i,r) in enumerate(zip(failed,aa)):
    assert len(r)==17 and r[0]==j and r[1:4]==results[i][1:4] and r[3]==sum(r[5:]) and r[4]==r[5]==0
   print('PASS all residual physical boards: no dimension, node or slot-limit counted as an exclusion')
  print('CLOSED',tr,flush=True)
