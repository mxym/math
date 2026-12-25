"""Arithmetic checks for the rank-free diamond-free cheap link lemma; graph proof in README."""
from collections import Counter
from itertools import combinations
from math import comb
def cap(d):return d*d//4+(d==3)
def psi(d):return d*d-cap(d)
def finite(d):
 es=list(combinations(range(d),2));h=Counter()
 # n<=6 checks every simple graph here
 for bits in range(1<<len(es)):
  adj=[0]*d
  for i,(v,w)in enumerate(es):
   if bits>>i&1:adj[v]|=1<<w;adj[w]|=1<<v
  if any((adj[v]&adj[w]).bit_count()>1 for i,(v,w)in enumerate(es)if bits>>i&1):continue
  h[bits.bit_count()]+=1
 return max(h)
def main():
 assert [finite(d)for d in range(7)]==[cap(d)for d in range(7)]
 # For d>=7 there is no exceptional d-3; checking both parities at their minimum
 # suffices since floor(d²/4)-floor((d-3)²/4)-d then grows by one per increment of two.
 for v in (7,8):
  fun=lambda x:x*x//4-(x-3)**2//4-x
  assert fun(v)>=0 and fun(v+2)-fun(v)==1
 assert [psi(x)for x in range(8)]==[0,1,3,6,12,19,27,37]
 # At d>=4, psi(d)=ceil(3d²/4) and all second differences >=1.
 assert all(psi(i+2)-2*psi(i+1)+psi(i)>=1 for i in range(6))
 for v in (4,5):
  assert 4*(psi(v+2)-2*psi(v+1)+psi(v)) in (4,8)
  assert psi(v+4)-2*psi(v+3)+psi(v+2)==psi(v+2)-2*psi(v+1)+psi(v)
 # A single cube has all 12 edges cheap, 12 face diagonals and four body diagonals.
 assert 2*(24-12)+2*12//3==8*(3*2-(3*3//4))
 assert 2*24==8*psi(3)
 print('PASS diamond-free local maxima d=0,...,6 = 0,0,1,3,4,6,9; all-d recurrence; convex balanced envelope and cube equality.')
if __name__=='__main__':main()
