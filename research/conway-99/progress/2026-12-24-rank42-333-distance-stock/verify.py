import io,tarfile,types,sys,hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import sympy as sm
from functools import cache
from itertools import product
from math import gcd,lcm
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b'
T=tarfile.open(fileobj=io.BytesIO(b));src=lambda f:T.extractfile(next(n for n in T.getnames()if n.endswith('/'+f))).read().decode()
fl=types.ModuleType('flint');sys.modules['flint']=fl;fl.fmpq_mat=None
for f in ('short_shell_moments','higher_moments'):
 mod=types.ModuleType(f);sys.modules[f]=mod;mod.__file__='/tmp/'+f+'.py';exec(src(f+'.py').split('if __name__')[0],mod.__dict__)
f='original_site_populations';mod=types.ModuleType(f);sys.modules[f]=mod;exec("\"\"\"Verify the full vector identity at every station of every no-Fano M51/Y24 inventory.\nUsage: python verify.py rank42-one-fano-rich.tar.gz\nThe pinned companion source is public at 2b6a274df0a988b4701d0367b72dd661968ee9f5,\nresearch/conway-99/progress/2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz.\nRequires Python and SymPy only. Auxiliary sources are read from the authenticated tar, not extracted.\nThe modular pre-elimination selects genuine integer identities; the final span test is exact over Q.\n\"\"\"\n\nfrom collections import Counter\nfrom fractions import Fraction\nfrom functools import cache\nfrom itertools import combinations, product\nfrom math import comb\n\n\ndef chi(n):\n    return (0, 1, 1, -1, 1, -1, -1)[n % 7]\n\n\n@cache\ndef bernoulli(k):\n    if k == 0:\n        return Fraction(1)\n    return -sum(comb(k + 1, i) * bernoulli(i) for i in range(k)) / (k + 1)\n\n\n@cache\ndef series(k, character_on_divisor):\n    constant = 0\n    if character_on_divisor:\n        generalized = sum(chi(a) * comb(k, j) * bernoulli(j) *\n                          Fraction(a, 7)**(k-j)\n                          for a in range(1, 7) for j in range(k + 1))\n        constant = -7**(k-1) * generalized / (2*k)\n    return [constant] + [\n        sum(d**(k-1) * chi(d if character_on_divisor else n//d)\n            for d in range(1, n + 1) if n % d == 0)\n        for n in range(1, 15)]\n\n\n\ncut=28\n@cache\ndef form(k, left):\n    small = series(k, left)\n    return small + [\n        sum(d**(k-1)*chi(d if left else n//d) for d in range(1, n+1) if n%d == 0)\n        for n in range(len(small), cut+1)]\n\n\nfrom functools import reduce\nfrom fractions import Fraction as F\nfrom math import gcd,lcm\nimport sympy as sm\ndef simp(v):\n q=[F(x) for x in v];d=lcm(*(x.denominator for x in q));z=[int(d*x) for x in q];g=reduce(gcd,z,0) or 1\n return [x//g for x in z]\n@cache\ndef hp(d,ip,v2,n):\n f=[F(1)]\n for j in range(d//2):f.append(-f[-1]*F((d-2*j)*(d-2*j-1),2*(j+1)*(n+2*d-2*j-4)))\n L=lcm(*(c.denominator for c in f))\n return sum(int(c*L)*ip**(d-2*j)*v2**j for j,c in enumerate(f))\n@cache\ndef fourier(RR,d):\n def conv(a,b):\n  return [sum(a[i]*b[j-i] for i in range(j+1))for j in range(28)]\n k=22+d;dim=1+2*(k//3);bs={};ws={}\n for a,l,r in product(range(3,k//2+1,2),(0,1),(0,1)):\n  b=k-a;x=list(map(F,conv(form(a,l),form(b,r))));pw=(2*l-1)*((a-1)//2)+(2*r-1)*((b-1)//2);y=[F(7)**pw*u for u in conv(form(a,1-l),form(b,1-r))]\n  for i in range(dim):\n   c=x[i]\n   if not c:continue\n   if i not in bs:bs[i]=[z/c for z in x];ws[i]=[z/c for z in y];break\n   x=[z-c*t for z,t in zip(x,bs[i])];y=[z-c*t for z,t in zip(y,ws[i])]\n assert len(bs)==dim,(len(bs),dim,d)\n mat=sm.Matrix([bs[i][:22]+[v*7**(RR//2-11+d//2)for v in ws[i][:4]]for i in sorted(bs)])\n return [simp(list(col)) for col in mat.nullspace()]\n",mod.__dict__)
s=src('regenerate.py');s=s[s.index('from higher_moments import'):s.index('perm=sorted')]
s=s.replace("(D/'hoff-source.py').read_text()", "src('hoff-source.py')").replace("arg='026,125,230'","arg='026,228,230'").replace("l=48;inq(tot(2,22),l);inq(lin((-1,tot(2,22))),-56)","eq(tot(0,14),2)")
s=s.replace("if (a,t)==(0,26)and abs(d)>7:continue","if (a,t)==(0,26)and abs(d)>7:continue\n  if (a,t)==(3,33)and d not in (5,12):continue")
s=s.replace("if (a,t)==(0,14)and (d,e)not in ((7,-7),(-7,7)):continue","if (a,t)==(0,14)and (d,e)not in ((7,-7),(-7,7)):continue\n  if (a,t)==(3,33)and d!=e:continue")
from collections import defaultdict,Counter
import math,itertools
exec(s)
print('N/rows',N,len(rows0),flush=True)
pr=1000003;bs={};ee=[]
for r,c in zip(rows0,rhs):
 row=list(r)+[c];l=lcm(*(F(x).denominator for x in row));g=gcd(*(z:=[int(x*l) for x in row]))
 if not g:continue
 row=[i//g for i in z];v=np.array([n%pr for n in row],dtype=np.int64)
 for i in sorted(bs):
  if v[i]:v=(v-v[i]*bs[i])%pr
 if not np.any(v):continue
 j=np.flatnonzero(v)[0];bs[j]=(v*pow(int(v[j]),-1,pr))%pr;ee.append(row)
print('rank',len(ee),flush=True)
piv=sorted(bs);perm=piv+[i for i in range(N+1) if i not in bs]
A=sm.Matrix(ee)[:,perm];R,pii=A.to_DM().rref();R=R.to_Matrix()
print('exact',len(pii),N,flush=True); assert N not in bs
free=[j for j in range(N)if j not in piv];G={ix:[F(ri==ix) for ri in free]+[F(0)] for ix in free}
for rid,j in enumerate(piv):
 G[j]=[-F(R[rid,perm.index(k)])for k in free]+[F(R[rid,perm.index(N)])]
def red(row):return [sum(c*v for c,v in zip(row,col)if c)for col in zip(*(G[i]for i in range(N)))]
R0=list(G.values())+[red(r)[:-1]+[red(r)[-1]-b]for r,b in zip(im,ib)]
def prove(row,bound,price):
    v=red(row)
    for i,c in price:
        c=F(c);assert c>=0
        v=[x-c*y for x,y in zip(v,R0[i])]
    assert not any(v[:-1]) and v[-1]==F(bound),(v,bound)
    print('strict exact bound',bound,'positive prices',len(price))
pM=[(21,'2357/27790'),(22,'564/1985'),(23,'2987/27790'),(27,'71/1985'),(32,'121/1985'),(33,'271/13895'),(67,'5219/27790'),(68,'5912/13895'),(69,'1147/3970'),(101,'192/13895'),(127,'1527/27790'),(131,'84/1985'),(168,'2168/13895'),(182,'544/13895'),(183,'257/27790'),(186,'11/2779'),(187,'1217/27790'),(189,'61/5558'),(195,'152/2779'),(211,'463/27790'),(217,'473/5558')]
pL=[(20,'441/319'),(21,'95/319'),(22,'215/319'),(23,'104/319'),(32,'129/319'),(33,'127/319'),(68,'497/638'),(69,'491/638'),(99,'8/319'),(100,'2/319'),(127,'109/638'),(167,'479/319'),(168,'47/29'),(170,'5/638'),(171,'1/58'),(182,'233/638'),(186,'3/638'),(187,'1/638'),(195,'237/638'),(211,'2/319'),(217,'13/29')]
assert (N,len(ee),len(free))==(179,158,21)
prove([-x for x in tot(2,22)],'-793483/27790',pM)
prove(both(3,33,5,5),'2976/319',pL)

# Explicit small named-sector check on this one-Fano inventory.
from itertools import product,combinations
from math import comb
def comps(n,k,p=()):
 if k==1:yield (*p,n);return
 for i in range(n+1):yield from comps(n-i,k-1,(*p,i))
def out(k,tot,ps,os):
 E,O,ed,od=maps[k];N=[]
 for e,o in zip(E,O):
  v=sum(a*b for a,b in zip(e,ps));w=sum(a*b for a,b in zip(o,os))
  for s in (1,-1):
   p=ed*od*tot+od*v+4*ed*s*w
   if p%(8*ed*od) or p<0:return None
   N.append(p//(8*ed*od))
 return N
maps={
 230:([(0,-3,-3),(3,0,3),(-3,0,-3),(0,3,3)],[(5,-15,15,-5),(-5,-15,-5,15),(-15,5,15,5),(15,5,5,15)],4,14),
 444:([(3,9,0),(9,3,0),(-9,-9,-6),(-3,-3,6)],[(12,0,3,-3),(0,12,3,3),(-3,-3,-12,0),(3,-3,0,-12)],4,7),
 228:([(1,-17,0),(17,17,18),(-1,-1,-18),(-17,1,0)],[(1,0,-5,5),(5,5,-1,0),(-5,5,0,-1),(0,1,-5,-5)],12,7),
 129:([(-13,5,0),(-5,-5,-18),(13,13,18),(5,-13,0)],[(-5,0,25,-25),(-25,-25,5,0),(25,-25,0,5),(0,-5,25,25)],12,7)}
for h in range(0,18,2):
 steps=0;passp=0;stepss=0;hit=0
 for A in range(h+1):
  D=h-A;cs=[(444,D),(230,1900+A+2*D),(228,896+h),(129,7760+5*A-D)]
  for p in comps(A,4):
   ps=[4*v-A for v in p[:3]];steps+=1
   def good(k,n):
    E,O,ed,od=maps[k]
    return all((ed*n+sum(x*y for x,y in zip(v,ps)))%(4*ed)==0 and ed*n+sum(x*y for x,y in zip(v,ps))>=0 for v in E)
   if not all(good(k,n)for k,n in cs):continue
   passp+=1
   for os in product(*(range(-v,v+1,2)for v in p)):
    stepss+=1
    if all(out(k,n,ps,os) is not None for k,n in cs):hit+=1
 print('small',h,steps,passp,stepss,hit)
 assert hit==0
