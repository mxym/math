from fractions import Fraction as F
from itertools import combinations
from collections import Counter

def inv(M):
 n=len(M);r=[[F(x)for x in row]+[F(i==j)for j in range(n)]for i,row in enumerate(M)]
 for i in range(n):
  assert r[i][i]>0
  a=r[i][i];r[i]=[x/a for x in r[i]]
  for k in range(n):
   if k==i:continue
   a=r[k][i];r[k]=[x-a*y for x,y in zip(r[k],r[i])]
 return [z[n:]for z in r]
def psd(M):
 a=[list(map(F,row))for row in M]
 while a:
  if any(a[i][i]<0 for i in range(len(a))):return False
  if a[0][0]==0:
   if any(a[0]):return False
   a=[r[1:]for r in a[1:]];continue
  q=a[0][0];a=[[a[i][j]-a[i][0]*a[0][j]/q for j in range(1,len(a))]for i in range(1,len(a))]
 return True
r=[43,86,89,101,149,172,178,202];G=[sum(1<<(j+8)for j,a in enumerate(r)if a>>i&1)for i in range(8)]+r
K=[[27*(i==j)+1-9*(G[i]>>j&1)for j in range(16)]for i in range(16)];I=inv(K)
S=[];ee=[]
for a in range(256):
 for b in range(256):
  if a.bit_count()!=4 or b.bit_count()!=4:continue
  s=a|(b<<8)
  if s>(s^65535):continue
  d=[(g&(s if s>>i&1 else s^65535)).bit_count() for i,g in enumerate(G)]
  e=sum(d[i]for i in range(8)if a>>i&1)
  if 4 in d or e<11:continue
  S.append((255^a)|(b<<8));ee.append(e)
assert Counter(ee)=={11:8,12:1}
V=[[1-2*(s>>i&1)for i in range(16)]for s in S]
L=[[63*sum(V[a][i]*I[i][j]*V[b][j]for i in range(16)for j in range(16))/4 for b in range(9)]for a in range(9)]
allcounts=Counter();six=[]
for n in range(10):
 for c in combinations(range(9),n):
  mat=[[14*(i==j)-L[x][y]for j,y in enumerate(c)]for i,x in enumerate(c)]
  if psd(mat):
   allcounts[n]+=1
   if n==6:six.append(c)
assert [allcounts[i]for i in range(10)]==[1,9,36,84,102,54,8,0,0,0]
assert all(ee.index(12) in c for c in six)
i=ee.index(12)
assert L[i][i]==F(28,5) and all(not L[i][j]for j in range(9)if j!=i)
# Three orthogonal vectors with identical crossing-twelve half violate Bessel.
assert 3*L[i][i]>14
print('PASS 512 subsets of the 9 native half masks: PSD sizes 0..9:',[allcounts[i]for i in range(10)])
print('PASS exactly 8 six-masks, all require the crossing-twelve half; at most two orthogonal copies of that half at arbitrary palette.')
