from pathlib import Path
from fractions import Fraction as F
from math import ceil
import runpy,sys,json,base64,gzip
P=Path(__file__).resolve().parent;G=runpy.run_path(str(P/'project.py'))
Z=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob('prices-*.b64')))))
used={tuple(map(int,s.split('/')[1:])) for q in Z.values()for _,s,_ in q['terms']if s.startswith('proj/')}
assert used=={(26,7),(26,9),(27,7),(27,8),(28,7),(28,8)}
G['all_bounds'](used)
src=Path(sys.argv[1])if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py';sys.argv=[str(src)]+sys.argv[2:];env=runpy.run_path(str(src))
S,E,N,U,J,T,o,r,k,put=[env[x] for x in ('S','E','N','U','J','T','o','r','k','put')]
# Two additional Gram kernels, each proved by squaring an integer-valued function of the nine finite relations.
from math import gcd
C=put.__globals__['C'];K=put.__globals__['K']
for i,vv,par in [(2,[0,0,-1,1,-1,1,0,48,-48],-1),(4,[-2,0,0,1,1,0,0,50,50],1)]:
 assert i not in K
 q=[sum(vv[j]*vv[l]*row[l]for j,row in enumerate(mat)for l in range(9))for mat in C]
 g=gcd(*q);q=[v//g for v in q];assert q==vv and q[7]>0 and q==[par*q[j]for j in (0,6,5,4,3,2,1,8,7)]
 K[i]=(q,par)
 print('PASS integer square of finite kernel',i,flush=True)
dims={28:(2411,[19,-31,1840,-2282,60156,-13]),27:(2238,[21,-29,1846,-2120,63098,-11]),26:(2076,[23,-25,1883,-1946,67200,-9])}
count=0
for d,(Nmax,ends) in dims.items():
 for lab,objective,result in zip(['J','minusJ','N','hiN','T','minusS0'],[J,-J,N,-N,T,-S],ends):
  z=Z.pop(f'{d}/{lab}');assert (z['allow'],z['goal'])==('kw',lab)
  L=F(z['floor']);acc=L*o;seen=set()
  for typ,key,m in z['terms']:
   w=F(m);assert (typ,key)not in seen and w and (typ=='e' or (typ=='i'and w>0));seen.add((typ,key))
   if key.startswith('proj/'):
    _,dim,b=key.split('/');assert typ=='i' and int(dim)==d;b=int(b);v=put(8,2,d)+b*put(8,4,d)+G['C'][d][b]*o
   elif key=='tight/nsec':assert typ=='i';v=(1840+Nmax)*N-1840*Nmax*o-U
   elif key=='tight/nsmall':assert typ=='i';v=Nmax*o-N
   elif key=='nativeEP':assert typ=='i';v=S-E
   elif key.startswith('scheme/'):
    _,i,dim,h=key.split('/');assert typ=='i'and d+1<=int(dim)<=30;v=put(int(i),int(h),int(dim))
   elif key.startswith('tg/'):
    assert typ=='i';b=int(key.split('/')[1]);v=U-(2*b+1)*N+b*(b+1)*o
   elif key=='atleast14':assert typ=='i';v=J-14*o
   else:v=(r if typ=='i' else k)[key]
   acc+=w*v
  assert len(acc)==221 and acc==objective and ceil(L)==result
  count+=len(seen);print('PASS original account',d,lab,len(seen),result,flush=True)
assert not Z and count==2672
print('PASS all eighteen original prices and six exact perturbed kernels; high native 123 in native dimension 17 requires 23..25 native cocliques.')

