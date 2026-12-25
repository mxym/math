"""Exact rank-free cut replay. Pass the published three-cube-joint-high directory."""
import json,base64,zlib,importlib.util,sys,collections
from itertools import combinations
from pathlib import Path
D=Path(__file__).resolve().parent
assert len(sys.argv)==2,"pass directory of 085c752d three-cube joint-high verifier"
F=Path(sys.argv[1]).resolve()
sp=importlib.util.spec_from_file_location('prior_cube',F/'verify.py');old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
C24=(1<<24)-1;pairs=[(0,1),(1,2),(2,0)]
def add(A,v):return tuple(a|(((v>>j)&1)<<len(A)) for j,a in enumerate(A))+(v,)
def sg(w):return (1 if w&15 else -1)if w.bit_count()==3 else 0
def typ(w):return -1 if w.bit_count()==3 else sum(1<<i for i in range(3)if w&(255<<(8*i)))
def apply(pi,u):return old.mask(j for j,x in enumerate(pi)if u>>x&1)
def system(A,external,t):
 n=len(A);P=list(combinations(range(n),2));off=1+n+len(P);ip={v:1+n+i for i,v in enumerate(P)};dirs=[]
 y=[99-n,*[14-w.bit_count()for w in A],*[2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count() for i,j in P]]
 assert min(y)>=0
 blocked=[0]*n
 for i,j in P:
  if not y[ip[i,j]]:blocked[i]|=1<<j;blocked[j]|=1<<i
 for i,j in pairs:
  pp=(15<<(8*i))|(240<<(8*j));h=[(a&pp).bit_count()for a in A[24:]];zz=[0]*24+[int(v==0)-int(v==2)for v in h]
  d=[(-2 if k//8 in (i,j)else 1)for k in range(24)]+[3*v-2 for v in h]
  y += [8-h.count(2),11-h.count(0),*[d[k]-sum(zz[x]for x in old.pts(a))for k,a in enumerate(A)]]
  dirs.append((pp,sum(1<<(24+k)for k,v in enumerate(h)if v==2)))
 sx=[0]*24+[sg(a&C24)for a in A[24:]];si=[1 if j%8<4 else -1 for j in range(24)]+[0]*(n-24)
 y += [16-sx.count(1),16-sx.count(-1)]+[4*si[k]-sum(sx[x]for x in old.pts(a))for k,a in enumerate(A)]
 cats=(0,1,2,4,3,5,6);sizes=[7-t]+[4+t]*3+[8-t]*3;outside=[typ(x&C24)for x in A[24:]]
 y += [s-outside.count(i)for i,s in zip(cats,sizes)];out=[]
 for w in sorted(external):
  v=w&C24;ids=list(old.pts(w))
  if any(w&blocked[x] for x in ids):continue
  if any((w&a).bit_count()+((w>>i)&1)>2 for i,a in enumerate(A)):continue
  if any((v&pp).bit_count()==2 and w&hh for pp,hh in dirs):continue
  p=[0]+[1+i for i in ids]+[ip[x]for x in combinations(ids,2)];m=[]
  for l,(pp,_) in enumerate(dirs):
   h=(v&pp).bit_count();r=off+(n+2)*l
   if h in (0,2):p.append(r+(h==0));(p if h==0 else m).extend(r+2+i for i in ids)
  s=sg(v);r=off+3*(n+2)
  if s:p.append(r+(s<0));(p if s>0 else m).extend(r+2+i for i in ids)
  b=typ(v)
  if b in cats:p.append(r+2+n+cats.index(b))
  size=w.bit_count();ub=99-n if size==0 else 14 if size==1 else 2 if size==2 else 1
  out.append((w,p,m,ub))
 return y,out
def bound(a,y,c):
 assert len(a)==len(y)and all(type(x)is int for x in a)
 margin=-sum(b*c for b,c in zip(a,y))
 for w,p,m,u in c:
  margin+=min(0,sum(a[i]for i in p)-sum(a[i]for i in m))*u
 assert margin>0
 return margin
def replay(A,root,ww,au,seq,t):
 B=add(A,root);au=[list(p)+[24] for p in au if apply(p,root)==root];assert au
 w0={w for w in ww if w.bit_count()!=6};_,base=system(B,w0|{u+(1<<24)for u in w0},t);rem={u for u,_,_,_ in base};stats=collections.Counter()
 assert seq and isinstance(seq[-1][0],str)
 for k,(r,a)in enumerate(seq):
  if r=='degree':
   assert k+1==len(seq);h=min(len({u&C24 for u in rem if (u&C24).bit_count()==3 and u>>v&1})for v in range(24));assert h==a and h<4
   stats['degree terminals']+=1;break
  if r=='base':assert k+1==len(seq);y,c=system(B,rem,t)
  else:
   assert isinstance(r,int)and r in rem
   C=add(B,r);y,c=system(C,rem|{u+(1<<25)for u in rem},t)
  bound(a,y,c);stats['integer cuts']+=1;stats['paid columns']+=len(c)
  if r=='base':stats['base terminals']+=1;break
  eq={apply(p,r)for p in au};assert eq<=rem;rem-=eq
 return stats
def load(f):return json.loads(zlib.decompress(base64.b64decode(f.read_bytes())))
if __name__=='__main__':
 data=load(D/'prices.b64');prior=old.load()['certs'];counts=collections.Counter();used=set();ds=old.boards();assert len(ds)==36
 for i,A in enumerate(ds):
  ww=old.oldwords(A);au=list(old.perms(A));todo={(w,)for w in ww if w.bit_count()==6}
  while todo:
   (r,)=min(todo);orbit=old.sym((r,),au);assert orbit<=todo;todo-=orbit;key=f'{i};{r}';counts['single orbits']+=1
   if key in prior:
    y,c=old.indexes(A,(r,),ww);old.check(prior[key],y,c);counts['prior direct']+=1;continue
   counts.update(replay(A,r,ww,au,data[key],1));used.add(key)
 assert len(used)==48 and used==set(data) and counts['single orbits']==174
 print('PASS, all ranks: no exterior vertex touches opposite shores of every one of three matched cubes.',dict(counts))
