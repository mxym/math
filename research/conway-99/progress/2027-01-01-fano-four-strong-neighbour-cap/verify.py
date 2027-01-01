from pathlib import Path
from tempfile import TemporaryDirectory
import sys,hashlib,subprocess
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from charts import load,charts
sha=['3a2f658bac8679b996cb64a936776bce42d72d80cc93c5483e0d6b628e7e78f6','0ac48a511de23d8e31c7fa2bbc668f79ae953823fad1fe0c2cdf23d2e503fbb8']
expect=['PASS 28800 bound 374 host-gram 26062 parity 938 post-bound 1332 post-parity 8 priced 86','PASS 17280 bound 650 host-gram 14094 parity 794 post-bound 1564 post-parity 22 priced 156']
def run():
 book=load(Path(sys.argv[1]).resolve()/'boards.py')
 with TemporaryDirectory()as t:
  root=Path(t);exe=root/'core';subprocess.run(['c++','-std=c++17','-O3',P/'core.cpp','-o',exe],check=True)
  for i in ((int(x) for x in sys.argv[2:]) if len(sys.argv)>2 else range(2)):
   assert i in(0,1);q=root/'chart';charts(book,('aadbabbaaa','aadbabdaaa')[i],q);assert hashlib.sha256(q.read_bytes()).hexdigest()==sha[i]
   r=subprocess.run([exe,q,P/('prices'+str(i+1)+'.txt')],capture_output=True,text=True,check=True).stdout.strip();print(r,flush=True);assert r.split(' | ')[0]==expect[i]
if __name__=='__main__':run()
