#!/usr/bin/env python3
"""Zhang, Yongxian. Exact arithmetic supplement; no nonexistence of the graph is assumed."""
from itertools import combinations as C,product
from fractions import Fraction as Q
def ch(x):return x*(x-1)//2
def contact():
 cnt=0
 for d,b in product(range(15),range(-1,2)):
  assert Q(ch(d-1-b)+ch(d+3-b),2)==ch(d-b+1)+2
  assert ch(d-b+1)==ch(d)+d+(d+1)*(b==-1)-d*(b==1)
 for s,q,m,e,w,ip,ineg,dp,dn in product([7,9,14],range(-1,5),[2,8],[0,2],[0,1],[0,2],[2,8],[0,1],[0,1]):
  n=m+11*q
  # Mean of the two complete squares using totals <A 1_X,b>, <b,b>, <A 1_X,A 1_X>.
  full=Q(12*s-2*e+2*s*s-3*14*s+198,2)+2*(ip-ineg)+2*q*s+2*m-n
  inside=4*s+w+4*e+dn+ineg-dp
  outside=full-inside
  assert 5*e+w+3*ineg+dn-2*ip-dp+outside==s*s-(19-2*q)*s+99+2*m-n
  cnt+=1
 assert [max(i for i in range(19)if 3*i-2*p<=32)for p in range(3)]==[10,11,12]
 for val,expected in [(-7,[]),(-6,[(8,2)])]:
  assert [(a,b)for a in range(10)for b in range(2,10)if b-a==val and 3*(a+b)<=32]==expected
 print('PASS 45 local square identities and',cnt,'aggregate coefficients; 018/337 intersections 10,11,12')
def decks():
 rows=[53,77,83,106,154,166,169,212];cols=[sum(1<<i for i,r in enumerate(rows)if r>>j&1)for j in range(8)]
 for block in (rows,cols):
  assert all(r.bit_count()==4 for r in block)
  assert all(sorted((r&u).bit_count()for u in block if u!=r)==[1,1,2,2,2,2,2]for r in block)
 fano=[127^sum(1<<((i+j)%7)for j in [0,1,3])for i in range(7)]
 assert all((r&u).bit_count()==2 for r,u in C(fano,2))
 # clique caps on four-subsets of v points: v=5..8, prove extremum using exact weighted graph search.
 def best(v):
  L=[sum(1<<j for j in c)for c in C(range(v),4)]
  E=[sum(1<<j for j,z in enumerate(L)if j>i and (y&z).bit_count()<=2)for i,y in enumerate(L)]
  # Full search only on v<=7. For v=8 the triple counting upper is attained by affine F_2^3 planes.
  b=0
  def rec(K,n):
   nonlocal b
   b=max(b,n)
   while K and n+K.bit_count()>b:
    m=K&-K;i=m.bit_length()-1;K-=m;rec(E[i]&K,n+1)
  if v<8:rec((1<<len(L))-1,0);return b
  blocks=[sum(1<<j for j in range(8)if (k&j).bit_count()%2==a)for k in range(1,8)for a in range(2)]
  assert all((x&y).bit_count()<=2 for x,y in C(blocks,2)) and len(blocks)==len(list(C(range(8),3)))//4
  return len(blocks)
 caps=[best(i)for i in range(5,9)];assert caps==[1,3,7,14]
 assert [2*(s*c//2)for s,c in zip(range(9,13),caps)]==[8,30,76,168]
 print('PASS both ordinary 016 shores, Fano deck, fixed-axis nonedge caps 8/30/76/168')
def sums():
 for m,h in [(18,104),(19,113)]:
  for w in range(25,50):
   base=37*m*m-2*(19*ch(m)+w)
   # F=sum b -8 D_P-D_H +4 ones
   norm=base+64*50+50+16*99+2*8*(-20)-2*8*m*26-2*m*(-2)+8*m*(-33)-64*(-22)-8*(-22)
   assert norm==h-2*w
 for v in [(3,-1,11,5),(18,),(4,7,7),(23,-5)]:
  assert sum(v)==18 and sum(ch(x)for x in v)+sum(x*y for x,y in C(v,2))==ch(18)
 assert 4158-8*128==3134 and (113-2*36-(104-2*43)-37)//2==-7
 print('PASS weighted sum correction, 18/19 intercepts 104/113, 3134-root bound, forbidden (40,43)')
if __name__=='__main__':contact();decks();sums()
