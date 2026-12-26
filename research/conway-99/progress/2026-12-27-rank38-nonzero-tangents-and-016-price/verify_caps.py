from itertools import product,combinations
from collections import Counter,defaultdict
inv=[0,1,4,5,2,3,6]
def bad(a,b,c):return a*b*c<0 and sum(abs(x)==2 for x in (a,b,c))==1
signed=[0,1,2,0,0,-2,-1]
def search(a,b,c,disc):
 C=[[0,a,b],[a,0,c],[b,c,0]]
 h=2*a*b*c%7
 J=[[(-c*c*inv[h])%7,(b*c*inv[h])%7,(a*c*inv[h])%7],[(b*c*inv[h])%7,(-b*b*inv[h])%7,(a*b*inv[h])%7],[(a*c*inv[h])%7,(a*b*inv[h])%7,(-a*a*inv[h])%7]]
 # inverse off(0,1)=bc/det, off(0,2)=ac/det, off(1,2)=ab/det.
 lam=1 if ((h in (1,2,4))==(disc==1))else 3
 def dp(x,y):return (sum(x[i]*J[i][j]*y[j]for i in range(3)for j in range(3))+x[3]*y[3]+lam*x[4]*y[4])%7
 ps=[(*s,z,t)for s in product((1,2),(1,-1,2,-2),(1,-1,2,-2)) if not any(bad(C[i][j],s[i],s[j])for i,j in combinations(range(3),2)) for z,t in product(range(7),repeat=2)if not dp((*s,z,t),(*s,z,t))]
 cp=[[signed[dp(x,y)]for y in ps]for x in ps]; hist=Counter(); mats=defaultdict(list)
 def go(cl,pool):
  n=len(cl)+3;G=[row+[ps[x][i]for x in cl]for i,row in enumerate(C)]+[[*ps[x][:3],*[cp[x][y]for y in cl]]for x in cl]
  m=sum(abs(G[i][j])==2 for i,j in combinations(range(n),2))
  if 18*m>n*(36-n) or n in (6,7,8,9,10) and m>{6:9,7:10,8:11,9:12,10:13}[n]:return
  hist[n,m]+=1;
  if n>=7:mats[n].append(G)
  for i,x in enumerate(pool):
   go(cl+[x],[y for y in pool[i+1:]if cp[x][y] and all(not bad(u,v,cp[x][y])for u,v in zip(ps[x][:3],ps[y][:3])) and all(not bad(cp[x][z],cp[y][z],cp[x][y])for z in cl)])
 go([],list(range(len(ps))));return hist,mats
def pos_edges(G):
 n=len(G);sign=[1]+[1 if G[0][i]>0 else -1 for i in range(1,n)]
 assert all(sign[i]*sign[j]*G[i][j]>0 for i,j in combinations(range(n),2))
 return [[i!=j and abs(G[i][j])==2 for j in range(n)]for i in range(n)]
def isomorphic(A,B):
 n=len(A);da=list(map(sum,A));db=list(map(sum,B))
 def rec(ix):
  k=len(ix)
  if k==n:return True
  return any(rec(ix+[j]) for j in range(n)if j not in ix and da[k]==db[j] and all(A[k][t]==B[j][v] for t,v in enumerate(ix)))
 return rec([])
for disc,n0,num in ((1,8,10),(3,9,252)):
 H=Counter();M=[]
 for e in range(4):
  a,b,c=[2]*e+[1]*(3-e)
  for sign in (1,-1):
   if bad(a,b,sign*c):continue
   h,m=search(a,b,c*sign,disc);H.update(h);M+=m[n0]
 assert max(n for n,m in H)==n0 and len(M)==num
 if disc==1:
  assert all(sorted(map(sum,pos_edges(G)))==[1]*8 for G in M)
 else:
  w='aaaaaaaaccacacaaccaaacaacaaccacaacaa';i=iter(w);B=[[False]*9 for _ in range(9)]
  for j in range(9):
   for k in range(j):B[j][k]=B[k][j]=(next(i)=='c')
  assert all(isomorphic(pos_edges(G),B) for G in M)
 print('PASS disc',disc,'cap',n0,'marked equality configurations',num)
