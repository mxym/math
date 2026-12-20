import itertools as it,sys
from collections import Counter
def ed(W,i,j):W[i]|=1<<j;W[j]|=1<<i
def ok(W):return all((W[i]&W[j]).bit_count()+(W[i]>>j&1)<=2 for i in range(len(W))for j in range(i))
def xxlist():
 for e in it.combinations_with_replacement(it.combinations(range(4),2),4):
  if any(sum(v in p for p in e)!=2 for v in range(4)):continue
  if any(e.count((a,b))>1 for a,b in ((0,1),(2,3),(0,2),(1,3))):continue
  yield e
def outer(m):
 if m==1:
  for A,B in it.product(((1,2),(2,1),(2,3)),repeat=2):yield A,B,[(next(z for z in (1,2,3)if z not in A),next(z for z in (1,2,3)if z not in B))]
 else:
  for p in it.permutations((1,2,3)):yield (2,3),(2,3),list(zip((1,2,3),p))
def frame(m,A,B,ab,xx):
 W=[0]*35;ed(W,18,19);ed(W,20,17)
 for z in (0,9,13):ed(W,20,z)
 ed(W,9,13);ed(W,9,10);ed(W,13,14)
 if m==1:ed(W,11,12);ed(W,15,16)
 for a,b in ab:ed(W,9+a,13+b)
 for r in range(4):
  ed(W,18,9+r);ed(W,19,13+r);ed(W,21+r,18+r//2);ed(W,21+r,27+3*(r%2));ed(W,17,1+r);ed(W,1+r,21+r)
  if (m==1 and r>=2)or(m==2 and r<2):ed(W,21+r,9+A[r%2])
  else:ed(W,21+r,13+B[r%2])
 ed(W,0,17);ed(W,17,18);ed(W,17,19)
 for j,p in enumerate(xx,5):
  for x in p:ed(W,j,21+x)
 for k in range(6):
  ed(W,25+k,18+k%3)
  for l in range(k):
   if k//3==l//3 or k%3==l%3:ed(W,25+k,25+l)
 for y,p in enumerate((25,28,26,29),31):ed(W,y,20);ed(W,y,p)
 return W
def run(m,idxs=range(4)):
 ctr=Counter();outs=[]
 for xi,xx in enumerate(xxlist()):
  if xi not in idxs:continue
  for A,B,ab in outer(m):
   core=frame(m,A,B,ab,xx)
   if not ok(core):continue
   for au,bu in it.product(it.permutations((1,2,3)),repeat=2):
    W=core.copy()
    for z,a in zip((0,3,4),au):ed(W,z,9+a)
    for z,b in zip((0,1,2),bu):ed(W,z,13+b)
    if not ok(W):continue
    for ha in it.combinations(range(4),2):
     N=W.copy();sides=[]
     for k in range(4):
      h=int(k not in ha);a=2-sum(v<2 for v in xx[k])
      if not (0<=a-(h==0)<=1):break
      ed(N,5+k,9+4*h);sides.append(0 if a-(h==0) else 1)
     else:
      if sides.count(0)!=2:continue
      if not ok(N):continue
      for pa,pb in it.product(it.permutations(A),it.permutations(B)):
       U=N.copy();jj=[0,0]
       for k,h in enumerate(sides):
        ed(U,5+k,9+4*h+(pa,pb)[h][jj[h]]);jj[h]+=1
       if not ok(U):continue
       ctr['Z']+=1
       want=[2-(U[z]>>20&1)-(U[z]&U[20]).bit_count() for z in range(18)]
       if sum(want)!=16 or min(want)<0:continue
       ctr['quota']+=1
       u=tuple(w&((1<<31)-1)for w in U[:31]);key=min(tuple(sum(1<<p[j] for j in bits(u[i]))for i in inv)for p,inv in perms(m,xi,xx));key=(m,xi,key)
       if key not in gauge:
        gauge[key]=[ctr['Z'],0,U];print('NEW',m,xi,ctr['Z'],len(gauge),flush=True) if verbose else None
       gauge[key][1]+=1
       frameg[m,xi,ctr['Z']]=gauge[key][0]
 print('m',m,dict(ctr),flush=True)

from functools import lru_cache
def bits(a):
 while a:
  z=a&-a;yield z.bit_length()-1;a-=z
@lru_cache(None)
def perms(m,xi,xx):
 xx=tuple(xx);out=set()
 for ca,side,ba,bb in it.product(range(2), repeat=4):
  ex=[((i//2)^ca)*2+((i%2)^side)for i in range(4)];ne=[tuple(sorted((ex[i],ex[j])))for i,j in xx]
  for q in it.permutations(range(4)):
   if any(ne[i]!=xx[q[i]]for i in range(4)):continue
   p=[-1]*31;p[0]=0;p[17]=17;p[18:21]=[18+ca,19-ca,20]
   for i in range(4):
    p[1+i]=1+ex[i];p[5+i]=5+q[i];p[21+i]=21+ex[i]
   for h,b in enumerate((ba,bb)):
    for r in range(4):p[9+4*h+r]=9+4*(h^ca)+(r if r<2 or b==0 else 5-r)
   for j in range(6):
    c=j%3;p[25+j]=25+3*((j//3)^side)+(2 if c==2 else c^ca)
   assert sorted(p)==list(range(31));out.add((tuple(p),tuple(p.index(i)for i in range(31))))
 return sorted(out)
gauge={};frameg={};verbose=False
def extend(U,r,ctr,m):
 def ix(a):
  while a:
   b=a&-a;yield b.bit_length()-1;a^=b
 K=[[2-((U[i]>>j)&1)-(U[i]&U[j]).bit_count()for j in range(35)]for i in range(35)]
 menus=[]
 pool=[i for i in range(18)if r[i] and not (U[i]>>20&1)]
 for yi in range(4):
  y=31+yi;pc=yi//2;ls=[]
  for Z in it.combinations(pool,4):
   mask=sum(1<<z for z in Z);n=[sum((U[z]>>(18+d))&1 for z in Z)for d in range(2)]
   low=[2-int(pc==d)-n[d]for d in range(2)]
   if sorted(low)!=[0,1] or sum(1<=z<=4 for z in Z)!=1:continue
   if any(K[u][v]<1 for u,v in it.combinations(Z,2))or any(K[u][v]<1 for u in Z for v in ix(U[y])):continue
   if any((mask&U[j]).bit_count()+int(j in Z)>K[y][j]for j in range(35)if y!=j):continue
   ls.append((Z,mask,low.index(1)))
  if not ls:return False
  menus.append(ls)
 ctr['allYlocal']+=1
 def rec(i,M,rem,low):
  if i==4:
   if low!=[2,2]or any(rem):return False
   # Remaining representatives: X_i and Y_{pi(i)} must share a C_c contact; they already have <=1 known common.
   ctr['beforeXY']+=1
   if not any(all((M[21+t]&M[31+perm[t]]).bit_count()<=1 for t in range(4))for perm in it.permutations(range(4))):return False
   ctr['pickY']+=1
   ky=tuple(M[31+j]&((1<<18)-1)for j in range(4));allY[ky]=M
   return False
  y=i+31
  for Z,mask,col in menus[i]:
   if low[col]>=2 or any(rem[u]==0 for u in Z):continue
   N=M.copy();N[y]|=mask
   for u in Z:N[u]|=1<<y
   if not ok(N):continue
   rr=rem.copy()
   for u in Z:rr[u]-=1
   ll=low.copy();ll[col]+=1
   if rec(i+1,N,rr,ll):return True
  return False
 return rec(0,U,r,[0,0])



import numpy as np
def catalogs(m):
 # All cubic graphs with the named cap colors, high/low labels, and C_c split, before the Y-to-C_c permutation is fixed.
 h=[i//2 ^ int(m==2)for i in range(4)];SD=[[i for i in range(4)if h[i]==d]+[4+2*d,5+2*d] for d in (0,1)];S=np.zeros((12,12),np.int8)
 def mk(edges):
  M=np.zeros((12,12),np.int8)
  for i,j in edges:M[i,j]=M[j,i]=1
  return M
 def bip(d):
  hh=SD[d];out=[]
  for ns in it.product(it.combinations(range(4),2),it.combinations(range(4),2),range(4),range(4)):
   nn=ns[:2]+((ns[2],),(ns[3],))
   if any(sum(j in r for r in nn)!=1+int(j//2!=d)for j in range(4)):continue
   out.append(mk([(i,j+8)for i,js in zip(hh,nn)for j in js]))
  return out
 a,b=SD
 if m==1:
  ac=[mk([(a[2],a[3]),(b[2],b[3]),*zip(a,j)])for j in it.permutations(b)]
 else:
  def mt(g):return [[(g[0],g[i]),tuple(v for j,v in enumerate(g)if j not in(0,i))]for i in (1,2,3)]
  ac=[mk([*X,*Y,*zip(a[2:],z)])for X,Y,z in it.product(mt(a),mt(b),it.permutations(b[2:]))]
 A=np.asarray(ac)[:,None,None]+np.asarray(bip(0))[None,:,None]+np.asarray(bip(1))[None,None,:];A=A.reshape(-1,12,12)
 cols=h+[0,0,1,1]+[2]*4;B=mk([]);D=np.zeros((3,12),int);X=np.zeros((4,12),int)
 for i,d in enumerate(cols):D[d,i]=1
 for i in range(4):X[i,i]=X[i,8+i]=1
 K=12*np.eye(12,dtype=np.int16)+2-A-A@A-D.T@D-X.T@X;ok=(K>=0).all(axis=(1,2));A=A[ok];K=K[ok];print('catalog',m,len(A),flush=True)
 out={}
 for r in it.permutations(range(4,8)):
  Y=np.zeros((4,12),int)
  for i,l in enumerate(r):Y[i,8+i]=Y[i,l]=1
  take=(K>=Y.T@Y).all(axis=(1,2));out[r]=A[take]
 print('perperm',min(map(len,out.values())),max(map(len,out.values())),flush=True);return out


def qval(Z,adj,coef,dg,off):
 return dg*(Z*Z).sum(-1)+coef*((Z@adj)*Z).sum(-1)+off*Z.sum(-1)**2
def inv0(W,ct):
 n=len(W);raw=[]
 for dg,coef,off in [(27,-9,1),(44,11,-2)]:
  e,V=np.linalg.eigh(dg*np.eye(n)+coef*W+off);nz=e>1e-8
  if e[0]<-1e-8:
   for sc in (128,2048,32768,262144):
    z=np.rint(sc*V[:,0]).astype('int64')
    if qval(z,W,coef,dg,off)<0:ct['Wintegers']+=1;return None
  raw.append((dg,coef,off,(V[:,nz]/e[nz])@V[:,nz].T,V[:,~nz]))
 return raw
class intproj:
 def __init__(self,W,B,spec):
  self.W=W;self.B=B;self.k=len(B);self.s=[]
  for dg,coef,off,inv,V0 in spec:
   D=coef*B+off
   L=D@inv;T=off+dg*np.eye(self.k)-L@D.T;self.s.append((dg,coef,off,L,T))
 def good(self,graphs):
  W=self.W;B=self.B;valid=np.arange(len(graphs))
  for dg,coef,off,L,T in self.s:
   if not len(valid):break
   ev,U=np.linalg.eigh(T[None,:,:]+coef*graphs[valid]);out=ev[:,0]<-1e-8
   if not np.any(out):continue
   indices=valid[out];U=U[out,:,0];X=-U@L
   norm=np.maximum(abs(U).max(axis=1),abs(X).max(axis=1));U/=norm[:,None];X/=norm[:,None]
   got=np.zeros(len(indices),bool)
   for sc in (128,2048,32768,262144):
    qs=np.flatnonzero(~got);xx=np.rint(X[qs]*sc).astype('int64');uu=np.rint(U[qs]*sc).astype('int64')
    assert np.max(abs(xx))<=262144 and np.max(abs(uu))<=262144
    xAx=((xx@W)*xx).sum(axis=1);xBu=((uu@B)*xx).sum(axis=1);uAu=np.einsum('bi,bij,bj->b',uu,graphs[indices[qs]],uu,optimize=False)
    vv=dg*((xx*xx).sum(axis=1)+(uu*uu).sum(axis=1))+coef*(xAx+2*xBu+uAu)+off*(xx.sum(axis=1)+uu.sum(axis=1))**2
    got[qs]=vv<0
    if np.all(got):break
   out[out]=got;valid=valid[~out]
  return valid
def sieve(raw,ys,m,ct):
 W=np.array([[raw[i]>>j&1 for j in range(35)]for i in range(35)],np.int64);spec=inv0(W,ct)
 if spec is None:return False
 names=[(18+((i//2)^int(m==2)),21+i)for i in range(4)];low=[]
 for j,y in enumerate(ys):
  d=next(h for h in range(2)if 2-(h==j//2)-(raw[31+j]&raw[18+h]&((1<<18)-1)).bit_count());low.append(d);names.append((18+d,31+j))
 names.extend((20,21+i,31+j) for i in range(4) for j in range(4))
 B=np.zeros((24,35),np.int64)
 for r,js in enumerate(names):B[r,list(js)]=1
 good=np.ones(24,bool);join=np.ones((24,24,2),bool)
 for p in range(24):
  # Incompatible with an exact null relation of W? Ask for an integer negative vector of the 36-site matrix, not for a numerical rank claim.
  for dg,coef,off,inv,V0 in spec:
   if V0.shape[1] and np.max(abs((coef*B[p]+off)@V0))>1e-7:
    ww=np.zeros((36,36),np.int64);ww[:35,:35]=W;ww[35,:35]=ww[:35,35]=B[p]
    e,V=np.linalg.eigh(dg*np.eye(36)+coef*ww+off)
    for sc in (128,2048,32768,262144):
     q=np.rint(sc*V[:,0]).astype('int64')
     if qval(q,ww,coef,dg,off)<0:good[p]=False;break
   if not good[p]:break
  if good[p]:
   single=np.zeros((1,1,1),dtype=np.int8);good[p]=len(intproj(W,B[p:p+1],spec).good(single))>0
 if not good[:8].all():ct['HLintegers']+=1;return False
 # Only test pairs that fail an approximate 2-by-2 inequality. Other pairs stay allowed.
 for dg,coef,off,inv,V0 in spec:
  D=coef*B+off;T=off-D@inv@D.T;diag=dg+np.diag(T);bound=diag[:,None]*diag[None,:]
  for k in (0,1):
   bad=np.triu((T+coef*k)**2>bound+1e-7,1)
   for p,q in zip(*np.where(bad)):
    if not(good[p] and good[q] and join[p,q,k]):continue
    pair=np.array([[[0,k],[k,0]]],dtype=np.int8)
    if len(intproj(W,B[[p,q]],spec).good(pair))==0:join[p,q,k]=join[q,p,k]=False
 if 'C' not in GLOB:GLOB['C']=catalogs(m)
 OK=0
 for pi in it.permutations(range(4)):
  if any((raw[21+i]&raw[31+j]).bit_count()>1 for i,j in enumerate(pi)):continue
  cs=[8+4*i+pi[i]for i in range(4)]
  if not all(good[z]for z in cs):continue
  lo=[j for d in range(2)for j in range(4)if low[j]==d];ix=[*range(4),*[4+j for j in lo],*cs];pair=tuple(4+lo.index(j)for j in pi);E=GLOB['C'][pair];B0=B[ix];ct['pi']+=1
  keep=np.ones(len(E),bool)
  for i in range(12):
   for j in range(i):
    b0,b1=join[ix[i],ix[j]]
    if not b0:keep&=E[:,i,j]!=0
    if not b1:keep&=E[:,i,j]==0
  E=E[keep]
  if not len(E):continue
  R=2-B0-B0@W;E=E[((E@B0)<=R).all(axis=(1,2))];ct['core']+=len(E)
  if not len(E):continue
  ids=intproj(W,B0,spec).good(E);OK+=len(ids)
  if len(ids) and ct['okC']<2:print('CEX',ys,pi,E[ids[0]].ravel().tobytes().hex(),flush=True)
 ct['okC']+=OK;ct['okY']+=bool(OK);return bool(OK)
def doit(m,xi,fid,lim):
 global allY
 run(m,[xi]);U=next(v[2]for v in gauge.values()if v[0]==fid);allY={};want=[2-(U[z]>>20&1)-(U[z]&U[20]).bit_count()for z in range(18)]
 extend(U,want,Counter(),m);print('Y',len(allY),flush=True);ct=Counter()
 for i,(ys,w)in enumerate(allY.items()):
  if i>=lim:break
  if sieve(w,ys,m,ct): print('SURV',ys,flush=True)
 print(m,xi,fid,min(lim,len(allY)),ct,flush=True)
GLOB={}
if __name__=='__main__':doit(*map(int,sys.argv[1:]))
