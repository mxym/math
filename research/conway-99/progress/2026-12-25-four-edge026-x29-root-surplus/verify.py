"""Exhaust the X=29 saturated four-edge signed core, with exact inequalities only."""
from itertools import permutations,combinations,product
from functools import lru_cache
from pathlib import Path
from collections import Counter
import base64,zlib,json,hashlib,sys
R=range(4);S=range(5);bc=int.bit_count
@lru_cache(None)
def rev13(x):return int(f'{x:013b}'[::-1],2)
ps=tuple((tuple(2*i+(j^flip) for i in (0,)+perm for j in (0,1))+
          tuple(8+i for i in (0,)+perm)+(12,))for perm in permutations((1,2,3))for flip in (0,1))
@lru_cache(None)
def code_row(i,x):return sum((x>>j&1)<<(12-t)for t,j in enumerate(ps[i]))
def canonical(rows,cols):
 return min(tuple(code_row(i,v[j])for j in p)for v in (rows,cols)for i,p in enumerate(ps))
def assignments(V,lost):
 U=[v|(1<<(8+i//2)) for i,v in enumerate(V)]
 for slots in product(*(tuple(j for j in S if j!=i//2) for i in lost)):
  W=U.copy()
  for i,j in zip(lost,slots):W[i]|=1<<(8+j)
  if all(bc(W[i]&W[j])<=2-int(i^1==j)for i,j in combinations(range(8),2)):yield W
def cores():
 stats=Counter();K=set()
 for perm in permutations(((0,1,1),(1,0,1),(1,1,0))):
  H=[(0,0,0,0)]+[(0,)+r for r in perm]
  for foot in product((0,1),repeat=3):
   X=[0]*8;Y=[0]*8;ix=[];iy=[]
   for i,j,t in product(R,R,(0,1)):
    p,n=2*i+t,2*j+(t^H[i][j])
    if i==j and i and t==foot[i-1]:ix.append(p);iy.append(n);continue
    X[p]|=1<<n;Y[n]|=1<<p
   stats['inside']+=1
   for RX,RY in product(assignments(X,ix),assignments(Y,iy)):
    rx=[sum((RY[j]>>(8+i)&1)<<j for j in range(8))for i in S]
    ry=[sum((RX[j]>>(8+i)&1)<<j for j in range(8))for i in S]
    gx=[4-bc(t)for t in rx];gy=[4-bc(t)for t in ry]
    if min(gx+gy)<1:continue
    cand=[[v for v in range(32) if bc(v)==gx[i] and all(bc((rx[i]|v<<8)&r)<=2 for r in RX)]for i in S]
    def grow(i,V,g):
     if i==5:
      if tuple(g)!=tuple(gy):return
      rr=[a|(v<<8)for a,v in zip(rx,V)]
      col5=[sum(((v>>j)&1)<<a for a,v in enumerate(V))for j in S]
      cc=[r|v<<8 for r,v in zip(ry,col5)]
      if any(bc(w&z)>2 for w,z in combinations(cc,2)) or any(bc(w&r)>2 for w in cc for r in RY):return
      K.add(canonical(RX+rr,RY+cc));stats['finished']+=1
      return
     for v in cand[i]:
      w=rx[i]|v<<8
      if any(bc(w&(rx[j]|z<<8))>2 for j,z in enumerate(V)):continue
      g2=[g[j]+(v>>j&1)for j in S]
      if any(a>b for a,b in zip(g2,gy)):continue
      grow(i+1,V+[v],g2)
    grow(0,[],[0]*5)
 assert stats=={'inside':48,'finished':25324}, stats
 return K

def basemat(key):
 B=[rev13(r)for r in key];C=[sum((b>>i&1)<<j for j,b in enumerate(B))for i in range(13)]
 A=[(b<<13)|(1<<(i^1) if i<8 else 0)for i,b in enumerate(B)] + [c|(1<<(13+(i^1)) if i<8 else 0)for i,c in enumerate(C)]
 M=[[27*(i==j)+1-9*(a>>j&1) for j in range(26)]for i,a in enumerate(A)]
 return A,M

def positive(M):
 # Symmetric fraction-free Schur complements. A zero pivot with a nonzero
 # off-diagonal violates PSD. No other zero pivot occurs on this domain.
 Z=[r.copy()for r in M];prev=1
 for i in range(26):
  p=Z[i][i]
  if p<0:return False
  if p==0:
   assert any(Z[i][j] for j in range(i+1,26)), 'unhandled singular PSD candidate'
   return False
  for j in range(i+1,26):
   for k in range(j,26):Z[j][k]=(p*Z[j][k]-Z[i][j]*Z[i][k])//prev
  prev=p
 return True

pairs=list(combinations(range(26),2));ids={t:i+27 for i,t in enumerate(pairs)}
def packed(key):
 a=0
 for x in key:a=(a<<13)|x
 return base64.b64encode((a<<7).to_bytes(22,'big')).decode()

def check(key,entry):
 A,M=basemat(key); mode,coef,z=entry
 assert mode=='u' and len(z)==26 and all(type(x)==int for x in z)
 b=[73]+[14-bc(a)for a in A]+[2-(A[i]>>j&1)-bc(A[i]&A[j])for i,j in pairs]
 assert min(b)>=0
 price=[0]*len(b)
 for i,v in coef:assert not price[i] and type(v)==int;price[i]=v
 assert sum(c*t for c,t in zip(price,b))<0
 r=28*sum(z[i]*v*z[j]for i,row in enumerate(M)for j,v in enumerate(row));u=sum(z)
 assert r>=0
 def lists(H,part):
  out=[]
  for V in combinations(range(13*part,13*part+13),H):
   if any(not b[ids[t]]for t in combinations(V,2)):continue
   selfp=sum(price[1+i]for i in V)+sum(price[ids[t]]for t in combinations(V,2))
   a=sum(1<<i for i in V);sz=sum(z[i]for i in V)
   if part:out.append((V,a,sz,selfp));continue
   ban=sum(1<<j for j in range(13,26)if any(not b[ids[i,j]]for i in V))
   via=[sum(price[ids[i,j]]for i in V)for j in range(13,26)]
   out.append((V,a,sz,selfp,ban,via))
  return out
 for H in range(4):
  bs=lists(H,1)
  for V,a,sz,sp,ban,via in lists(H,0):
   base=sp+price[0]
   for W,bm,sz2,sp2 in bs:
    if bm&ban or (u-9*(sz+sz2))**2>r:continue
    if base+sp2+sum(via[j-13]for j in W)>=0:continue
    m=a|bm
    if any(bc(v&m)+(m>>j&1)>2 for j,v in enumerate(A)):continue
    raise AssertionError(('negative price on necessary column',key,V,W))
def go():
 p=Path(__file__).resolve().parent
 b=zlib.decompress(base64.b64decode(''.join(x.read_text().strip()for x in sorted(p.glob('prices.*.b64'))),validate=True))
 assert hashlib.sha256(b).hexdigest()=='760401b8062c50637712a851385ad051e643fa6be7083a6f67cbf916b22206eb'
 prices=json.loads(b);assert len(prices)==510
 K=cores();live=set()
 for k in sorted(K):
  if positive(basemat(k)[1]):
   t=packed(k);assert t not in live;live.add(t);check(k,prices[t])
 assert live==set(prices)
 print('PASS all 48 interior frames, 25324 labelled necessary cores,',len(K),'normalized cores,',len(live),'exact positive cores; pooled 0/1/2/3 exterior columns all strictly excluded')
if __name__=='__main__':go()
