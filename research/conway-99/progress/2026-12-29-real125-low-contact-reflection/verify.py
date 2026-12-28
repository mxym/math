from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from fractions import Fraction as F
import os,sys,shutil,hashlib
p=Path(__file__).resolve().parent
with TemporaryDirectory() as t:
 os.chdir(t)
 for f in ['one.py','sym.py']:shutil.copy(p/f,f)
 run([sys.executable,'one.py'],check=True)
 assert len(Path('gamma3.txt').read_text().splitlines())==752
 for name,src,inp,out in [('pos','positive.cpp','gamma3.txt','label'),('canon','gamcanon.cpp','label','rep'),('join','low.cpp','rep','arcs')]:
  run(['c++','-std=c++17','-O2',str(p/src),'-o',name],check=True)
  with open(inp,'rb')as a,open(out,'wb')as b:run(['./'+name],stdin=a,stdout=b,check=True)
 rows=[q.split()for q in Path('arcs').read_text().splitlines()]
 assert all(x[0]=='R' for x in rows) and len(rows)==18
 assert [sum(int(r[i]) for r in rows) for i in [4,5,6]]==[82,0,0]
 from itertools import product,combinations
 from math import comb
 def cases(t):return [(c,u,v) for c,u,v in product(range(3),repeat=3) if u+v+2*c==8-2*t and max(u,v)+comb(c,2)<=2]
 assert cases(0)==[] and set(cases(1))=={(1,2,2),(2,1,1)}
 for c,u,v in cases(1):
  assert 19-(2+v)-comb(c,2)==15==19-(2+u)-comb(c,2)
 rows=[set(range(5))-{i,(i+1)%5}for i in range(5)]
 for i,j in combinations(range(5),2):
  if len(rows[i]&rows[j])!=1:continue
  price=[(x,y)for x,y in combinations(range(5),2)if len(rows[x]&rows[y])==1 and (x,y)!=(i,j)]
  assert len(price)==4 and sorted(sum(z in w for w in price)for z in range(5))==[1,1,2,2,2]
  assert sum(i not in w and j not in w for w in price)==2
 print('PASS: unconditioned tau=0 closed, tau=1 two cap cases; double pentagon/path checks; 4008 orientations ->18 ->82 ->0 for four consecutive A2.')
