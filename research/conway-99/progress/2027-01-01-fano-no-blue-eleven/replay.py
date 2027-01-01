"""From zero. Optional [lo,hi) slices rebuild the full front but only replay the named final interval."""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import sys,subprocess
P=Path(__file__).resolve().parent
U=Path(sys.argv[1]).resolve();V=Path(sys.argv[2]).resolve()
sys.path[:0]=[str(P),str(V)]
from inputs import prep
from front import compute
def run():
 L=compute();assert len(L)==281
 lo,hi=map(int,sys.argv[3:]) if len(sys.argv)>3 else (0,len(L));assert 0<=lo<hi<=len(L)
 tails={132,261,105,168,214,247,160,221};good=Counter()
 with TemporaryDirectory()as tmp:
  path=Path(tmp);e0=path/'fast';e1=path/'full'
  for x,f in [(e0,'shore11.cpp'),(e1,'geoc11.cpp')]:subprocess.run(['c++','-O3','-std=c++17',str(P/f),'-o',x],check=True)
  for i in range(lo,hi):
   s,_=L[i];assert prep(s,i,path)
   x=e1 if i in tails else e0
   t=subprocess.run([x,path/f'{i}.iv','200000000'],text=True,capture_output=True)
   assert t.returncode==0 and (t.stdout.startswith('RESULT 0 ')or t.stdout.strip()=='EMPTY unary'),(i,t.returncode,t.stdout[-500:],t.stderr[-500:])
   good[x.name]+=1
   print('verified',i,x.name,t.stdout.strip(),flush=True)
 print('PASS 262868 => 702 => 281; tested interval',lo,hi,dict(good),flush=True)
if __name__=='__main__':run()
