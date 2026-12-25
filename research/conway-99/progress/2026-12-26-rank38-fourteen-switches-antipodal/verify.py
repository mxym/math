"""Physical 14-switch proof, the close-to-Turan stratum, and all-rank prices."""
from itertools import combinations
from pathlib import Path
from hashlib import sha256
from math import comb
from tempfile import TemporaryDirectory
from subprocess import run
import sys
assert __debug__
base=Path(__file__).resolve().parent
def read(p):
 lines=p.read_text().splitlines();n,m=map(int,lines[0].split());C=[]
 for l in lines[1:]:
  r=list(map(int,l.split()));assert len(r)==6*m
  C.append(tuple(sorted(tuple(r[j:j+6])for j in range(0,len(r),6))))
 assert len(C)==n
 return sorted(C)
def gram(m,v):
 return min(sum(x-int(x>0 and x%7==6)for x in (a,b,m-a-b))-2*(v-sum(comb(x,2)for x in (a,b,m-a-b)))for a in range(m+1)for b in range(m-a+1)if sum(comb(x,2)for x in (a,b,m-a-b))<=v)
def high():
 assert gram(13,25)==7
 # Nontripartite threshold at n13: all 25 nonzero weights are exactly one.
 assert 13*12//2-25==56-13//3+1
 assert 11-1>=9>6 # three positive part sizes totalling 11: at most one is 6 mod7
 v=26;out=[v]
 for m in range(14,18):
  v=(m*v+m-3)//(m-2);out.append(v)
 assert out==[26,31,36,42,48]
 # If 14 switches at W>=30, s+matching<=105. Only these two Fano types.
 hi=[(a,e,7*a+8*(14-a)+e)for a in range(15)for e in range(22)if not (a==14 and e)and 7*a+8*(14-a)+e+a//2<=105]
 assert hi==[(13,0,99),(14,0,98)]
 for a,e,R in hi:assert R+2+(a-2)//2>105 and R+3+(a-3)//2>105 and a-int(a%7==1)>6
 # For eleven at W>=35 and at most five sevens, save at least three matched units.
 assert [a for a in range(6)if 7*a+8*(11-a)+3<=86]==[5]
 assert 7*5+8*6==83 and all(x%7 for x in (28+2,30+2,32+2)) and 8-1>6
def main():
 high()
 cfg=[(14,29,14,'e2477111378817cfd40843457db815402c4a67ea46cf273d064d78df0746e917',290,242),(15,34,11,'77e38ee09f3a7c0f9201028bddf826f8cec449739bb906614e5f00f7129be055',346,230)]
 if len(sys.argv)>1:
  assert len(sys.argv)==6
  from importlib import util
  p=Path(sys.argv[5]);assert sha256(p.read_bytes()).hexdigest()=='e8a44dcbda2aeebfbaa3a2302b757dbab0a98f89cdfcec678192ed74c910188a'
  sp=util.spec_from_file_location('prior',p);prior=util.module_from_spec(sp);sp.loader.exec_module(prior)
 with TemporaryDirectory()as tmp:
  e=Path(tmp)/'bill';run(['c++','-std=c++17','-O3',str(base/'verify.cpp'),'-o',str(e)],check=True)
  for m,z,k,sha,n,w in cfg:
   p=base/f'charts{m}.txt';C=read(p);assert sha256(p.read_bytes()).hexdigest()==sha and len(C)==n
   if len(sys.argv)>1:
    ac=prior.A;M=prior.charts(m,z)
    assert C==sorted(M)
   o=run([str(e),str(k)],input=p.read_bytes(),capture_output=True,check=True).stdout.decode().splitlines()
   assert o[0].startswith(f'm/k {m} {k} charts {n} low {w} surviving 0 income ')
   print(o[0],flush=True)
 for t in range(19):
  for k in range(1+min(t,{14:13,15:11,16:7,17:4,18:1}.get(t,t))):
   K=int((t,k)==(15,11));m=t+k
   assert 2*k+K>=3*m-55 and k>=2*m-41
 assert 55*4158==228690 and 41*4158==170478
 for B,lower in [(91122,22338),(96443,30320),(97054,31236)]:assert (3*B-228690+1)//2==lower
 print('PASS: 14 groups <=13 switches throughout rank 38; 11 switches in 15 groups spend at least six distinct genuine Fanos. Finite no-orthogonal-four floors and full physical global tariffs checked.')
if __name__=='__main__':main()
