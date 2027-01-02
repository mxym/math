from itertools import product,combinations
from functools import lru_cache
from collections import Counter
import sys,time
pcount=int.bit_count
def el(x):
 while x:
  s=x&-x;yield s.bit_length()-1;x^=s
def mask(L):return sum(1<<x for x in L)
def md(x,y):return (x[0]*y[1]+x[1]*y[0]+x[2]*y[2]+x[3]*y[3])%7
e=(1,0,0,0);v=[e]+[(-(i*i+j*j)%7,4,i,j)for i,j in product(range(7),repeat=2)]
W=[tuple(q*k%7 for q in x)for x in v for k in (1,2,3)]
Ws={w:i for i,w in enumerate(W)}|{tuple(-z%7 for z in w):i for i,w in enumerate(W)}
A=[mask(i for i,q in enumerate(W)if md(x,q)in(3,4))for x in W]
from pathlib import Path
import runpy,hashlib
up=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2027-01-02-rank40-fano-twenty-nine'
u=up/'verify.py';assert hashlib.sha256(u.read_bytes()).hexdigest()=='c0dde6dd721d026d9948a4bdbd90e95ede9bea0a611894a316f4f0181f7b7a0b'
K=runpy.run_path(str(u))['charts']()
T=set()
for s in K:
 for a in range(7):
  for b in range(7):
   if (a*a+b*b)%7!=1:continue
   for d in (1,-1):
    L=[(a*(i//7)-b*d*(i%7),b*(i//7)+a*d*(i%7))for i in s]
    for i,j in product(range(7),repeat=2):
     T.add(tuple(sorted(((x+i)%7)*7+(y+j)%7 for x,y in L)))
assert len(T)==5096
D=[7<<(i//3*3)for i in range(150)]
allpts=list(product(range(7),repeat=4))
@lru_cache(None)
def stars(i):
 f=W[i]; w=next(z for z in Ws if md(z,f)==1);s=next(z for z in allpts if md(z,f)==md(z,w)==0 and md(z,z)==1)
 t=next(z for z in allpts if md(z,f)==md(z,w)==md(z,s)==0 and md(z,z)==1)
 dest=[]
 for x,y in product(range(7),repeat=2):
  z=tuple((-(x*x+y*y)*h+4*j+x*k+y*l)%7 for h,j,k,l in zip(f,w,s,t));dest.append(Ws[z])
 assert set(dest)==set(el(A[i]))
 return tuple(mask(dest[x]for x in a)for a in T)
@lru_cache(None)
def touch(i,j):
 return tuple(s for s in stars(i) if s>>j&1)
def redpool(S,T,n):
 for j in el(T):
  T&=~(D[j] & ~S) if S&D[j] else T
 for j in el(S):
  z=A[j]&S
  if z.bit_count()>5:return 0
  if z.bit_count()==5:T&=~(A[j]&~S)
  if any(A[k]&z for k in el(z)):return 0
  for k in el(z):T&=~(A[j]&A[k])
 cand=T&~S
 if len({i//3 for i in el(cand)})+S.bit_count()<n:return 0
 return T

def complete(S,P,n,ct):
 ct['finishnodes']+=1
 P=redpool(S,P,n)
 if not P:return False
 groups={j//3 for j in el(P)}
 if len(groups)==n:
  add=mask(j for j in el(P&~S)if (P&D[j]).bit_count()==1)
  if add:return complete(S|add,P,n,ct)
 nopt=n-S.bit_count()
 fixedsum=sum(min(5,(A[j]&P).bit_count())for j in el(S))
 gmax=[max(min(5,(A[j]&P).bit_count()) for j in el(P&(7<<(3*k)))) for k in groups if not S&(7<<(3*k))]
 if fixedsum+sum(sorted(gmax,reverse=True)[:nopt]) < ((n*n-15*n+5)//6)*2: return False
 if not nopt:
  ct['actual']+=1
  print('SURV',sorted(el(S)),flush=True);return True
 cand=tuple(el(P&~S));j=max(cand,key=lambda k:(S&A[k]).bit_count()*3+(P&A[k]).bit_count())
 return complete(S|(1<<j),P,n,ct) or complete(S,P^(1<<j),n,ct)
def run(st,n=29):
 root=0;R=tuple(3*(i+1)for i in st);S=mask(R)|1;U=redpool(S,(1<<150)-1,n);c=Counter();examples=[]
 def rec(chosen,S,P,d):
  c[d]+=1
  if d==len(chosen):
   c['done']+=1
   assert not complete(S,P,n,c)
   if len(examples)<5:examples.append((S.bit_count(),P.bit_count()))
   return
  opts=[]
  for j in chosen[d:]:
   sel=A[j]&S
   O=[z for z in touch(j,0)if z&sel==sel and z&P==z]
   if not O:return
   opts.append((len(O),j,O))
  _,j,O=min(opts);cc=chosen[:d]+(j,)+tuple(k for k in chosen[d:]if k!=j)
  for z in O:
   V=S|z
   if (len({i//3 for i in el(V)})!=V.bit_count()):continue
   pp=redpool(V,P&~(A[j]&~z),n)
   if pp:rec(cc,V,pp,d+1)
 for cc in combinations(R,4):
  rec(cc,S,U,0)
 return c,examples

EXPECTED=[(5, 1477, 2640, 890, 88, 284, 0), (5, 1293, 2335, 1153, 139, 501, 0), (5, 1541, 4719, 836, 18, 44, 0), (5, 1605, 4868, 1018, 10, 28, 0), (5, 1615, 3688, 625, 31, 76, 0), (5, 1127, 1995, 820, 157, 557, 0), (5, 1240, 2851, 1096, 236, 866, 0), (5, 1125, 2436, 1124, 178, 794, 0), (5, 1585, 3994, 855, 28, 72, 0), (5, 1436, 3355, 1038, 61, 216, 0), (5, 1715, 4194, 975, 20, 60, 0)]
if __name__=='__main__':
 assert len(K)==len(EXPECTED)
 for p,expect in zip(K,EXPECTED):
  c,_=run(p);got=tuple(c[j]for j in (0,1,2,3,4,'finishnodes','actual'));assert got==expect,(p,got)
  print(p,got,flush=True)
 print('PASS',sum(x[4]for x in EXPECTED),'fully closed-star subproblems;',sum(x[5]for x in EXPECTED),'terminal nodes. No family of 29.')
