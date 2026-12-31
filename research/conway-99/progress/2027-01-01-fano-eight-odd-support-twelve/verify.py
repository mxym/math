"""Create all marked domains and verify each terminal RUP, without libraries."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run,PIPE
from argparse import ArgumentParser
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import pattern,configs,fields
from cnf import make
ap=ArgumentParser();ap.add_argument('--case',nargs=2,type=int,help='check only a specified zero-based type and orbit');opt=ap.parse_args()
if not __debug__:raise RuntimeError('do not disable assertions')
base=Path(__file__).resolve().parent
with TemporaryDirectory() as tmp:
 tdir=Path(tmp)
 for prog in ['truelearn','rupcheck']:
  run(['g++','-O3','-std=c++17',base/(prog+'.cpp'),'-o',tdir/prog],check=True)
 count=total=0; inventory=[]
 for t,bits in enumerate(('0000010000000010110010101101','0000010010001110100110110101')):
  G=pattern(bits); choices=configs(G)
  assert (len(choices),sum(choices.values()))==[(14,204),(9,114)][t]
  for j,(key,m)in enumerate(sorted(choices.items())):
   if opt.case and opt.case!=[t,j]:continue
   signs=fields(G,key)[:-1]
   assert len(signs)==(59 if len(key)==1 else 58)
   assert all(sum(s[i]!=0 for s in signs)==14 for i in range(8))
   assert all(sum(a*b for a,b in zip((s[i]for s in signs),(s[k]for s in signs)))==2*G[i][k]for i in range(8)for k in range(i))
   C=make(signs,2);fname=tdir/'case.cnf';pf=tdir/'case.rup'
   with fname.open('w')as o:
    print('p cnf',C.n,len(C.c),file=o)
    for c in C.c:o.write(' '.join(map(str,c))+' 0\n')
   with fname.open('rb')as i,pf.open('wb')as o:run([tdir/'truelearn'],stdin=i,stdout=o,stderr=PIPE,check=True)
   with pf.open('rb')as i:r=run([tdir/'rupcheck',fname],stdin=i,stdout=PIPE,check=True).stdout.decode().split()
   assert r[:2]==['RUP','verified'] and tuple(map(int,r[2:4]))==(C.n,len(C.c)) and int(r[4])>0
   count+=1;total+=m;inventory.append((t,j,int(r[4])))
   print(t,j,m,C.n,len(C.c),r[4],'RUP PASS',flush=True)
 assert (count,total)==(23,318) if not opt.case else count==1
 print('PASS',count,'orbits;',total,'charts after a harmless common sign;',sum(k for t,j,k in inventory),'RUP additions.')
