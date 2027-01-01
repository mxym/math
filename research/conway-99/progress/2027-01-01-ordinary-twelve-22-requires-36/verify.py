from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse, subprocess, sys
D=Path(__file__).resolve().parent
P=argparse.ArgumentParser();P.add_argument('--workdir',type=Path);P.add_argument('--stop-after-boards',action='store_true')
a=P.parse_args()
def run(w):
 w.mkdir(parents=True,exist_ok=True)
 def cc(name):
  dest=w/name;subprocess.run(['g++','-std=c++17','-O3','-march=native','-D_GLIBCXX_ASSERTIONS',str(D/(name+'.cpp')),'-o',str(dest)],check=True);return dest
 subprocess.run([sys.executable,'-IB',str(D/'charges.py')],check=True)
 data=w/'boards.g6'
 with data.open('w')as f:r=subprocess.run([cc('boards')],text=True,stdout=f,stderr=subprocess.PIPE,check=True)
 h=sha256(data.read_bytes()).hexdigest();lines=[r.stderr.strip(),h+'  boards.g6']
 target=(D/'expected.txt').read_text().splitlines()
 assert lines==target[:2]
 print(*lines,sep='\n',flush=True)
 if not a.stop_after_boards:
  with data.open()as f:r=subprocess.run([cc('two')],stdin=f,text=True,stdout=subprocess.PIPE,check=True)
  assert r.stdout.strip().splitlines()==target[2:];print(r.stdout.strip());print('PASS')
if a.workdir:run(a.workdir.resolve())
else:
 with TemporaryDirectory()as w:run(Path(w))
