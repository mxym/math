import numpy as np,itertools as it,collections,math,sys
P=list(it.permutations(range(3)))
groups=((0,6,7),(1,4,5),(2,5,7),(3,4,6))
def chart(q,r,s):
 W=np.zeros((24,24),dtype=np.int8)
 def add(a,b):W[a,b]=W[b,a]=1
 for v in range(8):
  for a,b in it.combinations(range(3),2):add(3*v+a,3*v+b)
 for i,j in it.product(range(2),repeat=2):
  M=P[q if i==j==1 else 0]
  for a,b in enumerate(M):
   x=3*i+a;y=6+3*j+b;z=12+6*i+3*j+a
   add(x,y);add(x,z);add(y,z)
 for g,h,k in ((4,7,r),(5,6,s)):
  for a,b in enumerate(P[k]):add(3*g+a,3*h+b)
 K=12*np.eye(24,dtype=int)+2-W-W@W
 return W,K
def basewords(K):
 F=[]
 for i,j in ((0,1),(2,3)):
  F+=[(3*i+a,3*j+b) for a,b in it.product(range(3),repeat=2) for _ in range(K[3*i+a,3*j+b])]
 assert len(F)==24
 return F
def caps(r,s,f):
 return tuple((12+a,15+b,18+P[s][b],21+P[r][a]) for a,b in enumerate(P[f]))
def cube(T,gs):
 X,Y,Z=[[3*g+a for a in range(3)] for g in gs];m=T[np.ix_(X,Y)];n=T[np.ix_(X,Z)].copy();p=T[np.ix_(Y,Z)].copy()
 if min(m.min(),n.min(),p.min())<0:return []
 cells=sorted([(i,j)for i,j in it.product(range(3),repeat=2) if m[i,j]],key=lambda ij:-m[ij])
 out=[]
 def visit(pos,w):
  if pos==len(cells):
   if not n.any() and not p.any():out.append(tuple(w))
   return
  i,j=cells[pos];need=int(m[i,j])
  for sub in it.combinations([k for k in range(3) if n[i,k] and p[j,k]],need):
   for k in sub:n[i,k]-=1;p[j,k]-=1
   visit(pos+1,w+[(X[i],Y[j],Z[k]) for k in sub])
   for k in sub:n[i,k]+=1;p[j,k]+=1
 visit(0,[])
 return out
def tables(q,r,s):
 W,K=chart(q,r,s)
 if K.min()<0:return
 F=basewords(K)
 for f in range(6):
  D=caps(r,s,f);T=K.copy()
  for w in [*D,*F]:
   for i,j in it.product(w,repeat=2):T[i,j]-=1
  if T.min()<0:continue
  dd=[cube(T,g) for g in groups]
  yield f,F,D,dd
def counts():
 hist=collections.Counter();tots=collections.Counter();exp=0
 for q in (0,1,3):
  cc=collections.Counter()
  for r,s in it.product(range(6),repeat=2):
   for f,F,D,dd in tables(q,r,s):
    a=math.prod(len(z) for z in dd);cc[a]+=1;exp+=a
    for z in dd:tots[len(z)]+=1
  print(q,dict(cc),'large',max(cc) if cc else 0,flush=True)
 print('raw covered contact tables',exp,'cubetypes',tots,flush=True)

def bitids(f):return int.from_bytes(np.packbits(f,bitorder='little').tobytes(),'little')
def setbits(a):
 while a:
  m=a&-a;yield m.bit_length()-1;a^=m
def rowenumerate(free,req,one=True,clash=None,valid=None):
 out=[]
 def rec(x,chosen,rr):
  while True:
   must=ban=0;best=None
   for h,gr in rr:
    pool=x&gr;m=pool.bit_count()
    if h<0 or h>m:return
    if not h:ban|=pool
    elif h==m:must|=pool
    elif best is None or math.comb(m,h)<best[0]:best=math.comb(m,h),pool,h
   if must&ban:return
   if clash is not None and must:
    for j in setbits(must):
     if must&clash[j]:return
     ban|=clash[j]
   if must or ban:
    chosen|=must;x&=~(must|ban);rr=[(h-(must&gr).bit_count(),gr)for h,gr in rr];continue
   if best is None:
    if valid is None or valid(chosen):out.append(chosen)
    return
   _,pool,h=best
   for ys in it.combinations(setbits(pool),h):
    take=sum(1<<j for j in ys)
    remov=pool
    if clash is not None:
     if any(clash[j]&take for j in ys):continue
     for j in ys:remov|=clash[j]
    rec(x&~remov,chosen|take,[(h-(take&gr).bit_count(),gr)for h,gr in rr])
    if one and out:return
   return
 rec(free,0,req);return out
def pack(W,K,words):
 nv=len(words);nc=len(W);C=np.zeros((nv,nc),np.int8)
 for i,w in enumerate(words):C[i,list(w)]=1
 assert np.array_equal(C.T@C,K)
 shared=C@C.T;H=2-C@(W+np.eye(nc,dtype=np.int8))
 if H.min()<0 or (shared-np.diag(np.diag(shared))).max()>2:return None
 need=14-C.sum(1)
 block=(H==0).astype(np.int8)@C.T
 pos=(shared<=1)&(block==0)&(block.T==0)&(~np.eye(nv,dtype=bool))
 pp=[bitids(row) for row in pos];groups=[bitids(col) for col in C.T]
 rr=[[(int(v),g) for v,g in zip(row,groups) if v>0]+[(int(n),p)] for row,n,p in zip(H,need,pp)]
 if any((g&p).bit_count()<h for p,req in zip(pp,rr) for h,g in req):return None
 return pp,rr,shared
def siteactions(q):
 M=((P[0],P[0]),(P[0],P[q]))
 inv=lambda h:tuple(h.index(x) for x in range(3))
 mm=lambda f,g:tuple(f[u] for u in g)
 for z in (False,True):
  Q=tuple(tuple(inv(M[j][i])for j in range(2))for i in range(2)) if z else M
  for rr,cc in it.product(it.permutations(range(2)), repeat=2):
   V=[[Q[i][j] for j in cc]for i in rr]
   for h in P:
    A=[mm(mm(h,inv(V[0][0])),V[i][0]) for i in range(2)]
    B=[mm(h,inv(V[0][j])) for j in range(2)]
    if mm(mm(B[1],V[1][1]),inv(A[1]))!=P[q]:continue
    p=[-1]*24
    for i in range(2):
     for t in range(3):p[3*(rr[i]+(2 if z else 0))+t]=3*i+A[i][t]
    for j in range(2):
     for t in range(3):p[3*(cc[j]+(0 if z else 2))+t]=6+3*j+B[j][t]
    for i,j in it.product(range(2),repeat=2):
     a,b=(cc[j],rr[i]) if z else (rr[i],cc[j])
     for t in range(3):
      st=M[a][b][t] if z else t
      p[12+6*a+3*b+t]=12+6*i+3*j+A[i][st]
    assert len(set(p))==24
    yield tuple(p)
def rectcan(q):
 ps=list(siteactions(q))
 coremaps={}
 for r,s in it.product(range(6),repeat=2):
  W,_=chart(q,r,s); mapel=[]
  for p in ps:
   invp=np.argsort(p);w=W[np.ix_(invp,invp)]
   a=tuple(np.argmax(w[12:15,21:24],axis=1));b=tuple(np.argmax(w[15:18,18:21],axis=1))
   nr,ns=P.index(a),P.index(b)
   assert np.array_equal(w,chart(q,nr,ns)[0])
   mapel.append(((nr,ns),p))
  if min(x for x,p in mapel)==(r,s):coremaps[r,s]=[p for x,p in mapel if x==(r,s)]
 cache=set()
 for (r,s),aut in coremaps.items():
  W,K=chart(q,r,s)
  for f,F,D,dd in tables(q,r,s):
   for ix,g in enumerate(it.product(*dd)):
    words=F+list(D)+list(it.chain.from_iterable(g))
    sig=tuple(sorted(tuple(sorted(w))for w in words))
    if sig in cache:continue
    eq={tuple(sorted(tuple(sorted(p[i]for i in w))for w in words))for p in aut};cache|=eq
    yield (q,r,s,f,ix),W,K,words,len(eq)


def triangles(ws,side):
 ids=range(12*side,12*side+12)
 canon={tuple(w):i for i,w in reversed([(j,ws[j]) for j in ids])}
 for tri in it.combinations(canon.values(),3):
  if len(set(it.chain.from_iterable(ws[i]for i in tri)))==6:yield tuple(sorted(tri))

def ext5(W,K,ws,X,T,S,count=False):
 I=sorted(T,key=lambda i:next(v for v in ws[i]if v//3==X));J=sorted(S,key=lambda i:next(v for v in ws[i]if v//3==X));new=I+J
 inds=[i for i in range(75)if i not in new];NN=np.zeros((30,30),np.int8);NN[:24,:24]=W
 for h,i in enumerate(new):
  for v in ws[i]:NN[24+h,v]=NN[v,24+h]=1
 for h,k in it.combinations(range(6),2):
  if h//3==k//3 or h%3==k%3:NN[24+h,24+k]=NN[24+k,24+h]=1
 KK=12*np.eye(30,dtype=int)+2-NN-NN@NN
 if KK.min()<0 or any(KK[24+i,24+j]for i,j in it.combinations(range(6),2)):return None
 c=np.zeros((69,24),np.int8)
 for h,i in enumerate(inds):c[h,list(ws[i])]=1
 hv=2-c@(W+np.eye(24,dtype=np.int8));ng=2-c@NN[24:,:24].T
 if hv.min()<0 or ng.min()<0:return None
 orig=bitids(c[:,3*X:3*X+3].sum(axis=1)==0)
 assert orig.bit_count()==51
 sh=c@c.T;conf=[bitids(v>=2)&~(1<<i) for i,v in enumerate(sh)]
 labels=[bitids(col) for col in c.T]
 F=bitids(np.asarray(inds)<24);D=bitids((np.asarray(inds)>=24)&(np.asarray(inds)<27))
 domains=[]
 for j in range(6):
  cc=NN[24+j,:24]
  pot=orig&bitids(((hv<(cc[None,:])).sum(axis=1)==0)&((ng<((NN+np.eye(30,dtype=np.int8))[24+j,24:][None,:])).sum(axis=1)==0))
  req=[(int(x),g) for x,g in zip(KK[24+j,:24],labels)]+[(int(KK[24+j,24+j]),orig)]
  if any(h>0 and (p:=pot&g).bit_count()<h for h,g in req):return None
  dd=rowenumerate(pot,req,False,conf,lambda a:j>=3 or (a&F).bit_count()==(a&D).bit_count())
  if not dd:return None
  domains.append(dd)
 def solutions():
  # Rows for six new sites must partition the 51 eligible points.
  ix=sorted(range(6),key=lambda j:len(domains[j])); marks=[None]*6
  def scan(lev,used):
   if lev==6:
    assert used==orig
    if (sum((u&D).bit_count()for u in marks[:3])) in(2,3):yield tuple(marks)
    return
   j=ix[lev]
   for a in domains[j]:
    if not used&a:
     marks[j]=a;yield from scan(lev+1,used|a)
  yield from scan(0,0)
 return NN,KK,inds,solutions()
def rect5(q,lo,hi):
 overall=np.zeros(4,dtype=int);ncharts=0
 for idx,(key,W,K,ws,orb)in enumerate(rectcan(q)):
  if not lo<=idx<hi:continue
  ct=[0]*4;first=None;ncharts+=1
  for X in range(4):
   for T in triangles(ws,X//2):
    ts=sum(1<<j for j in T)
    for S in it.combinations(range(27+12*X,39+12*X),3):
     if len(set(it.chain.from_iterable(ws[j]for j in S)))<9:continue
     ct[0]+=1;res=ext5(W,K,ws,X,T,S)
     if res is None:continue
     ct[1]+=1;N,R,rem,sols=res
     for m in sols:
      ct[2]+=1
      nw=[ws[u]+tuple(24+j for j,z in enumerate(m)if(z>>i)&1)for i,u in enumerate(rem)]
      Z=pack(N,R,nw)
      if Z is None:continue
      pp,rr,sh=Z;cf=[bitids(l>=2)&~(1<<i)for i,l in enumerate(sh)]
      if not all(rowenumerate(pp[i],rr[i],True,cf)for i in sorted(range(len(pp)),key=lambda i:pp[i].bit_count())):continue
      ct[3]+=1
      if first is None:first=(X,T,S,m)
      break
  print('rect5',q,idx,ct,first,flush=True);overall+=ct
 print('TOTAL',q,lo,hi,ncharts,overall.tolist(),flush=True)
if __name__=='__main__':rect5(*map(int,sys.argv[1:]))
