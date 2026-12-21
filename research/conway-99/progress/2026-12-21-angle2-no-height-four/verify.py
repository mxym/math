import numpy as np
from itertools import combinations,permutations,product
from collections import Counter
pairs=list(combinations(range(4),2));outs=list(combinations(range(6),2))
pi=[[pairs.index(tuple(sorted((p[a],p[b]))))for a,b in pairs]for p in permutations(range(4))]
def allrep():
 def gen(T,c):
  if len(T)==6:
   if all(x==2 for x in c):yield tuple(T)
   return
  for a,b in outs:
   if c[a]==2 or c[b]==2:continue
   c[a]+=1;c[b]+=1;yield from gen(T+[(1<<a)|(1<<b)],c);c[a]-=1;c[b]-=1
 seen=set();reps=[];total=0
 for T in gen([],[0]*6):
  total+=1
  if T in seen:continue
  reps.append(T)
  for p in pi:
   t=[0]*6;u=[0]*6
   for i in range(6):
    for j in range(6):
     if T[i]>>j&1:t[p[i]]|=1<<p[j];u[p[j]]|=1<<p[i]
   seen.update([tuple(t),tuple(u)])
 assert len(seen)==total
 return total,reps
def chart(T):
 # 0..9 positive (0..3 adjacent to v); 10..19 negative (10..13 adjacent to v);
 # 20=v of height four; 21..26 its six zero neighbors.
 B=np.zeros((27,27),dtype=np.int64)
 def ed(a,b):B[a,b]=B[b,a]=1
 for i in range(4):
  ed(i,10+i);ed(i,20);ed(10+i,20)
 for i,(a,b)in enumerate(pairs):
  for x in(a,b):ed(4+i,10+x);ed(14+i,x)
 for i in range(6):
  for j in range(6):
   if T[i]>>j&1:ed(4+i,14+j)
 for t in range(21,27):ed(t,20)
 for t in(21,23,25):ed(t,t+1)
 return B
tot,T=allrep();print('TOTAL',tot,len(T),flush=True)
live=[];cc=Counter()
for i,t in enumerate(T):
 B=chart(t);K=12*np.eye(27,dtype=np.int64)+2-B-B@B;d=14-B.sum(axis=1)
 if np.min(K)<0:cc['cn']+=1;continue
 live.append(i)
print('OLD',cc,len(live),flush=True)

stat=Counter()
def cuts(B):
 S=B[:20,:20];cy=[]
 pos=list(combinations(range(10),3));neg=list(combinations(range(10,20),3))
 for P in pos:
  Q=[i for i in range(10,20) if S[i,list(P)].sum()==2]
  for N in combinations(Q,3):
   if all(S[i,list(N)].sum()==2 for i in P):cy.append(tuple(P+N))
 for ia,U in enumerate(cy):
  A=set(U)
  for V in cy[:ia]:
   C=set(V)
   if A&C:continue
   stat['disjoint']+=1
   W=set(range(20))-A-C
   if any(S[x,list(C)].sum()!=1 or S[x,list(A)].sum()!=1 for x in W):continue
   stat['wing']+=1
   cross=S[np.ix_(U,V)]
   if cross.sum()!=4 or cross[:3].sum()!=2:continue
   stat['cross']+=1
   for X0 in combinations(sorted(W),4):
    X=set(X0);Y=W-X
    if min(W)not in X or sum(i<10 for i in X)!=2:continue
    stat['two-two']+=1
    if sum(x<4 or 10<=x<14 for x in X)!=1 or sum(x<4 or 10<=x<14 for x in Y)!=1:continue
    stat['height']+=1
    if any(S[x,list(X)].sum()!=1 or S[x,list(Y)].sum()!=1 for x in W):continue
    stat['mates']+=1
    H=np.zeros((29,29),dtype=np.int64);H[:27,:27]=B
    def ed(a,b):H[a,b]=H[b,a]=1
    ed(27,28);ed(27,21);ed(28,21)
    for x in X:ed(x,27)
    for x in Y:ed(x,28)
    K=12*np.eye(29,dtype=np.int64)+2-H-H@H
    if np.min(K)<0:continue
    yield U,V,tuple(sorted(X)),tuple(sorted(Y))
hits=[]
for id in live:
 C=list(cuts(chart(T[id])))
 if C:hits.append((id,len(C)))
print("STATS",stat);print("HITS",hits,"sum",sum(j for i,j in hits),flush=True)

B=chart(T[1596]);U,V,X,Y=next(cuts(B))
def cyc(U,x):
 S=[x]
 while len(S)<6:
  S.append(min(i for i in U if i not in S and B[S[-1],i]))
 assert B[S[-1],S[0]];return S
A=cyc(U,min(i for i in U if i<10));C=cyc(V,min(i for i in V if i>=10))
E=[(i,j)for i in range(6)for j in range(6)if B[A[i],C[j]]]
D=[[(r+t*i)%6 for i in range(6)]for r in range(6)for t in (1,-1)]
def canon(E):
 return min(tuple(sorted((y[b],x[a])if sw else(x[a],y[b])for a,b in E))for x,y,sw in product(D,D,(0,1))if (x[0]-y[0])%2==0)
ref=[[[0,0],[0,2],[1,3],[1,5]],[[0,0],[0,2],[1,3],[3,1]],[[0,0],[0,2],[1,3],[3,3]],[[0,0],[0,2],[1,3],[3,5]],[[0,0],[0,2],[1,3],[5,5]],[[0,0],[0,2],[3,1],[3,3]],[[0,0],[0,2],[3,3],[3,5]],[[0,0],[2,2],[1,1],[3,3]],[[0,0],[2,2],[1,1],[3,5]],[[0,0],[2,2],[1,3],[3,5]],[[0,0],[2,2],[1,3],[5,1]],[[0,0],[2,2],[1,3],[5,5]],[[0,0],[2,2],[3,3],[5,5]],[[0,0],[2,2],[3,5],[5,3]]]
print('SURVIVOR',A,C,X,Y,E,[i for i,F in enumerate(ref) if canon(F)==canon(E)])

def candidates(B):
 rows=[];M=99-len(B)
 K=12*np.eye(len(B),dtype=np.int64)+2-B-B@B
 for h in (1,2):
  for P in combinations(range(10),h):
   for N in combinations(range(10,20),h):
    sites=P+N;k=sum(i<4 or 10<=i<14 for i in sites)
    if k>2:continue
    for Z in combinations(range(21,27),2-k):
     row=np.zeros(27,dtype=np.int8);row[list(sites+Z)]=1;rows.append(row)
 U=np.array(rows,dtype=np.int64);U=U[np.all(U+U@B<=2,axis=1)]
 ii=np.triu_indices(len(B));r=K[ii]
 for i,j in zip(ii[0][r==0],ii[1][r==0]):U=U[(U[:,i]&U[:,j])==0]
 return U,ii,r,K

B=chart(T[1596]);Bt=np.zeros((29,29),dtype=np.int64);Bt[:27,:27]=B
def ed(a,b):Bt[a,b]=Bt[b,a]=1
ed(27,28);ed(27,21);ed(28,21)
for x in X:ed(27,x)
for x in Y:ed(28,x)
Z,ii,rr,k=candidates(B);old,cyA,cyB=Z,set(A),set(C)
maskwing=(np.sum(Z[:,:10],axis=1)==1)&(np.sum(Z[:,list(cyA)],axis=1)==1)&(np.sum(Z[:,list(cyB)],axis=1)==1)
Q=[]
for u,v in ((0,0),(1,0),(0,1)):
 z=Z[maskwing] if u or v else Z
 Q.append(np.column_stack((z,np.full(len(z),u),np.full(len(z),v))))
Q=np.vstack(Q).astype(np.int64)
Q=Q[np.all(Q+Q@Bt<=2,axis=1)]
rt=12*np.eye(29,dtype=np.int64)+2-Bt-Bt@Bt;ii=np.triu_indices(29);rhs=rt[ii]
for i,j in zip(ii[0][rhs==0],ii[1][rhs==0]):Q=Q[(Q[:,i]&Q[:,j])==0]
print('ROOTED',len(Q),flush=True)

assert tot==67950 and len(T)==1624 and len(live)==44 and cc=={'cn':1580}
assert hits==[(1596,1)] and [i for i,F in enumerate(ref)if canon(F)==canon(E)]==[3]
assert len(Q)==2322
wt=np.zeros(len(rhs),dtype=np.int64)
for i,w in ((225,-1),(226,1),(231,1),(233,1),(234,1),(243,1),(244,1),(333,-1)):wt[i]=w
cols=Q[:,ii[0]]*Q[:,ii[1]]
assert np.max(cols@wt)<=0 and rhs@wt==1
print("ALL 2322 integer columns at most zero; required margin",rhs@wt)
