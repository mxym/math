"""Standard-library exact proof for the (a,b)=(0,17) residual four-space."""
from itertools import product,combinations
from pathlib import Path
from collections import Counter
import json
def dot(x,y):return (sum(a*b for a,b in zip(x,y))+2*x[3]*y[3])%7
V=[v for v in product(range(7),repeat=4)if any(v)];V4=[v for v in V if dot(v,v)==3];V5=[v for v in V if dot(v,v)==2]
def det(A):
 m=[r[:]for r in A];n=len(m);s=d=1
 for i in range(n-1):
  if not m[i][i]:
   z=next((k for k in range(i+1,n)if m[k][i]),None)
   if z is None:return 0
   m[i],m[z]=m[z],m[i];s=-s
  h=m[i][i]
  for j in range(i+1,n):
   for k in range(i+1,n):
    a=m[j][k]*h-m[j][i]*m[i][k];assert a%d==0;m[j][k]=a//d
  d=h
 return s*m[-1][-1]
def cl(a,b):return -2 if a==b else -1 if all((u+v)%7==0 for u,v in zip(a,b)) else dot(a,b)
def small():
 w=dict(zip(range(-2,7),[108000,-58951,5909,-10000,9580,-3881,9580,-10000,-1347]));c=[3,0,1,6,1,0,3]
 for j,v in w.items():assert v<=19900*c[3 if j==-2 else 4 if j==-1 else j]-10000
 G=[[v for v in V4 if cl(V4[0],v)==k]for k in range(-2,7)];assert list(map(len,G))==[1,1,56,56,42,48,48,42,56];Q=[]
 for T in G:
  row=[sum(w[cl(T[0],y)]for y in S)for S in G]
  for x in T[1:]:assert all(sum(w[cl(x,y)]for y in S)==r for S,r in zip(G,row))
  Q.append([len(T)*r for r in row])
 assert all(Q[i][j]==Q[j][i]for i in range(9)for j in range(9));assert all(det([r[:i]for r in Q[:i]])>0 for i in range(1,10));print('N4 <= floor(199*24/100)=47')
def inverse(a):
 n=len(a);z=[list(r)+[int(i==j)for j in range(n)]for i,r in enumerate(a)]
 for i in range(n):
  k=next((k for k in range(i,n)if z[k][i]%7),None)
  if k is None:return
  z[k],z[i]=z[i],z[k];u=pow(z[i][i],-1,7);z[i]=[u*v%7 for v in z[i]]
  for j in range(n):
   if j!=i:z[j]=[(v-z[j][i]*b)%7 for v,b in zip(z[j],z[i])]
 return [r[n:]for r in z]
def orbits(R):
 n=len(V5);H=[[dot(x,y)for y in V5]for x in V5];adj=[sum(1<<j for j,z in enumerate(h)if z in(1,5))for h in H]
 S=next((0,)+j for j in combinations(range(1,n),3)if inverse([V5[i]for i in(0,)+j]))
 P=inverse([V5[i]for i in S]);ref=[tuple(sum(v[k]*P[k][j]for k in range(4))%7 for j in range(4))for v in V5];ord5={v:i for i,v in enumerate(V5)};perms=[]
 def extend(a):
  if len(a)==4:
   p=[ord5[tuple(sum(z[k]*V5[a[k]][j]for k in range(4))%7 for j in range(4))]for z in ref];assert p[0]==0 and len(set(p))==n;perms.append(p);return
  for j in range(n):
   if all(H[j][a[t]]==H[S[len(a)]][S[t]]for t in range(len(a))):extend(a+[j])
 extend([0]);assert len(perms)==672
 covered=set()
 for a in R:
  assert a==sorted(set(a))and a[0]==0 and all(H[i][j]in(1,5)for i,j in combinations(a,2))
  O={tuple(sorted(p[i]for i in a))for p in perms};assert not O&covered;covered|=O
 actual=set()
 def dfs(a,r):
  actual.add(a)
  while r:
   b=r&-r;r-=b;j=b.bit_length()-1;dfs(a+(j,),r&adj[j])
 dfs((0,),adj[0]);assert covered==actual and len(actual)==29016;print('all rooted cliques:',len(actual),'orbits:',len(R))
def verify():
 R=json.loads(Path('double14-q5clique-4-3.json').read_text());orbits(R);C=json.loads(Path('double14-q5all4-certs.json').read_text());assert [i for i,y,h in C]==[i for i,r in enumerate(R)if len(r)>=3]
 label={1:-6,2:16,4:-17,5:5};gaps=[]
 for i,Y,h in C:
  S=[V5[j]for j in R[i]];m=len(S);ij=[(a,b)for a in range(m)for b in range(a,m)];b=[99,357]+[0]*m+[231*label[dot(S[a],S[b])]for a,b in ij]+[7];y=dict(Y);need=sum(b[j]*t for j,t in y.items());up=99*max(-y.get(len(b)-1,0),0)
  for v in V:
   q=(-dot(v,v))%7;inside=int(v in S)
   if q>5 or(q==5 and not inside):continue
   r=[dot(s,v)for s in S]
   if any(t not in label for t in r):continue
   z=[label[t]for t in r];col=[1,q]+z+[z[a]*z[b]for a,b in ij]+[inside];n=sum(col[j]*t for j,t in y.items());u=[99,15,99,31,4,3][q];up+=n*inside+max(0,n)*(u-inside)
  gap=need-up;assert h==gap>0;gaps.append(gap)
 print('all exact terminal certificates:',len(gaps),'min/max/sum =',min(gaps),max(gaps),sum(gaps))
if __name__=='__main__':small();verify()
