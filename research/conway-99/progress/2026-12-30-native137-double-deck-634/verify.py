"""Cold integer replay. No optimizer, graph candidate or precomputed LP cone."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,sys,math
P=Path(__file__).resolve().parent
if len(sys.argv)==7:
 upstream=Path(sys.argv[1]);ext=sys.argv[2:]
else:
 assert len(sys.argv)==1
 upstream=P.parent/'2026-12-30-first-native-hoffman-dichotomy'/'verify.py';ext=[]
s=upstream.read_bytes();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()=='3a67a3bc60f02ab28af4818cbef5b99556ba2bbf'
s=s.decode().split("cuts={'dkl_J'")[0]
i=s.index('raw=gzip.decompress(base64.b64decode(');j=s.index('W=324*N+2*sum',i)
s=s[:i]+s[j:] # only skip opening that paper's unrelated stored dual-certificate dump
save=sys.argv;sys.argv=[str(upstream),*ext];en={'__file__':str(upstream),'__name__':'__main__'}
exec(compile(s,str(upstream),'exec'),en);sys.argv=save
R={str(k):v for k,v in en['R'].items()};K={str(k):v for k,v in en['K'].items()}
D,N,a,b,x,v,o,J,g,W,ta=[en[k]for k in ('D','N','a','b','x','v','o','J','g','W','targets')]
# Unlike the no-226 theorem, explicitly discard all clean-226 absence assumptions.
for k in ('actual226zero','c226hat','c226mate'):K.pop(k,None)
K['noDDD']=sum(b.values());K['noDmix']=sum(x.values());K['no_angle8']=a[8]
ar=en['ar']
for n in ('G016','G020','G024'):K['Z'+n]=ar[n]
L22=en['L'][22];U0=v[(22,22,28),1];U1=v[(22,22,28),0]
R['raw22/-7,0,1,28']=2*(U0+U1)-7*a[7]+28*L22
from itertools import combinations, product
from math import comb
canon=en['canonical']
ids={(ty,s,tuple(code)):i for i,row in enumerate(en['atlas'])if isinstance(row,list)for ty,s,code in [row]}
masks=[set(),{(0,1)},{(0,1),(1,2)},set(combinations(range(3),2))]
def missing(q,n,v,E):
 # Only conclusions from explicit integral shifts on the sites of this very mark.
 for k in product(range(-2,3),repeat=len(v)):
  ij=list(combinations(range(len(v)),2))
  a=q+sum(k)
  b0=n+sum(23*x*x+2*x*(7*y+2*q)for x,y in zip(k,v))+2*sum(k[i]*k[j]*(2-7*int((i,j)in E))for i,j in ij)
  z=[v[i]+3*k[i]-sum(k[j]for j in range(len(v))if tuple(sorted([i,j]))in E)for i in range(len(v))]
  for t in (-1,0,1):
   c=a-9*t;b=b0-22*a*t+99*t*t;zz=[w+t for w in z]
   if b-sum(w*w for w in zz)<abs(-11*c-sum(zz))or (abs(c)==1 and b<21) or (c==0 and 0<b<14):return True
 return False
holes=set()

from itertools import permutations
def typ(v,E):
 cs=[]
 for p in permutations(range(len(v))):
  w=tuple(v[i]for i in p);f=tuple(tuple(sorted((p[i],p[j])))in E for i,j in combinations(range(len(v)),2));cs.append((w,f))
 w,f=min(cs);return ''.join('p' if z==2 else 'n' for z in w)+'/'+''.join(str(int(z))for z in f)
def count(q,n,kzz):
 if kzz=='mass':js=0
 else:js=len(kzz.split('/')[0])
 edges=([(0,1 if js==0 else 99)]if js<=1 else enumerate([4158,693]if js==2 else [98406,49896,8316,231]))
 row=0*o
 for i,fac in edges:
  E=masks[i];ct=i if js<3 else 'T'+str(i)
  words=product(range(-3,4),repeat=2)if not js else product((-2,2),range(-3,4))if js==1 else product((-2,2),repeat=js)
  for zz in words:
   if js and typ(zz[:js],E)!=kzz:continue
   code=tuple(canon(q,n,E,zz));j=ids.get((ct,'C',code))
   if j is not None:row+=fac*R['atom%d'%j]
   else:assert missing(q,n,zz,E)
 return row
M={'Hge/137/23':{'pp/0':2,'nnp/001':2,'npp/010':-2,'nnp/011':1,'npp/110':-2},
   'Hge/137/109':{'n/':1,'np/0':-1,'np/1':-1,'nnp/001':2,'npp/010':1,'npp/110':1},
   'Hge/137/165':{'mass':2,'n/':-1,'p/':-2,'np/0':1,'pp/0':2,'np/1':1,'nnp/001':2,'npp/010':-1,'npp/110':-1}}
from collections import Counter
sk=set();tests=0
for r,s0 in product(range(3),repeat=2):
 vals=(2,)*r+(-2,)*s0;m=len(vals);edges=[(i,j)for i in range(r)for j in range(r,m)]
 for w in product((0,1),repeat=len(edges)):
  E=set(e for c,e in zip(w,edges)if c)
  if r==2 and any(not any((i,j)in E for i in range(r))for j in range(r,m)):continue
  if s0==2 and (any(not any((i,j)in E for j in range(r,m))for i in range(r)) or len(E)<2*r-1):continue
  tests+=1;sk.add(typ(vals,E))
  tab=Counter(mass=1)
  for size in range(1,4):
   for sel in combinations(range(m),size):
    ee={(i,j)for i,j in combinations(range(size),2)if (sel[i],sel[j])in E}
    tab[typ(tuple(vals[j]for j in sel),ee)]+=1
  assert all(sum(co*tab[mark]for mark,co in row.items())>=0 for row in M.values())
assert len(sk)==13
for key,row in M.items():R[key]=sum(co*count(1,37,mark)for mark,co in row.items())
for key,q,n,z in [('Heq/236/0',2,36,'nn/0'),('Heq/236/4',2,36,'nnn/000'),('Heq/339/0',3,39,'nn/0')]:
 K[key]=count(q,n,z)
f=json.loads((P/'price.json').read_text());floor_=F(f['floor']);acc=0*o
for ty,k,v in f['rows']:
 h=F(v);assert h and (ty=='e' or ty=='i' and h>0)
 acc+=h*(K[k]if ty=='e' else R[k])
assert len(f['rows'])==129 and floor_==F(59557641350675516384,94071799519275029)
assert ar['G226']-acc==floor_*o and 633<floor_<634
print('PASS:',tests,'labelled signed-double graphs, 13 distinct shapes; three inequalities, three null moments, 129 original-221 multipliers: genuine 226 >= 634.')
