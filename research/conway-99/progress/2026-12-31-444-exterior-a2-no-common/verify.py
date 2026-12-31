from pathlib import Path
import subprocess as S,tempfile,itertools as I,sys
d=Path(__file__).absolute().parent
gu=(10,17,96,1,2,4,4)
with tempfile.TemporaryDirectory()as t:
 def exe(n):
  p=Path(t)/n;S.run(['g++','-O2','-std=c++17',d/(n+'.cpp'),'-o',p],check=True);return p
 def run(p,*args,data=None):return S.run([p,*args],input=data,text=True,capture_output=True,check=True)
 cores=run(exe('core'));assert cores.stderr.splitlines()==['2 170 0 0','3 0 0 0']
 boards=sorted(set(tuple(map(int,s.split()[1:]))for s in cores.stdout.splitlines()));assert len(boards)==170 and all(len(b)==7 for b in boards)
 cells=run(exe('cells'));assert cells.stderr.splitlines()==['8 192 7','10 480 6'];p=Path(t)/'cells.txt';p.write_text(cells.stdout)
 rows=[]
 for B in boards:
  for pi in range(8):
   L=[x for x,xp in enumerate(B)if xp>>pi&1];assert len(L)==3
   for o in L:
    a,b=sorted(set(L)-{o})
    if gu[o].bit_count()>1 or (gu[o]>>a&1)or(gu[o]>>b&1):continue
    rows.append([len(rows),o+8,a+8,b+8,*B,*[3 if i==pi else 1 for i in range(8)]])
 assert len(rows)==1436
 live=run(exe('groups'),p,data=''.join(' '.join(map(str,v))+'\n' for v in rows));res=[list(map(int,s.split()))for s in live.stdout.splitlines()]
 assert res==[[i,0]for i in range(1436)]
 print('PASS broad 170 unmarked 15-site profiles, 1436 leaf/triple roles; all 480 labelled / six unlabelled (plus transposes) 6+6 groups covered; no common-positive A2')
