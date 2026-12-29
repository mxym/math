"""Exact certificate replay for all four-occupied squares; Python 3.10+, NumPy."""
import os,sys,gzip,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
os.chdir(Path(__file__).resolve().parent)
from extensions import *
from archive import load_archive
from collections import Counter
def read(n):
 b=gzip.decompress(load_archive(n));print(n,hashlib.sha256(b).hexdigest(),flush=True);return json.loads(b)
def key(k):i,p,h,w=k;return(i,p,h,None if w is None else tuple(w))
A=read('prices.json.gz');DICT={key(k):(l,g)for k,l,g in A};assert len(A)==len(DICT)==1567
full=set()
for i,(s,u,ra,rb,n,T,r) in enumerate(sh):
 da=18-s-ra;db=18-u-rb
 for p,h in it.product(range(da//2+1),range(db//2+1)):
  if ra>=2 and p==0 or rb>=2 and h==0:continue
  if not 0<=da-p<=4 or not 0<=db-h<=4:continue
  full.add((i,p,h,None))
assert len(sh)==389 and len(full)==1278
full-={(56,2,2,None),(235,2,1,None)}
tail={(i,j,k)for i in range(5)for j in range(10)for k in range(17)if 12<=j+k<=17};assert len(tail)==295
keep={(1,4,8),(1,5,7),(2,4,8),(2,5,7)};full.update((56,2,2,w)for w in tail-keep);assert full==set(DICT)
gap=10**100;rows=0;flags=Counter()
for (i,p,h,w),(pay,g)in DICT.items():
 cs=[c for c,t in pay if c[0]in ('p','c')]
 assert all(c[0] in ('c','p','b','e')and type(t)==int for c,t in pay)
 M,B,ni,nbase,ub=shortmodel(i,p,h,w,cs);cnt=0;r=0;b=[0]*len(ub)
 for c,t in pay:
  if c[0]=='b':
   j=c[1];assert 0<=j<nbase and t>=0
  elif c[0]=='e':
   j=ni+c[1];assert 0<=c[1]<len(M)-ni
  else:
   j=nbase+cnt;cnt+=1;assert t>=0
   if c[0]=='p':assert len(c[1])<=30 and max(map(abs,c[1]))<=100000
   else:assert max(map(abs,c[2]))<=40 and 0<=c[1]<40
  r+=int(B[j])*t
  for k in np.flatnonzero(M[j]):b[k]+=int(M[j,k])*t
  flags[c[0]]+=1
 assert cnt==len(cs)
 r+=sum(max(0,-y)*z for y,z in zip(b,ub))
 assert r==-g and r<0,(i,p,h,w,r,g)
 rows+=len(pay);gap=min(gap,g)
print('population/tip/edge certificates',len(sh),1278,'=',1276,'+2; edge ledger 295=291+4; prices',len(DICT),'components',rows,'strict least',gap,dict(flags),flush=True)
bad,live,short=read('tail.json.gz')
# The alternative exceptional table with unequal distances is eliminated by raw lattice shells.
s,u,ra,rb,n,T,r=sh[235]
assert (s,u,ra,rb,n)==(11,14,3,2,19) and T==((0,0,0,2),(0,3,4,0),(0,4,3,0),(1,1,1,0))
def tup(x):return tuple(map(tuple,x))
Q={tup(ed):v for i,ed,v in short if i==235};assert len(Q)==3;checked=set()
for RR,ev in iterate(*sh[235]):
 G,V,E,nms,q=opG(s,u,tuple(r),tuple((i,j)for i,j,k in RR),ev);q0,no,parts,vals=Q[ev];v=np.zeros(len(q),dtype=np.int64)
 for l,m in parts:v[nms.index(l)]=m
 assert np.array_equal(v@V,vals) and int(v@q)==q0 and int(v@G@v)==no
 assert (q0,no)in ((0,24),(2,28));checked.add(ev)
assert checked==set(Q);print('unequal-distance exceptional signature',len(Q),'exact short forbidden fields',flush=True)
def kcode(w,code):return tuple(w),tup(code)
neg={kcode(w,code):v for w,code,v in bad};exts={kcode(w,code):(R,price,g)for w,code,R,price,g in live}
assert len(neg)==len(bad)==2116 and len(exts)==len(live)==12 and not(set(neg)&set(exts))
allboards=set();scores=Counter()
for w in sorted(keep):
 for code,G in boards(w):
  k=kcode(w,code);assert k not in allboards;allboards.add(k);scores[w]+=1
  if k in neg:
   v=np.array(neg[k],dtype=np.int64);assert len(v)==32 and max(abs(v))<=100000;assert int(v@G@v)<0
assert allboards==(set(neg)|set(exts));print('explicit bipartite T boards',len(allboards),dict(scores),'integer negative vectors',len(neg),flush=True)
batch=0;lower=[]
for w,code in sorted(exts):
 R,p,g=exts[(w,code)];cnt,X,Y=ext(code,R);p=np.asarray(p,dtype=np.int64);assert np.max(abs(p))<=5
 l=int((X@p).min());h=int(Y@p)
 assert l>=0 and h==-g and h<0,(w,code,l,h)
 batch+=len(X);lower.append(g);print('external',w,code,len(X),l,h,flush=True)
print('PASS all 12 exterior atom inventories',batch,'strict least',min(lower),'hence Q=0 on L+226, n2 <=',3*2079,flush=True)
