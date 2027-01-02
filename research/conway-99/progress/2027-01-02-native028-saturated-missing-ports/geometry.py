from pathlib import Path
from hashlib import sha256
import tempfile,subprocess,sys,os
root=Path(__file__).resolve().parent;sys.path.insert(0,str(root))
import strips as S
from single import gen
def run():
 assert list(gen(4))==[] and list(gen(5))==[(((1,1),(4,4),(0,1),(2,2),(3,4)),3,0,1)]
 print("one path: e4/d1 zero; e5/d2 only (2,2)-paid fifth-edge profile")
 expect={(4,1):(9,38,0,0),(4,2):(37,0,0,0),(5,1):(0,0,0,0),(5,2):(102,0,0,0),(5,3):(412,0,0,0)}
 with tempfile.TemporaryDirectory() as wd:
  exe=Path(wd)/'exact'
  subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O2',str(root/'core.cpp'),'-o',str(exe)],check=True)
  for e in (4,5):
   D=S.strips(e)
   for d in range(1,e-1):
    ls,_=S.go(e,d,D);rows=[' '.join(map(str,(n,i,t,*a[2],*b[2])))for n,(a,b,i,t) in enumerate(ls)]
    data=f'{len(rows)} {e} {d}\n'+'\n'.join(rows)+'\n'
    lines=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(lines)==len(ls)
    c=[0]*3; live=[]
    for n,(rec,line) in enumerate(zip(ls,lines)):
     typ,id,*s=line.split();assert typ=='TAG' and int(id)==n and len(s)==3
     s=list(map(int,s));assert s[0]>=s[1]>=s[2]>=0
     for j in range(3):c[j]+=s[j]
     assert s[1:]==[0,0]
    assert (len(ls),*c)==expect[e,d]
    print(e,d, len(ls), *c, flush=True)
 print("PASS: all marked faulty path frames have no extension.")

if __name__=='__main__':run()
