"""Exact station/physical deficit price replay. Python stdlib only."""
from fractions import Fraction as Q
import itertools as I, json, zlib, base64, math, pathlib
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def inv(M):
 n=len(M);T=[[Q(v)for v in r]+[Q(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  p=next((j for j in range(i,n)if T[j][i]),None)
  if p is None:return None
  T[i],T[p]=T[p],T[i];f=T[i][i];T[i]=[v/f for v in T[i]]
  for j in range(n):
   if j!=i:
    c=T[j][i];T[j]=[x-c*y for x,y in zip(T[j],T[i])]
 return [row[n:]for row in T]

def core(k):
 n=7;pairs=[(i,j)for i in range(n)for j in range(i)];G=[[23 if i==j else 0 for j in range(n)]for i in range(n)]
 for (i,j),ch in zip(pairs,k):G[i][j]=G[j][i]=(-5,2,9)[int(ch)]
 D=[[(9*x-11)//7 for x in row]for row in G];B=[]
 for i in range(n):
  S=B+[i]
  if inv([[D[j][t]for t in S]for j in S]) is not None:B=S
 assert len(B)<=6
 V=inv([[D[j][t]for t in B]for j in B]);den=math.lcm(*(x.denominator for row in V for x in row));P=[[int(den*x)for x in row]for row in V]
 Z=[]
 for u in I.product((-1,0,1),repeat=n):
  if any((G[i][j]==-5 and u[i]==u[j]==1)or(G[i][j]==9 and u[i]*u[j]==-1)for i,j in pairs):continue
  h=[9*u[i]+1 for i in B];a=[dot(row,h)for row in P]
  if dot(a,h)>28*den or any(dot([D[i][j]for j in B],a)!=(9*u[i]+1)*den for i in range(n)):continue
  Z.append(u)
 perms=[p for p in I.permutations(range(n))if all(G[p[i]][p[j]]==G[i][j]for i,j in pairs)]
 seen=set();orbs=[]
 for u in Z:
  if u not in seen:
   o=sorted({tuple(u[i]for i in p)for p in perms});orbs.append(o);seen.update(o)
 C=len(orbs)
 def v(fn):return [Q(sum(fn(u)for u in o),len(o))for o in orbs]
 zero=[0]*C;eq=[];le=[]
 def ec(fn,b):eq.append((v(fn)+zero,b))
 def lc(fn,b):le.append((v(fn)+zero,b))
 def ld(fn,b):le.append((zero+v(fn),b))
 ec(lambda u:1,99)
 for i in range(n):ec(lambda u:u[i]==1,6);ec(lambda u:u[i]==-1,17)
 for i,j in pairs:
  t=G[i][j];ec(lambda u:u[i]*u[j],t)
  if t in (-5,2):lc(lambda u:u[i]==u[j]==(-1 if t==-5 else 1),1 if t==-5 else 2)
 for i in range(n):
  ld(lambda u:3*(u[i]==1)-4*(u[i]==-1),-240);ld(lambda u:(u[i]==1)-2*(u[i]==-1),-110)
 for j,o in enumerate(orbs):
  u=o[0];m=15 if 1 in u else 4 if -1 in u else 0
  a=[0]*(2*C);a[j]=m;a[j+C]=-1;le.append((a,0))
  a=[0]*(2*C);a[j]=-70;a[j+C]=1;le.append((a,0))
 for i in range(n):ld(lambda u:-(u[i]==1),-95);ld(lambda u:-(u[i]==-1),-157)
 return eq,le,C
def run(k,c):
 eq,le,C=core(k);vec=[0]*(2*C);rhs=0
 for table,du,sg in [(eq,c[0],False),(le,c[1],True)]:
  for j,price in du.items():
   assert not sg or price<=0
   a,b=table[int(j)];rhs+=b*price
   for h,x in enumerate(a):vec[h]+=price*x
 cap=[99]*C+[6930]*C;obj=[0]*C+[10**8]*C
 return Q(rhs-sum(max(0,q-p)*u for q,p,u in zip(vec,obj,cap)),10**8)
def main(data):
 cert=json.loads(zlib.decompress(base64.b64decode(data)))
 r=[run(k,c)for k,c in cert.items()]
 print(len(r),'exact original Gram price(s); minimum physical site deficit >=',min(r),' > 466')
 assert min(r)>466
 return cert
if __name__=='__main__':main(pathlib.Path(__file__).with_name('prices.b64').read_text())
