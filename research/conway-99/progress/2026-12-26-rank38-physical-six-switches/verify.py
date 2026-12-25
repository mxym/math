"""Run every actual switch chart, weighted field budget, 23/25-source cap and global count."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from collections import Counter
from itertools import product
from math import comb
from hashlib import sha256
import runpy,sys
assert __debug__
here=Path(__file__).resolve().parent
def T(x,k):
 q,r=divmod(x,k);return k*comb(q,2)+q*r
def L(m,z):
 return 14*comb(m,2)+(m-1)*z-T(z,2)-min(T(t,4)+T(16*m+2*z-t,20)+T(8*m+4*z-t,20)+T(9*m-5*z+t,51)for t in range(4*m+1))
def base(t,coeff,weighted):
 c,d,e=coeff;m=t*(2 if weighted else 1)
 # ||sum b||^2=18m²+19m−2L in an unweighted family.
 # ||2 E sum b||²=72t²+76t−2V with t independent groups.
 bb=4*(18*t*t+19*t)if weighted else 18*t*t+19*t
 return 3*m-2*c-2*d-9*e,bb+50*(c*c+d*d)-40*c*d+99*e*e-52*m*c+4*m*d-66*m*e+44*e*(c+d),m-3*c+2*d+e,-m+2*c-3*d+e
def lists(p):
 t=p.read_text().splitlines();n,m=map(int,t[0].split());ans=[]
 for a in t[1:]:
  u=list(map(int,a.split()));assert len(u)==6*m
  ans.append(tuple(sorted(tuple(u[j:j+6])for j in range(0,len(u),6))))
 assert len(ans)==n
 return sorted(ans)
def runone(e,p,k):
 with p.open()as f:o=run([str(e),str(k)],stdin=f,check=True,text=True,capture_output=True).stdout
 cnt=Counter();n=0;leaf=0
 for line in o.splitlines():
  s=line.split();n+=int(s[6]);leaf+=int(s[8])
  for x in s[11:]:
   a,b=x.replace('[','').replace(']','').split(':');cnt[tuple(map(int,a.split(',')))]+=int(b)
 print(p.name,'nodes',n,'leaf',leaf,'finite spectra',cnt,flush=True);return cnt
def main():
 assert base(15,(13,1,7),True)==(-1,463,0,0)
 assert base(16,(14,1,7),True)==(3,457,-1,0)
 assert base(23,(10,1,5),False)==(2,46,0,-1)
 assert max(L(23,z)for z in range(24))==12 and max(L(23,z)for z in range(1,24))==5
 assert max(L(25,z)for z in range(26))==-8
 assert 24+23+2*(-14+4)==27<33 and comb(6,2)-3==12<15
 assert [a for a in range(8)if 8*7-a+a//2<=212-4*40]==[7]
 assert 7*7+2+2>212-4*40 and 7*7+2+3>212-4*40
 assert min(8*10-a+a//2 for a in range(11))==75>221-4*37
 specs=[(16,39,7,228,'7bbc68a88913b00171ebf27c8df032a83cc78fdbc2fc438c133edbbcdc5da9b2',{(210,11):4,(212,11):2})]
 specs.append((15,36,10,2786,'081e034098878b79a74a76d866198b91a35063cfb541c2043999a8de7d69f7d0',{}))
 if len(sys.argv)>1:
  assert len(sys.argv)==6
  p=Path(sys.argv[5]);assert sha256(p.read_bytes()).hexdigest()=='e8a44dcbda2aeebfbaa3a2302b757dbab0a98f89cdfcec678192ed74c910188a'
  old=runpy.run_path(str(p))
 with TemporaryDirectory()as d:
  e=Path(d)/'joint';run(['c++','-O3','-std=c++17',str(here/'verify.cpp'),'-o',str(e)],check=True)
  for t,w,k,n,h,target in specs:
   p=here/f'charts{t}.txt';assert sha256(p.read_bytes()).hexdigest()==h and len(lists(p))==n
   if len(sys.argv)>1:assert lists(p)==sorted(old['charts'](t,w))
   assert runone(e,p,k)==target
 for t in range(19):
  for k in range(1+min(t,{18:1,17:4,16:6,15:9,14:12}.get(t,t))):
   assert 5*k>=8*(t+k)-148
 assert 148*4158==615384
 print('PASS full rank-38 physical weighted-switch budget and complete native chart.')
if __name__=='__main__':main()
