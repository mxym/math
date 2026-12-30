from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm
import sys,hashlib,json,base64,gzip,subprocess,os,tempfile
P=Path(__file__).resolve().parent
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def props(g,marks,n):
 H=[[22 if i==j else -5 if g>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1 else 4 for j in range(n)]for i in range(n)]
 S=[r[:]for r in H];inds=[];ix=list(range(n))
 for t in range(n):
  if any(S[i][i]<0 for i in range(t,n)):return None
  k=next((i for i in range(t,n)if S[i][i]),None)
  if k is None:
   if any(S[i][j] for i in range(t,n)for j in range(t,n)):return None
   break
  S[k],S[t]=S[t],S[k];ix[k],ix[t]=ix[t],ix[k]
  for r in S:r[t],r[k]=r[k],r[t]
  inds.append(ix[t]);pr=S[t][t]
  for i in range(t+1,n):
   for j in range(t+1,n):S[i][j]-=F(S[i][t]*S[t][j],pr)
 # The independent basis below is the lexicographically first set of independent principal columns, as H is PSD.
 I=sorted(inds);r=len(I);A=[[F(H[i][j])for j in I]+[F(i==j)for j in I]for i in I]
 for i in range(r):
  p=A[i][i];assert p>0;A[i]=[t/p for t in A[i]]
  for k in range(r):
   if k!=i:z=A[k][i];A[k]=[t-z*u for t,u in zip(A[k],A[i])]
 Q=[row[r:]for row in A];D=lcm(*(t.denominator for row in Q for t in row));Q=[[int(t*D)for t in row]for row in Q];B=[];U=[];Y=[];V=[];E=[]
 for b in marks:
  y=[9*(b>>i&1)-2 for i in range(n)];w=[y[i]for i in I];v=[dot(row,w)for row in Q];e=dot(w,v)
  if any(dot([row[i]for i in I],v)!=a*D for row,a in zip(H,y))or e>28*D:continue
  B.append(b);U.append(99 if e<=D else min(99,27*D//(e-D)));Y.append(w);V.append(v);E.append(e)
 return H,B,U,Y,V,E,D
def check(A,k,w):
 H,B,U,Y,V,E,D=A;n=len(H);col=[]
 for i,b in enumerate(B):
  if k is None:
   if U[i]:col.append((i,0,U[i]))
  else:
   d=28*D-E[k];p=dot(Y[i],V[k])
   for a in (0,1):
    if (a and b&B[k])or U[i]-(i==k)<=0:continue
    v=(1-9*a)*D-p
    if not d:
     if v:continue
     bound=98
    else:
     q=E[i]*d+v*v
     if q>28*D*d:continue
     bound=98 if q<=D*d else min(98,27*D*d//(q-D*d))
    mx=min(bound,U[i]-(i==k))
    if mx>0:col.append((i,a,mx))
 if w=='empty':assert not col;return 0,0
 assert col and isinstance(w,list) and len(set(i for i,p in w))==len(w)
 eq=[];ineq=[]
 for l in range(4):
  for J in combinations(range(n),l):
   m=sum(1<<i for i in J);rt=int(k is not None and B[k]&m==m)
   if l==3:
    all8=all(H[i][j]==4 for i,j in combinations(J,2));ineq.append((0,m,1,(4 if all8 else 1)-rt))
    if all8:ineq.append((0,m,-1,rt-3))
   else:eq.append((0,m,1,(99 if l==0 else 22 if l==1 else 1 if H[J[0]][J[1]]==-5 else 8)-rt))
   if l<2 and k is not None:eq.append((1,m,1,14 if l==0 else 4*(1-rt)))
 rows=eq+[(a,m,-s,-v)for a,m,s,v in eq]+ineq+[(2,i,1,u-(i==k))for i,u in enumerate(U)]
 if k is not None:rows.extend((3,j,1,c)for j,(i,a,c)in enumerate(col))
 total=0;cost=[0]*len(col)
 for h,p in w:
  assert type(h)==type(p)==int and 0<=h<len(rows) and p>0
  t,m,s,v=rows[h];total+=p*v
  for j,(i,a,c)in enumerate(col):
   if (t==0 and B[i]&m==m)or(t==1 and a and B[i]&m==m) or (t==2 and i==m)or(t==3 and j==m):cost[j]+=p*s
 assert min(cost)>=0 and total<0
 return len(w),-total
def replay(n,data,wit):
 z=[];left=[]
 for j,row in enumerate(data.splitlines()):
  g,*marks=map(int,row.split());A=props(g,marks,n);w=wit[j]
  if w=='nonpsd':assert A is None;continue
  assert A is not None
  if w is None:left.append((j,g,A[1]));continue
  for k,p in w[0]:
   assert A[2][k]>0;z.append(check(A,k,p));A[2][k]=0
  z.append(check(A,None,w[1]))
 return z,left
def run(front,temp):
 for k,path in [('base9',front/'base9.cpp'),('nine',front/'nine.cpp'),('wordmarks',P/'wordmarks.cpp')]:
  subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',path,'-o',temp/k],check=True)
 subprocess.run([temp/'base9'],cwd=temp,check=True)
 assert hashlib.sha256((temp/'n13bases.bin').read_bytes()).hexdigest()=='2e60ede5b078ed378709e4606a10126ab211bc59c57e5c6050f0b8fe91405b78'
 gs=subprocess.run([temp/'nine'],cwd=temp,check=True,capture_output=True);assert gs.stderr.split()==[b'274668',b'2038',b'24',b'22']
 data=subprocess.run([temp/'wordmarks','9'],input=gs.stdout,check=True,capture_output=True).stdout
 wit=json.loads(gzip.decompress(base64.b64decode((P/'prices.b64').read_text().strip(),validate=True)));assert len(wit)==len(data.splitlines())==22
 z,left=replay(9,data,wit);assert [i for i,g,b in left]==[4,5]
 cycles=[]
 for i,g,b in left:
  assert sorted(b)==sorted((1<<s)|(1<<t)for s,t in combinations(range(9),2))
  q=props(g,b,9)[0];sets=[];available=set(range(9))
  while available:
   h=available.pop();C=[h]
   for u in C:
    n=[j for j,v in enumerate(q[u])if v==4];assert len(n)==2
    for v in n:
     if v in available:available.remove(v);C.append(v)
   sets.append(len(C))
  cycles.append(sorted(sets))
 assert cycles==[[4,5],[9]]
 print('PASS 274668 -> 22 -> 2; every station belongs to exactly two of the nine; intersection-eight graph C4+C5 or C9; prices',len(z),'terms',sum(k for k,g in z),'min gap',min(g for k,g in z if k))
if __name__=='__main__':
 Fd=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-j14-binary-front'
 with tempfile.TemporaryDirectory()as temp:run(Fd,Path(temp))

