from pathlib import Path
from collections import Counter
import subprocess,tempfile
from frames import paired
P=Path(__file__).resolve().parent
def check():
 bs=paired();assert len(bs)==589
 inp='589\n'+''.join(' '.join(map(str,[i,*b,sum(1<<j for j in r)]))+'\n'for i,(b,r)in enumerate(bs))
 with tempfile.TemporaryDirectory()as d:
  z=Path(d)/'verify';subprocess.run(['c++','-std=c++17','-O3',str(P/'check.cpp'),'-o',str(z)],check=True)
  rows=[tuple(map(int,s.split()))for s in subprocess.run([str(z)],input=inp,text=True,stdout=subprocess.PIPE,check=True).stdout.splitlines()]
 scope={(i,j,k)for i in range(589)for j in range(-1,3)for k in range(j,3)}
 assert len(rows)==len(scope)==5890 and {r[:3]for r in rows}==scope
 sums=Counter()
 for i,j,k,t,u,z,internal in rows:
  assert internal==36 and z==0
  key='none'if k<0 else 'one'if j<0 else 'same'if j==k else 'distinct'
  sums[key]+=u
 assert sums=={'none':2586995,'one':407100,'same':527,'distinct':2473}
 print('PASS all 5890 five-pair triangle strata, four-root traces',dict(sums),'to zero; positive-control equalities',589*36)
if __name__=='__main__':check()
