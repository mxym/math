from itertools import combinations
from fractions import Fraction
from functools import partial
from math import lcm,comb
from station import dot

def mat_inverse(G):
 # Exact independent principal submatrix and common denominator, using symmetric Schur on a copy.
 A=[[Fraction(x) for x in r]for r in G];m=len(A);I=[]
 for j in range(m):
  if not A[j][j]:
   assert not any(A[j][h] for h in range(j+1,m));continue
  assert A[j][j]>0;I.append(j)
  for h in range(j+1,m):
   for i in range(j+1,m):A[h][i]-=A[h][j]*A[j][i]/A[j][j]
 A=[[Fraction(G[i][j])for j in I]+[Fraction(int(i==j))for j in I]for i in I];m=len(I)
 for j in range(m):
  p=A[j][j];assert p>0;A[j]=[v/p for v in A[j]]
  for h in range(m):
   if h!=j:
    t=A[h][j];A[h]=[u-t*v for u,v in zip(A[h],A[j])]
 Q=[r[m:]for r in A];D=lcm(*(t.denominator for r in Q for t in r));return I,[[int(t*D) for t in rr]for rr in Q],D
def partitions(B,L,U):
 pure=B.index(1<<13);S=[i for i,b in enumerate(B)if b>>13&1 and i!=pure];out=[]
 def rec(res,part):
  if not res:
   if L[pure]<=22-len(part)<=U[pure]:out.append(tuple(part))
   return
  bit=res&-res
  for i in S:
   m=B[i]^(1<<13)
   if m&bit and m&res==m:rec(res^m,part+[i])
 rec(8191,[]);return out
def automs(H):
 deg=[r.count(-5)for r in H];S=[]
 def rec(f,used):
  if len(f)==14:S.append(tuple(f[i]for i in range(14)));return
  def dest(i):return [j for j in range(14)if deg[i]==deg[j]and j not in used and all(H[i][k]==H[j][v]for k,v in f.items())]
  i=min((q for q in range(14)if q not in f),key=lambda q:len(dest(q)))
  for j in dest(i):
   f[i]=j;rec(f,used|{j});del f[i]
 rec({},set());return S
def orbits(B,H,parts):
 S=automs(H);assert len(S)==48 and all(s[13]==13 for s in S)
 K={tuple(sorted(B[i]for i in P)):j for j,P in enumerate(parts)};out={}
 for j,P in enumerate(parts):
  if any(j in k for k in out.values()):continue
  v=set()
  for f in S:
   row=tuple(sorted(sum(1<<f[i]for i in range(14)if B[k]>>i&1)for k in P));assert row in K;v.add(K[row])
  out[j]=sorted(v)
 assert set(out)=={0,1,2,4,5,7,8}and sum(map(len,out.values()))==39;return out

def model(A,ks):
 H,B,L,U,*_=A;pure=B.index(1<<13);keys=list(ks)+[pure];N=len(ks);mul=[1]*N+[22-N]
 Y=[[9*(b>>i&1)-2 for i in range(14)] for b in B];G=[[27*H[i][j]+H[13][i]*H[13][j]-sum(n*Y[k][i]*Y[k][j]for n,k in zip(mul,keys))for j in range(14)]for i in range(14)]
 I,Q,D=mat_inverse(G);C=[];vec=[];qv=[]
 for k,b in enumerate(B):
  if b>>13&1:continue
  ava=[j for j,i in enumerate(ks)if not b&B[i]]
  for r in range(5):
   for T in combinations(ava,r):
    t=sum(1<<j for j in T);w=[27*Y[k][i]-9*H[13][i]+9*((4-r)*Y[pure][i]+sum(Y[ks[j]][i]for j in T))for i in range(14)];v=[w[i]for i in I];u=[dot(q,v)for q in Q]
    if any(sum(G[i][s]*x for s,x in zip(I,u))!=D*w[i]for i in range(14))or dot(v,u)>486*D:continue
    h=comb(22-N,4-r)
    if r:h=min(h,[0,14,2,1,1][r])
    C.append((k,t,h));vec.append(v);qv.append(u)
 M=len(C);P=[[dot(u,v) for u in qv]for v in vec];E=[486*D-P[j][j]for j in range(M)]
 # Represent each base row as a vector indexed by coarse blocks plus its RHS.
 X=[];R=[]
 for n in range(4):
  for T in combinations(range(14),n):
   t=sum(1<<i for i in T);v=[int(B[k]&t==t)for k,s,h in C];paid=sum(c for c,k in zip(mul,keys)if B[k]&t==t)
   if n==3:
    same=all(H[i][j]==4 for i,j in combinations(T,2));R.extend([(v,(4 if same else 1)-paid),([-x for x in v],paid-(3 if same else 0))])
   else:X.append((v,(99 if not n else 22 if n==1 else 1 if H[T[0]][T[1]]==-5 else 8)-paid))
 for i,b in enumerate(B):
  if not(b>>13&1):
   v=[int(k==i)for k,s,h in C];R.extend([(v,U[i]),([-x for x in v],-L[i])])
 for n in range(1,4):
  for T in combinations(range(N),n):
   t=sum(1<<i for i in T);v=[int(s&t==t)for k,s,h in C]
   if n==3:R.append((v,1))
   else:X.append((v,14 if n==1 else 2))
   if n==1:
    for j in range(14):X.append(([int((B[k]>>j&1)and(s&t==t))for k,s,h in C],0 if B[ks[T[0]]]>>j&1 else 4))
 for j,(_,_,h)in enumerate(C):R.append(([int(i==j)for i in range(M)],h))
 return C,X,R,D,P,E
def fin(C,X,R,w,extra=()):
 rows=X+[([-v for v in a],-b)for a,b in X]+R+list(extra);m=len(C);z=[0]*m;rhs=0;used=set()
 for j,k in w:
  assert type(j)==type(k)==int and k>0 and 0<=j<len(rows)and j not in used;used.add(j);v,r=rows[j];rhs+=k*r
  for i,x in enumerate(v):z[i]+=k*x
 assert rhs<0 and min(z)>=0;return len(z),-rhs

def star(A,ks,mod,L,k,price):
 H,B,*_=A;C,X,R,D,P,E=mod;i,t,h=C[k];a=4-t.bit_count();m=22-len(ks);C2=[]
 for j,(b,s,g) in enumerate(C):
  bulk=4-s.bit_count();c=(t&s).bit_count()
  for z in range(max(0,a+bulk-m),min(a,bulk,2-c)+1):
   o=c+z
   for y in range(2):
    if y and(o>1 or B[i]&B[b]):continue
    xx=(3-9*y-3*o)*27*D-P[k][j]
    if xx*xx>E[k]*E[j]:continue
    cap=min(L[j]-int(j==k),comb(a,z)*comb(m-a,bulk-z))
    if cap>0:C2.append((j,y,z,cap))
 if price=='empty':assert not C2;return 0,0
 assert C2
 # Lazy row generation; every linear row uses exactly the 76 exterior stations other than the root block.
 XX=[];RR=[]
 def base(rows,target):
  for v,b in rows:target.append((lambda j,y,z,h,v=v:v[j],b-v[k]))
 base(X,XX);base(R,RR);XX.append((lambda j,y,z,h:y,10))
 for g in range(14):
  g0=sum((B[ks[q]]>>g&1)for q in range(len(ks))if t>>q&1)+a*(B[B.index(1<<13)]>>g&1)
  XX.append((lambda j,y,z,h,g=g:y*(B[C[j][0]]>>g&1),4*(1-(B[i]>>g&1))-g0))
 for q in range(len(ks)):XX.append((lambda j,y,z,h,q=q:y*(C[j][1]>>q&1),2-(t>>q&1)))
 XX.extend([(lambda j,y,z,h:y*z,a),(lambda j,y,z,h:y*(4-C[j][1].bit_count()-z),2*(m-a)),(lambda j,y,z,h:z,13*a),(lambda j,y,z,h:z*(z-1)//2,a*(a-1)//2)])
 for q in range(len(ks)):XX.append((lambda j,y,z,h,q=q:z*(C[j][1]>>q&1),a*(2-(t>>q&1))))
 for j,(_,_,u)in enumerate(C):
  if L[j]<u:RR.append((lambda c,y,z,h,j=j:int(c==j),L[j]-int(j==k)))
 rows=[(fn,r,1)for fn,r in XX]+[(fn,-r,-1)for fn,r in XX]+[(fn,r,1)for fn,r in RR]
 rhs=0;tot=[0]*len(C2);used=set()
 for j,num in price:
  assert 0<=j<len(rows)+len(C2)and j not in used and type(num)==int and num>0;used.add(j)
  if j>=len(rows):p=j-len(rows);tot[p]+=num;rhs+=C2[p][3]*num;continue
  fn,r,sg=rows[j];rhs+=num*r
  for p,v in enumerate(C2):tot[p]+=sg*num*fn(*v)
 assert rhs<0 and min(tot)>=0;return len(C2),-rhs

