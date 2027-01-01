from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
here=Path(__file__).resolve().parent
with TemporaryDirectory() as t:
 exe=Path(t)/'mixed-four'
 run(['g++','-O2','-std=c++17',str(here/'verify.cpp'),'-o',str(exe)],check=True)
 p=run([str(exe)],capture_output=True,text=True,check=True)
 lines=(p.stdout+p.stderr).splitlines()
 assert lines[0]=='signed C8 automorphisms 8; directed (+,-) edge orbit sizes 8,8,8,8'
 assert [int(t.split()[1]) for t in lines if t.startswith('cumulative')]==[23616,42112,60608,100064]
 assert lines[-1]=='4 abstract split classes / 100064 diagrams / 100064 no initial conflicts / 0 survive'
 for line in lines: print(line)
