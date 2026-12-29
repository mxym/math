from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
P=Path(__file__).resolve().parent
with TemporaryDirectory()as td:
 exe=Path(td)/'native'
 run(['c++','-O3','-std=c++17',str(P/'actual.cpp'),'-o',str(exe)],check=True)
 for i,tot in [(1,(88,1431,0,0,0,0)),(2,(536,4256,0,12288,0,0)),(3,(536,0,0,0,0,0))]:
  result=run([str(exe),str(i)],capture_output=True,text=True,check=True)
  rows=[list(map(int,l.split()[3:])) for l in result.stdout.splitlines()]
  assert len(rows)==(7 if i==1 else 6)
  assert tuple(map(sum,zip(*rows)))==tot,(rows,tot)
  print('type',i,'parity layers',len(rows),'complete counts',tot)
print('PASS: no nonunit orthogonal triple at any 028 without raw 026 or any genuine 230.')
