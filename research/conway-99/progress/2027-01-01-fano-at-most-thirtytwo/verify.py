from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
p=Path(__file__).resolve().parent
with TemporaryDirectory() as t:
 exe=Path(t)/'replay'
 run(['c++','-std=c++17','-O3',str(p/'verify.cpp'),'-o',str(exe)],check=True)
 for a in (1,2):run([str(exe),str(a)],check=True)
print('PASS: both weak anchor types have no extensions; rank-38 Fano count at most 32.')
