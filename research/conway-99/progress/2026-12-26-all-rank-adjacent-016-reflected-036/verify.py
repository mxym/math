from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run,Popen,PIPE
import sys
base=Path(__file__).resolve().parent
with TemporaryDirectory() as out:
 exe=Path(out)/'proof'
 run(['c++','-std=c++17','-O3',str(base/'check.cpp'),'-o',str(exe)],check=True)
 with Popen([sys.executable,'-B',str(base/'mothers.py')],stdout=PIPE)as p:
  run([str(exe)],stdin=p.stdout,check=True)
  assert p.wait()==0
print('PASS: no reflected clean adjacent-double 036 is a sum of two real 016s.')
