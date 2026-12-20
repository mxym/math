import numpy as np
from itertools import combinations,permutations,product
from scipy.sparse import coo_matrix

from concurrent.futures import ProcessPoolExecutor
import sys,os,json,time
X=tuple(range(12)); Y=tuple(range(12,24)); pts=tuple(range(26)); ar=tuple(combinations(pts,2)); pai={ab:26+i for i,ab in enumerate(ar)}; matchrow={v:351+i for i,v in enumerate(X[2:]+Y[2:])}; tot=371
TM=('3c6678000','5a7869c80','6c3ad1c80','6c3cc9cc0','3c6679088','743cc9c88','6c3ad1d88')
DEN=982800
WEI=[DEN,3*DEN//2,5*DEN//14,2*DEN//7,DEN,6*DEN//35,27*DEN//35]
def table():
  lookup=np.zeros(1<<18,np.int32)
  for idx,(h,wt) in enumerate(zip(TM,WEI)):
    n=int(h,16); a=lambda i,j:int(i!=j and n>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1)
    hub=-1
    if idx in (2,3):
      # The two conflicted F4/F5 marks share a unique hub; here obtain it without relying on a labeling.
      people=[]
      for i,j in combinations(range(9),2):
        if a(i,j):continue
        v=[k for k in range(9) if a(i,k) and a(j,k)]
        l=[k for k in range(9) if a(i,k) and not a(j,k)];r=[k for k in range(9) if a(j,k) and not a(i,k)]
        if (len(v),len(l),len(r))!=(2,2,2):continue
        z,=set(range(9))-{i,j,*v,*l,*r}
        if all(any(a(x,y) for x in L for y in v) or all(a(x,z) for x in L) for L in(l,r)):people.append(((i,j),v))
      hubs=[]
      for (p,v),(q,w) in combinations(people,2):
        if len(set(p)&set(q))==1 and len(set(v)|set(w))==4 and sum(a(x,y) for x in v for y in w)==2:hubs.extend(set(p)&set(q))
      assert len(people)==3 and len(hubs)==1;hub=hubs[0]
    for i,j in combinations(range(9),2):
      if a(i,j):continue
      both=[k for k in range(9) if a(i,k) and a(j,k)]; left=[k for k in range(9) if a(i,k) and not a(j,k)];right=[k for k in range(9) if a(j,k) and not a(i,k)]
      if (len(left),len(right),len(both))!=(2,2,2):continue
      z,=set(range(9))-{i,j,*both,*left,*right}
      if not all(any(a(x,y) for x in S for y in both) or all(a(x,z) for x in S) for S in (left,right)):continue
      for l,r in ((left,right),(right,left)):
        for ll,rr,bb in product(permutations(l),permutations(r),permutations(both)):
          four=ll+rr; bits=[a(x,y) for x in four for y in bb]+[a(x,y) for x in ll for y in rr]+[a(z,x) for x in bb+four]
          k=sum(v<<p for p,v in enumerate(bits)); price=wt*(1+(hub in (i,j))); assert lookup[k] in (0,price);lookup[k]=price
  return lookup
LOOK=table()
def partitions(n,lo=3):
  if not n:yield ()
  for h in range(lo,n+1):
    for s in partitions(n-h,h):yield(h,)+s
def charts():
  output=[]
  for kind,ends in enumerate([((0,1),(12,13)),((0,12),(1,13)),((0,13),(1,12))]):
    for a in range((2 if kind==0 else 1),22,2):
      for b in range(a,23-a,2):
        if kind==1 and a==1:continue
        for C in partitions((22-a-b)//2):
          if a+b>22:continue
          pool=[iter(X[2:]),iter(Y[2:])];edges=[]
          for (u,v),d in zip(ends,(a,b)):
            seq=[u]+[next(pool[(u//12+j)%2]) for j in range(1,d)]+[v]
            edges+=list(zip(seq,seq[1:]))
          for c in C:
            q=[next(pool[i%2])for i in range(2*c)];edges+=list(zip(q,q[1:]+q[:1]))
          output.append((kind,a,b,C,edges))
  return output
CH=charts()
def tab8(nx):
 mask=int("a669ea0",16)
 a=lambda i,j: int(i!=j and (mask>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1))
 tab=np.zeros(8192,np.int8); eligible=0
 for i,j in permutations(range(8),2):
  if a(i,j):continue
  both=[x for x in range(8) if a(i,x) and a(j,x)]
  left=[x for x in range(8) if a(i,x) and not a(j,x)]
  right=[x for x in range(8) if a(j,x) and not a(i,x)]
  if (len(left),len(right),len(both))!=(nx,3-nx,2):continue
  z,=set(range(8))-{i,j,*both,*left,*right}
  if not all(len(t)==1 or any(a(k,l) for k in t for l in both) or all(a(k,z) for k in t)for t in (left,right)):continue
  eligible+=1
  for ll,rr,bb in product(permutations(left),permutations(right),permutations(both)):
   vs=ll+rr;bits=[a(k,b)for k in vs for b in bb]+[a(k,l)for k in ll for l in rr]+[a(z,k)for k in bb+vs]
   tab[sum(u<<j for j,u in enumerate(bits))]=1
 assert eligible==4
 return tab
T8={n:tab8(n) for n in (1,2)}
def c8base(D,nx):
 lx=list(combinations(X,nx));ry=list(combinations(Y,3-nx))
 l=np.asarray(lx,dtype=np.int16);r=np.asarray(ry,dtype=np.int16)
 base=np.zeros((len(l),len(r)),dtype=np.int32)
 for a,u in enumerate(lx):
  for b,v in enumerate(ry):
   vs=u+v
   bits=[int(k in D[z])for z in vs for k in (24,25)]+[int(k in D[z]) for z in u for k in v]
   base[a,b]=sum(z<<j for j,z in enumerate(bits))
 return (l,r,base)
def cv8(mat,nx,l,r,base):
 kx=sum((mat[:,l[:,i]]<<i) for i in range(nx));ky=sum((mat[:,r[:,i]]<<i)for i in range(3-nx))
 valid=((kx==(1<<nx)-1)|(l[:,0]<2)|(nx==1))[...,None]&((ky==(1<<(3-nx))-1)|(r[:,0]<14)|(nx==2))[:,None,:]
 code=base[None,:,:]+((mat[:,24]+2*mat[:,25])[:,None,None]<<8)+(kx[:,:,None]<<10)+(ky[:,None,:]<<(10+nx))
 return np.sum(T8[nx][code]*valid,axis=(1,2))
def erows(D,T):
 return [(i,j)for i in T for j in D[i]&T if i<j]
def blocks(D,T):
 for (i,j),(k,l) in combinations(erows(D,T),2):
  if len({i,j,k,l})==4:yield i,j,k,l
def rec(obj,x,a,b,c,d,y,z):
 # Cost type within a *single* seven-site copy, by physical named roots 26,27.
 if len({x,a,b,c,d,y,z})!=7:return
 rr={26,27}
 if not rr<={x,a,b,c,d,y,z}:return
 if x in rr and rr&{y,z}:role=0
 elif rr<={a,b,c,d}:role=1 if rr<={a,c} or rr<={b,d} else 2
 elif rr&{a,b,c,d} and rr&{y,z}:role=3
 else:return
 key=(x,min(y,z),max(y,z))
 if key in obj:assert obj[key]==role
 obj[key]=role
def present(D):
 found={}
 for x,T in enumerate(D):
  for a,b,c,d in blocks(D,T):
   ex={x,a,b,c,d}
   for p,q in ((c,d),(d,c)):
    for y in (D[a]&D[p])-ex:
     for z in ((D[b]&D[q])-ex)&D[y]:rec(found,x,a,b,p,q,y,z)
 return found
def missing(D):
 # Tabulate each distinguishable copy of H minus the new vertex in each of its three orbits.
 needs={}
 def emit(S,x,a,b,c,d,y,z):
  rec(needs.setdefault(tuple(sorted(S)),{}),x,a,b,c,d,y,z)
 for a,b,c,d in blocks(D,set(range(len(D)))):
  ex={a,b,c,d}
  for p,q in ((c,d),(d,c)):
   for y in (D[a]&D[p])-ex:
    for z in ((D[b]&D[q])-ex)&D[y]:emit(ex,28,a,b,p,q,y,z)
 for x,T in enumerate(D):
  for a,b,c,d in blocks(D,T):
   ex={x,a,b,c,d}
   for i,j in ((a,b),(b,a)):
    for k,l in ((c,d),(d,c)):
     for y in (D[i]&D[k])-ex:emit((y,j,l),x,i,j,k,l,y,28)
  for a,b in erows(D,T):
   for m in T-{a,b}:
    ex={x,m,a,b}
    for i,j in ((a,b),(b,a)):
     for y in (D[m]&D[i])-ex:
      for z in (D[y]&D[j])-ex-{y}:emit((x,m,z),x,m,28,i,j,y,z)
 return needs
def count(st):
 return tuple(sum(v==i for v in st.values())for i in range(4))
# H charged on its old two diagonal marks in the builder's const. True new weights (2,1,1/2,1/2).
sh=(9*DEN//4,9*DEN//4,0,0)
def shift(a):return sum(i*j for i,j in zip(sh,a))

def problem(job,flags,cert):
  kind,a,b,C,edges=CH[job]
  if a==1 or b==1:return None
  D=[set()for _ in range(28)]
  def add(i,j):D[i].add(j);D[j].add(i)
  for i,j in edges:add(i,j)
  for i in X:add(i,26);add(i+12,27)
  for i in range(2):
    for j in [i,i+12,26,27]:add(24+i,j)
  bare=present(D);qbase=shift(count(bare));need=missing(D)
  def getmatches(i,j):
    trial=[t.copy()for t in D];trial[i].add(j);trial[j].add(i)
    return shift(count(present(trial)))-qbase
  def gettrace(K):
    key=tuple(sorted(K));found={}
    for ss in combinations(key,3):found.update(need.get(ss,{}))
    if len(key)==4:found.update(need.get(key,{}))
    return shift(count(found))
  residual=lambda i,j:2-int(j in D[i])-len(D[i]&D[j])
  rhs=[14-len(D[i])-int(i<24 and i%12>=2)for i in pts]+[residual(i,j)for i,j in ar]+[1]*20+[71]
  F0=[]; F1=[]; rows=[]; cols=[]; costs=[]; labels=[]
  xx=list(combinations(X,2)); yy=list(combinations(Y,2)); xp=np.array(xx,np.int32);yp=np.array(yy,np.int32)
  ux=[[next(iter(D[off+s]&set(Y if off==0 else X))) for s in (0,1)] for off in (0,12)]
  const=sum(1 for i in (0,1) if ux[i][0]==ux[i][1])
  forced=[frozenset([s,12+s,ux[0][s],ux[1][s]])for s in (0,1)]
  def col(rr,c,lab):k=len(costs);rows.extend(rr);cols.extend([k]*len(rr));costs.append(c);labels.append(lab);return k
  for S,op in [(X,ux[1]),(Y,ux[0])]:
    for i,j in combinations(S[2:],2):
      if residual(i,j)<=0:continue
      r=[matchrow[i],matchrow[j],pai[i,j]]
      for v,u in [(i,j),(j,i)]:
        r.extend(pai[min(u,w),max(u,w)] for w in D[v] if w<26 and w!=u)
      w=getmatches(i,j)
      col(r,w,('m',i,j))
  # fixed pattern portion of the 18-bit motif for two marked wings and common neighbors
  base=np.zeros((66,66),np.int32)
  for li,x in enumerate(xx):
    for ri,y in enumerate(yy):
      vs=x+y
      base[li,ri]=sum((bb in D[v])<<(2*h+b) for h,v in enumerate(vs) for b,bb in enumerate((24,25)))+sum((v in D[u])<<(8+2*q+t)for q,u in enumerate(x)for t,v in enumerate(y))
  traces=[]
  for side in [-1,24,25]:
    size=2 if side<0 else 1
    for x in combinations(X,size):
      for y in combinations(Y,size):
        H=tuple(x+y+(() if side<0 else(side,)));hs=set(H)
        if any(residual(i,j)<=0 for i,j in combinations(H,2)):continue
        if any(len(D[i]&hs)+(i in hs)>2 for i in pts):continue
        traces.append(H)
  bb8=[c8base(D,v)for v in (1,2)]
  place={}
  for start in range(0,len(traces),64):
    hs=traces[start:start+64]; mat=np.zeros((len(hs),26),np.int32)
    for i,HH in enumerate(hs):mat[i,list(HH)]=1
    lx=mat[:,xp[:,0]]+2*mat[:,xp[:,1]];ry=mat[:,yp[:,0]]+2*mat[:,yp[:,1]]
    code=base[None,:,:]+((mat[:,24]+2*mat[:,25])[:,None,None]<<12)+(lx[:,:,None]<<14)+(ry[:,None,:]<<16)
    valid=((lx==3)|(xp[:,0]<2))[...,None]&((ry==3)|(yp[:,0]<14))[:,None,:]
    cts=np.sum(LOOK[code]*valid,axis=(1,2)) + (DEN*27//14)*sum(cv8(mat,k,*bb8[k-1])for k in (1,2))
    for HH,c in zip(hs,cts):
      r=[tot,*HH]+[pai[i,j]for i,j in combinations(HH,2)]
      k=col(r,int(c)+gettrace(HH),('w',HH));place[frozenset(HH)]=k
  M=coo_matrix((np.ones(len(rows),np.int16),(rows,cols)),shape=(372,len(costs))).tocsc();cost=np.asarray(costs,dtype=float)/DEN
  opts=[]
  for f in flags:
    # bits 0,1: switches at X/Y roots; 2,3: switches at shared marked corners respectively
    if (f&1 and ux[0][0]==ux[0][1]) or (f&2 and ux[1][0]==ux[1][1]):opts.append(None);continue
    if any(f&(4<<i) and h not in place for i,h in enumerate(forced)):opts.append(None);continue
    lower=np.zeros(len(cost));upper=np.ones(len(cost))
    for s,h in enumerate(forced):
      if f&(4<<s):lower[place[h]]=1
    for k,lab in enumerate(labels):
      if lab[0]!='w':continue
      H=set(lab[1])
      for bit,marks,cross in [(1,{0,1},set(ux[0])|{12,13}),(2,{12,13},set(ux[1])|{0,1})]:
        if f&bit and marks<=H and H&cross:upper[k]=0
    if np.any(lower>upper):opts.append(None); continue
    rec=cert[len(opts)]
    assert rec is not None
    claimed,sparse_pi=rec
    pi=[0]*372
    for i,value in sparse_pi:
      assert 0<=i<372 and not pi[i] and type(value)==int
      pi[i]=value
    scale=100000
    assert count(bare)[0]==const
    exact=sum(int(b)*v for b,v in zip(rhs,pi))+qbase*scale
    for j,cj in enumerate(costs):
      value=int(cj)*scale
      for t in range(M.indptr[j],M.indptr[j+1]):
        value-=pi[M.indices[t]]*int(M.data[t])
      exact+=min(value*int(lower[j]),value*int(upper[j]))
    assert exact==claimed,(job,f,exact,claimed)
    opts.append(exact)
  return opts


if __name__=='__main__':
 from fractions import Fraction as F
 from collections import Counter
 import base64,zlib
 WEI[0]=2*DEN;LOOK=table()
 claims=json.loads(zlib.decompress(base64.b64decode(open('live-diagonal-prices.b64').read())))
 jobs=dict(claims)
 assert len(jobs)==len(claims)==74 and set(jobs)=={j for j,(_,a,b,_,_)in enumerate(CH)if a>1 and b>1}
 val=[F(problem(j,(0,),claims)[0],DEN*100000)for j,claims in jobs.items()]
 print(sorted(Counter(val).items()),flush=True)
 assert min(val)>=2
