"""From zero; exact local rank-38 two-Fano capacity. Uses the archived heavy-case generators."""
from pathlib import Path
from itertools import product
from subprocess import run
import runpy,hashlib,tempfile,os,sys
p=Path(__file__).resolve().parent
d=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p.parent/'2026-12-31-fano-square-no-three-heavy'
def pinned(file,sha):
 b=file.read_bytes();assert hashlib.sha256(b).hexdigest()==sha;return b
pinned(d/'verify.py','988eef6254c22f8d6a3f3ebaee921bca42ffb3a78af781a65bb2ee7763e81c58')
prefix=pinned(d/'stars.cpp','29dd03ebb56d13650ab5e59a87d29b803b4692f0977586b44d6d0d1e5a1039d3').decode().split('int main(int argc')[0]
g=runpy.run_path(d/'verify.py')
ps,z,first,ms,inv=g['tables'](1)
qs,zz,_,cs,ii=g['tables'](0)
assert len(first)==34 and len(qs)==5184 and len(ps)==576
with tempfile.TemporaryDirectory()as tmp:
 os.chdir(tmp);Path('stars.cpp').write_text(prefix+(p/'suffix.cpp').read_text())
 run(['c++','-O3','-std=c++17',str(p/'front.cpp'),'-o','front'],check=True);run(['c++','-O3','-std=c++17','stars.cpp','-o','stars'],check=True)
 with open('mixed34.in','w')as f:
  print(*g['base'](3),file=f)
  for pp in (first,qs):
   print(len(pp),file=f)
   for a,b in pp:print(*a,*b,file=f)
 with open('maps','w')as f:
  for w,s,t in product(range(8),range(2),range(2)):print(*cs[w,s,t],file=f)
  for pp in first:
   h=z[pp];fix=[];orbit=set()
   for w,a,b,c,x in product(range(8),range(2),range(2),range(2),range(2)):
    v=ms[w,a,b][h]
    if x:v=inv[v]
    orbit.add(v)
    if v==h:fix.append((4*w+2*a+c,4*w+2*b+c,x))
   assert len(orbit)*len(fix)==128
   print(len(orbit),len(fix),file=f)
   for tt in fix:print(*tt,file=f)
 with open('mixed34.in')as f,open('root','w')as o:run(['./front'],stdin=f,stdout=o,check=True)
 with open('root')as f:run(['./stars'],stdin=f,check=True)
print('PASS: mixed triple impossible; with the rank-free and all-heavy results each alternating square is on at most two physical Fano axes at rank 38.')
