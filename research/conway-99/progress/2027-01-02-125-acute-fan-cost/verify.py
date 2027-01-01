from pathlib import Path
import os,sys,json,hashlib,subprocess,tempfile,itertools,collections
from functools import lru_cache
u=Path(sys.argv[1]).resolve();p=Path(__file__).resolve().parent
def load():
 b=(u/'verify.py').read_bytes();assert hashlib.sha256(b).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
 assert hashlib.sha256((u/'cat18.cjs').read_bytes()).hexdigest()=='213dd2d8136f1fd798a62d153c03578538158b484119e7e4fc8968ef68a78549'
 ns={};exec(compile(b.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(u/'verify.py'),'exec'),ns)
 with tempfile.TemporaryDirectory() as t:
  subprocess.run(['node',str(u/'cat18.cjs')],cwd=t,check=True)
  boards=[ns['core'](c)for c in json.loads((Path(t)/'core18.json').read_text())]
 return ns,boards
ns,boards=load();sh=[ns['halves'](g)for g in boards];D=[]
for k,B in enumerate(boards):
 for L in itertools.combinations(range(len(sh[k])),3):
  if not all(ns['compat'](B,sh[k][i],sh[k][j])for i,j in itertools.combinations(L,2)):continue
  H=[sh[k][i][0]for i in L];m=H[0]&H[1]&H[2]
  if any(not (B[x]>>y&1)for x in ns['loc'](m&511)for y in ns['loc'](m&(511<<9))):continue
  if all((a&b).bit_count()==2 and (a&b&511).bit_count()==1 for a,b in itertools.combinations(H,2)):
   assert all(sum((B[x]&h).bit_count()for x in ns['loc'](h&511))==11 for h in H)
   D.append((k,L))
assert D==[(13,(2,3,6)),(23,(0,3,4)),(23,(1,2,5))]
@lru_cache(None)
def get(k,i):return ns['charts'](boards[k],sh[k][i][0])
import itertools,collections
from functools import lru_cache
P=tuple(range(8));N=tuple(range(8,16));rows=(43,86,89,101,149,172,178,202);C=[sum(((rows[q]>>x)&1)<<(8+q)for q in range(8))for x in range(8)]+list(rows);pc=int.bit_count;O=set(range(16))
H=[]
for pp in itertools.combinations(P,4):
 for n in itertools.combinations(N,4):
  s=sum(1<<i for i in pp+n);v=[pc(s&a)for a in C]
  if sum(v[i]for i in pp)!=11 or any(v[i] not in ((2,3)if s>>i&1 else (1,2))for i in range(16)):continue
  H.append(s)
def cod(B,ps,ms,x,y,zm):
 return min(tuple(sum(((B[i]>>j)&1)<<u for u,j in enumerate(b))for i in a)+(sum(((zm>>j)&1)<<u for u,j in enumerate(a+b)),)
   for a0 in itertools.permutations(sorted(set(ps)-{x})) for a in [(x,)+a0]
   for b0 in itertools.permutations(sorted(set(ms)-{y})) for b in [(y,)+b0])
def make():
 ok=set()
 for k,L in D:
  A=boards[k];V=sh[k]
  for i,j in itertools.permutations(L,2):
   h=V[i][0];g=V[j][0];a,b=ns["loc"](h&g)
   for z in (0,1):
    def side(s,H):return [l for l in range(18) if ((l>=9)^z)==s and (H>>l)&1]
    x,y=(b,a)if z else(a,b)
    def fs(i,n):return {t for f,s in get(k,i)for t in f[n*4:n*4+4]}
    for v in fs(i,z)&fs(j,1-z):
     if (v&h&sum(1<<i for i in side(0,h)))or(v&sum(1<<i for i in side(1,g))):continue
     ok.add((cod(A,side(0,h),side(1,h),x,y,v),cod(A,side(0,g),side(1,g),x,y,v)))
 return ok
def named(zz):
 out=[]
 for x,y in itertools.product(P,N):
  if not C[x]>>y&1:continue
  for z in (set(P)if zz else set(N))-{x,y}:
   if(C[x]|C[y])>>z&1:continue
   h=[s for s in H if s>>x&s>>y&1 and not(s>>z&1)];r=[cod(C,[i for i in P if s>>i&1],[i for i in N if s>>i&1],x,y,C[z])for s in h]
   out.append((x,y,z,h,r))
 return out
def autos():
 Z=[]
 for pp in itertools.permutations(range(8)):
  m=[sum(1<<pp[i]for i in range(8)if C[j]>>i&1)for j in N]
  try:n=[C[8:].index(v)+8 for v in m]
  except ValueError:continue
  Z.append(pp+tuple(n))
 return Z
def im(s,pm):return sum(1<<pm[i]for i in range(16)if s>>i&1)
def cap(T,ll,rr,G):
 (x,y,z,h,_)=T
 return min((a[x],a[y],a[z],im(h[ll],a),im(h[rr],a))for a in G)

def census():
 ok=make();L=named(1);R=named(0);G=autos();D0=collections.Counter();D1=collections.Counter();ex=collections.Counter()
 for A in L:
  for B in R:
   vs=[(i,j)for i,r in enumerate(A[4])for j,s in enumerate(B[4])if(r,s)in ok];D0[len(vs)]+=1;count=min(len(vs),1);assert len(vs)<=2
   for l,v in itertools.combinations(vs,2):
    I=(A[3][l[0]]&A[3][v[0]]).bit_count()+(B[3][l[1]]&B[3][v[1]]).bit_count()-2
    if not 5<=I<=9:continue
    count=2
    ex[min((cap(A,l[0],v[0],G),cap(B,l[1],v[1],G)),(cap(A,v[0],l[0],G),cap(B,v[1],l[1],G)))]+=1
   D1[count]+=1
 assert len(ok)==19 and len(L)==len(R)==128 and D0=={0:6464,1:9088,2:832} and D1=={0:6464,1:9600,2:320} and len(ex)==5 and set(ex.values())=={64}
 print('125 paired types: 3 / 19; named 128 x 128; raw',sorted(D0.items()),'pair cap',sorted(D1.items()),'double orbit count',len(ex),flush=True)
 return ex
ex=census()

with tempfile.TemporaryDirectory() as t:
 t=Path(t);q=t/'boards'
 with q.open('w') as f:
  print(len(D),file=f)
  for k,L in D:
   print(*boards[k],file=f)
   for i in L:
    charts=get(k,i);print(sh[k][i][0],len(charts),file=f)
    for aa,bb in charts:print(*aa,*bb,file=f)
  print(len(ex),file=f)
  for (a,b),v in sorted(ex.items()):print(*a,*b,v,file=f)
 subprocess.run(['g++','-std=c++17','-O2',str(p/'glue.cpp'),'-o',str(t/'check')],check=True)
 with q.open() as f:subprocess.run([str(t/'check')],stdin=f,check=True)
print('PASS all marked pairs and ten individual 33-site joins; at most one acute center per 125.')
