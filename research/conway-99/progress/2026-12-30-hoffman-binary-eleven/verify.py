from pathlib import Path
from itertools import combinations
import sys,os,tempfile,subprocess,hashlib,base64,gzip,json
P=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def price(g,bounds,w):
 n=11;marks=[list(map(int,z.split(':'))) for z in bounds]
 B,lo,hi=map(list,zip(*marks))
 def ed(i,j):return (g>>(j*(j-1)//2+i))&1
 pair=list(combinations(range(n),2));trip=list(combinations(range(n),3))
 rows=[(0,99,1)]+[(1<<i,22,1)for i in range(n)]+[((1<<i)|(1<<j),1 if ed(i,j) else 8,1)for i,j in pair]
 rows+=[(k,-v,-p)for k,v,p in rows]
 tri=[(sum(1<<i for i in s),not any(ed(i,j) for i,j in combinations(s,2)))for s in trip]
 rows.extend((k,4 if big else 1,1)for k,big in tri);rows.extend((k,-3,-1)for k,big in tri if big)
 used=set();col=[0]*len(B);rhs=0;h=len(rows)
 for i,v in w:
  assert type(i)==type(v)==int and v>0 and 0<=i<h+2*len(B) and i not in used;used.add(i)
  if i<h:
   mask,limit,sg=rows[i];rhs+=v*limit
   for j,b in enumerate(B):
    if mask&b==mask:col[j]+=sg*v
  else:
   j=i-h
   if j<len(B):rhs+=hi[j]*v;col[j]+=v
   else:j-=len(B);rhs-=lo[j]*v;col[j]-=v
 assert rhs<0 and min(col)>=0
 return -rhs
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
def check(A,k,w,cuts=()):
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
 extra=[]
 for j,(anchor,z) in enumerate(cuts):
  assert k is None and len(z)==n and 0<=anchor<n and all(type(q)==int for q in z)
  bound=27*sum(z[s]*z[t]*H[s][t]for s in range(n)for t in range(n))+dot(z,H[anchor])**2
  rows.append((4,0,1,bound))
  extra.append([int(B[i]>>anchor&1)*(sum(q*(9*(B[i]>>s&1)-2)for s,q in enumerate(z)))**2 for i,a,c in col])
 cut0=len(rows)-len(cuts)
 total=0;cost=[0]*len(col)
 for h,p in w:
  assert type(h)==type(p)==int and 0<=h<len(rows) and p>0
  t,m,s,v=rows[h];total+=p*v
  if t==4:
   for j,vv in enumerate(extra[h-cut0]):cost[j]+=p*vv
   continue
  for j,(i,a,c)in enumerate(col):
   if (t==0 and B[i]&m==m)or(t==1 and a and B[i]&m==m) or (t==2 and i==m)or(t==3 and j==m):cost[j]+=p*s
 assert min(cost)>=0 and total<0
 return len(w),-total

def run(w,nine,cached):
 cc=os.environ.get('CXX','c++')
 if cached:
  atlas=cached.read_bytes()
 else:
  subprocess.run([cc,'-O3','-std=c++17',nine/'base9.cpp','-o',w/'base9'],check=True)
  subprocess.run([w/'base9'],cwd=w,check=True);atlas=(w/'n13bases.bin').read_bytes()
 assert len(atlas)==274668*8 and sha(atlas)=='2e60ede5b078ed378709e4606a10126ab211bc59c57e5c6050f0b8fe91405b78'
 (w/'atlas').write_bytes(atlas)
 for s in ('front','marks'):subprocess.run([cc,'-O3','-std=c++17',P/(s+'.cpp'),'-o',w/s],check=True)
 q=subprocess.run([w/'front',w/'atlas','0','274668'],capture_output=True,check=True)
 print(q.stderr.decode().strip(),flush=True)
 assert q.stderr.strip()==b'0 274668 parity17300647 signs72883 uniq1355'
 assert sha(q.stdout)=='2cbb17eab670b027ce8b57003651363c7331d2b8126b95579cee398c971448fd'
 v=subprocess.run([w/'marks'],input=q.stdout,capture_output=True,check=True).stdout
 assert sha(v)=='449fc2d15282c29a7e642c6111085db6e78022c5881c6611dc607628bb342ede'
 cert=json.loads(gzip.decompress(b''.join(base64.b64decode(p.read_bytes().strip(),validate=True)for p in sorted(P.glob('prices-*.b64')))))
 lines=v.decode().splitlines();assert len(cert)==len(lines)==1355
 vals=[];terms=0;cols=0;keep=[];counts=[0,0,0]
 for i,(l,p) in enumerate(zip(lines,cert)):
  gg,*b=l.split();g=int(gg)
  if p is None:keep.append(i);continue
  tag=p[0];counts[tag]+=1
  if tag==0:
   v=price(g,b,p[1]);vals.append(v);terms+=len(p[1]);cols+=len(b);continue
  ints=[list(map(int,q.split(':')))for q in b]
  A=props(g,[q[0]for q in ints],11)
  assert A[1]==[q[0]for q in ints]and A[2]==[q[2]for q in ints]
  if tag==1:
   u,v=check(A,None,p[2],p[1]);terms+=u;vals.append(v)
  elif tag==2:
   _,a,b,ws=p;assert a<b and A[0][a][b]==-5;wanted=(1<<a)|(1<<b)
   for k,wk in ws:
    assert A[2][k]>0;u,v=check(A,k,wk);terms+=u;vals.append(v);A[2][k]=0
   assert not any(hi and q&wanted==wanted for q,hi in zip(A[1],A[2]))
  else:raise ValueError(tag)
 assert keep==[0,291,891]and counts==[1347,2,3]
 print('PASS 1355 -> three retained;',counts,'exact types;',terms,'terms; primary priced columns',cols,'; minimum gap',min(vals),'retained indices',keep)
if __name__=='__main__':
 nine=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-j14-binary-front'
 with tempfile.TemporaryDirectory()as d:run(Path(d),nine,Path(sys.argv[2]).resolve()if len(sys.argv)>2 else None)

