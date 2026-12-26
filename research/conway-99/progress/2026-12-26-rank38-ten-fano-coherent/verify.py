"""Conway-99: exact signed marking inventory, Python standard library."""
from fractions import Fraction as F
from itertools import product
from math import lcm
import base64,zlib,json
WORDS=["aaaaaaaaaaaaaabaaacccaacaccaacaaccaacaaaccaaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaacacacaacaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaaacaaca","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaacaacac","aaaaaaaaaaaaaccaacacaacaacaacaaacaaaccccaaaaa"]
def inv(m):
 n=len(m); a=[[F(v) for v in row]+[F(j==i) for j in range(n)]for i,row in enumerate(m)]
 for i in range(n):
  k=next(j for j in range(i,n)if a[j][i]);a[i],a[k]=a[k],a[i]
  t=a[i][i];a[i]=[z/t for z in a[i]]
  for j in range(n):
   if i!=j and a[j][i]:
    v=a[j][i];a[j]=[x-v*y for x,y in zip(a[j],a[i])]
 return [r[n:] for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(M,x):return [dot(r,x)for r in M]


W=WORDS[0];n=10;idx=range(n);E=[(i,j)for i in idx for j in range(i)];h=[[7*(i==j)for j in idx]for i in idx]
for j,(i,k)in enumerate(E):h[i][k]=h[k][i]={'a':1,'b':-1,'c':2,'d':-2}[W[j]]
B=inv([[2*v for v in rr]for rr in h]);C=inv([[35 if i==j else -1 if abs(h[i][j])==1 else -10 for j in idx]for i in idx])
d=lcm(9,*(x.denominator for rr in B for x in rr),*(126*x.denominator for rr in C for x in rr))
B=[[int(e*d)for e in row]for row in B];C=[[int(e*d/126)for e in row]for row in C]
tar=[99]+[14]*n+[15]*n+sum(([2*abs(h[i][j])]+[2 if abs(h[i][j])==1 else 0]*3 for i,j in E),[])+[7]*n+sum(([abs(h[i][j]),int(abs(h[i][j])==1),int(abs(h[i][j])==1)] for i,j in E),[])
pr=[0]*len(tar)
for j,q in json.loads(zlib.decompress(base64.b64decode('eJw9VNmxxDAIayg7Y8AH1LLz+m/jOUjan4jDBiMg3+949t/zXY/f7+7veT4v5POJCwXNBlQzohODOInr+bwBbRNvtPViEgvogzgfeyEbwgG7YQ4AjswDyOfNs6y15dAWtA2tWtujtR3QJjRE2YhyEOUgykGUgyjnvny+mGDgkIkEY4mwOZuzRNjM1gphy6FNUFGkpkhNkZpK6kXKxpBgJG24LCFhSkBmG0hthtxmTl0Hf535tcbAk91e9FE3VGyudK50rii+dEZR/EhICdUMWaB/Fob4t7t9NRbtm3ZdDDEwxcAEyzZBs3EIbLLayXGypRt3MCioiBU6oyKWqFgqYh08eWEOjSNkd4b6ydvg32SVQ2V3quBXoC02torijNnhVU6ZHVZ/mCrZhVQXUgWkupAqINWFVN5U3lTeZBeKXSh2odiFCvpJbS3ipp+UFCm54+m9uKDEx9Imbwk46YaMfvlu+6W7USS5SPJLEjxsvJ8hweA5LgNJ8DQJciVe7OLAxYFfDtpTClu6fFnAo9/t7Ndq/ULrF3e1VmPKoCO3wvaYyeASOGxhW8JBgnDFdd26izEbdTtCwqRnybAl8K8R77J03MlfaUyTxSXoNXO9lr9/Jexf+g=='))):pr[j]=q
assert dot(pr,tar)==-4
cnt=0;lowest=None
for u in product(range(3),repeat=10):
 S=[i for i in idx if u[i]==1];Z=[i for i in idx if u[i]==2]
 if any(abs(h[i][j])==2 and ((u[i]==2 and u[j])or(u[j]==2 and u[i])) for i,j in E):continue
 v=[(1 if h[S[0]][i]>0 else -1)if i in S else 0 for i in idx]
 if any(v[i]*v[j]*h[i][j]<0 for i,j in E):continue
 t=[-4+9*int(i in S)+18*int(i in Z) for i in idx]
 if dot(v,mv(B,v))+dot(t,mv(C,t))>4*d//9:continue
 for sign in ((-1,1)if S else (1,)):
  pp=[i for i in S if sign*v[i]>0]
  col=[1]+[int(i in S)for i in idx]+[int(i in Z)for i in idx]+sum(([int(i in S and j in S),int(i in Z and j in S),int(i in S and j in Z),int(i in Z and j in Z)]for i,j in E),[])+[int(i in pp)for i in idx]+sum(([int(i in pp and j in S),int(i in Z and j in pp),int(i in pp and j in Z)]for i,j in E),[])
  val=dot(col,pr);assert val>=0;cnt+=1;lowest=val if lowest is None else min(val,lowest)
assert cnt==2912 and lowest==0
print('PASS 2912 full signed station columns, min=0, required total=-4. Any ten-Fano system is coherent.')
