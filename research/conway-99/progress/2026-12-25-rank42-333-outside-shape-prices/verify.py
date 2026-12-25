from pathlib import Path
from itertools import product,combinations
from functools import cache,lru_cache
import sys,json,hashlib
base=Path(__file__).resolve().parent
prev=(base/'previous.py').read_bytes()
assert hashlib.sha256(prev).hexdigest()=='0f34373a140df9993573bbb1c19ec5556266eb5c750a0653595de542f0ee3d56'
exec(prev.decode().split("if __name__")[0])
@cache
def tested(k,t,e,cell,h):
 u,v=cell,0;du=6-7*u;dv=6
 for a,b,l in product(range(-3,4),range(-3,4),range(-2,3)):
  c=t+3*(a+b)+l;n=2*t*t+21*t-14*e+33*(a*a+b*b)+2*a*b*k-2*t*(a+b)+23*l*l+2*l*(2*t-7*h+a*du+b*dv)
  A,B,f=fold(c,n)
  if not allow(A,B):return False
  j=-h-a*u-b*v+3*l+f
  if abs(A)==1 and B==23 and (j if A>0 else -j)not in(-1,0,1,3):return False
  if A==0 and B in(22,26,30,32)and abs(j)>1:return False
  if A==0 and B==28 and abs(j)>2:return False
  if abs(A)==3 and B==33:
   sig=1 if A>0 else -1
   if j*sig not in(-1,0):return False
   ov=[sig*(33*a+b*k-t+l*du-33*f),sig*(33*b+a*k-t+l*dv-33*f)]
   if any(z not in K+(33,)for z in ov)or(33 in ov and k not in ov):return False
   if ov[0]==33 and j*sig!=-u or ov[1]==33 and j*sig!=-v:return False
  if A==0 and B==22 and any(abs(z)>8 for z in(33*a+b*k-t+l*du-33*f,33*b+a*k-t+l*dv-33*f)):return False
 return True
@cache
def dpart(s,x):
 n=s//2;cy=s%2
 # Classify counts for all subsets S given a fixed neighbor subset x to this component.
 out=set()
 for S in range(1<<n):
  e=(S&(S>>1)).bit_count()+(cy and n>2 and S&1 and (S>>(n-1)))
  out.add((S.bit_count(),e,(S&x).bit_count()))
 return frozenset(out)
@lru_cache(maxsize=360)
def dparts(pats):
 if not pats:return frozenset({(0,0,0)})
 return frozenset((t+x,e+y,h+z)for t,e,h in dpart(*pats[0])for x,y,z in dparts(pats[1:]))
@lru_cache(maxsize=20000)
def good(k,cell,pats):
 return all(tested(k,t,e,cell,h)for t,e,h in dparts(pats))
@cache
def canon(s,x):
 n=s//2;cnt=n if s%2 else 1
 v=int(format(x,'0%db'%n)[::-1],2);m=(1<<n)-1
 return min(((y>>j)|(y<<(n-j)))&m for y in (x,v)for j in range(cnt))
@cache
def pats1(s,h):
 n=s//2
 return [(x,x.bit_count())for x in range(1<<n)if x.bit_count()<=h and canon(s,x)==x]
@cache
def ppatterns(p,h,last=0):
 if not p:return [((),0)]
 s=p[0];n=s//2
 return [(((s,x),)+pat,x+(xx<<n))for x,z in pats1(s,h)if x>=last for pat,xx in ppatterns(p[1:],h-z,x if len(p)>1 and p[1]==s else 0)]
def replay(k,p,y,price):
 A=[0]*k;i=0
 for s in p:
  n=s//2
  for j in range(n-1):A[i+j]|=1<<(i+j+1);A[i+j+1]|=1<<(i+j)
  if s%2:A[i]|=1<<(i+n-1);A[i+n-1]|=1<<i
  i+=n
 def ty(x):
  r=[]
  for s in p:
   n=s//2;r.append((s,canon(s,x&((1<<n)-1))));x>>=n
  return tuple(sorted(r))
 ii={};pp={};si={i:ii.setdefault(ty(1<<i),len(ii))for i in range(k)}
 pi={(i,j):pp.setdefault(ty((1<<i)|(1<<j)),len(pp))for i,j in combinations(range(k),2)}
 aa=len(ii);bb=len(pp); rhs=[0]*(2+2*aa+bb);rhs[:2]=[66-2*k,33+k]
 for i,a in si.items():rhs[2+a]+=4-2*A[i].bit_count();rhs[2+aa+a]+=10+A[i].bit_count()
 for (i,j),a in pi.items():rhs[2+2*aa+a]+=2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()

 assert len(y)==len(rhs) and sum(i*j for i,j in zip(y,rhs))==price<0
 counters=[0,0]
 for cell,hi in [(1,2),(0,6)]:
  for pat,x in ppatterns(p,hi):
   sub=[i for i in range(k)if x>>i&1]
   val=y[1-cell]+sum(y[2+(1-cell)*aa+si[i]]for i in sub)+sum(y[2+2*aa+pi[u]]for u in combinations(sub,2))
   counters[0]+=1
   if val>=0:continue
   counters[1]+=1
   if any((d&x).bit_count()>2-(x>>i&1)for i,d in enumerate(A)):continue
   if good(k,cell,pat):
    raise AssertionError((k,p,cell,x,val))
 return counters
rows=json.loads((base/'prices.json').read_text())
assert len(rows)==len(set((k,tuple(p))for k,p,y,d in rows))==166
def ed(p):return sum(s//2-1+s%2 for s in p)
def we(p):return sum(s//2 if s%2 else max(0,s//2-2)for s in p)
allrows=[];coverage=[0,0]
for k in K:
 ps=set(ex(k));old=len(ps)
 for kk,pat,y,d in rows:
  if k!=kk:continue
  p=tuple(pat);ps.remove(p)
  for i,n in enumerate(replay(k,p,y,d)):coverage[i]+=n
 out=(len(ps),max(ed(p)for p in ps),max(we(p)for p in ps),max((s//2 for p in ps for s in p if not s%2),default=0))
 if k==17:assert [tuple(s for s in p if s!=2)for p in ps if 9 in p]==[(9,)]
 allrows.append(out);print('Outside',k,old,'->',out,flush=True)
assert allrows==list(zip((3,1,1,3,6,7,9,10,15,32,42,52,66,93),(3,0,0,2,3,3,4,5,5,7,8,8,9,10),(3,0,0,0,1,2,2,2,3,3,4,5,5,6),(2,1,1,2,3,4,3,3,5,5,6,7,7,8)))
print('PASS: 166 genuine negative-total prices; all external occupancy orbits and negative-price masks',coverage)
