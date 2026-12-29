from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
here=Path(__file__).resolve().parent
def main():
 full='--literal' in sys.argv
 with TemporaryDirectory() as temp:
  exe=Path(temp)/'check';inp=Path(temp)/'words'
  subprocess.run(['g++','-std=c++17','-O3',str(here/'propagate.cpp'),'-o',str(exe)],check=True)
  with inp.open('wb')as f:
   p=subprocess.run([sys.executable,'-IB',str(here/'domain.py')]+(['--all']if full else []),stdout=f,stderr=subprocess.PIPE,check=True)
  import ast
  stat=ast.literal_eval(p.stderr.decode().strip())
  if not full:assert stat=={'j8':14756,'signed':1400,'marked':3970}
  with inp.open('rb')as f:t=subprocess.run([str(exe)],stdin=f,stdout=subprocess.PIPE,check=True).stdout.decode().strip()
  n=stat['marked'];assert t==f'{n} 0 3:{n}'
  print(stat,t,'PASS')
if __name__=='__main__':main()
