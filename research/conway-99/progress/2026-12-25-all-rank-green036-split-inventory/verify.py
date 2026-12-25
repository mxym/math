from pathlib import Path
from tempfile import TemporaryDirectory
import shutil, subprocess, os, sys
here=Path(__file__).resolve().parent
def run(*cmd):subprocess.run(list(cmd),check=True)
with TemporaryDirectory() as temp:
 os.chdir(temp);t=Path(temp)
 for name in ('localprice.json','multicut.json','cap.txt'):shutil.copy(here/name,t/name)
 run(sys.executable,'-B',here/'profiles.py')
 for f,o in [('split','survivors'),('list','survivors2')]:
  run('c++','-std=c++17','-O2',here/(f+'.cc'),'-o',t/f);run(t/f,t/'charts.txt',t/o)
 assert (t/'survivors2').read_bytes()==(t/'survivors').read_bytes()
 assert len((t/'charts.txt').read_text().splitlines())==2506
 key=[int(l.split()[0])for l in (t/'splits.txt').read_text().splitlines()];assert len(key)==len(set(key))==33
 run(sys.executable,'-B',here/'profiles.py')
 run(sys.executable,'-B',here/'receipts.py')
