"""Complete deterministic all-rank minimum-deficit proof; no external mathematical libraries."""
import sys
from pathlib import Path
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
import base64,lzma,json,subprocess,tempfile,os
from collections import Counter
import mother,ledger,geometry
assert sys.flags.optimize==0
raw=json.loads(lzma.decompress(base64.b64decode((D/'price-data.txt').read_text())))
last={('222',1021):1464,('222',1093):0,('222',1096):0,('222',1317):0,('222',1383):0,('222',3504):1464,('233',154):0,('333',3):12835}
completed=set();calls=cnt=sub=cols=0;empty=0
def actual(tmp,ss,i,B):
 l,ms=geometry.construct(B)
 if not ms:
  print('physical',ss,i,'no consistent legs',flush=True);assert last[ss,i]==0;return
 p=tmp/('leg-'+ss+'-'+str(i));cells=[(h,i)for i in (2,3,4)for h in (0,1)]
 with open(p,'w')as f:
  print(len(ms),*map(len,l),file=f)
  for ls in l:
   for s,t,a in ls:print(*(v for zs in (s,t)for z in zs for v in z),*a,file=f)
  for x in ms:print(*x,file=f)
 with open(str(p)+'.outer','w')as f:
  for k,t in enumerate(ledger.T):
   if t in cells:continue
   ds=[int(not(set(t)&set(c)))-ledger.dot(ledger.E[c],z)for z in B[k]for c in cells]
   assert all(0<=d<=4 for d in ds)
   print(*t,*ds,file=f)
 out=subprocess.check_output([str(tmp/'core'),str(p),str(p)+'.out'],text=True).strip()
 o=out.split();assert int(o[o.index('valid')+1])==last[ss,i],out
 # The executable is intentionally called even for 233, whose 164 consistent joins have no compatible three-block pair.
 out2=subprocess.check_output([str(tmp/'outside'),str(p)],text=True).strip();r=out2.split()
 assert int(r[0])==last[ss,i] and r[1:3]==['->','0'] and not Path(str(p)+'.joint').read_text().strip(),out2
 if last[ss,i]:assert list(map(int,r[-3:]))=={('222',1021):[20,0,20],('222',3504):[88,0,88],('333',3):[789,3,792]}[ss,i]
 print('physical',ss,i,'|',out,'|',out2,flush=True)
with tempfile.TemporaryDirectory()as t:
 tmp=Path(t)
 for x in ('core','outside'):subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(D/(x+'.cpp')),'-o',str(tmp/x)],check=True)
 for us,B,reps in mother.mother():
  ss=''.join(map(str,us));print('mother',ss,len(B),len(reps),flush=True);cnt+=len(B);sub+=len(reps)
  for i in reps:
   key=ss+':'+str(i)
   if key not in raw:
    assert (ss,i)in last;actual(tmp,ss,i,B[i]);completed.add((ss,i));continue
   p=raw.pop(key);s=[{tuple(x)for x in a}for a in p['s']];assert all(0<=x<21 and 0<=y<4 for a in s for x,y in a)
   data=ledger.build(B[i],us,s);y=p['y'];calls+=1
   if data is None:assert y==[];empty+=1;continue
   nv,rhs,ri,ci,d,_=data;v=[0]*len(rhs);a=[0]*nv;cols+=nv
   for k,price in y:assert isinstance(price,int)and 0<=k<len(rhs);v[k]=price
   for j,k,c in zip(ri,ci,d):a[k]+=c*v[j]
   assert min(a)>=0 and sum(i*j for i,j in zip(v,rhs))<0,(ss,i)
assert not raw and completed==set(last) and (cnt,sub,calls)==(5348,497,489)
# D>=132+2N0+N1; 3D>=264+10n+3N1+N2. Their intersection leads to integer grid cap 136.
from fractions import Fraction
assert max(int(min(792+2*n,836-Fraction(4*n,3))//6)for n in range(232))==136
print('PASS',cnt,'boards',sub,'orbits',calls,'priced, including',empty,'empty site systems;',cols,'nonnegative columns; last 8 physically excluded; every point D_v>=4, G<=136.')
