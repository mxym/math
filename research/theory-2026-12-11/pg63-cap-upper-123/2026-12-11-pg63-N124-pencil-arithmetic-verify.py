#!/usr/bin/env python3
from itertools import combinations_with_replacement
def specs(total,hi,lo=0):
 return [r for r in combinations_with_replacement(range(lo,hi+1),4) if sum(r)==total]
def need(q,k,n=124):
 a,b,c,d=q
 req=tuple(sorted((a-k,b-k)))
 assert sum(req)==n-c-d+k
 return (d,c),req
def cover(Q,cut,expected):
 T={}
 for q in Q:
  p,r=need(q,cut)
  T.setdefault(p,set()).add(r)
 assert T==expected, (T,expected)
 return T
B=specs(184,48,40)
assert len(B)==15
bad=cover(B,20,{
 (48,48):{(20,28),(21,27),(22,26),(23,25),(24,24)},
 (48,47):{(22,27),(23,26),(24,25)},
 (48,46):{(24,26),(25,25)},
 (47,47):{(23,27),(24,26),(25,25)},
 (47,46):{(25,26)},
 (46,46):{(26,26)},
})
J10=[(43,46,46,46),(44,45,46,46),(45,45,45,46)]
j10=cover(J10,19,{(46,46):{(24,27),(25,26)},(46,45):{(26,26)}})
A=specs(181,47,40)
assert len(A)==11
j9=cover(A,19,{
 (47,47):{(21,28),(22,27),(23,26),(24,25)},
 (47,46):{(23,27),(24,26),(25,25)},
 (47,45):{(25,26)},
 (46,46):{(24,27),(25,26)},
 (46,45):{(26,26)},
})
L=[q for q in specs(181,48,37) if q[1]<=43 and q[3]>=46]
assert L==[(42,43,48,48),(43,43,47,48)]
assert cover(L,19,{(48,48):{(23,24)},(48,47):{(24,24)}})
for x in specs(184,56,0):
 a,b,c,h=x
 if h<49:continue
 if a>=43:
  assert sum(56-u for u in x)==40 and max(56-u for u in x)<=13
 elif b>=43:
  assert a<=42 and h+c+b>=142 and 168-h-c-b<=26
 else:
  r,s=56-h,56-c
  assert c>=44 and 0<=r<=s and r+s<=12 and a<=42 and 0<=b<=42
  assert a+b-40==32+r+s
print('N124 exact pencil certificate:',len(B),len(J10),len(A),len(L),bad,j10,j9)
