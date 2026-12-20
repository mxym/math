import numpy as np
from itertools import combinations,permutations,product
from scipy.sparse import coo_matrix,eye,hstack
from scipy.optimize import linprog
from concurrent.futures import ProcessPoolExecutor
import sys,os,json,time
X=tuple(range(12)); Y=tuple(range(12,24)); pts=tuple(range(26)); ar=tuple(combinations(pts,2)); pai={ab:26+i for i,ab in enumerate(ar)}; matchrow={v:351+i for i,v in enumerate(X[2:]+Y[2:])}; tot=371
TM=('f67e0000','f67e1a00','1757e04a0','1757e44a0','1b5bb2b00','2b6af1a00','4baa65a00','4bcb16300','8ea5c2500','a63475200','c34b53380')
WEI=[37800,6370,37800,2436,5400,8330,3570,6405,3570,0,2940]
DEN=245700
def table():
  lookup=np.zeros(1<<18,np.int32)
  for h,wt in zip(TM,WEI):
    n=int(h,16); a=lambda i,j:int(i!=j and n>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1)
    for i,j in combinations(range(9),2):
      if a(i,j):continue
      both=[k for k in range(9) if a(i,k) and a(j,k)]; left=[k for k in range(9) if a(i,k) and not a(j,k)];right=[k for k in range(9) if a(j,k) and not a(i,k)]
      if (len(left),len(right),len(both))!=(2,2,2):continue
      z,=set(range(9))-{i,j,*both,*left,*right}
      if not all(any(a(x,y) for x in S for y in both) or all(a(x,z) for x in S) for S in (left,right)):continue
      for l,r in ((left,right),(right,left)):
        for ll,rr,bb in product(permutations(l),permutations(r),permutations(both)):
          four=ll+rr; bits=[a(x,y) for x in four for y in bb]+[a(x,y) for x in ll for y in rr]+[a(z,x) for x in bb+four]
          k=sum(v<<p for p,v in enumerate(bits)); assert lookup[k] in (0,wt);lookup[k]=wt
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
def problem(job,flags):
  kind,a,b,C,edges=CH[job]
  if a==1 or b==1:return None
  D=[set()for _ in range(28)]
  def add(i,j):D[i].add(j);D[j].add(i)
  for i,j in edges:add(i,j)
  for i in X:add(i,26);add(i+12,27)
  for i in range(2):
    for j in [i,i+12,26,27]:add(24+i,j)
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
      w=88410 if set([i,j])==set(op) else 0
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
  place={}
  for start in range(0,len(traces),64):
    hs=traces[start:start+64]; mat=np.zeros((len(hs),26),np.int32)
    for i,HH in enumerate(hs):mat[i,list(HH)]=1
    lx=mat[:,xp[:,0]]+2*mat[:,xp[:,1]];ry=mat[:,yp[:,0]]+2*mat[:,yp[:,1]]
    code=base[None,:,:]+((mat[:,24]+2*mat[:,25])[:,None,None]<<12)+(lx[:,:,None]<<14)+(ry[:,None,:]<<16)
    valid=((lx==3)|(xp[:,0]<2))[...,None]&((ry==3)|(yp[:,0]<14))[:,None,:]
    cts=np.sum(LOOK[code]*valid,axis=(1,2))
    for HH,c in zip(hs,cts):
      r=[tot,*HH]+[pai[i,j]for i,j in combinations(HH,2)]
      k=col(r,int(c),('w',HH));place[frozenset(HH)]=k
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
    res=linprog(cost,A_eq=M,b_eq=rhs,bounds=np.array((lower,upper)).T,method='highs',options={'threads':1})
    if res.status==2:
      # Always feasible exact penalty model, any feasible actual graph has zero slack.
      extra=eye(M.shape[0],format='csc'); nd=M.shape[1]
      res=linprog(np.r_[cost,np.full(744,4.)],A_eq=hstack((M,extra,-extra),format='csc'),b_eq=rhs,bounds=[*zip(lower,upper),*([(0,None)]*744)],method='highs',options={'threads':1})
    if not res.success:raise RuntimeError((job,f,res.message))
    # The numerical LP is only used to find a multiplier; the score below is an exact integer inequality.
    scale=100000; pi=np.rint(res.eqlin.marginals*DEN*scale).astype(np.int64)
    red=np.array(costs,dtype=np.int64)*scale - M.T@pi
    exact=int(np.array(rhs,dtype=np.int64)@pi + int(np.sum(np.minimum(red*lower.astype(np.int64),red*upper.astype(np.int64)))) + const*DEN*scale)
    ce=[(int(i),int(v))for i,v in enumerate(pi)if v!=0]
    opts.append([exact,ce]);
  return opts
def runner(a):
  j,flags=a;return j,problem(j,flags)
if __name__=='__main__':
  flags=[int(s)for s in sys.argv[1].split(',')]; jobs=[int(s)for s in sys.argv[2].split(',')]if len(sys.argv)>2 else[j for j,(k,a,b,_,_)in enumerate(CH) if a>1 and b>1]
  print('charts:',len(CH),'uncov',len(jobs),'flags',flags,flush=True)
  with ProcessPoolExecutor(int(os.getenv('WORKERS','2'))) as pool:
    for j,z in pool.map(runner,[(j,flags)for j in jobs]): print(json.dumps([j,z]),flush=True)
