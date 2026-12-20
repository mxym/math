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
       if ctr['Z'] not in (5,20):continue
       F[ctr['Z']]=[x&((1<<31)-1) for x in U[:31]]
       before=ctr['pickY'];want=[2-(U[z]>>20&1)-(U[z]&U[20]).bit_count() for z in range(18)]
       if sum(want)!=16 or min(want)<0:continue
       ctr['quota']+=1
       if extend(U,want,ctr,m):ctr['Yes']+=1
       print('allY',ctr['Z'],ctr['pickY']-before,flush=True)
 print('m',m,dict(ctr),flush=True)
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
   if ctr['Z']==5:
    Y=tuple(M[31+j]&((1<<18)-1) for j in range(4));rows[Y]=M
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


import json
from functools import lru_cache
from pathlib import Path
F,rows={},{}
SWAP=(0,3,4,1,2,8,6,7,5,13,14,15,16,9,10,11,12,17,19,18,20,23,24,21,22,26,25,27,29,28,30)
def bits(mask):
 while mask:
  z=mask&-mask;yield z.bit_length()-1;mask-=z
@lru_cache(None)
def menu(vis):
 N=31+len(vis);tags=[21,22,23,24,*range(31,N)];keys=[(i,j)for i in range(N)for j in range(i,N)]+[(j,N)for j in range(4)]+[(i,N+1+d)for i in (*range(18),*range(25,31))for d in range(3)]
 idx={k:i for i,k in enumerate(keys)};sm=[]
 def add(p,Z,T,j):
  d=[2-int(p%3==h)-sum((F[5][z]>>(18+h))&1 for z in Z)-sum((q-21)//2==h if q<25 else h==2 for q in T) for h in range(3)]
  if j<0:
   hidden=3-sum(sum(F[5][z]>>(18+h)&1 for h in range(3))for z in Z)-len(T)
   if not 0<=hidden<=4-len(vis):return
   d[2]-=hidden
   if min(d)<0 or sum(d)!=2:return
  else:
   if sorted(d[:2])!=[0,1]:return
   d[2]=1
  sites=tuple(sorted([25+p,*Z,*T]+([20]if j>=0 else [])));features=[(idx[t],1)for t in it.combinations_with_replacement(sites,2)]
  features.extend((idx[i,N+1+h],a)for i in (*Z,25+p)for h,a in enumerate(d)if a)
  if j>=0:features.append((idx[j,N],1))
  sm.append((p,sum(1<<i for i in sites),tuple(features)))
 for j in set(range(4))-set(vis):
  for Z in it.combinations([*range(1,9),10,11,12,14,15,16],4):
   if sum(z<=4 for z in Z)==1 and sum(5<=z<=8 for z in Z)==1:add((0,3,1,4)[j],Z,(),j)
 for Z in it.combinations(range(18),3):
  n=3-sum(sum(F[5][z]>>(18+h)&1 for h in range(3))for z in Z)
  for p in range(6):
   for k in range(n+1):
    for T in it.combinations(tags,k):add(p,Z,T,-1)
 for t,j in enumerate(vis):
  for i in range(4):sm.append((6+t,0,((idx[21+i,31+t],1),(idx[j,N],1))))
 return keys,sm
def verify(raw,cert):
 vis=tuple(cert['v']);I=[*range(31),*(31+j for j in vis)];N=len(I)
 assert tuple(raw[31+j]&((1<<18)-1)for j in vis)==tuple(cert['y'])
 W=[sum(((raw[i]>>j)&1)<<t for t,j in enumerate(I))for i in I]
 # Assign interchangeable lows separately in each cap class. Temporarily align exposed c-sites in visible order, then remove their X-Y cross-contacts.
 C=[(1<<(18+i//2))|(1<<(21+i))for i in range(4)]+[1<<(18+i//2)for i in range(4)]+[(1<<20)|(1<<(21+i))for i in range(4)]
 low=[0,0]
 for t,j in enumerate(vis):
  D=[2-int(d==j//2)-(W[31+t]&W[18+d]&((1<<18)-1)).bit_count()for d in range(2)];assert sorted(D)==[0,1]
  h=D.index(1);assert low[h]<2;C[4+2*h+low[h]]|=1<<(31+t);low[h]+=1;C[8+t]|=1<<(31+t)
 keys,options=menu(vis);r=[]
 for i,j in keys:
  if j<N:
   a=(14-W[i].bit_count() if i==j else 2-(W[i]>>j&1)-(W[i]&W[j]).bit_count())-sum((u>>i&1)*(u>>j&1)for u in C)
   a+=int(j>=31 and i==21+j-31)
  elif j==N:a=1
  else:a=sum(2-(u&(W[i]|(1<<i))).bit_count() for u in C if u>>(18+j-N-1)&1)
  assert a>=0;r.append(a)
 w=dict(cert['w']);assert len(w)==len(cert['w']) and all(0<=k<len(r)and type(v)is int for k,v in w.items())
 groups=[None]*(6+len(vis));accepted=0;CWs=[ww|1<<i for i,ww in enumerate(W)]
 for p,mask,features in options:
  if any(not r[k] for k,n in features)or any((mask&u).bit_count()>2 for u in CWs):continue
  accepted+=1;s=sum(w.get(k,0)*v for k,v in features)
  if groups[p] is None or groups[p]<s:groups[p]=s
 sizes=[r[keys.index((25+p,25+p))] for p in range(6)]+[1]*len(vis)
 if any(s and m is None for m,s in zip(groups,sizes)):return (accepted,None)
 gap=sum(r[k]*a for k,a in w.items())-sum((m or 0)*s for m,s in zip(groups,sizes))
 assert gap>0,(cert['v'],cert['y'],gap)
 return (accepted,gap)
def main(args):
 run(1,[0]);assert len(rows)==928
 assert sorted(SWAP)==list(range(31)) and all(bool(F[5][i]>>j&1)==bool(F[20][SWAP[i]]>>SWAP[j]&1)for i in range(31)for j in range(31))
 assert all(SWAP[18+i]==18+(1-i if i<2 else 2)for i in range(3))
 assert list(SWAP[21:25])==[23,24,21,22] and list(SWAP[25:31])==[26,25,27,29,28,30]
 covered=set();count=Counter();bylen=Counter();min_gap=None
 stage1=set()
 for cert in sum([json.loads(Path(a).read_text())for a in args],[]):
  hits=[ys for ys in rows if all(ys[j]==val for j,val in zip(cert['v'],cert['y']))]
  if len(cert['v'])==1:stage1.update(hits)
  assert hits and len(cert['v'])==len(cert['y']) and sorted(set(cert['v']))==cert['v'];n,gap=verify(rows[hits[0]],cert)
  if gap is not None:min_gap=gap if min_gap is None else min(min_gap,gap)
  bylen[len(cert['v'])]+=1;covered.update(hits);count[len(cert['v'])]+=len(hits)
 assert len(stage1)==920 and len(bylen)==2
 print('rows, covered, certificates by width, min gap',len(rows),len(covered),dict(bylen),min_gap)
 assert covered==rows.keys()
if __name__=='__main__':main(sys.argv[1:])
