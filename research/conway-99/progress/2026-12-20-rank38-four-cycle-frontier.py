"""Standard-library exact GF(7) universal four-cycle 48-mark test. No search dependency.
Run with no arguments for deterministic algebra controls (not claimed SRG cores);
or pass a JSON object {"A":[48 rows as integers],"k":0 or 1 or 2}, ordered corners/hats/ten singleton groups.
"""
from itertools import combinations
import json,random,sys
P=7
def tr(a):return [list(v) for v in zip(*a)]
def mat(a,b):return [[sum(x*y for x,y in zip(t,u))%7 for u in zip(*b)] for t in a]
def rr(a):
 t=[[q%7 for q in r] for r in a];pv=[];n=len(t)
 if not n:return [],[]
 for j in range(len(t[0])):
  k=len(pv);u=next((h for h in range(k,n) if t[h][j]),None)
  if u is None:continue
  t[k],t[u]=t[u],t[k];v=pow(t[k][j],-1,7);t[k]=[x*v%7 for x in t[k]]
  for h in range(n):
   if h!=k and t[h][j]:
    z=t[h][j];t[h]=[(x-z*y)%7 for x,y in zip(t[h],t[k])]
  pv.append(j)
  if len(pv)==n:break
 return pv,t
def rk(a):return len(rr(a)[0])
def diag(a):
 p=rr(a)[0];m=[[a[i][j]%7 for j in p] for i in p];d=1
 for j in range(len(p)):
  k=next(i for i in range(j,len(p)) if m[i][j]);m[j],m[k]=m[k],m[j];d=d*m[j][j]*(1 if j==k else -1)%7;v=pow(m[j][j],-1,7)
  for l in range(j+1,len(p)):
   z=m[l][j]*v;m[l]=[(x-z*y)%7 for x,y in zip(m[l],m[j])]
 return len(p),d
def null(a):
 p,t=rr(a);n=len(t[0]);qs=[i for i in range(n) if i not in p];return [[(1 if i==q else 0) if i not in p else -t[p.index(i)][q]%7 for i in range(n)] for q in qs]
def edges(A,i,j):
 assert i!=j and not A[i]>>j&1
 A[i]|=1<<j;A[j]|=1<<i
def core(k,seed,same=False):
 """Generate a square-shaped integer graph for algebra controls. No SRG claim."""
 rand=random.Random(seed);I=range(4);sites=[list(range(8+i*10,18+i*10)) for i in I];F=[{} for _ in I];A=[0]*48
 for i in I:
  edges(A,i,(i+1)%4);edges(A,i,4+i);edges(A,(i+1)%4,4+i)
  for l in range(0,10,2):edges(A,sites[i][l],sites[i][l+1])
  for h in sites[i]:edges(A,i,h)
 for i in range(k):edges(A,4+i,6+i)
 for i in I:
  if i%2<k:continue
  for j in ((i+2)%4,(i+3)%4):
   u=sites[j][0] if same else rand.choice(sites[j]);F[i][j]=u;edges(A,4+i,u)
 def rematch(i,j,deny):
  u,v=sites[i][:],sites[j][:]
  for a,b in deny:u.remove(a);v.remove(b)
  for t in range(2000):
   rand.shuffle(v)
   if all(not (A[a]>>b&1) for a,b in zip(u,v)):break
  else:raise RuntimeError('rematch')
  for a,b in zip(u,v):edges(A,a,b)
 for i in I:
  j=(i+1)%4;h=(i+1)%4;hh=(h+2)%4
  rematch(i,j,[(F[h][i],F[hh][j])] if F[h] else [])
 for i in range(2):
  j=i+2
  for s in range(2):
   if s<k:deny=[]
   else:
    t=s if i in F[s] else s+2;u=s if j in F[s] else s+2
    assert t!=u;deny=[(F[t][i],F[u][j])]
   rematch(i,j,deny)
 return A
def check(A,k):
 assert len(A)==48 and all(0<=e<1<<48 and not e>>i&1 for i,e in enumerate(A))
 D0=[[A[i]>>j&1 for j in range(48)] for i in range(48)];assert D0==tr(D0)
 G=[[3*(i==j)-D0[i][j]+4 for j in range(48)] for i in range(48)];a=diag(G);G8=[r[:8] for r in G[:8]];assert diag(G8)==(6+k,[4,4,2][k])
 u=[r[8:] for r in D0[4:8]];H=[r[8:] for r in D0[8:]];I=range(40)
 for s in range(k,2):
  for i in I:
   for j in I:H[i][j]+=u[s][i]*u[s+2][j]+u[s+2][i]*u[s][j]
 for i,r in enumerate(H):
  assert [sum(r[10*j:10*j+10]) for j in range(4)]==[2 if (i//10-j)%4==2 else 1 for j in range(4)]
 N=[[3*(i==j)-H[i][j] for j in I] for i in I];C=[[int(i//10==j) for i in I] for j in range(4)]+[[u[s][i]-u[s+2][i] for i in I] for s in range(k,2)];Z=null(C);assert len(Z)==34+k
 B=mat(mat(Z,N),tr(Z));T=[[sum(a*b for a,b in zip(z,u[s]))%7 for s in range(k,2)] for z in Z]
 E=([[1,2],[2,1]],[[4]],[])[k]
 if E:
  F=mat(mat(T,E),tr(T));B=[[(b+c)%7 for b,c in zip(p,q)] for p,q in zip(B,F)]
 r,d=diag(B);n40=40-rk(N);assert a[0]==10-k+r
 # hyperbolic pairs contribute (-1)^(2-k), old units as above.
 assert (a[1]*pow(d*[4,4,2][k]*(-1)**(2-k)%7,-1,7))%7 in (1,2,4)
 if a[0]<=38:assert n40>=2+2*k
 return dict(k=k,direct_rank=a[0],disc=a[1],compression_rank=r,compression_null=len(Z)-r,repaired_null=n40)

def ps(p):
 a=[r[:] for r in p];n=len(p);den=1;rank=0
 for i in range(n):
  h=a[i][i]
  if h<0:return -1
  if h==0:
   if any(a[i][j] for j in range(i+1,n)):return -1
   continue
  rank+=1
  for j in range(i+1,n):
   for k in range(j,n):
    w=h*a[j][k]-a[j][i]*a[i][k];assert not w%den;a[j][k]=a[k][j]=w//den
  den=h
 return rank
def verify(a):
 A=a['A'];k=a['k'];n=len(A);assert n==48
 D=[[A[i]>>j&1 for j in range(n)] for i in range(n)]
 assert all((A[i]&A[j]).bit_count()<=2-D[i][j] for i,j in combinations(range(n),2))
 assert all(A[i].bit_count()<=14 for i in range(n))
 assert all((A[i]&A[j]).bit_count()==2-D[i][j] for i in range(4) for j in range(n) if i!=j)
 r=ps([[27*(i==j)-9*D[i][j]+1 for j in range(n)] for i in range(n)])
 s=ps([[44*(i==j)+11*D[i][j]-2 for j in range(n)] for i in range(n)])
 assert r>=0 and s>=0
 out=check(A,k);print('physical prior pair budgets+complete corner quotas, exact two real Gram ranks',r,s,out)
 return out

def iv(a):
 n=len(a);_,t=rr([row+list(int(i==j) for j in range(n)) for i,row in enumerate(a)]);return [r[n:] for r in t]
def discriminant_gate(A,k):
 else0=check(A,k);H=[[(A[8+i]>>(8+j))&1 for j in range(40)] for i in range(40)];u=[[(A[4+j]>>(8+i))&1 for i in range(40)] for j in range(4)];d=2-k
 for h in range(k,2):
  for i in range(40):
   for j in range(40):H[i][j]+=u[h][i]*u[h+2][j]+u[h+2][i]*u[h][j]
 N=[[3*(i==j)-H[i][j] for j in range(40)] for i in range(40)]
 Z=[[int(h==10*g+i)-int(h==10*g+9) for h in range(40)] for g in range(4) for i in range(9)];A0=mat(mat(Z,N),tr(Z));p=rr(A0)[0];K=null(A0);n=len(K);ds=diag(A0)[1]
 t=u[k:2];v=[[x-y for x,y in zip(u[h],u[h+2])] for h in range(k,2)]
 U=mat(t+v,tr(Z)) if d else [];I=iv([[A0[i][j] for j in p] for i in p]);E=([[1,2],[2,1]],[[4]],[])[k]
 L=mat(U,tr(K)) if n and d else [[] for i in range(2*d)];M=[[0]*(2*d) for _ in range(2*d)]
 if d:
  e=iv(E);ub=[[r[i] for i in p] for r in U];H0=mat(mat(ub,I),tr(ub))
  M=[[(((-e[i][j]) if i<d and j<d else 0)-H0[i][j])%7 for j in range(2*d)] for i in range(2*d)]
 S=[[0]*n+[L[j][i] for j in range(2*d)] for i in range(n)]+[list(L[j])+M[j] for j in range(2*d)]
 r,dd=diag(S);g,disc=else0['direct_rank'],else0['disc'];dn=diag(N)[1];assert g==44-2*d-n+r
 assert (disc*pow(((-1)**d*ds*dd)%7,-1,7))%7 in (1,2,4)
 if g==38 and n==6-2*d:assert (dn in (1,2,4))==(k==1) and r==0
 return dict(repaired_null=n,repaired_disc=dn,compressed_small_matrix_rank=r,direct_rank=g,direct_disc=disc)
if __name__=='__main__':
 for o in json.load(open(sys.argv[1])):
  verify(o);print(o['k'],discriminant_gate(o['A'],o['k']))
