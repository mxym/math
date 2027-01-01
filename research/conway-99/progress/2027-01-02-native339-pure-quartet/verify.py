"""Integer replay on the two forced 446 pivots and an alleged third negative-double J.
OPENBLAS_NUM_THREADS=1 python3 -IB verify.py [five-matched-fork-directory]
"""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from collections import Counter
import sys,base64,gzip,json
import numpy as np
here=Path(__file__).resolve().parent
lib=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'2027-01-02-native339-five-matched-fork'
for name,sha in [('boards.py','c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62'),('rows.py','a6448251a3911b400950c183e4a2c2da8463b98315ac354d82573eb0ef324ab5')]:
 assert sha256((lib/name).read_bytes()).hexdigest()==sha
sys.path.insert(0,str(lib));import boards,rows as E
X=(1,0,0,-1,-1,-1,0,-1);Y=(-1,2,-1,0,-1,0,-1,-1);J=(0,-1,1,1,1,1,1,1)
Z=[tuple([(-1)**j,-(-1)**j]+[int(k==j) for k in range(5)]+[0]) for j in range(5)]
ids=(390,391,394,395,396)
def corebanks():
 labels=list(boards.rec([],list(range(64))));assert len(labels)==778
 for idx in ids:
  _,g=labels[idx];S=E.start(g);M,b,A,ne=E.span(S);M=list(map(int,M))
  f={c:(tuple(map(int,x)),tuple(map(int,t))) for typ,c,x,t in E.fields(S,M) if typ==(3,39)}
  assert len(f)==25 and len(set(M))==len(M)
  # The two genuine rim contacts (1,5) and (2,4) are uniquely specified even before assigning any outside edge.
  assert [m for m in M if m&63==34]==[34] and [m for m in M if m&63==20]==[20]
  assert f[X][1][M.index(34)]==f[Y][1][M.index(20)]==-2 and -2 not in f[J][0]
  yield idx,g,M,b,A,ne,f,S[3]
def systems(core,third,cnt):
 idx,g,M,b,A,ne,F,_=core
 f=tuple(F);n=20+int(third);sh=(X,Y,J) if third else (X,Y)
 for extra in ([ [k] for k,w in enumerate(F[J][1]) if w==-2] if third else [[]]):
  ks=[M.index(34),M.index(20)]+extra;assert len(set(ks))==len(ks)
  base=[M[k] for k in ks]
  for pat in (range(8) if third else [1]):
   cnt['all']+=1
   gs=list(g)+base
   for i,m in enumerate(base,18):
    for j in range(18):
     if m>>j&1:gs[j]|=1<<i
   for k,(i,j)in enumerate(combinations(range(18,n),2)):
    if pat>>k&1:gs[i]|=1<<j;gs[j]|=1<<i
   if any((gs[a]&gs[c]).bit_count()>2-(gs[a]>>c&1) for a in range(n) for c in range(a)):cnt['core-cap']+=1;continue
   if any((sig==1 and not e)or(sig==-1 and e)
     for i,v in enumerate(sh)for j,k in enumerate(ks)if i!=j
     for sig,e in [(F[v][1][k],gs[18+i]>>(18+j)&1)]):cnt['anchor-sign']+=1;continue
   EE=[];K=[]
   for t,m in enumerate(M):
    if any(F[v][1][t]==-2 for v in sh):continue
    for mask in range(1<<len(ks)):
     if any((F[v][1][t]==1 and not(mask>>i&1))or(F[v][1][t]==-1 and(mask>>i&1)) for i,v in enumerate(sh)):continue
     q=m|mask<<18
     if any((q&a).bit_count()>2-(q>>k&1) for k,a in enumerate(gs)):continue
     EE.append(q);K.append(t)
   assert EE
   ad=(np.array(gs,dtype=np.int64)[:,None]>>np.arange(n))&1
   ve=(np.array(EE,dtype=np.int64)[:,None]>>np.arange(n))&1
   r=np.asarray(b,dtype=np.int64)-A[:,ks].sum(axis=1);eq=[];be=[];good=np.ones(len(K),bool)
   for i in range(18,n):eq.append(ve[:,i]);be.append(14-ad[i].sum())
   for i in range(18,n):
    for j in range(i):eq.append(ve[:,i]*ve[:,j]);be.append(2-ad[i,j]-ad[i]@ad[j])
   bad=False
   for c,(a,z)in F.items():
    x=np.array(a+tuple(z[k] for k in ks),dtype=np.int64);xx=np.array(z,dtype=np.int64)[K];d=np.flatnonzero(x==-2)
    if len(d)>1:bad=True;break
    if len(d):
     r0=d[0]
     if any((x[j]==1 and not ad[r0,j])or(x[j]==-1 and ad[r0,j])for j in range(n)):bad=True;break
     good&=(xx!=-2)&((xx!=1)|(ve[:,r0]==1))&((xx!=-1)|(ve[:,r0]==0))
    for i in range(18,n):eq.append(ve[:,i]*xx);be.append(-4*x[i]-6-ad[i]@x)
   if bad:yield None;continue
   AA=np.vstack([A[:ne,K],eq,A[ne:,K]])[:,good];bb=np.r_[r[:ne],be,r[ne:]]
   yield AA,bb,ne+len(eq)

def check():
 bank=json.loads(gzip.decompress(base64.b64decode((here/'charges.b64').read_text().strip(),validate=True)))
 cores=list(corebanks())
 for third,name in [(False,'pair'),(True,'third')]:
  cc=Counter();i=0
  for core in cores:
   for v in systems(core,third,cc):
    y=bank[name][i];i+=1
    if v is None:assert y is None;cc['other-core-sign']+=1;continue
    A,b,n=v;yy=np.zeros(len(b),dtype=np.int64)
    assert len(set(k for k,_ in y))==len(y)
    for k,t in y:assert type(t)is int and 0<=k<len(b);yy[k]=t
    assert min(yy[n:],default=0)>=0
    assert (1+max(int(np.abs(A).max(initial=0)),int(np.abs(b).max(initial=0))))*sum(abs(int(t))for t in yy)<2**61
    assert int((yy@A).min())>=0 and int(yy@b)<0
    cc['price']+=1;cc['columns']+=A.shape[1];cc['min-gap']=min(cc['min-gap']or -int(yy@b),-int(yy@b))
  print(name,i,dict(cc),flush=True);assert i==len(bank[name])
  if third:assert (cc['all'],i,cc['other-core-sign'],cc['price'])==(136,41,7,34)
  else:assert (cc['all'],i,cc['price'])==(5,5,5)
if __name__=='__main__':check()

