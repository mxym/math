import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from five import *
from itertools import combinations_with_replacement as rep
from math import isqrt
from pathlib import Path
import json,sys
from fractions import Fraction as Q
from functools import reduce
from math import gcd
from collections import Counter,defaultdict
def getY():
 Y=np.zeros((39,39),int);Y[:3,:3]=1-np.eye(3,dtype=int)
 for l in range(6):
  for v in range(6):
   i=3+6*l+v;Y[v//2,i]=Y[i,v//2]=1
   for w in range(v):
    j=3+6*l+w
    if v//2==w//2 or v%2==w%2:Y[i,j]=Y[j,i]=1
 W=27*np.eye(39,dtype=int)-9*Y+np.ones((39,39),int);S=sp.Matrix(W);pv=list(S.rref()[1]);P=S.extract(pv,pv).inv();den=int(s.ilcm(*[i.q for i in P]));V=np.array(P*den,dtype=np.int64)
 assert len(pv)==31 and max(abs(int(x))for x in V.flat)*64*39*39<2**63
 # For fixed r, count complete convex envelope on actual vertices; all rows of PSD/adj matrices are represented.
 root=(0,0,2,2,4,4);sig=lambda a:np.array([1-9*(i>=3 and i==3+6*((i-3)//6)+a[(i-3)//6])for i in pv]);u=sig(root)
 go=defaultdict(set);nc=Counter()
 for typ in set(permutations([0,0,1,1,2,2])):
  for ss in product(range(2),repeat=6):
   word=tuple(2*a+b for a,b in zip(typ,ss));ov=sum(a==b for a,b in zip(word,root))
   if ov>2:continue
   v=sig(word)
   for e in range(2):
    if ov>2-e:continue
    f=Q(den*(1-9*e)-int(u@V@v),63*den)
    go[e,ov].add(f)
 return go
def permsK():
 P=[]
 for p in permutations(range(4)):
  for ss in product([1,-1],repeat=3):
   w=(1,)+ss
   if all(w[i]*w[j]*K[p[i],p[j]]==K[i,j]for i in range(4)for j in range(4)):P.append(p);break
 return P
def classes(n):
 P=proj(n);de=int(s.ilcm(*[i.q for i in P]));V=np.array(P*de,dtype=np.int64)
 gr=defaultdict(list)
 for y in product(*(range(-v,v+1,2)for v in n)):
  v=np.array(y);b=2*de+15*int(v@V@v)
  if b<0:continue
  t=0 if b==0 else int(s.prod(f for f,a in s.factorint(b).items()if a%2))
  h=isqrt(b//t)if t else 0
  assert t*h*h==b;gr[t].append((y,h))
 return V,de,gr
REC={};WRITE=False;cnt=Counter()
def impossible(cols,rhs,key,part):
 if not cols:return True
 ar=np.array(cols,dtype=np.int64);r=np.array(rhs,dtype=np.int64);assert ar.shape[1]==len(r)
 mi=ar.min(axis=0);ma=ar.max(axis=0); tot=sum(r[:part]);assert (ar[:,:part].sum(axis=1)==1).all()
 if any(r<mi*tot)or any(r>ma*tot):cnt['single_row']+=1;return True
 if WRITE:
  from scipy.optimize import linprog
  from scipy.sparse import csr_matrix
  primal=linprog(np.zeros(len(ar)),A_eq=csr_matrix(ar.T),b_eq=r,method='highs')
  if primal.success:return False
  if primal.status!=2:raise Exception(primal.message)
  dual=linprog(r,A_ub=csr_matrix(-ar),b_ub=np.zeros(len(ar)),bounds=(-1,1),method='highs')
  assert dual.success and r@dual.x<0
  for scale in [1,2,3,4,5,6,8,10,12,14,20,24,30,40,48,60,120,420,1000,10000,100000,1000000,10000000]:
   y=np.rint(scale*dual.x).astype(np.int64);y[:part]+=max(0,-min(ar@y))
   if r@y<0:break
  else:raise RuntimeError(('could not rationalize',key,r@dual.x))
  dv=reduce(gcd,map(abs,y));y=y//dv;REC[key]=[[i,int(v)]for i,v in enumerate(y)if v]
 else:
  if key not in REC:return False
  y=np.zeros(len(r),dtype=np.int64)
  for i,v in REC[key]:assert not y[i]and 0<=i<len(r);y[i]=v
 assert max(max(abs(int(v))for v in ar.flat),max(abs(int(v))for v in r))*sum(abs(int(v))for v in y)<2**63
 assert (ar@y).min()>=0 and r@y<0,(key,min(ar@y),r@y)
 cnt['priced']+=1;cnt['columns']+=len(ar);return True
def run():
 fs=getY(); geo=defaultdict(set)
 for k,s0 in fs.items():
  for f in s0:geo[f].add(k)
 assert list(map(len,[fs[k]for k in ((1,0),(0,0),(1,1),(0,1),(0,2))]))==[18,18,15,15,12]
 need={(1,0):2,(0,0):15,(1,1):6,(0,1):24,(0,2):12}
 p=12;ps=permsK()
 for n in ((i,j,k,p-i-j-k)for i in range(p+1)for j in range(p+1-i)for k in range(p+1-i-j)):
  if any(tuple(n[i]for i in pi)<n for pi in ps):continue
  cnt['compositions']+=1
  V,de,gr=classes(n);dims=[i for i in range(4)if n[i]];pairs=list(rep(dims,2));full=840*de;N=np.array(n);B=14*np.diag(N)+N[:,None]*np.array(K,dtype=int)*N[None,:]
  for cl in sorted(gr):
   if not cl or full%cl:continue
   L=full//cl;kinds=sorted(gr[cl]+gr.get(0,[])); base='-'.join(map(str,n))+'_'+str(cl);active=kinds[:]
   cycles=0
   while active:
    gcols=[[1]+[t[i]*t[j]for i,j in pairs]+[h*h]for t,h in active];rhs=[60]+[4*B[i,j]for i,j in pairs]+[L]
    if impossible(gcols,rhs,base+'g'+str(cycles),1):break
    cnt['rowrounds']+=1; nexts=[]
    for v0,(y,hh)in enumerate(active):
     rows=set();yv=np.array(y)
     for t,h in active:
      tv=np.array(t);z=int(yv@V@tv)
      ranges=[range(-ni+abs(a+b),ni-abs(a-b)+1,4)for ni,a,b in zip(n,y,t)]
      for d in product(*ranges):
       for hs in ((-h,h)if h else(0,)):
        f=Q(15*(sum(d)*de-z)+cl*hh*hs,840*de)
        for e,c in geo.get(f,[]):
         row=[int((e,c)==k)for k in need]+[t[i]*t[j]for i,j in pairs]+[hs*hs]+[hs*t[i]for i in dims]
         row+=[d[i]for i in dims]+[e*t[i]for i in dims]+[e*hs]+[e*d[i]for i in dims]
         row+=[d[i]*d[j]for i,j in pairs]+[t[i]*d[j]for i in dims for j in dims]+[hs*d[i]for i in dims]
         row+=[t[i]for i in dims]+[hs]+[c*t[i]for i in dims]+[c*hs]+[c*d[i]for i in dims]
         rows.add(tuple(row))
     rr=list(need.values())+[4*B[i,j]-y[i]*y[j]for i,j in pairs]+[L-hh*hh]+[-hh*y[i]for i in dims]
     rr+=[-n[i]for i in dims]+[-4*y[i]for i in dims]+[-4*hh]+[-4*n[i]for i in dims]
     rr+=[4*(14*(i==j)*n[i]+int(K[i,j])*y[i]*y[j])-n[i]*n[j]for i,j in pairs]
     rr+=[4*(14*(i==j)*y[i]+int(K[i,j])*n[i]*y[j])-y[i]*n[j]for i in dims for j in dims]+[-hh*n[i]for i in dims]
     rr+=[-y[i]for i in dims]+[-hh]+[-6*y[i]for i in dims]+[-6*hh]+[-6*n[i]for i in dims]
     if not impossible(sorted(rows),rr,base+'r'+str(cycles)+'_'+str(kinds.index((y,hh))),5):nexts.append((y,hh))
    assert len(nexts)<len(active),(n,cl,'remaining',nexts)
    active=nexts;cycles+=1
 assert cnt=={'compositions':72,'single_row':187,'rowrounds':10,'priced':82,'columns':9279};print('PASS 12-pair six-prism all-site price:',dict(cnt))
if __name__=='__main__':
 pth=Path(__file__).with_name('prices.json');WRITE='--generate' in sys.argv
 if not WRITE:REC=json.loads(pth.read_text())
 run()
 if WRITE:pth.write_text(json.dumps(REC,sort_keys=True,separators=(',',':'))+'\n')
