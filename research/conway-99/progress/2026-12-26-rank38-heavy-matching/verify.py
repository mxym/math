"""Pure finite Gram/graph verifier and exact original charts. No graph candidate is assumed."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from hashlib import sha256
from math import comb
import runpy,sys
assert __debug__
base=Path(__file__).resolve().parent
A=runpy.run_path(str(base/'a13.py'))
def ranks(n,cap):
 for a in range(n+1):
  for b in range(a,n+1):
   c=n-a-b
   if c<b:continue
   parts=(a,b,c);W=sum(comb(s,2)for s in parts)
   if W<=cap:yield parts,n-sum(s%7==6 for s in parts)-2*(cap-W)
def high():
 assert min(v for p,v in ranks(11,17))==7
 assert 55-17==40-11//3+1 and 78-25==56-13//3+1
 assert [p for p,v in ranks(13,26)if v<=6]==[(4,4,5)]
 assert A['rank']([[1+int(i==j)for j in range(5)]for i in range(5)])==5
 assert A['enum']([4,4,4],[(0,1,2)])=={11:324}
 assert A['enum']([3,3,5],[(0,1),(0,1)])=={10:4,11:12,12:4,13:8}
 assert A['enum']([3,4,4],[(0,1),(0,2)])=={11:618,12:324,13:1512}
 assert 324+4+12+4+8+618+324+1512==2806
 z=27;tab=[z]
 for n in range(14,18):
  z=(n*z+n-3)//(n-2);tab.append(z)
 assert tab==[27,32,37,43,49]
 for k,M in [(13,97),(11,82),(7,52)]:
  assert [(a,b)for a in range(k+1)for b in range(30)if not(a==k and b)and 8*k-a+b+a//2<=M]==[(k,0)]
  assert 7*k+(k-2)//2+2>M and 7*k+(k-3)//2+3>M and k-int(k%7==1)>6
def charts(f):
 t=f.read_text().splitlines();n,m=map(int,t[0].split());L=[]
 for line in t[1:]:
  y=list(map(int,line.split()));assert len(y)==6*m
  L.append(tuple(sorted(tuple(y[i:i+6])for i in range(0,len(y),6))))
 assert len(L)==n
 return sorted(L)
def main():
 high()
 cfg=[(14,31,13,2745,228,'b31b2b2825545ecadb36c9ab3d2daf363ac63ab932e0aa927e698988bff64d21')]
 cfg.append((15,35,11,1222,230,'b37771a8f3e5d6c0979fab6ca265897001220dae978d19af507c496ef3f73b5f'))
 if len(sys.argv)>1:
  assert len(sys.argv)==6
  p=Path(sys.argv[5]);assert sha256(p.read_bytes()).hexdigest()=='e8a44dcbda2aeebfbaa3a2302b757dbab0a98f89cdfcec678192ed74c910188a'
  old=runpy.run_path(str(p))
 with TemporaryDirectory()as t:
  e=Path(t)/'m0';run(['c++','-std=c++17','-O3',str(base/'verify.cpp'),'-o',str(e)],check=True)
  for m,u,k,num,L,h in cfg:
   p=base/f'charts{m}.txt';assert sha256(p.read_bytes()).hexdigest()==h
   c=charts(p);assert len(c)==num
   if len(sys.argv)>1:assert c==sorted(old['charts'](m,u))
   line=run([str(e),str(k)],input=p.read_bytes(),capture_output=True,check=True).stdout.decode().splitlines()[0]
   assert line.startswith(f'm/k {m} {k} charts {num} low {L} surviving 0 income');print(line,flush=True)
 for t in range(19):
  for k in range(1+min(t,{18:1,17:4,16:7,15:10,14:12}.get(t,t))):
   assert 2*k>=3*(t+k)-55 and k>=2*(t+k)-40
 assert 55*4158==228690 and 40*4158==166320
 print('PASS exact no-K4 tariff and complete heavy-switch entire-rank chart.')
if __name__=='__main__':main()
