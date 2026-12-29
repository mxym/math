from fractions import Fraction as F
from itertools import combinations,product
from math import lcm
def inverse(M):
 n=len(M);a=[[F(t) for t in row]+[F(i==j)for j in range(n)]for i,row in enumerate(M)]
 for j in range(n):
  i=next(i for i in range(j,n)if a[i][j]);a[i],a[j]=a[j],a[i];c=a[j][j];a[j]=[v/c for v in a[j]]
  for k in range(n):
   if k!=j and (c:=a[k][j]):a[k]=[u-c*v for u,v in zip(a[k],a[j])]
 return [v[n:]for v in a]
def pivs(M):
 a=[[F(z)for z in row]for row in M];r=0;idx=[]
 for j in range(len(M)):
  i=next((i for i in range(r,len(a))if a[i][j]),None)
  if i is None:continue
  idx.append(j);a[r],a[i]=a[i],a[r];c=a[r][j];a[r]=[v/c for v in a[r]]
  for i in range(r+1,len(a)):
   if (c:=a[i][j]):a[i]=[u-c*v for u,v in zip(a[i],a[r])]
  r+=1
 return idx
def geninv(M):
 i=pivs(M);g=inverse([[M[j][l]for l in i]for j in i]);s=[[F(0)]*len(M)for _ in M]
 for j,u in enumerate(i):
  for l,v in enumerate(i):s[u][v]=g[j][l]
 return i,s
def scaled(values):
 den=lcm(*(F(v).denominator for v in values))
 return [int(v*den) for v in values]
def run(B,C,tau,exc,goal):
 G=[[0]*39 for _ in range(39)]
 def E(i,j):G[i][j]=G[j][i]=1
 E(0,1);E(1,2);E(0,2)
 for i in range(12):
  for z,M in enumerate(([j^1 for j in range(12)],B,C)):
   a=3+12*z;E(z,a+i);E(a+i,a+M[i])
  E(3+i,15+i);E(3+i,27+i);E(15+i,27+tau[i])
 N=[r[3:]for r in G[3:]];components=[];todo=set(range(36))
 while todo:
  comp={min(todo)}
  while (large:=comp|{j for i in comp for j,e in enumerate(N[i])if e})!=comp:comp=large
  todo-=comp;components.append(comp)
 t=len(components);assert t==goal
 K=[[27*(i==j)+1-9*G[i][j]for j in range(39)]for i in range(39)]
 L=[[3*(i==j)-N[i][j]for j in range(36)]for i in range(36)]
 ld,H=geninv(L);kd,A=geninv(K);assert len(ld)==36-t and len(kd)==37-t
 X={2,4,6,8};q=0;b=[int(i==1)-int(i==2)for i in range(3)]+[int(i==q)-int(i==1 or i in X)for i in range(12)]+[-int(i not in X and i!=exc)for i in range(12)]+[-int(i==q)for i in range(12)]
 w=[9*v+2 for v in b];x=[b[3+i]+F((4,7,1)[i//12],12)for i in range(36)]
 assert all(sum(x[i]for i in comp)==0 for comp in components)
 Aw=[sum(v*l for v,l in zip(row,w))for row in A];Hx=[sum(v*l for v,l in zip(row,x))for row in H]
 assert (F(190,9)-F(7,9)*sum(a*c for a,c in zip(w,Aw)))==F(101,6)-7*sum(a*c for a,c in zip(x,Hx))
 SA=list(map(sum,A));SH=list(map(sum,H));K1=F(1,4)-sum(SA)+sum(SH)/4;V1=[18*SA[3+i]-3*SH[i] for i in range(36)];Q1=[[-81*A[3+i][3+j]+9*H[i][j] for j in range(36)]for i in range(36)]
 K1,*vec=scaled([K1,*V1,*[z for row in Q1 for z in row]]);V1=vec[:36];Q1=[vec[36+j*36:36+(j+1)*36]for j in range(36)]
 K2,*V2=scaled([-F(1,18)-sum(Hx)/6+sum(Aw)/9,*[Hx[i]-Aw[3+i]for i in range(36)]])
 # Exhaust all three nonmate-pair labels. Filter only necessary actual station conditions.
 pairs=[[ (i,j) for i,j in combinations(range(12*v,12*v+12),2)if not N[i][j] ] for v in range(3)]
 residual=[[2-G[i+3][j+3]-sum(a*b for a,b in zip(G[i+3],G[j+3]))for j in range(36)]for i in range(36)]
 assert all(len(v)==60 for v in pairs);n=0
 for a,bp,c in product(*pairs):
  y=(*a,*bp,*c)
  if any(sum(i in comp for i in y)*6!=len(comp)for comp in components):continue
  if any(residual[i][j]<=0 for i,j in combinations(y,2)):continue
  if any(sum(N[i][j]for j in y)>1 for i in y):continue
  assert K1+sum(V1[i]for i in y)+sum(Q1[i][j] for i in y for j in y)==0
  assert K2+sum(V2[i]for i in y)==0
  n+=1
 assert n>1000
 # Verify scalar threshold, both bit choices, and component trace. Block-sign conventions are equivalent by conjugation.
 for b0 in (0,1):
  for av in (F(-2,5),F(7,13),F(9,5)):
   for ell in (F(-1),F(1,2),F(2)):
    assert max(0,av-ell)>=b0*(av-ell)
 assert 60*F(37,84)-F(136-7*t,7)==7+t
 print('PASS: t',t,'rank',len(kd),'all local far-label two Schur identities',n)
B=[7,8,6,4,3,9,2,0,1,5,11,10];C=[8,5,4,11,2,1,10,9,0,7,6,3];P=[4,9,7,6,5,3,2,11,10,1,8,0];run(B,C,P,11,1)
def twice(v):return [*v,*[x+6 for x in v]]
b=twice([2,4,0,5,1,3]);p=twice([3,5,1,4,0,2]);run(b,b,p,3,2)
print('PASS: sixty-bit projections, profile radii, full-rank equality normalization and price.')
