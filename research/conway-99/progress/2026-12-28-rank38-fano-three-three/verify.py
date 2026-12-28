from itertools import product,permutations,combinations
from collections import Counter,defaultdict
Q=(53,77,83,106,154,166,169,212)
def a(i,j):
 if (i<8)==(j<8):return 0
 if i>=8:i,j=j,i
 return (Q[i]>>(j-8))&1
def N(i):return {j for j in range(16) if a(i,j)}
# all shore-preserving automorphisms, explicitly tested
aut=[]
sh=[frozenset(N(j)) for j in range(8,16)]
for p in permutations(range(8)):
 ns=[frozenset(p[k]for k in v)for v in sh]
 if set(ns)==set(sh):aut.append(p+tuple(8+sh.index(v)for v in ns))
pkgs=[]
for p,q in product(range(8),range(8,16)):
 if a(p,q):continue
 O=[i for i in range(16) if i not in (p,q) and not a(p,i) and not a(q,i)]
 for r,s in product([i for i in O if i>=8],[i for i in O if i<8]):
  if not a(r,s):continue
  tpl=(p,q,r,s)
  if min(tuple(h[v] for v in tpl) for h in aut)!=tpl:continue
  pkgs.append((tpl,tuple(v for v in O if v not in (r,s))))
print('aut',len(aut),'quad',len(pkgs))

# Fixed Fano p,r on line q, distinct line s through p; rp,sp complement in a flag.
# Relabel Fano core incidence so p=point1=0, q=form2=8, r=point4=3, s=form4=10.
fs=(0,8,3,10)
def fadj(i,j):
 if (i<7)==(j<7):return 0
 if i>=7:i,j=j,i
 return ((i+1)&(j-6)).bit_count()%2
p,q,r,s=fs
assert len(set(fs))==4 and [fadj(i,j)for i,j in combinations(fs,2)]==[0,0,0,0,0,1]
# Rank-three invertible maps on F2^3 and their induced actions on normals certify
# the single orbit of ordered flags (p,q,r,s), independent of any C8 relabel.
def perm7(basis):
 return tuple(__import__('functools').reduce(int.__xor__,(basis[k] for k in range(3) if (i>>k)&1),0) for i in range(1,8))
flagimages=set()
for basis in permutations(range(1,8),3):
 P=perm7(basis)
 if len(set(P))<7:continue
 L=[next(v for v in range(1,8) if all(((x&u).bit_count()-(P[x-1]&v).bit_count())%2==0 for x in range(1,8))) for u in range(1,8)]
 flagimages.add((P[p]-1,6+L[q-7],P[r]-1,6+L[s-7]))
assert len(flagimages)==7*3*2*2
r2,=set(v for v in range(7)if not fadj(v,q))-{p,r}
s2,=set(v for v in range(7,14)if not fadj(v,p))-{q,s}
fdata={(min(i,j),max(i,j)):fadj(i,j)for i,j in combinations(range(14),2)}
def aff(board,ms,adj):
 C=dict(board)
 for i,j in combinations(range(len(ms)),2):
  x,y=sorted((ms[i],ms[j]));v=adj(i,j)
  if x==y or (x,y) in C and C[x,y]!=v:return
  C[x,y]=v
 return C
def combine():
 n=Counter()
 for (x,ox),(y,oy) in product(pkgs,repeat=2):
  xm=dict(zip(x,fs));t=14
  for i in range(16):
   if i not in xm:xm[i]=t;t+=1
  XM=[xm[i]for i in range(16)]
  B=aff(fdata,XM,a);assert B
  yp,yq,yr,ys=y
  for om in permutations(ox):
   if any((z<8)==(v<8) for z,v in zip(oy,om)):continue
   ym=dict(zip(y,(p,q,r2,s2)));ym.update({z:xm[v]for z,v in zip(oy,om)});t=26
   for i in range(16):
    if i not in ym:ym[i]=t;t+=1
   n['pre']+=1;YM=[ym[i]for i in range(16)]
   C=aff(B,YM,a)
   if not C:continue
   n['compatible']+=1
   def nb(i):return {j for j in range(t) if C.get(tuple(sorted((i,j))))==1}
   if any(len(nb(i)&nb(j))>2-C.get((i,j),0) for i,j in combinations(range(t),2)):continue
   n['pair']+=1
   yield C,XM,YM
 print('boards',n)

import functools
def mask(ix):return sum(1<<i for i in ix)
def extpos(n,adj,maxh):
 sep=n//2;neighbors=tuple(mask([j for j in range(n)if adj(i,j)])for i in range(n))
 p=[]
 for h in range(maxh+1):
  for pp in combinations(range(sep),h):
   if h==2 and (neighbors[pp[0]]&neighbors[pp[1]]).bit_count()>=2:continue
   for nn in combinations(range(sep,n),h):
    if h==2 and (neighbors[nn[0]]&neighbors[nn[1]]).bit_count()>=2:continue
    m=mask(pp+nn)
    if all((m&neighbors[i]).bit_count()<=2-((m>>i)&1)for i in range(n)):p.append(m)
 return p
FEXT=extpos(14,fadj,1);XEXT=extpos(16,a,2)
@functools.lru_cache(None)
def masks(core,typ):
 n=len(core);adj=fadj if typ==0 else a
 full=mask(core)
 have={o:[mask([core[j]for j in range(n)if adj(i,j)])] for i,o in enumerate(core)}
 base=FEXT if typ==0 else XEXT
 return full,have,[mask([core[j]for j in range(n)if (v>>j)&1])for v in base]
def domains(C,X,Y):
 n=34;core=[tuple(range(14)),tuple(X),tuple(Y)]
 aux=[masks(c,typ)for c,typ in zip(core,[0,1,1])]
 mm=[]; metadata=[]
 for i in range(n):
  FXY={};fixed=mask([j for j in range(n)if j!=i and tuple(sorted((i,j))) in C]);ones=mask([j for j in range(n)if j!=i and C.get(tuple(sorted((i,j))))==1]);arr=[0];now=0
  for m,h,e in aux:
   v=[z for z in h.get(i,e) if not (z^ones)&fixed&m]
   arr=list({p|q for p in arr for q in v if not ((p^q)&now&m)})
   now|=m
  mm.append(tuple(sorted(arr)))
  metadata.append({z:sum(1<<j for j in (1,2) if i not in core[j] and (z&aux[j][0]).bit_count()==4) for z in mm[-1]})
 return mm,metadata
def arc(C,X,Y,limit=100000):
 mm,meta=domains(C,X,Y)
 if any(not l for l in mm):return 'domain',0
 count=0;n=34;m=len(mm);
 # Bitsets of support rows for inter-vertex constraints
 supp={}
 for i in range(n):
  for j in range(i):
   ar=[];br=[0]*len(mm[j])
   for ia,x in enumerate(mm[i]):
    e=(x>>j)&1; rr=0
    for ib,y in enumerate(mm[j]):
     if ((y>>i)&1)!=e or (x&y).bit_count()>2-e or e and (meta[i][x]&meta[j][y]):continue
     rr|=1<<ib;br[ib]|=1<<ia
    ar.append(rr)
   supp[i,j]=ar;supp[j,i]=br
 def walk(dom):
  nonlocal count
  count+=1
  
  todo=set(range(n))
  while todo:
   j=todo.pop();dj=dom[j]
   for i in range(n):
    if i==j:continue
    di=dom[i];new=0
    while di:
     b=di&-di;ix=b.bit_length()-1;di-=b
     if dj&supp[i,j][ix]:new|=b
    if not new:return 0
    if new!=dom[i]:dom[i]=new;todo.add(i)
  sizes=[(d.bit_count(),i)for i,d in enumerate(dom) if d&(d-1)]
  if not sizes:return emit([mm[j][dom[j].bit_length()-1]for j in range(n)],X,Y)
  _,i=min(sizes);bits=dom[i]
  while bits:
   b=bits&-bits;bits-=b
   new=dom[:];new[i]=b;res=walk(new)
   if res:return res
  return 0
 v=walk([(1<<len(z))-1 for z in mm])
 return ['dns0','ac','model'][1+v] if v in (-1,0,1) else 'xx',count

def exts(mat,xt,yt):
 F,Y,X=tuple(range(14)),tuple(yt),tuple(xt);masks3=[masks(v,t)for v,t in [(F,0),(X,1),(Y,1)]]
 full=0;arr=[0]
 for m,known,bank in masks3:
  old=full;full|=m;key=old&m;ds=defaultdict(list)
  for v in bank:ds[v&key].append(v)
  arr=[p|v for p in arr for v in ds[p&key]]
 n=len(mat)
 remain={i:14-x.bit_count()for i,x in enumerate(mat)}
 remain.update({(i,j):2-((mat[i]>>j)&1)-(mat[i]&mat[j]).bit_count() for i,j in combinations(range(n),2)})
 zero=tuple(mask([j for j in range(n)if j!=i and remain[tuple(sorted((i,j)))]==0]) for i in range(n))
 good=[]
 for x in arr:
  if ((x>>p)^(x>>q))&1:continue
  if any((x&v).bit_count()>2-((x>>i)&1) for i,v in enumerate(mat)):continue
  if any((x&zero[i]) and ((x>>i)&1) for i in range(n)):continue
  good.append(x)
 return good,remain

import json,hashlib
def signature(mat):return hashlib.sha256(','.join(map(str,mat)).encode()).hexdigest()
def emit(mat,x,y):
 global all_leaves
 all_leaves+=1
 good,r=exts(mat,x,y);codes=[0]+[mask(k if isinstance(k,tuple)else [k])for k,v in r.items() if v]
 if any(not any(a&m==m for a in good) for m in codes): hist['empty-neighborhood']+=1;return 0
 sig=signature(mat);payment=rec[sig];used[sig]=payment
 w={int(k):int(v)for k,v in payment};assert set(w)<=set(codes)
 nr={mask(k if isinstance(k,tuple)else [k]):v for k,v in r.items() if v};nr[0]=99-len(mat)
 assert sum(nr[k]*v for k,v in w.items())<0
 assert all(sum(v for k,v in w.items()if a&k==k)>=0 for a in good)
 hist['integer-price']+=1
 return 0

def verify(rec_in):
 global rec,used,hist,all_leaves
 rec,used,hist,all_leaves=rec_in,{},Counter(),0
 cs=Counter()
 for id,(C,X,Y) in enumerate(combine()):
  # Writing X=f, Y=-g, these four opposite sites are the acute agreements.
  acute=[u for i,u in enumerate(X)if u in Y and (i<8)!=(Y.index(u)<8)]
  assert len(acute)==4
  miss=4-sum(C.get(tuple(sorted((u,v))),0)for u,v in combinations(acute,2))
  cs['boards',miss]+=1
  if miss:continue
  def sq(i,j):return sum(a(i,y) and a(j,h) and a(h,y)for h in range(16)for y in range(16)if h!=i and y!=j)
  ed=[tuple(sorted((sq(X.index(i),X.index(j)),sq(Y.index(i),Y.index(j)))))for i,j in combinations(acute,2)if C.get(tuple(sorted((i,j))))]
  cs['three-three',ed.count((3,3))]+=1
  if ed.count((3,3))<=2:continue
  casecount=all_leaves
  name,nodes=arc(C,X,Y)
  assert name in ('ac','domain'),(id,name)
  cs['all-local' if all_leaves==casecount else 'shell',miss]+=1
 assert cs[('boards',0)]==64 and cs[('boards',1)]==57 and cs['three-three',3]==1 and cs['three-three',4]==0 and cs['shell',0]==1,cs
 print('PASS: missing-edge cases and first-shell counts',dict(cs),all_leaves,hist,'distinct prices',len(used))
 return used
if __name__=='__main__':
 from pathlib import Path
 import sys,base64,zlib
 folder=Path(__file__).parent
 if len(sys.argv)>1:
  rec={}
  for pth in Path(sys.argv[1]).glob('prices-*.json'):rec.update(json.loads(pth.read_text()))
  active=verify(rec);(folder/'prices.b64').write_bytes(base64.b64encode(zlib.compress(json.dumps(active,sort_keys=True,separators=(',',':')).encode(),9)))
 else:
  rec=json.loads(zlib.decompress(base64.b64decode((folder/'prices.b64').read_bytes())));assert verify(rec)==rec

