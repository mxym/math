import itertools,collections,sys
from functools import lru_cache
from itertools import product,permutations,combinations
P=list(permutations(range(3)))
def mat(t):
 cs=tuple([P[0]]*3+[P[0],P[t[0]],P[t[1]]]+[P[0],P[t[2]],P[t[3]]])
 U=list(product(range(3),repeat=3))
 def adj(x,y):
  s,r,u=x;z,q,v=y
  return x!=y and ((s==z and (r==q or cs[3*s+r][u]==cs[3*z+q][v]))or (s!=z and r==q and u==v))
 N=[sum(1<<j for j,y in enumerate(U)if adj(x,y))for x in U]; R=[[int(j!=i)*(2-(N[i]>>j&1)-(N[i]&N[j]).bit_count())for j in range(27)]for i in range(27)]
 if min(map(min,R))<0:return
 I={x:i for i,x in enumerate(U)}
 C=[]
 for rs in P:
  for ns in product(range(3),repeat=3):
   cs0=tuple(I[s,r,u]for s,(r,u)in enumerate(zip(rs,ns)))
   if all(R[i][j]>0 for i,j in combinations(cs0,2)):C.append(cs0)
 return N,R,C
mul=lambda a,b:tuple(a[i]for i in b)
inv=lambda a:tuple(a.index(i)for i in range(3))
def orb(t):
 c=[[P[0]]*3,[P[0],P[t[0]],P[t[1]]],[P[0],P[t[2]],P[t[3]]]]
 ret=set()
 for sr in P:
  for rr in P:
   for perm in P:
    v=[]
    for s in sr[1:]:
     for r in rr[1:]:
      q=mul(inv(c[s][rr[0]]),mul(c[s][r],mul(inv(c[sr[0]][r]),c[sr[0]][rr[0]])))
      v.append(P.index(mul(perm,mul(q,inv(perm)))))
    ret.add(tuple(v))
 return ret
def solve(t):
 N,R,C=mat(t)
 f={}
 for rs in P:
  cell=[[9*s+3*r+t for t in range(3)]for s,r in enumerate(rs)]
  L=[[q for q in C if q[0]==i and q[1]==j and all((N[y]&sum(1<<v for v in q)).bit_count()<=2-int(y in q)for y in range(27))]for i in cell[0] for j in cell[1]]
  needs=[R[i][j]for i in cell[0] for j in cell[1]]
  D={(i,k):R[i][k]for i in cell[0]+cell[1]for k in cell[2]}
  result=[]
  def rec(ii,ls):
   if ii==9:
    if all(x==0 for x in D.values()):result.append(tuple(ls))
    return
   for u in combinations(L[ii],needs[ii]):
    for i,j,k in u:D[i,k]-=1;D[j,k]-=1
    if all(x>=0 for x in D.values()):rec(ii+1,ls+list(u))
    for i,j,k in u:D[i,k]+=1;D[j,k]+=1
  rec(0,[])
  f[rs]=result
 return f


def stab(t):
 c=[[P[0]]*3,[P[0],P[t[0]],P[t[1]]],[P[0],P[t[2]],P[t[3]]]]
 ans=[]
 for sr in P:
  for rr in P:
   for perm in P:
    v=[]
    for s in sr[1:]:
     for r in rr[1:]:
      q=mul(inv(c[s][rr[0]]),mul(c[s][r],mul(inv(c[sr[0]][r]),c[sr[0]][rr[0]])))
      v.append(P.index(mul(perm,mul(q,inv(perm)))))
    if tuple(v)!=t:continue
    a=[9*sr.index(s)+3*rr.index(r)+mul(perm,mul(inv(c[sr[0]][rr[0]]),c[sr[0]][r]))[u]for s,r,u in product(range(3),repeat=3)]
    ans.append((a,sr))
 return ans
def items(t):
 B={tuple(sorted(sum(S,())))for S in product(*solve(t).values())}
 M={(a,r)for a in B for r in range(3)};st=stab(t);out=[]
 while M:
  a,r=min(M);o={(tuple(sorted(tuple(sorted(mp[x]for x in q))for q in a)),sr.index(r))for mp,sr in st}
  assert o<=M;M-=o;out.append((a,r,len(o)))
 return out
def rotate(t,B,root):
 sr=[root]+[s for s in range(3)if s!=root]
 c=[[P[0]]*3,[P[0],P[t[0]],P[t[1]]],[P[0],P[t[2]],P[t[3]]]]
 v=tuple(P.index(mul(c[s][r],inv(c[root][r])))for s in sr[1:]for r in (1,2))
 mp=[9*sr.index(s)+3*r+c[root][r][u]for s,r,u in product(range(3),repeat=3)]
 return v,tuple(sorted(tuple(sorted(mp[x]for x in q))for q in B))

def mb(x):return sum(1<<i for i in x)
def sets(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
@lru_cache(None)
def corecalc(t):return mat(t)[0]

def check(t,B,r,L):
 B=tuple(map(tuple,B)); N=corecalc(tuple(t));u=tuple(sorted(L[0],key=lambda x:B[x][0]));v=tuple(sorted(L[1],key=lambda x:B[x][0]))
 ix=u+v
 if len(set(ix))!=12:return 'overlap',0
 U=[mb(q)for q in B];h=[row for row in N]+[0]*12
 for j,x in enumerate(ix):
  z=27+j;h[z]=U[x]
  for y in B[x]:h[y]|=1<<z
 for i,x in enumerate(ix):
  ci=B[x][0]//3;si=i//6;ti=B[x][0]%3
  for j,w in enumerate(ix):
   cj=B[w][0]//3;sj=j//6;tj=B[w][0]%3
   if i!=j and ((ci==cj and (si==sj or ti==tj))or(si==sj and B[x][si+1]==B[w][sj+1])):h[27+i]|=1<<(27+j)
 R={(i,j):2-(h[i]>>j&1)-(h[i]&h[j]).bit_count()for i,j in combinations(range(39),2)}
 if min(R.values())<0:return 'inner',0
 grids=[]
 for s in range(2):grids.append((7<<(9*(s+1)+3*r))|(((1<<6)-1)<<(27+6*s)))
 for c in range(3):
  if c==r:continue
  grids.append((7<<(3*c))|mb(27+i for i,x in enumerate(ix)if B[x][0]//3==c))
 O=[z for z in range(72)if z not in ix];dom=[]
 for x in O:
  A=U[x];tmp=[]
  for k in (1,2):
   for Z in combinations(range(27,39),k):
    S=A|mb(Z)
    if any((S&g).bit_count()!=1 for g in grids):continue
    if any(not R[i,j] for i,j in combinations(sets(S),2)):continue
    if any((h[y]&S).bit_count()>2-(S>>y&1)for y in range(39)):continue
    tmp.append(S)
  if not tmp:return 'nosite',0
  dom.append(tmp)
 rows=list(R);rr=[R[p]for p in rows]
 sig=[[mb(i for i,(u,v)in enumerate(rows)if S>>u&1 and S>>v&1)for S in row]for row in dom]
 loc=[{i:mb(j for j,a in enumerate(x)if a>>i&1) for i in range(len(rows))if any(a>>i&1 for a in x)}for x in sig]
 A=[[(k,cc[i])for k,cc in enumerate(loc)if i in cc]for i in range(len(rows))]
 nodes=0
 def dfs(d):
  nonlocal nodes;nodes+=1
  while True:
   ch=False
   for a,z in zip(A,rr):
    optional=[];fixed=0
    for k,m in a:
     x=d[k]&m
     if x:
      if x==d[k]:fixed+=1
      else:optional.append((k,x))
    if fixed>z or fixed+len(optional)<z:return False
    if not optional:continue
    if fixed==z:
     for k,x in optional:d[k]^=x
     ch=True
    elif fixed+len(optional)==z:
     for k,x in optional:d[k]=x
     ch=True
   if not ch:break
  n,k=min(((x.bit_count(),k)for k,x in enumerate(d)if x.bit_count()>1),default=(1,-1))
  if k<0:return True
  for j in sets(d[k]):
   e=d.copy();e[k]=1<<j
   if dfs(e):return True
  return False
 ans=dfs([(1<<len(row))-1 for row in dom]);return ('surv'if ans else 'nofit'),nodes

def run():
 from pathlib import Path
 from tempfile import TemporaryDirectory
 from subprocess import run as go
 from collections import defaultdict,Counter
 from concurrent.futures import ThreadPoolExecutor
 src=Path(__file__).resolve().parent;D=[]
 mother=[(0,1,2,4),(0,1,3,4),(0,3,1,2),(1,2,2,1),(1,2,4,5),(3,4,4,3)]
 counts=[]
 for t in mother:
  I=items(t);counts.append((len(I),sum(z[2]for z in I)))
  for B,r,sz in I:
   v,Bnew=rotate(t,B,r);D.append((v,Bnew))
 assert counts==[(7,12),(63,108),(57,108),(270,972),(28,168),(13,192)]
 print("ROOTED representatives",counts,"total",len(D),flush=True)
 with TemporaryDirectory()as tmp:
  tmp=Path(tmp);exe=tmp/'solver'
  go(['c++','-O3','-std=c++17',str(src/'search.cpp'),'-o',str(exe)],check=True)
  files=[]
  for k in range(4):
   file=tmp/str(k);files.append(file)
   with file.open('w')as o:
    for i in range(k,len(D),4):
     t,B=D[i];o.write(str(i)+' '+' '.join(map(str,corecalc(t)))+'\n')
     for q in B:o.write(' '.join(map(str,q))+'\n')
  common=defaultdict(lambda:[[],[]])
  for phase in ('disjoint','shared'):
   def one(f):return go([str(exe),str(f),phase],capture_output=True,text=True,check=True).stdout
   with ThreadPoolExecutor(4)as pool:outputs=list(pool.map(one,files))
   seen=set();tot=[0]*6;hits=0
   for outp in outputs:
    for line in outp.splitlines():
     a=line.split()
     if a[0]=='BEGIN':id=int(a[1]);continue
     if a[0]=='DONE':
      assert id==int(a[1]) and id not in seen;seen.add(id)
      for j,y in enumerate([*a[2:7],a[8]]):tot[j]+=int(y)
     elif a[0]=='GRID':
      assert phase=='shared' and a[-2:]==['ROWOK','2']
      common[id,int(a[2])][int(a[1])-1].append(tuple(map(int,a[3:9])));hits+=1
     else:raise AssertionError(line)
   assert seen==set(range(len(D)))
   if phase=='disjoint':assert tot==[294713,857225,1735,0,0,2493904] and hits==0
   else:assert tot==[37151,32070,4939,142,0,1104816] and hits==142
   print(phase,tot,flush=True)
  H=Counter()
  for (id,r),sides in common.items():
   for L in product(*sides):
    z,n=check(*D[id],r,L)
    assert n==(0 if z=='inner'else 1);H[z]+=1
  assert H=={'inner':4,'nofit':19}
 print("paired shared completions:",dict(H))
 for G in (126,):
  for u in range(232):
   for v in range((231-u)//2+1):
    for w in range((231-u-2*v)//3+1):
     n=u+2*v+3*w;D=924+2*n-6*G
     assert 3*D<594-6*n or D<41*u+61*v+84*w
 print("PASS: no second balanced triple, G <= 125.")
if __name__=='__main__':run()
