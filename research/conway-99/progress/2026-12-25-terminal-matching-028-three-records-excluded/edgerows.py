from physical import mixing
from itertools import chain
def edgecheck(C,k,p,labels):
 D,I,A,B,Q=labels(C)
 e,hit,ds,rem=k
 R,eq,E,bb=mixing(C);n=len(E)
 v=[[r[y]*(i==x)+r[x]*(i==y) for x,y in E] for i,r,t in R]
 R0=v[:eq];b0=bb[:eq];U=v[eq:];ub=bb[eq:len(R)]
 def row(i,js):return [int(x==i and y in js)+int(y==i and x in js)for x,y in E]
 for h in range(3):
  ww=[row(i,B[h])for i in A[h]];R0.append([sum(r)for r in zip(*ww)]);b0.append(e)
  for t,u in enumerate(D):R0.append(row(u,[Q[h]]));b0.append(int(hit[h]==t+1))
 for t,u in enumerate(D):R0.append([a-b for a,b in zip(row(u,A[0]),row(u,B[0]))]);b0.append(ds[t])
 inside={j for cs in A+B for j in cs};ds=[j for j in range(-15,16) if j*(j-1)<=rem]
 for i in range(len(C)):
  if i in inside or i in I+D:continue
  r=[a-b for a,b in zip(row(i,A[0]),row(i,B[0]))];U.extend([r,[-v for v in r]]);ub.extend((max(ds)*C[i][1],-min(ds)*C[i][1]))
 y=dict(p);rhs=b0+ub+bb[len(R):];cuts=len(R0)+len(U)
 assert p and len(y)==len(p) and all(type(i)is type(t)is int and 0<=i<len(rhs)for i,t in p)
 assert all(y.get(i,0)>=0 for i in range(len(R0),len(rhs))) and sum(rhs[i]*t for i,t in p)<0
 rows=R0+U
 for j in range(n):assert sum(rows[i][j]*t for i,t in p if i<cuts)+y.get(cuts+j,0)>=0
 return n+len(rhs)-len(R0)
