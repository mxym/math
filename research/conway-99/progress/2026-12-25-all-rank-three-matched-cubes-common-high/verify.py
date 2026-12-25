"""Standard-library proof replay for any three genuine, mutually matched signed cubes."""
import base64, hashlib, json, zlib, collections
from itertools import combinations,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from frames import *
D=Path(__file__).resolve().parent
def pts(w):
 while w:
  x=w&-w;yield x.bit_length()-1;w^=x
def oldwords(A):
 bs=[0]+[(1<<i)|(1<<(4+j))for i,j in product(range(4),repeat=2)]
 words=[(1<<(x+s))|(1<<(8+y+s))|(1<<(16+z+s)) for s in(0,4)for x,y,z in product(range(4),repeat=3)]
 words += [a|(b<<8)|(c<<16)for a,b,c in product(bs,repeat=3)];assert len(words)==5041
 return [w for w in words if legal(A,w)]
def legal(A,w):
 for i in pts(w):
  for j in pts(w&((1<<i)-1)):
   if (A[i]&A[j]).bit_count()+((A[i]>>j)&1)>=2:return False
 return all((w&r).bit_count()+((w>>i)&1)<=2 for i,r in enumerate(A))
def perms(A):
 for f,g,h in permutations(range(3)):
  for s in (0,1):
   for perm in P:
    a=[8*f+4*s+j for j in perm]
    b=[next(x for x in range(8*f+4*(1-s),8*f+4*(1-s)+4)if not(A[v]>>x)&1)for v in a]
    ls=a+b
    for j in (g,h):ls += [next(x for x in range(8*j,8*j+8)if (A[v]>>x)&1)for v in a+b]
    if all(mask(j for j in range(24)if A[i]>>ls[j]&1)==r for i,r in zip(ls,A)):yield ls
def twos(A,ww):
 ls=sorted(w for w in ww if w.bit_count()==6);out=[]
 for a,b in combinations(ls,2):
  k=a&b
  if k.bit_count()<=2 and all((A[i]&A[j]).bit_count()+((A[i]>>j)&1)==0 for i,j in combinations(pts(k),2)):out.append((a,b))
 return ls,out
def sym(r,autom):
 return {tuple(sorted(mask(j for j,x in enumerate(p)if (w>>x)&1) for w in r)) for p in autom}
def indexes(A,r,words):
 k=len(r);n=24+k;v=tuple(A[i]|mask(24+j for j,w in enumerate(r)if w>>i&1) for i in range(24))+tuple(r)
 E=list(combinations(range(n),2));pair={(a,b):j+n+1 for j,(a,b)in enumerate(E)};S=(1+n+len(E))
 y=[99-n,*[14-x.bit_count()for x in v],*[2-((v[i]>>j)&1)-(v[i]&v[j]).bit_count()for i,j in E]]
 assert min(y)>=0
 for i,j in ((0,1),(1,2),(2,0)):
  y += [8-k,11]+[(-2 if t//8 in(i,j)else 1)+sum((a>>t)&1 for a in r) if t<24 else 4 for t in range(n)]
 idx=[]
 for w in words:
  for b in range(1 if w.bit_count()>=4 else(1<<k)):
   x=w|(b<<24)
   if not legal(v,x):continue
   # Sparse + and - column indices. HHH mark forces independence from any word high in some source.
   pp=list(pts(x));plus=[0]+[i+1 for i in pp]+[pair[a]for a in combinations(pp,2)];minus=[]
   for l,(i,j)in enumerate(((0,1),(1,2),(2,0))):
    h=(w&((15<<(8*i))|(240<<(8*j)))).bit_count();R=S+(n+2)*l
    if h==1:continue
    plus.append(R+(h==0));(plus if h==0 else minus).extend(R+2+i for i in pp)
   idx.append((x,plus,minus))
 return y,idx
def check(data,y,cols):
 v=data;assert len(v)==len(y) and all(isinstance(x,int) for x in v)
 margin=-sum(a*b for a,b in zip(y,v));assert margin>0
 for _,p,m in cols:assert sum(v[i]for i in p)>=sum(v[i]for i in m)
 return margin
def treecheck(node,y,cols,lo,hi):
 if 'y' in node:
  v=node['y'];assert len(v)==len(y) and all(isinstance(x,int) for x in v)
  s=[sum(v[i]for i in a)-sum(v[i]for i in b)for _,a,b in cols];tar=sum(a*b for a,b in zip(v,y))
  assert sum(a*(l if a>=0 else h)for a,l,h in zip(s,lo,hi))>tar
  return 1,1
 w=node['w'];ind=next(i for i,c in enumerate(cols)if c[0]==w);j=node['q'];l,h=lo[ind],hi[ind];assert l<=j<h
 hi[ind]=j;a,b=treecheck(node['l'],y,cols,lo,hi);hi[ind]=h;lo[ind]=j+1;c,d=treecheck(node['h'],y,cols,lo,hi);lo[ind]=l
 return 1+a+c,b+d
def load():return json.loads(zlib.decompress(base64.b64decode((D/'prices.b64').read_bytes())))
if __name__=='__main__':
 data=load();ct=collections.Counter();dom=boards();assert len(dom)==36;bank=data['certs']; lkeys=set();margin=10**9
 for i,A in enumerate(dom):
  au=list(perms(A));assert list(range(24))in au;ww=oldwords(A);ls,bb=twos(A,ww);allset=set(bb)
  dead=set()
  for k,ss in [(1,[(w,)for w in ls]),(2,bb)]:
   left=set(ss);aa=0
   while left:
    a=min(left);e=sym(a,au);assert e<=left;left-=e;ct['n'+str(k)]+=1
    key=f'{i};'+','.join(map(str,a))
    if k==2 and any(s in dead for s in a):continue
    if k==1 and key not in bank:continue
    b=bank[key];lkeys.add(key);y,cols=indexes(A,a,ww)
    ct['word']+=len(cols);ct['cost'+str(k)]+=1
    if isinstance(b,list):margin=min(margin,check(b,y,cols))
    else:
     assert k==2 and b['noextra']==False
     lo=[0]*len(cols);hi=[(99-26 if w==0 else 14 if w.bit_count()==1 else 2 if w.bit_count()==2 else 1)for w,_,_ in cols]
     nn,nl=treecheck(b['tree'],y,cols,lo,hi);ct['nodes']+=nn;ct['leaves']+=nl
    if k==1:dead.update(x[0]for x in e)
   if k==1 and len(dead)==len(ls):ct['zero_mothers']+=1
 assert set(bank)==lkeys
 print('PASS: 36 bare mothers, no two triple-high sites; exact all-domain counts',dict(ct),'least direct margin',margin)
