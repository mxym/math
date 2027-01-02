import os,subprocess,tempfile,sys
from pathlib import Path
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here))
import strips2 as s
with tempfile.TemporaryDirectory() as td:
 exe=str(Path(td)/'exact')
 subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17',str(here/'exact.cpp'),'-o',exe],check=True)
 for e,d,nS,ns,njoin,npre,counts in ((4,1,26,36,9,10,[24,0,0]),(5,2,28,80,94,142,[400,0,0])):
  D=s.strips(e);ls,marks=s.go(e,d,D)
  assert (len(D),sum(map(len,D.values())),len(ls),marks['norm'])==(nS,ns,njoin,npre)
  rows=[]
  for tag,(a,b,i,dt) in enumerate(ls):
   assert len(a[2])==len(b[2])==2*e-1
   rows.append(' '.join(map(str,(tag,i,dt,*a[2],*b[2]))))
  src=f'{njoin} {e} {d}\n'+'\n'.join(rows)+'\n'
  out=subprocess.run([exe],input=src,text=True,capture_output=True,check=True).stdout.splitlines()
  assert len(out)==njoin
  total=[0]*3
  for tag,line in enumerate(out):
   m,z,a,b,c=line.split(); assert m=='TAG' and int(z)==tag
   for i,u in enumerate((a,b,c)):total[i]+=int(u)
   assert b==c=='0'
  assert total==counts,(e,total)
  print(e,d,'strip cores, strips, norm survivors, full input, old cores, one/two full families:',nS,ns,npre,njoin,*total)
for c in (0,1):
 vals=[4*g//3+2*g-(2*g+2)//3+12*c for g in range(31-8*c)]
 worst=max(vals); assert worst==(70 if c else 80)
 assert (82-worst+3)//4==(3 if c else 1)
 print('C8 present',bool(c),'net ceiling without double grids',worst,'required double grids',(82-worst+3)//4)
# The nonempty simple cubic case has at least four g3 vertices.
assert max(4*g//3+2*g-(2*g+2)//3 for g in range(27))==68
assert 68+4*3<82<=68+4*4
print('Nonempty g3: >=3 double grids, >=4 if no heavy C8')
print('PASS')

