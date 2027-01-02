"""Actual simultaneous mixed Fano paths. Standard Python and C++17 only."""
import hashlib,sys,itertools,subprocess,tempfile,ctypes as ct
from collections import Counter,defaultdict
from pathlib import Path
P=Path(__file__).resolve().parent
A=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parent/'2027-01-02-mixed-path-four-one-orbit'
for fname,sha in [('atlas.py','e5fb281c50620e9704663d2414c2a6ae31b3d3eb75b05e6fca46df974d9bddbb'),('layer.py','7ee0101f5b600999e66ac2d4e4f48a1acf491941dd2d407191810748dae297eb')]:
 assert hashlib.sha256((A/fname).read_bytes()).hexdigest()==sha
sys.path.insert(0,str(A))
from atlas import bit,bits,bc,autos,graph,inputs,cross
from layer import hist
Foo,D,A0,BB=inputs();B=BB[0]
order=A0+tuple(i for i in range(14)if i not in A0)
fr=[bit(j for j,x in enumerate(order)if (Foo[y]>>x)&1)for y in order]
sg=[1 if y<7 else -1 for y in order]
SH={n:{t for t in itertools.combinations(range(14),n) if n==1 or (sum(sg[i]for i in t)==0 and all(bool(fr[i]>>j&1)==(sg[i]!=sg[j]) for i,j in itertools.combinations(t,2)))}for n in (1,2,4)}
U=ct.c_uint64
def data():
    reg=hist(D);au=autos(D);assert len(au)==8
    def pt(m,t):return bit(t[x]for x in bits(m))
    H=[tuple(h)for h,x in reg];tab={tuple(sorted(h)):k for k,h in enumerate(H)}
    perms=[tuple(t[x]for x in B)for t in au];assert len(set(perms))==8
    reps={k for k,h in enumerate(H)if tuple(sorted(h))==min(tuple(sorted(pt(q,t)for q in h))for t in au)}
    maps=[[tab[tuple(sorted(pt(q,t)for q in h))]for h in H]for t in au]
    drest=tuple(i for i in range(16)if i not in B);dverts=B+drest
    index=(0,1,2,3)+tuple(range(14,26));dmask=bit(index)
    lu={j:i for i,j in zip(dverts,index)}
    def convert(m):return bit(lu[i]for i in bits(m&dmask))
    cnt=0;act=set();rows=defaultdict(set)
    for G in cross(Foo,D,A0,B,0):
     hi=[i for i in range(4,14)if bc(G[i]&dmask)==4]
     blind=[i for i in range(14,26)if not G[i]&16383]
     if any(G[i]>>j&1 for vv in(hi,blind) for i,j in itertools.combinations(vv,2)):continue
     r=tuple(convert(G[i])for i in range(4,14));rr=Counter(r)
     for k,(h,c)in enumerate(reg):
      if any(c[q]<v for q,v in rr.items()):continue
      cnt+=1
      for it,t in enumerate(au):
       j=maps[it][k];act.add(j)
       if j in reps:rows[j].add((perms[it],tuple(65536+x for x in perms[it])+tuple(pt(q,t)for q in r)))
    assert (cnt,len(act),len(rows))==(2657,1107,148)
    return reg,rows

def pair(H,f,g,cap):
 ft={v:[i for i,x in enumerate(f)if x==v]for v in set(f)};gt={v:[i for i,x in enumerate(g)if x==v]for v in set(g)}
 keys=sorted(ft.keys()&gt.keys());T=[];must=sum(max(0,len(ft[x])+len(gt[x])-(cap[x] if x else 11))for x in keys)
 if must>4:return 0
 for x in keys:
  L,M=ft[x],gt[x];k=cap[x]if x else 11
  T.append([tuple(zip(u,v))for n in range(max(0,len(L)+len(M)-k),min(len(L),len(M))+1)for u in itertools.combinations(L,n)for v in itertools.permutations(M,n)])
 found=0
 for opts in itertools.product(*T):
  eq=sum(opts,());q=len(eq)
  if q not in(1,2,4):continue
  cells=[(sg[i],sg[k])for i,k in eq];s=sum(v*w for v,w in cells);d=0
  if abs(s)==q:
   if tuple(sorted(i for i,k in eq))in SH[q]and tuple(sorted(k for i,k in eq))in SH[q]:d=2
  elif s==0 and q==4 and len(set(cells))==4:d=1
  if d:yield eq,s

def glue(H,fields,eqs,ang,cap):
 l=len(fields);roots=list(range(14*l+24))
 def root(i):
  while i!=roots[i]:roots[i]=roots[roots[i]];i=roots[i]
  return i
 def join(i,j):
  x,y=root(i),root(j);roots[max(x,y)]=min(x,y)
 for t,f in enumerate(fields):
  for k,v in enumerate(f):
   if v>=65536:join(v-65536,24+14*t+k)
   elif v in H:join(16+H.index(v),24+14*t+k)
 for x,y,eq in eqs:
  for k,h in eq:join(24+14*x+k,24+14*y+h)
 ids=sorted({root(i)for i in range(len(roots))});size=len(ids)
 if any(root(i)!=i for i in range(24)):return False
 V=[[ids.index(root(24+14*t+k))for k in range(14)]for t in range(l)]
 if any(len(set(rr))!=14 for rr in V):return False
 if any(len(set(V[x])&set(V[y]))!=len(eq) for x,y,eq in eqs):return False
 keys={}
 for t,f in enumerate(fields):
  for v,i in zip(f,V[t]):
   if i in keys and keys[i]!=v:return False
   keys[i]=v
 cnt=Counter(keys.values())
 if any(k> (cap[v] if v else 11)for v,k in cnt.items()):return False
 G=[0]*size;K=[0]*size
 def row(i,m,v):
  if (G[i]^v)&m&K[i]:return False
  G[i]|=v;K[i]|=m;return True
 def link(i,j,w):return row(i,1<<j,w<<j)and row(j,1<<i,w<<i)
 for i in range(16):assert row(i,(1<<24)-1,D[i]|bit(16+j for j,h in enumerate(H)if h>>i&1))
 for j,h in enumerate(H):assert row(16+j,(1<<24)-1,h)
 for t,f in enumerate(fields):
  v=V[t];m=bit(v)
  for k,i in enumerate(v):
   if not row(i,m,bit(v[j]for j in bits(fr[k]))):return False
   if f[k]<65536 and not all(link(i,h,f[k]>>h&1)for h in range(16)):return False
 sig=[bit(v[i]for i in range(14)if sg[i]==s)for v in V for s in (1,-1)]
 return bool(lib.possible(size,(U*size)(*G),(U*size)(*K),(U*(2*l))(*sig),l,(ct.c_int*(l*l))(*ang)))

def run():
 reg,rows=data();pair_checks=0;tt=0;candidate=0;tot=0;ss=Counter();live=Counter()
 for hi,U0 in sorted(rows.items()):
  H,external=reg[hi];cap=Counter(external);cap.update({65536+k:1 for k in range(16)});V=sorted(U0);pairs={};adj=[0]*len(V)
  # At most one actual Fano per directed ordinary path by six-site closure.
  for i,(t,f)in enumerate(V):
   for j,(r,g)in enumerate(V[:i]):
    if t==r:continue
    tot+=1;lst=[]
    for eq,z in pair(H,g,f,cap):
     pair_checks+=1
     if glue(H,(g,f),[(0,1,eq)],[0,abs(z),abs(z),0],cap):lst.append((eq,z))
    if lst:pairs[j,i]=lst;adj[j]|=1<<i
  for i in range(len(V)):
   for j in bits(adj[i]):
    for k in bits(adj[i]&adj[j]):
     tt+=1;fs=(V[i][1],V[j][1],V[k][1])
     for (e,z),(t,v),(w,u)in itertools.product(pairs[i,j],pairs[i,k],pairs[j,k]):
      candidate+=1;A=[0,abs(z),abs(v),abs(z),0,abs(u),abs(v),abs(u),0]
      if glue(H,fs,[(0,1,e),(0,2,t),(1,2,w)],A,cap):
       live[tuple(sorted((abs(z),abs(v),abs(u))))]+=1
       if sum(live.values())<9:print('unresolved',hi,i,j,k,z,v,u,flush=True)
  ss[len(pairs)]+=1
 print('RESULT',tot,pair_checks,tt,candidate,'survivors',sorted(live.items()),flush=True)
 assert (tot,pair_checks,tt,candidate)==(37144,76772,4,4)
 return live
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as td:
  so=Path(td)/'geometry.so'
  subprocess.run(['g++','-O2','-std=c++17','-fPIC','-shared',str(P/'geometry.cpp'),'-o',str(so)],check=True)
  lib=ct.CDLL(str(so));live=run()
  assert not live
  print('PASS. No three path partners for one ordinary 016.')
