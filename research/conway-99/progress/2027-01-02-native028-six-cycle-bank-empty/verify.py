from pathlib import Path
from hashlib import sha256
import tempfile,subprocess,sys,os
root=Path(__file__).resolve().parent;sys.path.insert(0,str(root))
assert sha256((root/'strips2.py').read_bytes()).hexdigest()=='4bd0d16c56440273e29914d96061ac70c212ed6f7e2c5019cef7b93ac2ec4557'
import strips2 as S
def edges(m):
 e=(len(m)+1)//2
 return {tuple(sorted((m[a],m[b])))for a,b in [(0,1),(1,2)]+[(i,i+1)for i in range(3,2*e-1,2)]}
def run():
 expect={(4,1):(9,8,0,0),(4,2):(33,264,24,12),(5,2):(94,0,0,0),(5,3):(275,584,0,0)}
 with tempfile.TemporaryDirectory() as wd:
  exe=Path(wd)/'exact'
  subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O2',str(root/'exact.cpp'),'-o',str(exe)],check=True)
  for e in (4,5):
   D=S.strips(e)
   for d in (e-3,e-2):
    ls,_=S.go(e,d,D);rows=[' '.join(map(str,(n,i,t,*a[2],*b[2])))for n,(a,b,i,t) in enumerate(ls)]
    data=f'{len(rows)} {e} {d}\n'+'\n'.join(rows)+'\n'
    lines=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(lines)==len(ls)
    c=[0]*3; live=[]
    for n,(rec,line) in enumerate(zip(ls,lines)):
     typ,id,*s=line.split();assert typ=='TAG' and int(id)==n and len(s)==3
     s=list(map(int,s));assert s[0]>=s[1]>=s[2]>=0
     for j in range(3):c[j]+=s[j]
     if s[2]:
      a,b,i,dt=rec;assert (e,d)==(4,2) and not ({(1,2),(2,4)} & (edges(a[2])|edges(b[2])))
      live.append((n,*s))
    assert (len(ls),*c)==expect[e,d],(e,d,c)
    print('e,d,input, named cores, one side, both sides',e,d,len(ls),*c,'with zero C6 marks on every two-sided survivor',flush=True)
 # Universal lower bound using single-path capacity one. Stronger row
 # shown conditionally if no single-path C6 receipt exists either.
 for singmax in (1,0):
  vals=[]
  for g3 in [0]+list(range(4,31,2)):
   for c in range(1+int(g3>=8)+1):
    if c>1 or (c and g3<8):continue
    g1=30-g3
    v=(2*g1*singmax)//3-2*g1+12*c
    vals.append((c,(82-v+3)//4))
  assert (min(k for c,k in vals if c==0),min(k for c,k in vals if c))==(21,18)
 print('PASS')
if __name__=='__main__':run()

