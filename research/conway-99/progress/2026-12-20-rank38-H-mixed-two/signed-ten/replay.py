"""Run in an empty directory with the H+B pair-11.txt, anchor_verify.py, and the standard-library prepare_grams.py."""
from pathlib import Path
import sys,subprocess
def cmd(*args):subprocess.run(args,check=True)
def capture(*args):
 r=subprocess.run(args,text=True,capture_output=True,check=True);print(r.stdout,flush=True);return r.stdout
for c in ('000','029'):cmd(sys.executable,'allowed.py','pair-11.txt',f'anchor-observations-{c}.tsv')
cmd(sys.executable,'input.py')
if not Path('pair-11.gram').exists():cmd(sys.executable,'prepare_grams.py')
cmd(sys.executable,'gram.py');cmd('g++','-O3','-std=c++17','sign5.cpp','-o','five');cmd('g++','-O3','-std=c++17','join.cpp','-o','join')
tab={(0,1):(729,75482811,16,43075),(0,2):(1224,24155037,0,18861),(0,3):(269,25910,0,25),(29,1):(2946,16708298,2,5668),(29,2):(3583,15408308,1,7459),(29,3):(654,140382,0,52)}
for c,expected in [(0,[1311409,1311409]),(29,[1094678,1168720])]:
 raw=capture('./five',f'sign5-{c}.txt','2000000000',f'sign5-{c}').splitlines();out=[list(map(int,v.split()))for v in raw]
 assert [v[0]for v in out]==[1,-1]and all(v[2]<2000000000 for v in out)and [v[3]for v in out]==expected
 for e in (1,2,3):
  o=capture('./join',str(c),str(e));line=[v.split()for v in o.splitlines()if v.startswith('final ')];assert len(line)==1
  v=line[0];assert (int(v[1]),int(v[2]),int(v[10]))==(c,e,0)and tuple(int(v[i])for i in [4,6,8,12])==tab[c,e]
print('Both scalar charts excluded.')
