from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import runpy,sys
from math import comb
P=Path(__file__).resolve().parent
F=runpy.run_path(str(P/'front.py')); E=runpy.run_path(str(P/'exact.py'))
assert len(F['getcols']())==70
if '--terminal' not in sys.argv:
 assert F['run'](4)==[]
 assert F['run'](7)==sorted(tuple(sorted(E['board'](c)))for c in range(16))
with TemporaryDirectory()as td:
 exe=str(Path(td)/'core')
 run(['g++','-std=c++17','-O2',str(P/'core.cpp'),'-o',exe],check=True)
 s=run([exe],capture_output=True,text=True,check=True).stdout.splitlines()
 ns=[list(map(int,[p[1],p[3],p[5],p[7]]))for row in s if ' nodes 'in row for p in[row.split()]]
 assert [t[0]for t in ns]==list(range(16)) and all(v==231 and v<k for _,v,n,k in ns) and sum(t[2]for t in ns)==96
 assert len(list(E['read'](s)))==96
 assert E['allverify'](s)==[32,64]
print('PASS t0=8/6/0 marks, t4 at most one mark')
