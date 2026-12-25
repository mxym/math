"""Two exact charge-norm cuts on every realizable minimum-transversal chart."""
from math import comb
from pathlib import Path
from collections import Counter
from tempfile import TemporaryDirectory
from subprocess import run
from hashlib import sha256
import runpy,sys
assert __debug__
base=Path(__file__).resolve().parent
def bal(s,n):
 a,b=divmod(s,n);return n*comb(a,2)+a*b
def bound(m,z):
 return 14*comb(m,2)+(m-1)*z-bal(z,2)-min(bal(v,4)+bal(16*m+2*z-v,20)+bal(8*m+4*z-v,20)+bal(9*m-5*z+v,51) for v in range(4*m+1))
def check():
 assert max(bound(21,z)for z in range(22))==26
 assert max(bound(21,z)for z in range(1,22))==20
 def norm(m,base2,a,b,e): # −sum b +aD_P+bD_H+e·1
  return base2+50*(a*a+b*b)-40*a*b+99*e*e-52*m*a+4*m*b+66*m*e-44*e*(a+b)
 assert norm(21,18*21**2+19*21,9,1,-5)==78
 assert norm(34,4*(18*17**2+19*17),15,1,-8)==432
 assert norm(13,18*13**2+19*13,6,0,-3)==142
 for m,a,b,e in [(21,9,1,-5),(34,15,1,-8)]:assert -3*m+2*a+2*b-9*e==2
 assert 4158*54==224532 and 4158*55*8==1829520
 for t in range(19):
  z=min(t,19-t,(22-t)//2,(32-t)//4,2 if t>=16 else 99,1 if t==18 else 99)
  for k in range(1+min(t,{14:12,15:9,16:6,17:4,18:1}.get(t,t))):
   m=t+k;eq=(t,k)in {(17,4),(18,1)};b=0 if eq else z+min(k,z)
   assert eq==(2*k-3*m+55==0) and 2*k+eq>=3*m-54 and 8*(2*k-3*m+55)>=b
 assert [comb((n-22)//2,2) for n in (26,30,32)]==[1,6,10]
 bb=base/'charts17.txt';assert sha256(bb.read_bytes()).hexdigest()=='dea3bfa670ae15b786cacc11fba87326eefc4b24a3a288e6ccf76637e81479e9'
 lines=bb.read_text().splitlines();assert lines[0]=='127 17' and len(lines)==128
 if len(sys.argv)>1:
  assert len(sys.argv)==6
  p=Path(sys.argv[5]);assert sha256(p.read_bytes()).hexdigest()=='e8a44dcbda2aeebfbaa3a2302b757dbab0a98f89cdfcec678192ed74c910188a'
  rows=[] 
  for line in lines[1:]:
   v=list(map(int,line.split()));assert len(v)==102;rows.append(tuple(sorted(tuple(v[i:i+6])for i in range(0,102,6))))
  assert sorted(rows)==sorted(runpy.run_path(str(p))['charts'](17,43))
 with TemporaryDirectory()as d:
  e=Path(d)/'run';run(['c++','-std=c++17','-O3',str(base/'verify.cpp'),'-o',str(e)],check=True)
  o=run([str(e),'4'],input=bb.read_bytes(),capture_output=True,check=True)
 H=Counter();ex=[]
 for row in o.stderr.decode().splitlines():
  l,v,r7,nn14,r10,r12,na14,cut,num=map(int,row.split())
  assert not r7 and not nn14 and r10+r12+na14>=1 and (r12 or r10+na14>=2)
  H[l,cut]+=num
  if l==22 and not cut:ex.append((v,r10,num))
 target={22:(1,3,1),23:(17,2,0),24:(69,169,0),25:(0,642,2),26:(2396,500,540)}
 assert sum(H.values())==4342 and all(tuple(H[l,i]for i in range(3))==v for l,v in target.items())
 assert ex==[(188,4,1)] and 4*44+7*4>203
 print('PASS: 127 complete mothers; 4342 physical envelopes; 644/644 (norm 28) gone; only 4×r10 at norm34. True 226/230/232 and two all-rank-38 bills.',flush=True)
if __name__=='__main__':check()
