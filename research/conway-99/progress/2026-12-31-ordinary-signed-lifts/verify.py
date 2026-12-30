"""Exact, standalone Conway 99 ordinary-016 signed midpoint check. Standard library only."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from deck import bits,decks
from itertools import combinations,product
from math import lcm,comb
from fractions import Fraction as F
from collections import Counter

def inv(mat):
 n=len(mat);a=[[F(y)for y in row]+[F(i==j)for j in range(n)]for i,row in enumerate(mat)]
 for i in range(n):
  t=a[i][i];assert t>0
  a[i]=[v/t for v in a[i]]
  for j in range(n):
   if j!=i:
    t=a[j][i];a[j]=[v-t*w for v,w in zip(a[j],a[i])]
 return [r[n:]for r in a]
def psd(mat):
 m=[[F(y)for y in row]for row in mat];n=len(m)
 for i in range(n):
  d=m[i][i]
  if d<0:return False
  if d==0:
   if any(m[i][j] for j in range(i+1,n)):return False
   continue
  for j in range(i+1,n):
   for k in range(i+1,n):m[j][k]-=m[i][j]*m[i][k]/d
 return True
cols=(43,86,89,101,149,172,178,202)
G=[sum(1<<(8+j)for j,c in enumerate(cols)if c>>i&1)for i in range(8)]+list(cols)
S=[]
for a,b in product(range(256),repeat=2):
 if a.bit_count()!=4 or b.bit_count()!=4:continue
 q=a|b<<8
 if q>(q^65535):continue
 d=[(g&(q if q>>v&1 else q^65535)).bit_count()for v,g in enumerate(G)]
 if 4 not in d and sum(d[i]for i in bits(a))>=11:S.append((a^255)|b<<8)
assert len(S)==9
V=[[1-2*(s>>i&1)for i in range(16)]for s in S]
K=[[27*(i==j)+1-9*(g>>j&1)for j in range(16)]for i,g in enumerate(G)]
I=inv(K);d=lcm(*(x.denominator for row in I for x in row));B=[[int(v*d)for v in row]for row in I];assert d==14805
native=[[63*sum(V[i][v]*I[v][w]*V[j][w]for v,w in product(range(16),repeat=2))/4 for j in range(9)]for i in range(9)]
D=[w[:8] for w,pi in decks(cols)];H=sorted({m for h in D for m in h})
pns=[1<<i|1<<j for i in range(8)for j in range(8,16)]
foot=[0]+pns+H;idx={m:i for i,m in enumerate(foot)};coord=[tuple(bits(m))for m in foot]
coeff=[2-(G[i]>>j&1)for i in range(8)for j in range(8,16)]
W=[[idx[m] for m in h]for h in D]
cor=[(idx[m],[idx[n]for n in pns if m&n==n])for m in H]
f=[1]*8+[-1]*8
T={k:Counter()for k in range(2,10)};keep=[]
for k in range(2,10):
 for s in combinations(range(9),k):
  for sig0 in product((1,-1),repeat=k-1):
   sig=sig0+(1,);xx=[sum(a*V[j][t]for a,j in zip(sig,s))+(k%2)*f[t] for t in range(16)]
   assert all(z%2==0 for z in xx)
   x=[z//2 for z in xx]
   # Track the known charge-one translated lower bound for BOTH signs on an odd combination.
   mx=max(map(abs,x))
   if k%2:mx=max(mx,max(abs(f[i]-x[i])for i in range(16)))
   y=[sum(a*b for a,b in zip(r,x))for r in B];s0=sum(y)
   d0=63*d*sum(a*b for a,b in zip(x,y))
   r=[]
   for co in coord:
    z=(s0-9*sum(y[t]for t in co))%d;r.append(min(z,d-z)**2)
   base=d0+11*r[0]+sum(r[i]*v for i,v in enumerate(coeff,1))
   fix={m:r[m]-sum(r[n]for n in ns)for m,ns in cor}
   deriv=base+min(sum(fix[h]for h in h8)for h8 in W)
   lower=max(14*mx-2,-(-deriv//(d*d)));T[k][lower]+=1
   if k==7 and lower<=30:keep.append((s,sig))
assert all(sum(t.values())==comb(9,k)*2**(k-1)for k,t in T.items())
assert sum(sum(t.values())for t in T.values())==9832
lo=[min(T[k])for k in T];assert lo==[12,16,16,20,21,29,30,38]
assert T[7][29]==8 and T[7][30]==14 and len(keep)==22
print('signed integer extensions by k=2..9: 9832 words; minima',lo)
checked=0
for s,sg in keep:
 for A in combinations(range(7),4):
  a=set(A)
  M=[[(14 if i==j else -3*sg[i]*sg[j] if ((i in a)!=(j in a))else 0)-native[s[i]][s[j]]for j in range(7)]for i in range(7)]
  assert not psd(M);checked+=1
assert checked==770
print('rank-free signed 4 by 3 biclique: 2304 words -> 22 ->',checked,'Gram tests -> 0')
r=[max(j for j in range(comb(k,2)+1)if 14*k+4*(k%2)-6*j>=lo[k-2] and 14*k+4*(k%2)-6*j not in (20,24))for k in range(2,9)]
assert r==[1,3,5,8,9,12,13]
print('no 020/024 sparse signed cuts k=2..8:',r,'PASS')

