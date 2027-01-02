"""Regenerate the named ordinary/Fano traces and join three orthogonal partners."""
from pathlib import Path
from collections import defaultdict
from itertools import combinations,product,permutations
from tempfile import TemporaryDirectory
import subprocess,hashlib,sys,argparse
p=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--atlas',type=Path,default=p.parent/'2027-01-02-mixed-path-four-one-orbit');up=parser.parse_args().atlas.resolve()
def h(a):return hashlib.sha256(a).hexdigest()
def read(digest,path):
 b=path.read_bytes();assert h(b)==digest,(path,h(b));return b
read('e5fb281c50620e9704663d2414c2a6ae31b3d3eb75b05e6fca46df974d9bddbb',up/'atlas.py')
read('7ee0101f5b600999e66ac2d4e4f48a1acf491941dd2d407191810748dae297eb',up/'layer.py')
sys.path.insert(0,str(up))
from atlas import graph,bit,autos
from layer import hist
D=graph([43,86,89,101,149,172,178,202]);F=graph([bit((i+j)%7 for j in (0,1,2,4)) for i in range(7)])
R=hist(D);A=autos(D);B=autos(F)
assert (len(R),len(A),len(B))==(1820,8,168)
fixed=[u for u in B if u[:2]==(0,1)]
assert fixed==[(0,1,2,3,4,5,6,7,8,9,10,11,12,13),(0,1,4,3,2,6,5,7,9,8,12,11,10,13),(0,1,5,3,6,2,4,11,8,9,12,7,10,13),(0,1,6,3,5,4,2,11,9,8,10,7,12,13)]
assert len({(u[0],u[1])for u in B})==42
M=sorted({min((u[i],u[j])for u in A)for i in range(8) for j in range(8,16)if not D[i]>>j&1})
assert M==[(0,10),(0,12),(0,14),(0,15)]
rr=[(k,x,y,*a) for x,y in M for k,(a,b) in enumerate(R)]
src=('\n'.join(' '.join(str(t) for t in r)for r in [D,F,[len(rr)],*rr])+'\n').encode()
assert h(src)=='be4c9f2c934e82f9235295440ffa1ba6c43fd043833c4d898cd4ec57637a8742'

from atlas import bits
H=[tuple(a) for a,b in R]
def rem(a,m):return bit(a[i] for i in bits(m))
def pc(x):return x.bit_count()
idx={frozenset(h):i for i,h in enumerate(H)}
trans={};reps=set()
for k,hh in enumerate(H):
 ds=[idx[frozenset(rem(a,z)for z in hh)]for a in A];h0=min(ds)
 trans[k]=h0,[a for a,i in zip(A,ds)if i==h0];reps.add(h0)
assert len(reps)==243
def get_trace(x,y,ft,hh):
 hi=[0,0];lo=[0,0,0,0]
 for j,v in enumerate(ft,2):
  shore=int(j>=7)
  if v in hh:hi[shore]|=1<<hh.index(v)
  elif v:
   assert pc(v&255)==pc(v>>8)==1
   l=(v&255).bit_length()-1;r=(v>>8).bit_length()-1
   z=1<<(8*l+r);q=2*shore+int(bool(lo[2*shore]&z));assert not lo[q]&z;lo[q]|=z
 return hi,lo
def named():
 with TemporaryDirectory()as td:
  exe=Path(td)/'census';subprocess.run(['g++','-std=c++17','-O2',str(p/'enumerate.cpp'),'-o',str(exe)],check=True)
  q=subprocess.run([exe],input=src,capture_output=True,check=True)
 assert q.stderr.split()==b'RESULT 7280 167972 66360 0 812548 812548 214284 53571 0'.split()
 rows=q.stdout.splitlines();assert len(rows)==53571
 groups=defaultdict(set);full=defaultdict(lambda:defaultdict(set));mapped={}
 for line in rows:
  k,x,y,hp,hm,w,*ft=map(int,line.split());assert len(ft)==12
  hh,_=get_trace(x,y,ft,H[k]);assert hh==[hp,hm]
  h0,aa=trans[k]
  for a in aa:
   def mv(z):
    u=a,z
    if u not in mapped:mapped[u]=rem(a,z)
    return mapped[u]
   t=tuple(map(mv,ft));hi,low=get_trace(a[x],a[y],t,H[h0]);key=(a[x],a[y],*hi,mv(w),*low)
   groups[h0].add(key);full[h0][key].add(t)
 return groups,full
def cells(r):
 x,y,hp,hm,w,u,v,t,k=r
 return [(1<<x|1<<y|hp<<16,u,v,3+pc(hp)),(hm<<16,t,k,pc(hm)-3)]
def mayjoin(f,g,one):
 for d,a,a2,b in f:
  for e,v,v2,c in g:
   known=pc(d&e)
   least=known+pc(a&v&one)+pc((a2&v)|(a&v2))+pc(a2&v2)
   most=known+pc(a&v)+pc(a2&v2)+min(b,c)
   if not least<=1<=most:return False
 return True
def cases(h,rr,cap):
 pair=list(combinations(range(3),2));sg=list(product((1,-1),repeat=2));single=lambda v:tuple(int(v[i]==s and v[j]==t)for i,j in pair for s,t in sg)
 base=[tuple(int((x==i or y==i)if i<16 else bool(a>>(i-16)&1))-int(i>=16 and b>>(i-16)&1)for x,y,a,b,w,*z in rr)for i in range(24)]
 classes=[]
 for i,c in enumerate(cap):
  if not c:continue
  z=(1<<(i//8))|(1<<(8+i%8));opts=[]
  for x,y,a,b,w,u,v,t,k in rr:
   po=(u>>i&1)+(v>>i&1);mi=(t>>i&1)+(k>>i&1);opts.append(sorted(set(permutations([1]*po+[-1]*mi+[0]*(c-po-mi)))))
  values=sorted({tuple(sorted(zip(*o)))for o in product(*opts)});classes.append((z,values))
 def B(left,need,links,mn):
  if not left:
   if max(need+links)==0:yield []
   return
  for id in range(mn,27):
   v=tuple(id//3**i%3-1 for i in range(3));q=tuple(t-int(v[i]==s)for t,(i,s)in zip(need,product(range(3),(1,-1))));t=tuple(y-z for y,z in zip(links,single(v)))
   if min(q+t)<0 or max(q+t)>left-1:continue
   for tail in B(left-1,q,t,id):yield [v]+tail
 for pats in product(*(v for z,v in classes)):
  extras=[(z,v) for (z,_),pat in zip(classes,pats)for v in pat if any(v)];allv=base+[v for z,v in extras];n=tuple(1-sum(r) for r in zip(*(single(v)for v in allv)))
  if min(n)<0:continue
  ds=tuple(z for r in rr for z in (3+r[2].bit_count(),r[3].bit_count()-3))
  for bb in B(11,ds,n,0):
   e=extras+[(0,v)for v in bb if any(v)];yield base+[v for z,v in e],[0]*16+list(H[h])+[z for z,v in e]
def arm(k,rr,T,V,masks):
 r=rr[k];x,y=r[:2];ret=set()
 for t in T[k]:
  blocks=defaultdict(list);poss=defaultdict(list)
  for i,m in enumerate(t,2):blocks[m,1 if i<7 else -1].append(i)
  for j in range(16,len(masks)):
   if V[j][k]:poss[masks[j],V[j][k]].append(j)
  assert all(len(poss[kk])==len(vals)for kk,vals in blocks.items())
  for paths in product(*(permutations(poss[kk])for kk in blocks)):
   ids=[x,y]+[None]*12
   for vals,loc in zip(blocks.values(),paths):
    for p,i in zip(vals,loc):ids[p]=i
   # Full graph columns restricted to this labeled Fano. This removes only indistinguishable automorphisms.
   f=bit(ids);pos=bit(ids[:7]);T0=[]
   for i in range(len(masks)):
    if f>>i&1:T0.append(rem(ids,F[ids.index(i)]))
    else:T0.append(0)
   ret.add(tuple(T0))
 return sorted(ret)

def run():
 groups,full=named();count=edges=0;tri=[];out=[]
 for h in sorted(reps):
  rows=sorted(groups[h]);count+=len(rows);cap=[2-(D[i//8]>>(8+i%8)&1)-sum((b>>(i//8)&1)*(b>>(8+i%8)&1)for b in H[h])for i in range(64)];assert set(cap)<={0,1,2}and sum(cap)==64
  one=bit(i for i,v in enumerate(cap)if v==1);cs=list(map(cells,rows));adj=[set()for i in rows]
  for i in range(len(rows)):
   for k in range(i):
    if mayjoin(cs[i],cs[k],one):adj[i].add(k);edges+=1
  for i,nb in enumerate(adj):
   for j in sorted(nb):
    for k in sorted(nb&adj[j]):
     I=k,j,i;tri.append((h,I));rr=[rows[t]for t in I];T=[full[h][r]for r in rr]
     for V,ms in cases(h,rr,cap):
      aa=[arm(q,rr,T,V,ms)for q in range(3)]
      shared=[l for l,s in enumerate(V)if s[0]and s[1]];assert len(shared)==4;common=bit(shared)
      passes=sum(not any((a[t]^b[t])&common for t in shared)for a,b in product(*aa[:2]))
      out.append((h,len(V),tuple(map(len,aa)),tuple(shared),passes))
 assert (count,edges,tri)==(6400,2574,[(9,(6,17,28)),(258,(5,11,17))]),(count,edges,tri)
 assert out==[(9,41,(6,6,12),(28,30,34,35),0),(258,41,(24,24,12),(25,26,29,37),0),(258,42,(24,24,12),(25,26,29,41),0)],out
 print('PASS',len(rr),len(reps),count,edges,tri,out)
if __name__=='__main__':run()
