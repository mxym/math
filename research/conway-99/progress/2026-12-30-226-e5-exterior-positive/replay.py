import importlib.util,os,shutil,subprocess,sys,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory()as w0:
 w=Path(w0)
 for f in ('boards.py','export.py'):shutil.copy2(here/f,w/f)
 subprocess.run([sys.executable,'-B','export.py'],cwd=w,check=True)
 (w/'prices').write_bytes(b''.join(z.read_bytes()for z in sorted(here.glob('tariff-*.txt'))))
 subprocess.run(['g++','-std=c++17','-O3',str(here/'replay.cpp'),'-o',str(w/'replay')],check=True)
 with (w/'side.in').open('rb')as f:subprocess.run([str(w/'replay'),str(w/'prices')],stdin=f,check=True)
