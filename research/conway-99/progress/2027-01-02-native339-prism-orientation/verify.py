# Exact dual-prism test.  One input: the sealed seven-frame tables.
from functools import lru_cache
from collections import defaultdict
import sys
from itertools import permutations
import collections
from pathlib import Path
from itertools import combinations,product
from collections import Counter
import sys,json
from pathlib import Path
import gzip,base64,hashlib
HERE=Path(__file__).resolve().parent
def loadup(path):
 global gfor,orbit,ext,narrow,adds,arc,known,allowed
 sys.path.insert(0,str(path))
 from model import ext,narrow,adds
 from orbit import gfor,orbit
 data=gzip.decompress(base64.b64decode(''.join(f.read_text().strip()for f in sorted(path.glob('certificate-*.b64')))))
 assert hashlib.sha256(data).hexdigest()=='2ccfeae08724146303f7eb1cdcfdf14579df28ddd0d26988fb26b2cbc32ea4c9'
 cases=json.loads(data);arc={tuple(w):v[1]for w,k,v in cases if k=='role' and sum(m.bit_count()==1 for m in w)==2}
 known=list(sorted(arc));assert len(known)==7
 allowed=set().union(*(set(orbit(w))for w in known))
from functools import lru_cache
@lru_cache(None)
def before(L):
 g=gfor(L);e,D,Y,C=ext(g);assert narrow(g,e,D,Y,C)
 for layer in arc[tuple(L)]:
  for r,ls in layer.items():
   omit={m for m,_ in ls};D[int(r)]=[m for m in D[int(r)]if m not in omit]
 return g,e,D,Y,C
def run0(i):
 L=known[i];R,e,D,Y,C=before(L);T=[(1<<i)|(3<<(6+2*i)) for i in range(6)]
 edges=[(a,(a+1)%6)for a in range(6)if sum((R[v]&T[(a+1)%6]).bit_count()for v in [a,6+2*a,7+2*a])==2]
 A=set(sum(([a,b]for a,b in edges),[]))
 a,b=next((a,b)for a,b in combinations(A,2) if a%2!=b%2 and sum((R[v]&T[b]).bit_count()for v in [a,6+2*a,7+2*a])==3)
 prism=T[a]|T[b];rung=[(x,y)for x in [a,6+2*a,7+2*a]for y in [b,6+2*b,7+2*b]if R[x]>>y&1]
 opts=[m for r,ds in D.items()for m in ds];dom=[[m for m in opts if m&prism==1<<x|1<<y]for x,y in rung]
 return R,e,D,Y,C,a,b,prism,dom
def bits(m):return [i for i in range(m.bit_length()) if m>>i&1]
T=[1<<j|3<<(6+2*j)for j in range(6)]
@lru_cache(None)
def info(i,swap):
 R,e,D,Y,C,a,b,p,dm=run0(i)
 if swap:a,b=b,a
 def zf(mask,Dn,q):return Dn-(mask&T[a]).bit_count()-(-1)**a*(q[0]-q[1])
 Z=[zf(m,3*(T[a]>>h&1),Y[h])for h,m in enumerate(R)]
 J=[-1-3*(p>>h&1)+(p&m).bit_count()for h,m in enumerate(R)]
 out=[(r,m,zf(m,0,C(r)))for r,d in D.items()for m in d]
 return R,e,a,b,p,J,Z,out
def maps(i,j,sw):
 R,e,a,b,p,J,Z,OO=info(i,False);r,f,c,d,q,H,U,NN=info(j,sw)
 old=bits(T[b]);new=bits(T[c]);new2=bits(T[d]);old2=bits(T[a])
 ov={s:[h for h in range(18)if J[h]==-1 and not p>>h&1 and Z[h]==s] for s in [-1,1]}
 nv={s:[h for h in range(18)if H[h]==-1 and not q>>h&1 and U[h]==s] for s in [-1,1]}
 assert list(map(len,ov.values()))==[2,2] and list(map(len,nv.values()))==[2,2]
 for perm in permutations(old):
  pm=dict(zip(new,perm));pm.update({next(b for b in new2 if r[a]>>b&1):next(b for b in old2 if R[h]>>b&1)for a,h in zip(new,perm)})
  dom=[]
  for s in (-1,1):
   opts=[]
   for l in product([None]+ov[s],repeat=2):
    if l[0]==l[1]:continue
    opts.append({k:v for k,v in zip(nv[s],l) if v is not None})
   dom.append(opts)
  for x,y in product(*dom):
   shared={**pm,**x,**y}
   if any(((r[h]>>k)^(R[hg]>>kg))&1 for h,hg in shared.items()for k,kg in shared.items()):continue
   yield shared
def csp(i,j,sw,shared,solve=0):
 R,e,a,b,p,J,Z,OO=info(i,False);r,f,c,d,q,H,U,NN=info(j,sw)
 old=sorted(set(range(18))-set(shared.values()))
 new=sorted(set(range(18))-set(shared))
 def rel(h,m,inedge,G,share):
  return all(((m>>y)^(G[h]>>x))&1==0 for x,y in share.items())
 rs={v:[x for g,x,z in NN if z==Z[v] and rel(v,x,False,R,{y:x for x,y in shared.items()})]for v in old}
 cs={v:[x for g,x,z in OO if z==U[v] and rel(v,x,False,r,shared)]for v in new}
 if not all(rs.values()) or not all(cs.values()):return 0,None
 while True:
  bfr=sum(map(len,rs.values()))+sum(map(len,cs.values()))
  for l,h,rdom in [(rs,cs,old),(cs,rs,new)]:
   for a,opts in l.items():
    required=sum(1<<b for b,allowed in h.items() if all(q>>a&1 for q in allowed));forbid=sum(1<<b for b,allowed in h.items() if all(not(q>>a&1) for q in allowed))
    l[a]=[m for m in opts if m&required==required and not(m&forbid)]
    if not l[a]:return 1,None
  if sum(map(len,rs.values()))+sum(map(len,cs.values()))==bfr:break
 return 2,(rs,cs)
@lru_cache(None)
def features(i,sw,mark):
 dd=defaultdict(list)
 for r,m,z in info(i,sw)[-1]:dd[(z,m&mark)].append(m)
 return dd
def fast(i,j,sw,shared,anyopt=False):
 R,e,a,b,p,J,Z,OO=info(i,0);r,f,c,d,q,H,U,NN=info(j,sw)
 check=[]
 for g1,sw1,ole,bval,odom,ss in [(i,0,r,U,range(18),shared),(j,sw,R,Z,range(18),{y:x for x,y in shared.items()})]:
  hit=sum(1<<b for b in ss.values());db=features(g1,sw1,hit);rows={}
  for v in odom:
   if v in ss:continue
   need=sum(1<<h for k,h in ss.items() if ole[v]>>k&1)
   L=db.get((bval[v],need),[])
   if not L:return 0,(g1,sw1,v,bval[v],hit,need)
   rows[v]=L
  check.append(rows)
 return 1,check
loadup(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HERE.parent/'2027-01-02-native339-seven-frames')
nall=single=dead=0;hist=[]
for i in range(7):
 seen=sing=prop=0
 for j in range(7):
  for sw in (0,1):
   for shared in maps(i,j,sw):
    seen+=1
    t,d=fast(i,j,sw,shared)
    if not t:sing+=1;continue
    assert i==j==6 and len(shared)==8
    w,c=csp(i,j,sw,shared)
    assert w==1 and c is None
    prop+=1
 hist.append((seen,sing,prop))
 nall+=seen;single+=sing;dead+=prop
assert hist==[(1248,1248,0),(1248,1248,0),(1224,1224,0),(1224,1224,0),(1248,1248,0),(1248,1248,0),(1224,1222,2)]
assert (nall,single,dead)==(8664,8662,2)
print('Oriented color-exchange per first rim:',hist)
print('Raw alignments 7*7*2*6*36 =',7*7*2*6*36,'; complete overlap:',nall,'single empty:',single,'arc empty:',dead,'remaining: 0')
