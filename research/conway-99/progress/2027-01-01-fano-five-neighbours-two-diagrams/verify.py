"""Exact extended root-station projector check; only standard-library integers/rationals."""
from itertools import combinations,product,permutations
from fractions import Fraction
from math import lcm
from pathlib import Path
import importlib.util,sys,collections
from functools import lru_cache
def load(p):
 spec=importlib.util.spec_from_file_location('base',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def invert(A):
 n=len(A);B=[[Fraction(y)for y in x]+[Fraction(int(j==i))for j in range(n)]for i,x in enumerate(A)]
 for j in range(n):
  k=next(i for i in range(j,n)if B[i][j]);B[k],B[j]=B[j],B[k];d=B[j][j];B[j]=[v/d for v in B[j]]
  for i in range(n):
   if i!=j and B[i][j]:
    t=B[i][j];B[i]=[a-t*b for a,b in zip(B[i],B[j])]
 return [r[n:]for r in B]
def oracle(R):
 # A PSD block already passed. Greedily find a maximally nonsingular principal submatrix,
 # including the zero-rank case. Appending (v,d) requires both range and Schur inequalities.
 pts=[];n=len(R)
 for i in range(n):
  I=invert([[R[a][b]for b in pts]for a in pts])
  z=[R[i][a]for a in pts];q=R[i][i]-sum(x*sum(y*k for y,k in zip(row,z))for x,row in zip(z,I))
  assert q>=0
  if q:pts.append(i)
 I=invert([[R[a][b]for b in pts]for a in pts]);D=lcm(*(x.denominator for row in I for x in row))
 L=[[int(a*D)for a in row]for row in I];rest=[(k,[R[k][i]for i in pts])for k in range(n)if k not in pts]
 def test(v,d):
  c=[v[i]for i in pts];lc=[sum(x*y for x,y in zip(row,c))for row in L]
  if any(D*v[i]!=sum(x*y for x,y in zip(row,lc))for i,row in rest):return False
  return D*d>=sum(x*y for x,y in zip(c,lc))
 return test
def verify(base,books,prior,angles):
 F=load(base/'verify.py');mm=F.mm;dot=F.dot;I=range(7);H=range(7,14);V=range(14);T=range(5);pairs=list(combinations(T,2))
 A=lambda i,j:int((i<7)!=(j<7) and ((i%7+1)&(j%7+1)).bit_count()%2)
 Q=[{a,b,c,d}for(a,b),(c,d)in product(combinations(I,2),combinations(H,2))if all(A(u,v)for u,v in product((a,b),(c,d)))]
 packs=[z for z in combinations(range(21),5)if all(len(Q[i]&Q[j])<=1 for i,j in combinations(z,2))]
 old=packs[0];X=[Q[i]for i in old];W=[]
 for x in X:
  r=[{a,b}for a,b in product(I,H)if not({a,b}&x)and all(not A(a,j)and not A(b,j)for j in x|{a,b})];assert len(r)==1;W+=r
 reps=set();group=set()
 for a,b,c in permutations(range(1,8),3):
  g=[(a if i&1 else 0)^(b if i&2 else 0)^(c if i&4 else 0)for i in range(1,8)]
  if len(set(g))!=7:continue
  v=[next(t for t in range(1,8)if all(((t&gi).bit_count()-(j&i).bit_count())%2==0 for i,gi in enumerate(g,1)))for j in range(1,8)]
  pp=[u-1 for u in g]+[u+6 for u in v]
  for ds in (0,7):
   f=[(u+ds)%14 for u in pp];assert all(A(i,j)==A(f[i],f[j])for i in V for j in V)
   to=tuple(Q.index({f[t]for t in x})for x in X);reps.add(tuple(sorted(to)))
   if tuple(sorted(to))==old:group.add(tuple(old.index(i)for i in to))
 assert reps==set(packs)and len(packs)==21
 perm={tuple(pairs.index(tuple(sorted((g[i],g[j]))))for i,j in pairs)for g in group}
 def canon(z):return min(tuple(z[i]for i in g)for g in perm)
 A0=[[27*(i==j)+1-9*A(i,j)for j in V]for i in V];I0=[[(19+105*(i==j)if (i<7)==(j<7)else 9+35*A(i,j))for j in V]for i in V]
 A1=[[396*(i==j)-18+99*A(i,j)+693*(1 if (i<7)==(j<7)else -1)for j in V]for i in V];I1=[[(10649 if i==j else -1111 if (i<7)==(j<7)else 2189-2940*A(i,j))for j in V]for i in V]
 for A2,I2,m in [(A0,I0,63*35),(A1,I1,693*5880)]:assert mm(A2,I2)==[[m*(i==j)for j in V]for i in V]
 def signs(t):return 1 if t<7 else -1
 sg=[[signs(next(iter(x&(y|z))))if i!=j else 0 for j,(y,z)in enumerate(zip(X,W))]for i,x in enumerate(X)]
 for i,j in pairs:assert {signs(t)for t in X[i]&(X[j]|W[j])}=={sg[i][j]} and {signs(t)for t in X[j]&(X[i]|W[i])}=={sg[j][i]}
 S=[[int(t in x)for t in V]for x in X];B=[[int(t in x)for t in V]for x in W];f=[[u*signs(t)for t,u in enumerate(x)]for x in S]
 Y0=f+[[-4+9*u+18*w for u,w in zip(x,b)]for x,b in zip(S,B)];Y1=[[198*u-18-66*w for u,w in zip(x,b)]for x,b in zip(S,B)]
 yi0=mm(Y0,I0);yi1=mm(Y1,I1);p0=mm(yi0,list(zip(*Y0)));p1=mm(yi1,list(zip(*Y1)))
 domains=[(1,2)if X[i]&X[j]else(sg[i][j]*sg[j][i],2,-2)for i,j in pairs]
 C=collections.Counter(canon(z)for z in product(*domains)if sum(abs(v)==2 for v in z) in angles)
 sp=importlib.util.spec_from_file_location('screens',prior/'screens.py');sf=importlib.util.module_from_spec(sp);sp.loader.exec_module(sf)
 test24=sf.boardfilter(A,X,W,sg,books);audit=collections.Counter()
 import json
 prices=json.loads(Path(__file__).resolve().with_name('prices.json').read_text())
 @lru_cache(None)
 def local15(c,tag,h):
  # The full induced graph on f and one marked outside vertex is known from its named f-tag.
  c15=[int(t>=7)if t in X[c]else 2 if t in W[c]else 3 for t in V]+[h]
  mat=[sum(1<<j for j in V if A(t,j))+int(t in tag)*(1<<14)for t in V]+[sum(1<<t for t in tag)]
  cap=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9));cs=[sum(1<<i for i,s in enumerate(c15)if s==g)for g in range(4)]
  if any((mat[i]&cs[t]).bit_count()>cap[s][t]for i,s in enumerate(c15)for t in range(4)):return False
  return not any(s==c15[j]<2 and mat[i]&mat[j]&~cs[1-s]for i,s in enumerate(c15)for j in range(i))
 def vv(s,u,w):
  return list(s)+list(u)+list(w)+[u[i]*u[j]for i,j in pairs]+[w[i]*w[j]for i,j in pairs]+[a*b for a in u for b in w]+[a*b for a in s for b in w]
 local=[vv([r[t]for r in f],[r[t]for r in S],[r[t]for r in B])for t in V];tags=[()]+list(product(I,H));post=[]
 for z,wt in C.items():
  M=[[14*int(i==j)for j in T]for i in T];K=[[70*int(i==j)for j in T]for i in T];R=[[0]*5 for i in T];M7=[[0]+[4]*5]+[[4]+[0]*5 for i in T]
  for (i,j),t in zip(pairs,z):
   M[i][j]=M[j][i]=M7[i+1][j+1]=M7[j+1][i+1]=t
   K[i][j]=K[j][i]=-2 if abs(t)==2 else 7
   if abs(t)==1:R[i][j]=sg[i][j];R[j][i]=sg[j][i]
  if F.inv(M7)[1]not in(0,1,2,4):audit['finite']+=wt;continue
  masks=test24(M)
  if masks is None:audit['physical']+=wt;continue
  audit['remaining']+=wt;code=''.join('abcd'[(1,-1,2,-2).index(t)]for t in z);cert=prices[code]
  H0=[[35*(M[i][j] if i<5 and j<5 else 63*R[i][j-5]if i<5 else 63*R[j][i-5]if j<5 else 63*K[i-5][j-5])-p0[i][j] for j in range(10)]for i in range(10)]
  H1=[[5880*77*(693*abs(M[i][j])-1372-11*K[i][j])-p1[i][j]for j in T]for i in T]
  if not F.psd(H0)or not F.psd(H1):
   assert cert==['psd'];audit['spectrum']+=wt;continue
  test0,test1=oracle(H0),oracle(H1);need=[15]+[2-A(*t)for t in tags[1:]]
  glob=[0]*5+[14]*5+[15]*5+list(map(abs,z))+[2 if abs(t)==2 else 3 for t in z]+[0 if i==j else 2 if abs(M[i][j])==2 else 3 for i in T for j in T]+[3*R[i][j]for i in T for j in T]
  need +=[a-sum(x)for a,x in zip(glob,zip(*local))]+[0]*5+[2]*5+[5]*5
  for t in V:
   for G,tot in [(f,[-4*r[t]for r in f]),(S,[2+2*r[t]-2*b[t]for r,b in zip(S,B)]),(B,[3-3*r[t]-3*b[t]for r,b in zip(S,B)])]:need += [v-sum(a*A(t,k)for k,a in enumerate(row))for v,row in zip(tot,G)]
  cols={};cnt=[];minq=None
  for h,tag in enumerate(tags):
   y0=[1-9*int(u in tag)for u in V];y1=[-18+99*int(u in tag)for u in V]
   diag0=35*1764-dot(y0,mm([y0],I0)[0]);diag1=5880*(693**2*6//11)-dot(y1,mm([y1],I1)[0])
   b0=[dot(r,y0)for r in yi0];b1=[dot(r,y1)for r in yi1];count=0
   for status in product((0,1,-1,2),repeat=5):
    s=[t if abs(t)==1 else 0 for t in status];u=list(map(abs,s));w=[int(t==2)for t in status]
    if any((w[i]and t in X[i])or(s[i]and (t in W[i]or t in X[i]and signs(t)==s[i]))for t in tag for i in T):continue
    if any(s[i]*s[j]*M[i][j]<0 or (abs(M[i][j])==1 and any(s[a]*(u[b]+w[b])*sg[a][b]<0 for a,b in ((i,j),(j,i))))for i,j in pairs):continue
    cl=tuple({0:3,1:0,-1:1,2:2}[y]for y in status);key=h,cl
    if any(cl[i]<2 and key not in masks[i]for i in T):continue
    if not all(local15(i,tag,cl[i])for i in T):continue
    raw0=[35*63*t for t in s]+[35*63*(-4+9*x+18*b)for x,b in zip(u,w)];raw1=[5880*693*(198*x-18-66*b)for x,b in zip(u,w)]
    if not test0([x-y for x,y in zip(raw0,b0)],diag0)or not test1([x-y for x,y in zip(raw1,b1)],diag1):continue
    count+=1;data=vv(s,u,w);col=[int(h==j)for j in range(50)]+data+[x*(not tag)for x in data[:15]]+[x*(q in tag)for q in V for x in data[:15]]
    cols[key]=tuple(col)
   cnt.append(count)
  if min(cnt)==0:
   assert cert[0] in ('cell','price','pinned','pinnedglobal');audit['empty tag']+=wt;continue
  if cert==['keep']:
   assert code in ('aadbabbaaa','aadbabdaaa')
   assert sum(abs(v)==2 for v in z)== (1 if code=='aadbabbaaa' else 2)
   for v,(i,j)in zip(z,pairs):assert (v>0)==bool(X[i]&X[j])
   blue=[(i,j)for (i,j),v in zip(pairs,z)if abs(v)==2]
   assert len({k for e in blue for k in e})==2*len(blue)
   assert not F.inv(M7)[1]and any(F.inv([[M7[i][j]for i in range(6)if i!=q]for j in range(6)if j!=q])[1]for q in range(6))
   audit['retained labelled']+=wt
   print('necessary diagram only',wt,code,flush=True)
   continue
  terms,steps,bad=mincheck(need,cols,cert,tags,X,W,A)
  post.append((wt,code,len(cols),terms,steps,bad))
  print('integer certificate',wt,code,len(cols),terms,steps,bad,flush=True)
 print('PASS',len(packs),sum(C.values()),len(C),dict(audit),'priced classes/terms/columns/marked steps:',len(post),sum(q[3]for q in post),sum(q[2]for q in post),sum(q[4]for q in post))
 if angles=={1,2,3,4}:
  assert (sum(C.values()),len(C),len(post),sum(r[3]for r in post),sum(r[2]for r in post),sum(r[4]for r in post))==(1160,186,39,1017,19977,147)
  assert audit=={'finite':406,'physical':508,'remaining':246,'spectrum':19,'retained labelled':6}
def mincheck(need,cols,cert,tags,X,W,A):
 # On a fixed outside station distinguish a true neighbour from a distinct true nonneighbour.
 # There is no integrality heuristic: each marked impossibility is an integer linear separation.
 T=range(5);V=range(14);root=[[int(k>=7)if k in X[i]else 2 if k in W[i]else 3 for i in T]for k in V]
 caps=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9));alive=set(cols);terms=0;bad=0;steps=0
 def dot(ar,P):return sum(ar[i]*v for i,v in P)
 def check(rhs,rows,P):
  nonlocal terms,bad
  assert P is not None and len({i for i,v in P})==len(P) and all(isinstance(i,int) and isinstance(v,int) and 0<=i<len(rhs) and v for i,v in P)
  s=dot(rhs,P);assert s<0
  for row in rows:assert dot(row,P)>=0
  terms+=len(P);bad=min(s,bad)
 def nbrow(key):
  t,s=key;y=tags[t]
  return (1,)+tuple(int(i in y)for i in V)+tuple(int(v==h)for h in range(3)for v in s)
 def test(p,e):
  nonlocal steps
  ts,code=p.split(':');x=int(ts),tuple(map(int,code));assert x in alive;u=tags[x[0]];sx=x[1];steps+=1
  g=[14-len(u)]+[2-int(i in u)-sum(A(i,j)for j in u)for i in V]+[caps[sx[c]][h]-sum(root[i][c]==h for i in u)for h in range(3)for c in T]
  def rows():
   for y in alive:
    v=tags[y[0]];sy=y[1];cm=set(u)&set(v)
    if all(not(sx[c]==sy[c]<2 and any(root[i][c]!=1-sx[c]for i in cm))for c in T):yield cols[y]+(0,)*len(g)
    if len(cm)>1 or any(caps[sx[c]][sy[c]]==0 for c in T):continue
    if any(sx[c]<2 and sy[c]!=1-sx[c]and any(root[i][c]==sx[c]for i in v)or sy[c]<2 and sx[c]!=1-sy[c]and any(root[i][c]==sy[c]for i in u)for c in T):continue
    yield cols[y]+nbrow(y)
  check([a-b for a,b in zip(need,cols[x])]+g,rows(),e);alive.remove(x)
 if cert[0]=='price':
  check(need,cols.values(),cert[1])
 elif cert[0]in('pinned','pinnedglobal'):
  for x,q in cert[1]:test(x,q)
  if cert[0]=='pinnedglobal':check(need,(cols[k]for k in alive),cert[2])
  else:assert set(q[0]for q in alive)!=set(range(50))
 else:raise RuntimeError(cert[0])
 return terms,steps,bad
if __name__=='__main__':
 p=Path(__file__).resolve().parent.parent
 verify(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]),set(map(int,sys.argv[4:])) or {1,2,3,4})
