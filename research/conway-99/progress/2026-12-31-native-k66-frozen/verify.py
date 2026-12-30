from itertools import product
from collections import Counter
from math import gcd
from pathlib import Path
import runpy
def psd(X):
 while X:
  r=len(X);p=X[0][0]
  if p<0:return False
  if p==0:
   if any(X[0]):return False
   X=[row[1:]for row in X[1:]]
  else:
   Y=[[p*X[i][j]-X[i][0]*X[j][0]for j in range(1,r)]for i in range(1,r)]
   g=gcd(*(z for row in Y for z in row)) if Y else 1
   X=Y if g<=1 else [[z//g for z in row]for row in Y]
 return True
I=list(range(1,12))
def s(i):return (i%4)//2
def schur(Q):
 T=[sum(n for m,n in Q.items()if m>>i&1)for i in I]
 V=[]
 for i,ni in zip(I,T):
  r=[]
  for j,nj in zip(I,T):
   g=22 if i==j else 4 if s(i)==s(j) else -5
   hi=4 if s(i)==0 else -5;hj=4 if s(j)==0 else -5
   v=sum(n for m,n in Q.items()if m>>i&1 and m>>j&1)
   r.append(27*g+hi*hj-81*v+18*(ni+nj)-88)
  V.append(r)
 return psd(V)
def gen():
 for p in range(4):
  opts=[]
  for j,v in enumerate([5,5,1,1]):
   opts.append([row for row in product(range(v+1),repeat=4) if sum(row)==v and all(row[k]<=u for k,u in enumerate([5,5,1,1])) and (j>=2 or all(3<=p+row[k]<=4 for k in (0,1)))])
  for rows in product(*opts):
   if [sum(r[k]for r in rows)for k in range(4)]!=[5,5,1,1]:continue
   q=Counter({5:1,9:1,3:2+p,51:3-p,771:3-p,819: p})
   for j,r in enumerate(rows):
    for k,v in enumerate(r):
     if v:q[1+(1<<(j+4))+(1<<(k+8))]=v
   q=+q
   assert sum(q.values())==22
   yield p,rows,q


from itertools import permutations
import json
def perm(grp,toys,side=0):
 return tuple(4*grp[i//4]+2*(s(i)^side)+((i%2)^toys[i//2])for i in range(12))
def lut(p):return [sum(1<<p[i]for i in range(12)if m>>i&1)for m in range(4096)]
def tr(q,t):return tuple(sorted((t[m],n)for m,n in q))
def sub(q,j):return tuple((m,n)for m,n in q if m>>j&1)
def work():
 A={tuple(sorted(q.items()))for _,_,q in gen()if schur(q)};assert len(A)==24
 D=[]
 for i in range(12):
  g=i//4;gp=list(range(3));gp[0],gp[g]=gp[g],gp[0]
  t=lut(perm(gp,[i%2]+[0]*5,s(i)))
  D.append(sorted(tr(q,t)for q in A))
 match={(i,k,j):{h for h,b in enumerate(D[j])if sub(a,j)==sub(b,i)}for i in range(12)for k,a in enumerate(D[i])for j in range(12)if j!=i}
 done=set()
 def rec(d,sol):
  if not d:
   q={}
   for i,k in sol:
    for m,n in D[i][k]:assert q.setdefault(m,n)==n
   q[0]=99-sum(q.values());assert q[0]>=0
   done.add(tuple(sorted(q.items())))
   return
  i=min(d,key=lambda i: len(d[i]))
  for k in d[i]:
   nxt={j:v&match[i,k,j]for j,v in d.items()if j!=i}
   if all(nxt.values()):rec(nxt,sol+[(i,k)])
 rec({j:set(range(24))for j in range(12)},[])
 assert len(done)==576;print('labeled',len(done),flush=True)
 perms=[perm(g,b,side)for g,b,side in product(permutations(range(3)),product(range(2),repeat=6),range(2))]
 allm=set(m for q in done for m,n in q)
 tabs=[{m:sum(1<<p[i]for i in range(12)if m>>i&1)for m in allm}for p in perms]
 canon=[]
 while done:
  q=min(done);orb={tr(q,t)for t in tabs};assert orb<=done
  done-=orb;canon.append(q)
 assert len(canon)==7;print('canon',len(canon),flush=True)
 return canon

from itertools import combinations_with_replacement as CR
from collections import Counter
from math import comb
def data(Q,a=0):
 H=sorted(b for b in Q if b>>a&1);E=sorted(b for b in Q if b>>a&1==0)
 R=[]
 for b in E:R.append(('b',b,Q[b]))
 for i,v in enumerate(H):
  R.append(('d',i,14*Q[v]))
  for k in range(12):
   if v>>k&1==0:R.append(('f',(i,k),4*Q[v]))
 for i,j in CR(range(len(H)),2):
  if i!=j:R.append(('p',(i,j),2*Q[H[i]]*Q[H[j]]))
  elif Q[H[i]]>1:R.append(('p',(i,i),Q[H[i]]*(Q[H[i]]-1)))
 def cols():
  for b in E:
   for s in CR([i for i,v in enumerate(H)if b&v==0],4):
    t=Counter(s)
    if all(h<=Q[H[i]]for i,h in t.items()):yield b,t
 return R,cols
def colval(k,t,b,m):
 if k=='b':return int(t==b)
 if k=='d':return m[t]
 i,j=t
 if k=='f':return m[i]*(b>>j&1)
 return comb(m[i],2) if i==j else m[i]*m[j]

P=Path(__file__).resolve().parent
pops=Counter((p,schur(q))for p,rows,q in gen());assert pops=={(1,True):24,(2,False):4}
Q=work();zz=json.loads((P/'prices.json').read_bytes());assert len(zz)==7
cnt=terms=0
for m in range(7):
 R,cols=data(dict(Q[m]),0);z=zz[m]
 assert len(set(i for i,v in z))==len(z) and all(type(i)==type(v)==int and 0<=i<len(R)and v for i,v in z)
 w=[(R[i][0],R[i][1],v)for i,v in z]
 rhs=sum(R[i][2]*v for i,v in z);assert rhs<0
 n=0
 for b,h in cols():
  assert sum(v*colval(k,t,b,h)for k,t,v in w)>=0;n+=1
 cnt+=n;terms+=len(z);print('PASS orbit',m,'columns',n,'terms',len(z),'negative right side',rhs)
assert terms==79 and cnt==sum((13631,13631,13911,11319,11319,11319,11305))
print('PASS total',cnt,'columns;',terms,'signed integer terms; zero retained')
