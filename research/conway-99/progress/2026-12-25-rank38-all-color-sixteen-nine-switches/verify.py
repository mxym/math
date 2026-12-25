from itertools import product
from functools import lru_cache
from math import comb
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from importlib.util import spec_from_file_location,module_from_spec
from subprocess import run
import sys
assert __debug__
base=Path(sys.argv[3])
assert sha256((base/'frames.py').read_bytes()).hexdigest()=='8f0023f93c41be5f71bef68ec13f4db0b6925922091ed364a35aa153adf226de'
sp=spec_from_file_location('frame',base/'frames.py');fr=module_from_spec(sp);sp.loader.exec_module(fr)
def charts():
 fb=fr.fb
 six=fb.six(16,35);assert [(ns,h,c)for ns,h,c in six if h>1]==[]
 digs=[y for y in product(range(7),repeat=6)if sum(x*x for x in y)%7==4 and sum(x>0 for x in y)>1]
 out=set()
 for ns,off,c in six:
  if off>1:continue
  for ng in product(*(range(n//2+1)for n in ns)):
   co=sum(n*(n-1)+3*j*(n-j)for n,j in zip(ns,ng))
   if co>35 or any(ns[i]==ns[i+1]and ng[i]<ng[i+1]for i in range(5)):continue
   for y in digs if off else [(0,)*6]:
    if co+sum((n-j)*d+j*(-d%7)for n,j,d in zip(ns,ng,y))>35:continue
    out.add((off,tuple(sorted((n-j,j,min(d,-d%7)if n==2*j else d)for n,j,d in zip(ns,ng,y)))))
 assert len(out)==26
 return [f'16 16 NUM 142 35 46 {len(out)}']+[' '.join(map(str,(off,*(i for triple in z for i in triple))))for off,z in sorted(out)]


def main():
 assert fr.pr.Tu(16,3)==35 and fr.pr.L(16)==46
 a=list(fr.cases4(16,35));assert len(a)==18 and not any(c for d,p,c,h in a)
 assert sum(fr.four_rows(16,35,d,p,h)for d,p,c,h in a)==5070
 b=list(fr.fb.cases(16,35));assert len(b)==24 and sum(fr.fb.enumeration(16,35,*r)for r in b)==2315
 expected={1:[(0,0,1,126),(0,1,0,124),(1,0,0,136)],
           2:[(0,0,2,135),(0,1,1,133),(0,2,0,134)]}
 sig={1:(783,101,35,818),2:(1488,279,48,1712)}
 rows='\n'.join(charts())+'\n'
 with TemporaryDirectory()as tmp:
  exe=Path(tmp)/'face';run(['c++','-std=c++17','-O3',str(Path(__file__).with_name('faces.cpp')),'-o',str(exe)],check=True)
  for k in (1,2):
   out=run([str(exe)],input=rows.replace('NUM',str(k)),text=True,check=True,capture_output=True).stdout.splitlines()
   scores=[tuple(map(int,(v[1],v[2],v[3],v[5])))for v in (line.split()for line in out)if v[0]=='r7/r8/r9']
   assert scores==expected[k] and tuple(map(int,out[-1].split()[1:]))==(k,)+sig[k]
 # Extremal lower bill for fixed actual radii classes (10 denotes anything >=10).
 from itertools import combinations_with_replacement as cm,combinations
 for rad in cm(range(7,11),10):
  rr=[x for x in rad if x<10];cost=sum(rad);lower=112
  for x in rr:lower=max(lower,{7:136,8:124,9:126}[x])
  for x,y in combinations(rr,2):lower=max(lower,143 if x==7 else {(8,8):134,(8,9):133,(9,9):135}[x,y])
  assert lower+cost>212 or rad==(10,)*10 and lower+cost==212
 # Matching envelope, plus degree>=2 deletion increases 3N-4m by >=2.
 for t in range(19):
  cap={16:9,17:4,18:1}.get(t,t)
  for k in range(min(cap,t)+1):
   m=t+k;assert 11*k>=14*m-255
   assert 3*k+int((t,k)==(15,14))+2*int((t,k)==(15,15))>=4*m-73
 assert 255*4158==1060290 and 73*4158==303534
 print('PASS all-rank38 16 groups <=9 switches; one and two specified cheap directions cover all radii, with actual 7/7 orthogonality veto. 11N>=14B-1060290, and 3N+K29+2K30>=4B-303534.')
if __name__=='__main__':main()
