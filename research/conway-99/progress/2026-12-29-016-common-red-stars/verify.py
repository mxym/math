from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from collections import Counter
import sys
P=Path(__file__).resolve().parent;A=Path(sys.argv[1] if len(sys.argv)>1 else '../2026-12-29-016-full-outer-red-degree').resolve()
with TemporaryDirectory()as d:
 w=Path(d);run([sys.executable,'-IB',str(A/'prepare.py')],cwd=w,check=True)
 run(['g++','-O3','-std=gnu++17',str(P/'check.cpp'),'-o',str(w/'check')],check=True)
 with (w/'deckinput_full.txt').open()as f:
  ans=run([str(w/'check')],cwd=w,stdin=f,text=True,capture_output=True,check=True).stdout
 a={int(s[1]):int(s[5])for line in ans.splitlines() if (s:=line.split())[0]=='deck'}
 assert sorted(a)==list(range(243)) and max(a.values())==8 and ans.endswith('DONE\n')
 print('PASS 243 full physical exterior decks; degree upper histogram',sorted(Counter(a.values()).items()),'; 2Be<=8D.')
