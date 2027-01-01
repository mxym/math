from itertools import combinations,permutations,product
from collections import Counter
from pathlib import Path
rows=(43,86,89,101,149,172,178,202)
A=[sum(((rows[q]>>x)&1)<<(8+q)for q in range(8))for x in range(8)]+list(rows)
def autos():
 for L in permutations(range(8)):
  sub=[sum(1<<L[i]for i in range(8)if r>>i&1)for r in rows]
  if sorted(sub)==sorted(rows):yield tuple(L)+tuple(8+rows.index(v)for v in sub)
  tar=[A[i]>>8 for i in range(8)]
  if sorted(sub)==sorted(tar):yield tuple(x+8 for x in L)+tuple(tar.index(v)for v in sub)
H=list(autos());assert len(H)==16
def slots():
 for p in combinations(range(8),2):
  m=tuple(j for j in range(8,16)if all(A[i]>>j&1 for i in p))
  if len(m)!=2:continue
  s=sum(1<<i for i in p+m)
  bp=[i for i in range(8)if not(A[i]&s or s>>i&1)]
  bm=[i for i in range(8,16)if not(A[i]&s or s>>i&1)]
  for u,v in product(bp,bm):
   if A[u]>>v&1:
    x=tuple([u,v])+p+m
    far=[j for j in range(16)if not((s|A[u]|A[v]|1<<u|1<<v)>>j&1)]
    yield x,far,[j for j in range(16)if j not in x]
def rep(q):
 x,*_=q;return min((a[x[0]],a[x[1]],tuple(sorted(a[z]for z in x[2:4])),tuple(sorted(a[z]for z in x[4:6])))for a in H if a[x[0]]<8)
S=list(slots());D={rep(q):q for q in S};assert len(S)==48 and len(D)==6
def rem(x,p):
 z=0
 while x:
  a=x&-x;z|=1<<p[a.bit_length()-1];x^=a
 return z
def make():
 cov=[]
 with open('near26hosts.raw','w')as out:
  for F,G in product(D.values(),repeat=2):
   fs,ff,pr=F;gs,gf,qr=G
   for sw in product([0,1],repeat=2):
    left={v:i for i,v in enumerate(tuple(fs)+tuple(pr))}
    right=dict(zip(tuple(gs)+tuple(qr),[0,1,4+sw[0],5-sw[0],2+sw[1],3-sw[1]]+list(range(16,26))))
    P=[left[z]for z in ff if z>=8]+[right[z]for z in gf if z>=8];N=[left[z]for z in ff if z<8]+[right[z]for z in gf if z<8]
    K=[0]*26;F0=[0]*26;G0=[0]*26
    for mp,w in [(left,F0),(right,G0)]:
     for i,t in mp.items():
      w[t]=1 if i<8 else -1
      for j,u in mp.items():
       if A[i]>>j&1:K[t]|=1<<u
    print('FIX',*K,*F0,*G0,*P,*N,file=out)
    l={y:x for x,y in left.items()};r={y:x for x,y in right.items()};C=[]
    for X,Y in ((l,r),(r,l)):
     for a,b in product(H,H):
      if (a[0]>=8)!=(b[0]>=8):continue
      q=[(a[X[i]]if i in X else 16,b[Y[i]]if i in Y else 16)for i in range(26)]
      assert len(set(q))==26;t=tuple(sorted(q));C.append((t,tuple(t.index(x)for x in q)))
    sig=min(k for k,p in C);cov.append((sig,sorted(set(p for k,p in C if k==sig))))
 return cov
def canon26(cov):
 out={}
 with open('near26canon.raw','w')as o:
  for l in open('near26.complete'):
   if not l.startswith('CORE '):continue
   h,j,*gr=map(int,l.split()[1:]);s,ps=cov[h];opts=[]
   for p in ps:
    g=[0]*26
    for i,row in enumerate(gr):g[p[i]]=rem(row,p)
    opts.append((tuple(g),p))
   g=min(k for k,p in opts);i=out.setdefault((s,g),len(out));pp=[p for k,p in opts if k==g];print(i,len(pp),*(v for p in pp for v in p),file=o)
 assert len(out)==378
def fieldrows():
 return [[z[:26],z[26:]]for l in open('near26hosts.raw')for z in [list(map(int,l.split()[27:79]))]]
def blocks():
 ff=open('near26masks.raw');F=fieldrows()
 for l in ff:
  _,i,h,j,*K=l.split();i,h,j=map(int,(i,h,j));K=list(map(int,K));ms=list(map(int,next(ff).split()[1:]));yield i,h,j,K,ms,F[h]
