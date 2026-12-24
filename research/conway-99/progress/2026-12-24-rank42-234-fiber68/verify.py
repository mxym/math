"""Cold replay of the physical station, matching, odd-degree, and 228 price arithmetic.
Optional argument: the pinned native 80-row tar, to verify the final mass identity.
"""
from itertools import product, combinations
from math import comb
P=lambda n:tuple(combinations(range(n),2))
assert [(a,b,c)for a in range(29) for b in range(29)for c in range(29)
        if a+b+c==28 and a+2*b+3*c==54 and b+3*c==27]==[(3,24,1)]
def E(a,b):return tuple(sorted((a,b)))
tri=P(3)
passed=0
for par in product((0,1),repeat=3):
 n=17;r=16
 ed={E(0,14),E(1,15)}
 ci=lambda i:(2+i*4,3+i*4,4+i*4,5+i*4)
 Ps=[]
 for i in range(3):
  a,b,c,d=ci(i)
  ed.update([E(0,a),E(1,b),E(c,d),E(c,r)])
  Ps.append({0,1,a,b,c,d})
 for (i,j),p in zip(tri,par):
  a,b,*_=ci(i);c,d,*_=ci(j)
  ed.update([E(a,c if p else d),E(b,d if p else c)])
 N=[{j for j in range(n) if E(i,j)in ed}for i in range(n)]
 if any(len(N[i]&N[j])>2-(j in N[i])for i,j in P(n)):continue
 assert par==(0,0,0)
 C={0,1}|{x for i in range(3)for x in ci(i)[:2]}
 R={x for i in range(3)for x in ci(i)[2:]}
 def D2(U,V):
  return 21*len(U&V)-7*sum(len(N[i]&V)for i in U)+2*len(U)*len(V)
 assert [D2(C,C),D2(R,R),D2(C,R),D2(C,{r})-D2(R,{r})]==[128,156,96,25]
 # Check integrality formula coefficientwise: 2*gi = D_Pi - w.
 mult=lambda U,i:int(i in U)
 for i in range(n):
  x=sum(mult(U,i)for U in Ps)-2*mult({0,1},i)-2*mult(R,i)-2*mult({r},i)
  assert x==mult(C,i)-mult(R,i)-2*mult({r},i)
 assert 128+156-2*96+4*23+28-4*25+2*8-4*11==4*21
 passed+=1
assert passed==1
sh=[]
for k in product(range(26),range(26),range(13),range(3)):
 if sum(k)!=25 or sum(i*v for i,v in enumerate(k))!=24 or sum(comb(i,2)*v for i,v in enumerate(k))!=6:continue
 assert 12+sum(i*(i-1)*v for i,v in enumerate(k))==24
 sh.append(k)
assert len(sh)==3 and 2*(108-(24-12-6))//3==68
def Eprice(B,S,M,A,D):return 1300+48*B+4*S-20*M+2*A+D
assert [Eprice(b,s,m,0,0)for(b,s,m)in [(0,1,0),(0,0,1),(2,1,2),(2,0,3)]]==[1304,1280,1360,1336]
print("sole cubic core from eight pair-label assignments, positive triple and negative degree census, d-products and cost 21, inverse cap 68 PASS")

import sys
if len(sys.argv)>1:
 exec('import hashlib'+",io,sys,tarfile,types\nfrom pathlib import Path\nfrom fractions import Fraction as F\nfrom math import gcd,lcm\nb=Path(sys.argv[1]).read_bytes()\nassert hashlib.sha256(b).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b'\nT=tarfile.open(fileobj=io.BytesIO(b))\ndef src(f):return T.extractfile(next(n for n in T.getnames()if n.endswith('/'+f))).read().decode()\nfl=types.ModuleType('flint');sys.modules['flint']=fl;fl.fmpq_mat=None\nfor f in ('short_shell_moments','higher_moments'):\n mod=types.ModuleType(f);sys.modules[f]=mod;mod.__file__='/unused/'+f+'.py'\n exec(src(f+'.py').split('if __name__')[0],mod.__dict__)\nfrom higher_moments import rows\nr=rows()\nfor z in r:\n for t,s,m in [((1,25),(0,16),8),((1,27),(0,18),9),((1,27),(2,26),2),((0,26),(1,21),8)]:\n  z[s]=z.get(s,0)-m*z.get(t,0)\ndef basic(k):\n a,t=k\n return (t>=11*abs(a)and(t-a)%2==0 and not(a==0 and 0<t<14)and\n  not(abs(a)==1 and t<=19)and not(abs(a)==2 and t==24)and\n  (abs(a),t)not in {(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,26),(3,37)})\nkeys=sorted({k for z in r for k in z if basic(k)})\ndef den(k):\n a,t=k;return 1 if(9*t-11*a*a)%7==0 else 8\ndef simp(row):\n d=lcm(*(x.denominator for x in row));v=[int(d*x)for x in row];s=gcd(*v)\n return [x//s for x in v]if s else v\ndef reduce(row,base):\n v=simp(row)\n for j,r in sorted(base.items()):\n  if v[j]:\n   a=v[j];b=r[j];v=simp([b*x-a*y for x,y in zip(v,r)])\n return v\nbase={}\nfor z in r:\n v=reduce([F(z.get(k,0),den(k))for k in keys],base)\n if any(v):base[next(i for i,a in enumerate(v)if a)]=v\nassert (len(r),len(keys),len(base))==(80,45,38)\n")
 t={(2,30):1,(0,22):-2,(0,0):-904,(0,14):-20,(1,23):-4,(2,22):20,(3,35):-2,(4,44):-1}
 assert not any(reduce([t.get(k,0)for k in keys],base))
 print('80 native rows: 230 minus twice the oriented 022 count PASS')
