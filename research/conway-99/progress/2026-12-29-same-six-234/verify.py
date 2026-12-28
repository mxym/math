"""Pure-Python verifier, using integer class marginals instead of the discovery LP."""
from itertools import combinations, combinations_with_replacement,product
from pathlib import Path
from fractions import Fraction
import json, math
assert __debug__
def blocks(n, stock):
 A,B,C=stock
 if n<0:return []
 return [(a,b,n-a-b) for a in range(min(A,n)+1) for b in range(min(B,n-a)+1) if n-a-b<=C]
def columns(i,x):
 stock=[v-(a==i) for a,v in enumerate(x)]
 h=(i-1)//3 if i else None;s=(i-1)%3-1 if i else None
 core=2*h if i else 4
 for l in range(15-core):
  for m in range(15-core-l):
   n=14-core-l-m
   if i:
    if m+2*n!=16-5*h:continue
   elif (l,m,n)!=(0,8,2):continue
   for b in product(*(blocks(nd,stock[1+3*t:4+3*t])for t,nd in enumerate([l,m,n]))):
    row=(core,)+sum(b,())
    a=sum(row[3::3]);z=sum(row[1::3])
    if a-z!=(h-4*s-4 if i else 0):continue
    if s==1 and a>2:continue
    yield row
def val(key,i,row):
 if key[0]=='N':return int(i==key[1])
 j,k=key[1:]
 if key[0]=='E':return int(i==j)*row[k]-int(i==k)*row[j]
 assert key[0]=='Q'
 return row[j]*(row[k]-(j==k))+(i==j)*row[k]
def target(key,x):
 if key[0]=='N':return x[key[1]]
 if key[0]=='E':return 0
 j,k=key[1:];return 2*x[j]*(x[k]-(j==k))
def solve():
 data=json.loads(Path(__file__).with_name('prices.json').read_text())
 d={tuple(t):p for t,p in data};assert len(d)==len(data)
 expect={}
 for p0,p1 in product(range(7),repeat=2):
  p2=6-p0-p1
  if not 0<=p2<=6:continue
  for w0 in range(12-p0):
   for w2 in range(9-p2):
    w1=20-w0-w2
    if w1<0 or p1+2*p2!=w1+2*w2:continue
    x=[16]+[z for l,p,w in zip((11,64,8),(p0,p1,p2),(w0,w1,w2))for z in (w,l-p-w,p)]
    assert min(x)>=0 and sum(x)==99
    expect[p0,p2,w2,w0]=x
 assert set(expect)==set(d) and len(d)==10
 counts=[];gaps=[]
 for t,x in sorted(expect.items()):
  p=d[t];keys=[tuple(k)for k,v in p];assert len(set(keys))==len(keys)
  assert all(isinstance(v,int)for k,v in p)
  S=0;mn=None
  for i,size in enumerate(x):
   if size==0:continue
   for row in columns(i,x):
    S+=1
    w=sum(c*val(k,i,row) for k,c in p)
    mn=w if mn is None else min(w,mn)
  gap=99*mn-sum(c*target(k,x)for k,c in p);assert gap>0
  counts.append(S);gaps.append(gap)
  print(t,'columns',S,'positive gap',gap)
 assert counts==[161,309,204,305,300,104,160,163,67,92] and min(gaps)==444
 # The explicit blind contradiction, and the supporting arithmetic.
 assert 6*math.comb(4,2)>2*math.comb(6,2)
 M=max(math.comb(k,3)*(21-r)*(1 if k==6 or r<14 else 2 if r<=16 else 3)
       for k in range(3,7)for r in range(7,20) if k<6 or r>=10)
 assert M==220
 assert [math.ceil(p/M)for p in (Fraction(3215087378,95),Fraction(951577575227,5890))]==[153832,734356]
 rho=Fraction(44,9)+Fraction(847,81)*Fraction(63,34)
 assert rho==Fraction(825,34)
 def tau(n):return 6*math.comb(n//6,2)+n%6*(n//6)
 # At 26 already impossible: any larger group contains 26.
 assert (rho-24)*26**2+2*tau(26)>260
 print('PASS',len(d),'populations',sum(counts),'columns; least gap',min(gaps),'; max long-sum tariff',M)
if __name__=='__main__':solve()
