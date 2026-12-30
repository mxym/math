from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
from math import gcd
import sys,runpy,base64,gzip,json,hashlib
P=Path(__file__).resolve().parent
G=17938372445300
N=10
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def adj(i,j):return i!=j and ((G>>(max(i,j)*(max(i,j)-1)//2+min(i,j)))&1)
def small(m):return 99 if not m else 22 if m.bit_count()==1 else 1 if adj((m&-m).bit_length()-1,m.bit_length()-1) else 8
def initial(root,mB,old):
 V=runpy.run_path(str(root/'verify.py'));A=V['props'](G,mB,N)
 assert len(mB)==len(set(mB))==104 and set(V['props'](G,range(1<<N),N)[1])==set(mB)==set(A[1])
 H,B,U,Y,W,E,D=A;L=[0]*len(B);rows=[]
 for k in range(4):
  for s in combinations(range(N),k):
   m=sum(1<<i for i in s);a=3 if k==3 and not any(adj(i,j)for i,j in combinations(s,2))else 0
   for z in range(k+1):
    for sel in combinations(s,z):
     v=sum(1<<i for i in sel);other=[i for i in s if i not in sel];value=0
     for h in range(len(other)+1):
      for extra in combinations(other,h):
       n=v|sum(1<<i for i in extra);value+=(-1)**h*(a if n.bit_count()==3 else small(n))
     lo=hi=value
     if k==3:
      if (k-z)%2:lo-=1
      else:hi+=1
     rows.append(([j for j,b in enumerate(B)if (b&m)==v],lo,hi))
 for rnd in range(100):
  changed=False
  for ix,l,u in rows:
   lo=sum(L[j]for j in ix);hi=sum(U[j]for j in ix);assert lo<=u and hi>=l
   for j in ix:
    ll=max(L[j],l-hi+U[j]);uu=min(U[j],u-lo+L[j]);assert ll<=uu;changed|=ll!=L[j]or uu!=U[j];L[j]=ll;U[j]=uu
  if not changed:break
 assert rnd<99;z=[]
 for i,pr in old:assert U[i]>0;z.append(V['check'](A,i,pr));U[i]=0
 B=[b for b,u in zip(B,U) if u];assert len(B)==50
 return V['props'](G,B,N),sum(t for t,g in z)
def pivs(M):
 v=[list(map(F,r))for r in M];nr=len(v);nc=len(v[0]);i=0;cols=[]
 for j in range(nc):
  h=next((k for k in range(i,nr)if v[k][j]),None)
  if h is None:continue
  v[i],v[h]=v[h],v[i];u=v[i][j];v[i]=[t/u for t in v[i]]
  for k in range(i+1,nr):
   u=v[k][j]
   if u:v[k]=[a-u*b for a,b in zip(v[k],v[i])]
  cols.append(j);i+=1
  if i==nr:break
 return cols
def inv(M):
 n=len(M);A=[list(map(F,r))+[F(j==i)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  t=next(k for k in range(i,n)if A[k][i]);A[t],A[i]=A[i],A[t];v=A[i][i];A[i]=[x/v for x in A[i]]
  for k in range(n):
   if k!=i and A[k][i]:q=A[k][i];A[k]=[x-q*y for x,y in zip(A[k],A[i])]
 V=[r[n:]for r in A];assert all(t.denominator==1 for r in V for t in r);return [list(map(int,r))for r in V]
def pops(B):
 I=[(i,j)for j in range(N)for i in range(j)if adj(i,j)];assert len(I)==16
 slots=[sum(1<<k for k,(i,j) in enumerate(I)if b>>i&b>>j&1)for b in B];empty=[i for i,m in enumerate(slots)if not m];assert len(empty)==22
 covers=[]
 def rec(z,s):
  if not z:covers.append(s);return
  bit=z&-z
  for i,m in enumerate(slots):
   if(m&bit)and(m&z)==m:rec(z^m,s+[i])
 rec(2**len(I)-1,[]);assert len(covers)==70
 ss=[s for k in range(3)for s in combinations(range(N),k)];mk=[sum(1<<i for i in s)for s in ss]
 X=[[int((b&m)==m)for b in B]for m in mk];y=list(map(small,mk));Y=[[r[j]for j in empty]for r in X];C=pivs(Y);R=pivs(list(zip(*Y)));assert len(C)==len(R)==21
 free,=set(range(len(empty)))-set(C);V=inv([[Y[i][j]for j in C]for i in R]);out=[];raw=0
 tr=[(sum(1<<i for i in s),3 if not any(adj(i,j)for i,j in combinations(s,2))else 0)for s in combinations(range(N),3)]
 for S in covers:
  aa=[y[i]-sum(t[j]for j in S)for i,t in enumerate(X)]
  p0=[dot(v,[aa[i]for i in R])for v in V];pw=[dot(v,[Y[i][free]for i in R])for v in V]
  for t in range(100):
   qq=[x-t*h for x,h in zip(p0,pw)]
   if min(qq)<0:continue
   q=[0]*len(B)
   for i in S:q[i]=1
   for h,n in zip(C,qq):q[empty[h]]=n
   q[empty[free]]=t
   if any(dot(r,q)!=a for r,a in zip(X,y)):continue
   raw+=1
   if all(lo<=sum(v for v,b in zip(q,B)if b&m==m)<=lo+1 for m,lo in tr):out.append(q)
 assert(raw,len(out))==(368,52);return out
def check(A,q,pr):
 H,B,U,Y,W,E,d=A;roots=[i for i,v in enumerate(q)if v];pairs=list(combinations_with_replacement(roots,2));ei={k:h for h,k in enumerate(pairs)};n=len(pairs);L=[0]*n;U=[100000]*n;X=[];rhs=[];R=len(roots)
 for i in roots:
  for j in roots:
   a=ei[tuple(sorted((i,j)))];avail=q[j]-int(i==j);cap=[]
   for b in (0,1):
    if b and B[i]&B[j]:cap.append(0);continue
    t=28*d-E[i];v=(1-9*b)*d-dot(Y[j],W[i]);assert t>=0
    if not t:h=0 if v else 98
    else:
     h0=E[j]*t+v*v;h=0 if h0>28*d*t else 98 if h0<=d*t else 27*d*t//(h0-d*t)
    cap.append(min(h,avail))
   L[a]=max(L[a],q[i]*(avail-cap[0]));U[a]=min(U[a],q[i]*cap[1])
  for k in range(-1,N):
   X.append([(ei[tuple(sorted((i,j)))],1)for j in roots if k<0 or B[j]>>k&1]);rhs.append(q[i]*(14 if k<0 else 0 if B[i]>>k&1 else 4))
 assert all(0<=x<=y for x,y in zip(L,U));X.insert(0,[(i,1 if a==b else 2)for i,(a,b)in enumerate(pairs)]);rhs.insert(0,1386)
 rows=X+[[(i,-v)for i,v in t]for t in X]+[[(j,1)] for j in range(n)]+[[(j,-1)]for j in range(n)]
 rs=rhs+[-x for x in rhs]+U+[-x for x in L]
 typ,cuts,w=pr;assert typ=='px'and w
 for h,s in cuts:
  assert len(s)==R and set(map(type,s))=={int} and h in (0,1);sv=dict(zip(roots,s));a=sum(q[i]*sv[i]for i in roots);b=sum(q[i]*sv[i]**2 for i in roots)
  if h==0:
   ym=[sum(q[i]*sv[i]*y for i in roots for y in [Y[i][t]])for t in range(len(Y[0]))];wm=[sum(q[i]*sv[i]*W[i][t]for i in roots)for t in range(len(ym))]
   r=d*(27*b+a*a)-dot(ym,wm);m=9*d
  else:r=44*b-2*a*a;m=-11
  line=[m*(1+(i!=j))*sv[i]*sv[j]for i,j in pairs];z=max(1,gcd(*line));rows.append([(j,v//z)for j,v in enumerate(line)if v]);rs.append(r//z)
 assert len(set(i for i,v in w))==len(w);cost=[0]*n;total=0
 for j,v in w:
  assert type(j)==type(v)==int and v>0 and 0<=j<len(rows);total+=v*rs[j]
  for col,p in rows[j]:cost[col]+=p*v
 assert min(cost)>=0 and total<0;return len(w),-total,len(cuts)
if __name__=='__main__':
 known=[[4,5,8,9],[2,3,6,7],[1,3,9],[1,2,8],[0,5,7],[0,4,6],[1,5,7],[1,4,6],[0,3,9],[0,2,8]]
 assert all([j for j in range(N)if adj(i,j)]==known[i]for i in range(N))
 w=json.loads(gzip.decompress(base64.b64decode(''.join(x.read_text().strip()for x in sorted(P.glob('certificate-*.b64'))),validate=True)));A,terms=initial(Path(sys.argv[1]),w['order'],w['roots'])
 pop=pops(A[1]);stats=[check(A,q,w['prices'][i])for i,q in enumerate(pop)]
 print('PASS 244: 104 -> 50 marks, 54 rooted exclusions, terms',terms,'; 70 exact covers, 368 nonnegative integer populations, 52 triple-compatible populations')
 print('PASS all 52 populations excluded; final proof terms',sum(v[0]for v in stats),'minimum strict gap',min(v[1]for v in stats),'integer spectral inequalities',sum(v[2]for v in stats))

