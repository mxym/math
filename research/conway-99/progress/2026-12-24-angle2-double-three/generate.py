from itertools import permutations, product
from collections import Counter
pt=lambda p,n:(p&n).bit_count()&1
p,n=1,1
# index common 0,1 then P1,N1,P2,N2 six per group
P=[a for a in range(1,8) if a!=p]; N=[b for b in range(1,8) if b!=n]
gn=lambda g:[2+g*6+j for j in range(6)]
def mkbase():
 A=[0]*26
 def edge(i,j):A[i]|=1<<j; A[j]|=1<<i
 for q in range(2):
  P0=dict(zip(P,gn(2*q)));P0[p]=0;N0=dict(zip(N,gn(2*q+1)));N0[n]=1
  for i,j in product(P0,N0):
   if pt(i,j):edge(P0[i],N0[j])
 return A
BASE=mkbase()
PP=[[j for j,a in enumerate(P)if not pt(a,n)], [j for j,b in enumerate(N)if not pt(p,b)]]
def roots(fix=True):
 # both passive labels fix using P,N stabilizer; if not fix enumerate all
 for I in ([(PP[0].index(PP[0][0]),0)] if False else ([(P.index(2),N.index(4),P.index(2),N.index(4))] if fix else product(PP[0],PP[1],PP[0],PP[1]))):
  if any(pt(P[I[k]],N[I[k+1]]) for k in (0,2)):continue
  groups=[gn(g)for g in range(4)]
  use=[[v for j,v in enumerate(group) if j!=i]for group,i in zip(groups,I)]
  fars=[[group[j]for j in PP[g%2] if j!=I[g]]for g,group in enumerate(groups)]
  for im in permutations(use[2]):
   for jm,fa,fb in product(permutations(use[3]),permutations(fars[3]),permutations(fars[2])):
    E=list(zip(use[0],im))+list(zip(use[1],jm))+list(zip(fars[0],fa))+list(zip(fars[1],fb))
    A=BASE[:]
    for i,j in E:A[i]|=1<<j;A[j]|=1<<i
    if any((A[i]&A[j]).bit_count()+(A[i]>>j&1)>2 for i in range(26)for j in range(i)):continue
    yield I,A
from functools import lru_cache
def lin(v,p):return sum(((v>>j)&1)*p[j] for j in []) if False else ( (p[0] if v&1 else 0)^(p[1] if v&2 else 0)^(p[2] if v&4 else 0))
def tt(m):
 t=[lin(j,m)for j in range(8)];return None if len(set(t))!=8 else (t,[next(u for u in range(8)if all(pt(u,t[v])==pt(n,v)for v in range(1,8)))for n in range(8)])
def syms():
 G=[]
 for m in product(range(1,8),repeat=3):
  z=tt(m)
  if not z:continue
  s,t=z
  if s[1]==1 and t[1]==1 and s[2]==2 and t[4]==4:G.append((s,t))
 def T(c1,c2,ex):
  mp=list(range(26))
  for leg,(sp,sn)in enumerate((c1,c2)):
   j=1-leg if ex else leg
   for i,k in enumerate(P):mp[gn(2*leg)[i]]=gn(2*j)[P.index(sp[k])]
   for i,k in enumerate(N):mp[gn(2*leg+1)[i]]=gn(2*j+1)[N.index(sn[k])]
  return tuple(mp)
 G0=[T(a,b,q)for a,b,q in product(G,G,range(2))]
 # sign-swap row-label swap coordinate bits 1<->2; fixes before blind? P[2]=4; N[2]=4 yes
 tr=lambda i: ((i&1)|((i&2)<<1)|((i&4)>>1))
 h=list(range(26));h[:2]=[1,0]
 for leg in range(2):
  for i,k in enumerate(P):h[gn(2*leg)[i]]=gn(2*leg+1)[N.index(tr(k))]
  for i,k in enumerate(N):h[gn(2*leg+1)[i]]=gn(2*leg)[P.index(tr(k))]
 return sorted(set(G0+[tuple(h[t] for t in w)for w in G0]))
def vtx(s):
 while s:
  y=s&-s;yield y.bit_length()-1;s-=y
def corecanon():
 G=syms(); seen=set();R=[]
 def key(A):return tuple((A[x]>>14) for x in range(2,14))
 def act(k,mp):
  if mp[2]<14:la=[((i,14+j) if mp[i]<14 else (14+j,i)) for i,r in enumerate(k,2)for j in vtx(r)]
  z=[0]*12
  for i,r in enumerate(k,2):
   for j in vtx(r):
    a,b=sorted((mp[i],mp[14+j]));z[a-2]|=1<<(b-14)
  return tuple(z)
 for _,A in roots():
  k=key(A)
  if k in seen:continue
  orb={act(k,g)for g in G};seen|=orb
  
  R.append((k,A,len(orb)))
 return R
def choices(A,p):
 # p-only, excluding 2 double p/n. each word is p and one private near/far on opposite shores. Upper bounds for core codegrees are exact
 gs=(1-p,3-p);g1,g2=[gn(g)for g in gs]
 def cnt(u):return 2-(A[p]>>u&1)-(A[p]&A[u]).bit_count()
 l1=[u for u in g1 for _ in range(cnt(u))];l2=[u for u in g2 for _ in range(cnt(u))]
 assert(len(l1)==len(l2)==6)
 ret=[]
 for ws in set(tuple(sorted((1<<p|1<<u|1<<v for u,v in zip(l1,pp)))) for pp in permutations(l2)):
  if any(any((A[i]&w).bit_count()+(w>>i&1)>2 for i in range(26))for w in ws):continue
  if any((u&v).bit_count()>2 for i,u in enumerate(ws)for v in ws[:i]):continue
  if any(sum(bool(w>>i&1 and w>>j&1)for w in ws)>2-(A[i]&A[j]).bit_count()-(A[i]>>j&1) for i in g1 for j in g2):continue
  ret.append(ws)
 return ret

def pairtype(A):
 near=lambda q,g: [i for i in gn(g)if A[q]>>i&1]
 c=lambda q,g:sum((A[i]>>j)&1 for i in near(q,g)for j in near(q,g+2))
 return tuple(sorted((c(0,1),c(1,0))))
from functools import lru_cache
from itertools import combinations
def nearcores(A,sb,sc,counts=False):
 rows=A[:]+[3]+list(sb)+list(sc)
 for k in range(26,39):
  for v in vtx(rows[k]):rows[v]|=1<<k
 def can(B,i,j):
  if (B[i]&B[j]).bit_count()>1:return False
  for v in vtx(B[i]):
   if ((B[v]>>j)&1)+(B[v]&B[j]).bit_count()>=2:return False
  for v in vtx(B[j]):
   if ((B[v]>>i)&1)+(B[v]&B[i]).bit_count()>=2:return False
  return True
 def put(B,i,j):B[i]^=1<<j;B[j]^=1<<i
 if any((a&row).bit_count()+((a>>j)&1)>2 for i,a in enumerate(rows)for j,row in enumerate(rows[:i])):return
 left=[[],[]]
 for q,u0 in enumerate((27,33)):
  for u in range(u0,u0+6):
   nd=(rows[u]&rows[q]).bit_count()
   if nd==0:left[q].append(u)
   elif nd!=1:return
 def inner(B,ls):
  if not ls:yield None;return
  i=ls[0]
  for k in range(1,len(ls)):
   j=ls[k]
   if can(B,i,j):
    put(B,i,j);yield from inner(B,ls[1:k]+ls[k+1:]);put(B,i,j)
 def cx(B,ls,rs):
  if not ls:yield tuple(B);return
  i=ls[0]
  for j in rs:
   if can(B,i,j):
    put(B,i,j);yield from cx(B,ls[1:],[a for a in rs if a!=j]);put(B,i,j)
 for _ in inner(rows,left[0]):
  for _ in inner(rows,left[1]):
   yield from cx(rows,list(range(27,33)),list(range(33,39)))

def words39(A):
 def ids(i):return list(vtx(i))
 XX=[j for j in range(2,39)if (A[0]>>j)&1 and j!=26];YY=[j for j in range(2,39)if (A[1]>>j)&1 and j!=26]
 oldR=[j for j in range(2,26)if j not in XX+YY];ta={}
 for k in range(2):
  for sg in (0,1):ta[k,sg]=sum(1<<i for i in gn(2*k+sg)if i in oldR)
 FS=[sum(1<<i for i in range(14)),3+sum(1<<i for i in range(14,26))]
 neg=(2+sum(1<<i for i in (gn(1)+gn(3))));pos=(1+sum(1<<i for i in(gn(0)+gn(2))))
 W=[sum(1<<i for i in range(39)if not FS[k]>>i&1 and not FS[k]&A[i]) for k in range(2)]
 H=[[0 if i==j else 2-((A[i]&A[j]).bit_count())-(A[i]>>j&1)for j in range(39)]for i in range(39)]
 allowed=[sum(1<<j for j in range(39)if H[i][j]>0)for i in range(39)]
 def good(b):
  s=b
  while s:
   o=s&-s;s-=o;i=o.bit_length()-1
   if s&~allowed[i]:return False
  return True
 def signed(b,k):
  pp=(b&FS[k]&pos).bit_count();nn=(b&FS[k]&neg).bit_count()
  if max(pp,nn)>1:return []
  p=[0] if pp else [1<<i for i in ids(ta[k,0])];n=[0] if nn else [1<<i for i in ids(ta[k,1])]
  return [(x|y,False)for x in p for y in n if good(x|y|b)]+([(0,True)]if not pp and not nn and not b&W[k] else [])
 rows=[]
 for t in (1,):
  for xs in combinations(XX,t):
   x=sum(1<<i for i in xs)+(1<<26 if t==1 else 0)
   if not good(x):continue
   for ys in combinations(YY,t):
    b=x|sum(1<<i for i in ys)
    if not good(b):continue
    for (a,c),(d,e) in product(signed(b,0),signed(b,1)):
     w=b|a|d
     if (c and w&W[0])or(e and w&W[1])or not good(w):continue
     if any((av&w).bit_count()+(w>>i&1)>2 for i,av in enumerate(A)):continue
     rows.append((w,c,e))
 return rows,H,W

import sys,json
L=corecanon();assert len(L)==577 and sum(k for _,_,k in L)==7788;bm,lo,hi=map(int,sys.argv[1:4]);types=[i for i,(_,a,k)in enumerate(L)if pairtype(a)==(3,3)]
assert types==[0,4,9,14,183,188,191,546,547,550,573,575]
expected=dict(zip(types,[263,676,784,418,676,784,263,402,382,1312,434,458]))
for a in types:
 if bm!=-1 and a!=bm:continue
 b0=L[a][1]
 def app(w,h):return sum(1<<h[k]for k in vtx(w))
 aaa=choices(b0,0);bbb=choices(b0,1);assert len(aaa)==len(bbb)==1;aa=aaa[0];bb=bbb[0];sigs=[3]+list(aa)+list(bb);sg=dict(zip(sigs,range(26,39)))
 assert len(sg)==13
 Hext=[]
 for h in syms():
  if all(b0[h[k]]==app(w,h)for k,w in enumerate(b0)):
   Hext.append(h+tuple(sg[app(w,h)]for w in sigs))
 def xkey(B,h):return tuple(sorted((min(h[i],h[j]),max(h[i],h[j])) for i in range(27,39)for j in vtx(B[i]>>27)for j in [j+27] if i<j))
 seen=set();boardn=0;orbn=0
 for ix,B in enumerate(nearcores(b0,aa,bb)):
  k=xkey(B,tuple(range(39))); # physical key captures all elastic edges
  boardn+=1
  if k in seen:continue
  orb={xkey(B,h)for h in Hext};assert not (orb&seen);seen|=orb;ordx=orbn;orbn+=1
  if ordx<lo or ordx>=hi:continue
  R,H,W=words39(B);xx=[i for i in range(39)if (B[0]>>i)&1 and i not in (1,26)];yy=[i for i in range(39)if (B[1]>>i)&1 and i not in (0,26)]
  wx=[(list(vtx(w)),u+2*v) for w,u,v in R]
  print(json.dumps([a,ix,[list(vtx(w))for w in B],xx,yy,wx,len(orb),ordx],separators=(',',':')),flush=True)
 assert boardn==len(seen)==1312 and orbn==expected[a]
 print('GROUP',a,len(Hext),'rep',orbn,'physical',boardn,file=sys.stderr,flush=True)
