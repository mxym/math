from itertools import combinations,product
from collections import Counter
bc=int.bit_count
def mids(X):
    V=[x|(1<<(8+i//2))for i,x in enumerate(X)]
    loss=[4-bc(x)for x in X];opt=[list(combinations([v for v in range(5)if v!=i//2],g))for i,g in enumerate(loss)]
    for w in product(*opt):
        B=[v|sum(1<<(8+k)for k in a)for v,a in zip(V,w)]
        if any(bc(B[i]&B[j])>2-int(i==j^1)for i,j in combinations(range(8),2)):continue
        trans=[sum((B[i]>>(8+j)&1)<<i for i in range(8))for j in range(5)]
        if any(bc(r)>4 for r in trans):continue
        zeros=sum(not r for r in trans);fours=sum(bc(r)==4 for r in trans)
        if zeros>1 or fours>1:continue
        if any(bc(a&b)>2 for a,b in combinations(trans,2)):continue
        yield B,trans,zeros,fours
def full(X,Y):
 p2=sum(bc(t)==2 for t in X+Y)
 mX=list(mids(X));mY=list(mids(Y));c=Counter();c['middles']=len(mX)*len(mY)
 out=[]
 for (RX,ry,z0,f0),(RY,rx,z1,f1) in product(mX,mY):
    if p2+z0+z1>1 or f0+f1>1:continue
    gx=[4-bc(r)for r in rx];gy=[4-bc(r)for r in ry]
    cand=[[v for v in range(32)if bc(v)==gx[i]and all(bc((rx[i]|v<<8)&r)<=2 for r in RX)]for i in range(5)]
    def go(i,V,d):
        if i==5:
            if d!=gy:return
            W=[r|(sum((v>>j&1)<<a for a,v in enumerate(V))<<8)for j,r in enumerate(ry)]
            if any(bc(w&z)>2 for w,z in combinations(W,2))or any(bc(w&r)>2 for w in W for r in RY):return
            B=RX+[r|v<<8 for r,v in zip(rx,V)]
            # Compute positive-double sites g (on endpoints deg=2; exterior singles w=0)
            n=13
            A=[(r<<13)|(1<<(i^1)if i<8 else 0)for i,r in enumerate(B)]+[sum((B[i]>>j&1)<<i for i in range(13))|((1<<(13+(j^1)))if j<8 else 0)for j in range(13)]
            g=[4-bc(x) for x in X]+[2-bc(r)for r in rx]+[4-bc(y)for y in Y]+[2-bc(r)for r in ry]
            if any(not(A[i]>>j&1)for i in range(26)if g[i]==2 for j in range(26)if g[j]==-2):return
            c['full']+=1
            out.append(B)
            return
        for v in cand[i]:
            w=rx[i]|v<<8
            if any(bc(w&(rx[j]|z<<8))>2 for j,z in enumerate(V)):continue
            nd=[d[j]+(v>>j&1) for j in range(5)]
            if any(a>b for a,b in zip(nd,gy)):continue
            go(i+1,V+[v],nd)
    go(0,[],[0]*5)
 return c,out

def linear(p,flags):return tuple(2*p[i//2]+((i&1)^(flags>>(i//2)&1))for i in range(8))
from itertools import permutations
PP=[linear(p,h)for p in permutations(range(4))for h in range(16)]
def maps(X,Y):
 # X to target Y: individual column neighborhoods after row permutation, then match ordered pairs
 out=[]
 for p in PP:
    gp=[sum((X[p[i]]>>j&1)<<i for i in range(8)) for j in range(8)]
    gt=[sum((Y[i]>>j&1)<<i for i in range(8)) for j in range(8)]
    opt=[[j for j in range(8) if gp[j]==gt[2*k] and gp[j^1]==gt[2*k+1]]for k in range(4)]
    if not all(opt):continue
    for heads in product(*opt):
       if len({j//2 for j in heads})!=4:continue
       q=tuple(t for j in heads for t in (j,j^1))
       rp=p+tuple(8+(q[i]//2)for i in (0,2,4,6))+(12,)
       cp=q+tuple(8+(p[i]//2)for i in (0,2,4,6))+(12,)
       out.append((rp,cp))
 return out
def tr(B):return [sum((B[i]>>j&1)<<i for i in range(13))for j in range(13)]

def basemat(B):
 A=[(b<<13)|(1<<(i^1)if i<8 else 0)for i,b in enumerate(B)]+[c|(1<<(13+(i^1))if i<8 else 0)for i,c in enumerate(tr(B))]
 M=[[27*int(i==j)+1-9*(a>>j&1)for j in range(26)]for i,a in enumerate(A)]
 return A,M
def psd(M):
 # Exact pivots; drop a fully zero row/column when a singular principal
 # block is found. A negative diagonal or a zero pivot with nonzero
 # off-diagonal violates positive semidefiniteness.
 Z=[r.copy()for r in M];prev=1
 for i in range(len(Z)):
  p=Z[i][i]
  if p<0:return False
  if p==0:
   if any(Z[i][j]for j in range(i+1,len(Z))):return False
   continue
  for j in range(i+1,len(Z)):
   for k in range(j,len(Z)):
    v=p*Z[j][k]-Z[i][j]*Z[i][k];assert not v%prev;Z[j][k]=v//prev
  prev=p
 return True
def gen(Bases,rest):
 allkeys=[];stats=Counter()
 for r in rest:
  X,Y=Bases[r];dest=r;rev=[]
  for k in rest:
   if k>r:break
   m=maps(Y,Bases[k][0])
   if m:dest=k;rev=m;break
  # The complete set of full boards on a transpose-equivalent source is
  # sent bijectively onto the boards on its earlier representative.
  if dest<r:continue
  orig=maps(X,X);ct,B=full(X,Y);stats['extensions on retained orientations']+=ct['full']
  U=set()
  for b in B:
   al=[]
   for mat,gg in ((b,orig),(tr(b),rev)):
    for rp,cp in gg:
     al.append(tuple(sum((mat[i]>>j&1)<<k for k,j in enumerate(cp))for i in rp))
   U.add(min(al))
  stats['distinct full boards before PSD']+=len(U)
  for b in sorted(U):
   if psd(basemat(b)[1]):allkeys.append((r,list(b)))
 return allkeys,stats
