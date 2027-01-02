from itertools import combinations
from functools import lru_cache
from collections import Counter
def bit(i):return 1<<i
def el(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
P=list(range(1,8));a=[]
for i,j in combinations(P,2):
 pos=(bit(i-1)|bit(j-1));nl=[x for x in P if (i&x).bit_count()%2 and (j&x).bit_count()%2];neg=sum(bit(6+y)for y in nl);bo=[x for x in P if all((x&y).bit_count()%2==0 for y in nl)];bn=[x for x in P if all((x&y).bit_count()%2==0 for y in (i,j))];assert len(bo)==len(bn)==1
 a.append((pos,neg,bit(bo[0]-1)|bit(6+bn[0])))
# local signed support and blind counts cannot exceed whole graph totals. For red, try signs of the shared point.
def ok(i,j,x):
 p,n,b=a[i];q,m,c=a[j]
 if x==4:return i==j
 if i==j:return False
 if bool((p|n)&(q|m))!=(x>0):return False
 if x<0:q,m=m,q
 if (p&m)|(n&q):return False
 if abs(x)==2:return all((y&z).bit_count()<=1 for y,z in [(p,q),(n,m),(p,c),(n,c),(q,b),(m,b)]) and (b&c).bit_count()<=2
 for pp,nn,qq,mm in [(p,n,q,m),(n,p,m,q)]:
  if (pp&qq).bit_count()<=1 and not((nn&mm)|(nn&c)|(mm&b)):return True
 return False
tab={(x,i):sum(bit(j)for j in range(21)if ok(i,j,x))for x in (-2,-1,1,2,4)for i in range(21)}
D=lambda i,j:((i//7-j//7)**2+(i%7-j%7)**2)%7
angle=(0,-4,-1,2,-2,1,4)
def test(pts):
 n=len(pts);l=[[angle[D(i,j)]for j in pts]for i in pts]
 def recur(rem,c):
  if not rem:return True
  dd=min(rem,key=lambda v:c[v].bit_count());rem=rem-{dd}
  for h in el(c[dd]):
   v=c.copy()
   for j in rem:v[j]&=tab[l[j][dd],h]
   if all(v[j] for j in rem)and recur(rem,v):return True
  return False
 return recur(set(range(n)),[int(2**21-1)if i else 1 for i in range(n)])
# distance group fixing 0: linear complex maps z->a*z or a*conj(z), Norm(a)=1. translations allow a chosen point of any non-empty subset at origin.
sym=[]
for a0 in range(7):
 for b0 in range(7):
  if (a0*a0+b0*b0)%7!=1:continue
  for d in [1,-1]:
   sym.append([((a0*(i//7)-d*b0*(i%7))%7)*7+(b0*(i//7)+d*a0*(i%7))%7 for i in range(49)])
inv=lambda i,j:((i//7-j//7)%7)*7+(i%7-j%7)%7
def key(p):return min(tuple(sorted(g[inv(v,o)]for v in p))for o in p for g in sym)

def charts():
 S=[(0,)];sz=[]
 for k in range(2,7):
  T=set()
  for p in S:
   for q in range(1,49):
    if q in p or any(D(q,i) in (1,6)for i in p):continue
    T.add(key(p+(q,)))
  S=[v for v in sorted(T)if test(list(v))];sz.append((len(T),len(S)))
  if k==5:five=S.copy()
 assert sz==[(4,4),(12,12),(29,22),(24,11),(3,0)]
 return five
def md(x,y):return (x[0]*y[1]+x[1]*y[0]+x[2]*y[2]+x[3]*y[3])%7
def check():
 from itertools import product
 from pathlib import Path
 import json
 five=charts();cert=json.loads(Path(__file__).with_name('prices.json').read_text())
 assert list(map(list,five))==[p for p,t in cert]
 e=(1,0,0,0);v=[e]+[(-(i*i+j*j)%7,4,i,j)for i,j in product(range(7),repeat=2)]
 W=[tuple(q*k%7 for q in x)for x in v for k in (1,2,3)]
 assert len(set(W))==150 and all(md(w,w)==0 for w in W)
 n=len(W);A=[[int(md(x,y)in(3,4))for y in W]for x in W]
 G=[[int(i//3==j//3)for j in range(n)]for i in range(n)]
 for i in range(n):
  bits=sum(x<<k for k,x in enumerate(A[i]))
  for j in range(n):
   b2=sum(x<<k for k,x in enumerate(A[j]))
   assert (bits&b2).bit_count()==(49 if i==j else 0)+16*(1-G[i][j])
   assert sum(A[i][3*(j//3):3*(j//3)+3])==1-G[i][j]
 T=[[A[i][j]+7*(i==j)-2*G[i][j]for j in range(n)]for i in range(n)]
 nodes=leaves=terms=0
 for arms,proof in cert:
  on={0}|{3*(j+1)for j in arms};off={i for i in range(n)if i%3==0 and i not in on}|{j for i in on for j in range(i,i+3)if i!=j}
  xs=[i for i in range(n)if i not in off and i not in on];ns=len(xs)
  Z=[[row[j]for j in xs]for row in T];b=[10-sum(row[i]for i in on)for row in T]
  AA=Z+[[-x for x in row]for row in Z];bb=b+[-x for x in b]
  for i in range(50):AA.append([int(j//3==i)for j in xs]);bb.append(1)
  for i in on:
   for a0,j in enumerate(xs):
    if not A[i][j]:continue
    for a2,k in enumerate(xs[:a0]):
     if A[i][k]and A[j][k]:
      p=[0]*ns;p[a0]=p[a2]=1;AA.append(p);bb.append(1)
  def verify(fix,tree):
   nonlocal nodes,leaves,terms
   nodes+=1
   if len(tree)==3 and isinstance(tree[0],int):
    j,l,r=tree;assert 0<=j<ns and j not in fix
    verify(fix|{j:0},l);verify(fix|{j:1},r);return
   leaves+=1;terms+=len(tree);c=[0]*ns;y=0
   for h,k in tree:
    assert 0<=h<len(bb)and type(k)is int and k>0;y+=k*bb[h]
    for j,s in enumerate(AA[h]):c[j]+=s*k
   assert sum(x*fix[j]if j in fix else min(0,x)for j,x in enumerate(c))>y
  verify({},proof)
 print('PASS from 150 residues, 4/12/22/11/0 stars;',len(five),'cases;',nodes,leaves,terms)
if __name__=='__main__':check()
