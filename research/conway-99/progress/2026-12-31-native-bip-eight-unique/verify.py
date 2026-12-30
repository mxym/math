from itertools import combinations as C,permutations,product
from pathlib import Path
from collections import Counter
import runpy,json
D=Path(__file__).resolve().parent
from math import gcd
S=51
def pop(): 
 Q={0:17,15:3,240:3}
 for i,j in C(range(8),2):Q[1<<i|1<<j]=5 if (i>>2)==(j>>2) else 1
 return Q
Q=pop()
def ph(m,s=S):return ((m&s).bit_count()-(m&~s).bit_count())//2
def psd(H):
 while H:
  a=H[0][0]
  if a<0 or (a==0 and any(H[0])):return False
  if a:
   H=[[a*H[i][j]-H[i][0]*H[j][0]for j in range(1,len(H))]for i in range(1,len(H))]
   g=gcd(*(t for row in H for t in row))
   if g>1:H=[[t//g for t in row]for row in H]
  else:H=[row[1:]for row in H[1:]]
 return True
def phase_rows():
 return [b for b in range(256)if ((b&15).bit_count(),(b>>4).bit_count()) in ((2,0),(0,2),(1,3),(3,1)) and (b&~S).bit_count()-(b&S).bit_count()==2]
def neg(u):return ((u&51)<<2)|((u&204)>>2)

I=range(8);sg=lambda i:S>>i&1
def pregraphs():
 rows=[[] for _ in I]
 for j in I:
  for b in phase_rows():
   if not sg(j):b=neg(b)
   rows[j].append(tuple((b>>i)&1 for i in I))
  for k in I:
   if sg(k)==sg(j):rows[j].append(tuple(2 if i==k else int((i>>2)!=(k>>2))for i in I))
 W=[[{r[:i]for r in rows[j]}for i in range(9)]for j in I]
 def rec(R):
  k=len(R)
  if k==8:
   if sum(c==2 for r in R for c in r)!=8:yield tuple(R)
   return
  for a in rows[k]:
   if all(tuple(r[j]for r in R)+(a[j],)in W[j][k+1] for j in I):yield from rec(R+[a])
 return set(rec([]))
def orbits(G):
 perm=[p for p in permutations(I)if all((p[i]>>2)^ (p[0]>>2)==i>>2 and sg(p[i])^sg(p[0])==sg(i)^sg(0) for i in I)]
 def gen(M):
  for t in [M,tuple(zip(*M))]:
   for p in perm:
    A=tuple(tuple(row[i]for i in p)for row in t)
    for q in perm:
     if sg(p[0])==sg(q[0]):yield tuple(A[i]for i in q)
 out=[]
 while G:
  z=min(G);orb=set(gen(z));assert orb<=G;G-=orb;out.append((z,len(orb)))
 return out
def system(M):
 other=[];n=8
 for R in M:
  if 2 in R:other.append(R.index(2))
  else:other.append(n);n+=1
 assert len(set(other))==8
 e={}
 def add(i,j,x):
  if i==j:return x==2
  k=tuple(sorted((i,j)))
  if k in e:return e[k]==x
  e[k]=x;return True
 if not all(add(i,j,int(i//4!=j//4))for i,j in C(I,2)):return
 if not all(add(i,other[j],M[j][i])for i,j in product(I,I)):return
 if not all(add(other[i],other[j],int(i//4!=j//4))for i,j in C(I,2)):return
 H=[[22 if i==j else -5 if e[tuple(sorted((i,j)))]else 4 for j in range(n)]for i in range(n)]
 if not psd(H):return
 pairs=[(m,k)for m,k in product(sorted(Q),repeat=2)if ph(m)==ph(k) and all( (m>>u&1)==(k>>i&1) for i,u in enumerate(other) if u<8)]
 def bval(m,k):return m|sum((k>>i&1)<<t for i,t in enumerate(other) if t>=8)
 bits=[bval(m,k)for m,k in pairs]
 assert len(set(bits))==len(bits)
 # Marginals only need exact projected pairs; stronger spectral mark filter optional.
 use=[t for t,b in enumerate(bits)if psd([row+[9*(b>>i&1)-2]for i,row in enumerate(H)]+[[9*(b>>i&1)-2 for i in range(n)]+[28]])]
 B=[bits[t]for t in use];P=[pairs[t]for t in use]
 A=[];y=[];U=[];u=[]
 for j in range(2):
  for m in sorted(Q):A.append([int(x[j]==m)for x in P]);y.append(Q[m])
 for (i,j),v in sorted(e.items()):
  if j<8 or i in other and j in other:continue
  A.append([(b>>i&1)*(b>>j&1)for b in B]);y.append(1 if v else 8)
 for ss in C(range(n),3):
  if ss[-1]<8 or all(i in other for i in ss):continue
  m=sum(1<<i for i in ss);v=[int(b&m==m)for b in B];cross=any(e[x]for x in C(ss,2))
  U.append(v);u.append(1 if cross else 4)
  if not cross:U.append([-t for t in v]);u.append(-3)
 return B,A+[[-t for t in v]for v in A]+U,y+[-t for t in y]+u
def models():
 g=pregraphs();print('raw',len(g),Counter(sum(c==2 for r in M for c in r)for M in g),flush=True)
 o=orbits(g);print('orbits',len(o),Counter(sum(c==2 for r in M for c in r)for M,v in o),flush=True)
 return o
if __name__=='__main__':
 ps=json.loads((D/'prices.json').read_text());o=models();assert len(o)==len(ps)==17
 assert Counter(sum(c==2 for row in M for c in row)for M,t in o)=={0:12,2:3,4:2}
 assert sum(t for M,t in o)==4308
 nc=nt=0;mg=None
 for i,((M,t),p)in enumerate(zip(o,ps)):
  B,V,r=system(M);assert p and len({j for j,w in p})==len(p) and all(type(j)==type(w)==int and 0<=j<len(V)and w>0 for j,w in p)
  assert all(sum(w*V[j][k]for j,w in p)>=0 for k in range(len(B)))
  gap=-sum(w*r[j]for j,w in p);assert gap>0
  mg=gap if mg is None else min(mg,gap);nt+=len(p);nc+=len(B)
 print('PASS: all 4308 named diagrams, 17 orbit representatives, columns/terms/min strict gap:',nc,nt,mg)

