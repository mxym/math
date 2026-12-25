"""Replay with old short-circle, full-fiber, and broad-component price directories."""
from pathlib import Path
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
from itertools import product
from subprocess import run
from tempfile import TemporaryDirectory
from fractions import Fraction
import sys
assert __debug__
def load(p,n,sha):
 assert sha256(p.read_bytes()).hexdigest()==sha
 t=spec_from_file_location(n,p);m=module_from_spec(t);t.loader.exec_module(m);return m
old=Path(sys.argv[3])
# Uses unmodified old helpers, not their published assertions about six switches.
fr=load(old/'frames.py','frame','8f0023f93c41be5f71bef68ec13f4db0b6925922091ed364a35aa153adf226de')
co=load(old/'components.py','comp','3727eb4346c4a59af82808f4d60f92ff9e40078d731b267c1db5b5cb0e77afc1')
def frames():
 t,mu=17,38;fb,pr=fr.fb,fr.pr
 assert pr.Tu(t,3)>mu
 f4=list(fr.cases4(t,mu));assert len(f4)==3 and not any(c for d,p,c,h in f4)
 assert sum(fr.four_rows(t,mu,d,p,h)for d,p,c,h in f4)==99
 f5=list(fb.cases(t,mu));assert len(f5)==10 and sum(fb.enumeration(t,mu,*r)for r in f5)==653
 six=fb.six(t,mu);assert max(h for n,h,c in six)<=1
 digs=[v for v in product(range(7),repeat=6)if sum(x*x for x in v)%7==4 and sum(x>0 for x in v)>1];out=set()
 for ns,off,co in six:
  for neg in product(*(range(1+n//2)for n in ns)):
   cost=sum(n*(n-1)+3*j*(n-j)for j,n in zip(neg,ns))
   if cost>mu or any(ns[i]==ns[i+1]and neg[i]<neg[i+1]for i in range(5)):continue
   for y in digs if off else [(0,)*6]:
    if cost+sum((n-j)*d+j*(-d%7)for n,j,d in zip(ns,neg,y))>mu:continue
    out.add((off,tuple(sorted((n-j,j,min(d,-d%7)if n==2*j else d)for n,j,d in zip(ns,neg,y)))))
 assert len(out)==10
 return ['16 17 5 203 38 47 10']+[' '.join(map(str,(off,*(i for triple in a for i in triple))))for off,a in sorted(out)]
def main():
 f=frames()
 with TemporaryDirectory() as d:
  exe=Path(d)/'five';run(['c++','-O3','-std=c++17',str(Path(__file__).with_name('batches.cpp')),'-o',str(exe)],check=True)
  lines=run([str(exe)],input='\n'.join(f)+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
 want={(196,3,5,3),(198,5,5,12),(200,4,5,10),(202,0,5,1),(202,1,5,2),(203,4,4,50)}
 assert {tuple(int(y.split('=')[1])for y in z.split())for z in lines[:-1]}==want
 assert lines[-1]=='PASS mode 16, 10 native mother frames, 428 switching patterns, 284 retained, 5658 exact branch nodes.'
 assert 432-2*202==28 and 28+23+2*(-14+4)==31<33
 # Entire seven-marker price, including its actual at-most-one radius-seven correction.
 x=co.calc(10,5,3)
 assert x[18:]==[0,1,3,4,5,7,8,10,11,12,14,15,17,19,20]
 assert all(5*q>=7*m-129 and 8*q+(m==22)>=11*m-201 for m,q in enumerate(x))
 for m in range(33,200):
  q=Fraction(x[32]*m*(m-1),32*31);assert 5*q>=7*m-129 and 8*q>=11*m-201
 assert Fraction(20*2*199,32*31)>max(Fraction(7,5),Fraction(11,8))
 assert [-( -(7*b-129*4158)//5) for b in (96443,97054)]==[27744,28600]
 assert [-( -(11*b-201*4158)//8) for b in (96443,97054)]==[28140,28980]
 print('PASS: seven-marker 17 groups/5 non-seven switches pay 3 orthogonal native 028s for short toggles or 2 with a long. Across every m only a real size-22 five-edge matching can lose one. 5N>=7B-129*4158 gives 27744 / 28600 actual short pairs.')
if __name__=='__main__':main()
