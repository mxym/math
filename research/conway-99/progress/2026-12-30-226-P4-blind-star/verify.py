from pathlib import Path
import subprocess,tempfile,json,itertools
src=Path(__file__).resolve().parent
def main():
 for phase in (0,1):
  for alpha,beta in itertools.product(range(2,14), repeat=2):
   # h-neighbors 0=u,1=v; alpha,beta may coincide, are neither of those.
   a=[int(t==0 or t==alpha) for t in range(14)];b=[int(t==1 or t==beta) for t in range(14)]
   Bu=[int(t==0)-int(t==beta) for t in range(14)]
   Cu=[int(t==1)-int(t==alpha) for t in range(14)]
   for t in range(14):
    D=3*int(t in (0,1))-int(t in (0,1))-a[t]-b[t]
    assert D==Bu[t]+Cu[t]
 for k in [14,15]:
  for p,n in itertools.product(range(2*k+1),repeat=2):
   for d,e in itertools.product(range(2),repeat=2):
    if p+n+4*(d+e)==2*k and p+2*d==n+2*e:
     if d+e==1:assert n+p==2*k-4
     if d*e:assert n==p==k-4
 for s,k in [(14,15),(15,14)]:
  assert 58-2*s==2*k and 2*k+23-28 in (23,25)
  assert 2*k+46-4-56==(16 if s==14 else 14)
  assert 22-s-7== (1 if s==14 else 0)
  assert 2*k-28==(2 if s==14 else 0)
 assert 2*7*3*2*4*(10-2)==2688
 with tempfile.TemporaryDirectory() as w:
  tmp=Path(w);subprocess.run(['node',str(src/'cat18.cjs')],cwd=w,check=True,stdout=subprocess.DEVNULL)
  rows=json.loads((tmp/'core18.json').read_text())
  assert len(rows)==26
  subprocess.run(['c++','-std=c++17','-O2',str(src/'reverse.cpp'),'-o',str(tmp/'reverse')],check=True)
  data=''.join(' '.join(map(str,row))+'\n' for row in rows)
  lines=subprocess.check_output([str(tmp/'reverse')],input=data,text=True).splitlines()
  assert lines[25]=='id 25 cumul 37284'
  assert lines[26:]==['heights 1,1 co0 caps1 = 528','heights 1,1 co1 caps0 = 16080','heights 1,2 co0 caps2 = 60','heights 1,2 co1 caps1 = 4054','heights 1,2 co2 caps0 = 6224','heights 2,1 co0 caps2 = 60','heights 2,1 co1 caps1 = 4054','heights 2,1 co2 caps0 = 6224']
 print('PASS blind-star; middle doubles and Fano8x8 tariff; regenerated 26 supports / 37284 signed color profiles / only 11,12,21')
if __name__=='__main__':main()
