"""Finite exhaustive placement after necessary tests on three actual 018 fields."""
from itertools import combinations,product,permutations
from functools import lru_cache
from collections import Counter,defaultdict
G=((22,-6,-6,-6,-6,-6,-6),(-6,22,6,6,6,-6,-6),(-6,6,22,6,-6,6,-6),(-6,6,6,22,-6,-6,6),(-6,6,-6,-6,22,6,6),(-6,-6,6,-6,6,22,6),(-6,-6,-6,6,6,6,22))
K=[[25 if a==b else G[a][b]//2 for b in range(7)]for a in range(7)]
def inv(m):
 n=len(m);a=[[x%7 for x in row]+[int(i==j)for j in range(n)]for i,row in enumerate(m)]
 for j in range(n):
  i=next((r for r in range(j,n)if a[r][j]),None)
  if i is None:return
  a[j],a[i]=a[i],a[j];f=pow(a[j][j],-1,7);a[j]=[z*f%7 for z in a[j]]
  for i in range(n):
   if i!=j:
    d=a[i][j];a[i]=[(x-d*y)%7 for x,y in zip(a[i],a[j])]
 return [v[n:]for v in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
P=next(I for I in combinations(range(7),5)if inv([[K[i][j]for j in I]for i in I]))
MI=inv([[K[i][j]for j in P]for i in P]); dual=[[K[i][j]%7 for j in P]for i in range(7)]
# tabulate all 16807 vectors of the old nondegenerate five-space by literal dot-products.
by=defaultdict(list)
for x in product(range(7),repeat=5):
 l=tuple(dot(u,x) for u in dual);v=dot(x,[l[i]for i in P])
 by[v].append((l,x))

SG=lambda v:1 if v>0 else -1
def inside(i,e,j,f):return (18 if e==f else -7) if i==j else (22+e*f*G[i][j])//4
@lru_cache(None)
def ok3(x,y,z):
 return all(54+2*(e*x+h*y+e*h*z) not in (24, 26)for e,h in product((1,-1),repeat=2))
@lru_cache(None)
def check(a,b,c,d,beta,j):
 # q'=u_a - t u_b; Q=v_c-t2 v_d; beta*(u_a+t u_b)=v_c+t2 v_d.
 I=[i for i in range(7)if i not in (a,b)]
 t=SG(K[a][b]);tt=SG(K[c][d]);p=K[c][j]-tt*K[d][j];h=beta*(K[c][j]+tt*K[d][j])
 # l_i=2u_i.v_j; h=2l_a, l_b=t l_a, p=2Q.v_j.
 # identify four signed common parent vectors in OLD / NEW labels
 parents={}
 for r,k in product((c,d),(1,-1)):
  f=k if r==c else -k*tt; sh=beta*(k if r==c else k*tt)
  aa=(1+sh)//2;bb=(-1+sh)//2*t
  parents[(a,aa*f) if aa else (b,bb*f)]=(r,k,f)
 assert len(parents)==4
 accept={}
 for i in I:
  B=K[i][a]-t*K[i][b];rs=set()
  for T in range(-28,29):
   for e,z in product((1,-1),repeat=2):
    n=z*p+e*B+e*z*T
    if n%4 or abs(n//4)not in (0,1,2,3,4,7):break
    v=n//4
    if not all(ok3(inside(o,k,i,e),f*inside(r,y,j,z),v) for (o,k),(r,y,f)in parents.items()):break
   else:rs.add(T*4%7) # = T/2 mod7
  accept[i]=rs
 x0=p*pow(44,-1,7)%7
 return p%7,tuple((l,x)for l,x in by[(25-p*x0)%7]if (2*l[a]-h)%7==0 and (l[b]-t*l[a])%7==0 and all(l[i]in accept[i] for i in I))
def run():
 counts=Counter();cnt=Counter();win=[]
 for a,b in combinations(range(7),2):
  for c,d in combinations(range(7),2):
   for beta in (-1,1):
    J=[j for j in range(7)if j not in(c,d)]
    B={j:check(a,b,c,d,beta,j) for j in J}
    k=sum(not rows for p,rows in B.values());counts[k]+=1
    if k:continue
    def ext(Z,l):
     if l==5:return 1
     j=J[l];p,B0=B[j];res=0
     for s,x in B0:
      if all((dot(x,[v[i]for i in P])+p*q*pow(44,-1,7)-K[j][y])%7==0 for y,v,q in Z):
       res+=ext(Z+[(j,s,p)],l+1)
     return res
    n=ext([],0);cnt[n]+=1
    if n:win.append((a,b,c,d,beta,n))
 assert counts=={0:504,1:54,2:108,3:216} and cnt=={0:504} and not win
 print('PASS 882 marked pair/sign choices, empty-singleton histogram',sorted(counts.items()),'; all 504 five-row extensions zero',flush=True);return win
if __name__=='__main__':run()
