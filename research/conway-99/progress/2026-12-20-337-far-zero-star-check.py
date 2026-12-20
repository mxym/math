#!/usr/bin/env python3
"""Two integer certificates for triangles of far zero sites in a 337 under no unit 026."""
import itertools as it
from collections import Counter
N=[1,1,2,8,8,17,4,4,54];S=[1,1,-1,-1,-1,-1,0,0,0]
P={2,3,6};Q={2,4,7};ranges=range(9)
def allowed_edge(a,b):
 if a>b:a,b=b,a
 if a==0:return b in P
 if a==1:return b in Q
 if a==b and a in (2,6,7):return False
 return True
def degrees(v):
 if v<2:
  sr=P if not v else Q
  yield tuple(N[i] if i in sr else 0 for i in ranges);return
 x=int(v in P);y=int(v in Q);a=2-x;b=2-y;dN=6+4*S[v]+x+y
 for d2 in range(min(a,b,2)+1):
  for d3 in range(a-d2+1):
   for d4 in range(b-d2+1):
    d6=a-d2-d3;d7=b-d2-d4;d5=dN-d2-d3-d4;d8=14-x-y-dN-d6-d7
    z=(x,y,d2,d3,d4,d5,d6,d7,d8)
    if all(n>=0 and n<=N[i]-(i==v) and (not n or allowed_edge(v,i)) for i,n in enumerate(z)):yield z
def flags(v,d):
 # Seven unordered pairs in the neighborhood of v, sorted by edge color pair for unique enumeration.
 D=list(d);stack=[]
 def pair(a,b):
  if not allowed_edge(a,b):return False
  if v!=0 and a in P and b in P or v!=1 and a in Q and b in Q:return False
  t=sorted((S[v],S[a],S[b]))
  if t==[0,0,1]:return False
  if t==[-1,-1,-1]:
   if sum(u in P for u in (a,b,v))!=1 or sum(u in Q for u in (a,b,v))!=1:return False
   if any(S[v]==S[x]==S[y]==-1 for x,y in stack):return False
  return True
 def rec(lo=0):
  i=next((x for x,n in enumerate(D) if n),-1)
  if i<0:yield tuple(stack);return
  D[i]-=1
  for j in range(max(lo,i),9):
   if D[j] and pair(i,j):
    D[j]-=1;stack.append((i,j))
    yield from rec(j if D[i] else 0)
    stack.pop();D[j]+=1
  D[i]+=1
 yield from rec()

CERTS=[(12, {('v', 0): 398, ('tria', (0, 2, 3), 2): -26, ('tria', (0, 2, 3), 3): -31, ('tria', (0, 3, 3), 3): -40, ('tria', (0, 3, 6), 3): -39, ('tria', (0, 3, 6), 6): -12, ('tria', (0, 2, 6), 2): -28, ('v', 1): -302, ('tria', (1, 2, 4), 2): 2, ('tria', (1, 2, 4), 4): 7, ('tria', (1, 4, 4), 4): 24, ('tria', (1, 4, 7), 4): 19, ('tria', (1, 4, 7), 7): 40, ('tria', (1, 2, 7), 7): 20, ('tria', (2, 5, 5), 5): -4, ('tria', (2, 5, 8), 8): -6, ('tria', (2, 8, 8), 8): -2, ('tria', (3, 5, 7), 7): -12, ('tria', (3, 5, 8), 8): -3, ('tria', (3, 8, 8), 8): -2, ('tria', (3, 7, 8), 7): -11, ('tria', (3, 7, 8), 8): -2, ('tria', (3, 4, 5), 4): -7, ('tria', (3, 4, 5), 5): -4, ('tria', (3, 4, 8), 4): -6, ('tria', (3, 4, 8), 8): -6, ('tria', (4, 5, 6), 6): 12, ('tria', (4, 5, 8), 5): -4, ('tria', (4, 5, 8), 8): -1, ('tria', (4, 6, 8), 6): 10, ('tria', (4, 6, 8), 8): -2, ('tria', (5, 5, 7), 7): 4, ('tria', (5, 6, 7), 6): 10, ('tria', (5, 6, 7), 7): -14, ('tria', (5, 6, 8), 6): -2, ('tria', (5, 6, 8), 8): -2, ('tria', (5, 5, 8), 8): 4, ('tria', (6, 7, 8), 7): -10, ('tria', (6, 7, 8), 8): 2, ('tria', (6, 8, 8), 8): 2, ('tria', (7, 8, 8), 8): 4}), (6, {('v', 0): 250, ('tria', (0, 2, 3), 2): -13, ('tria', (0, 2, 3), 3): -20, ('tria', (0, 3, 3), 3): -26, ('tria', (0, 3, 6), 3): -27, ('tria', (0, 3, 6), 6): -6, ('tria', (0, 2, 6), 2): -14, ('v', 1): -166, ('tria', (1, 2, 4), 2): 1, ('tria', (1, 2, 4), 4): 2, ('tria', (1, 4, 4), 4): 12, ('tria', (1, 4, 7), 4): 8, ('tria', (1, 4, 7), 7): 26, ('tria', (1, 2, 7), 7): 13, ('tria', (2, 5, 5), 5): -1, ('tria', (2, 5, 8), 8): -3, ('tria', (2, 8, 8), 8): -1, ('tria', (3, 5, 7), 7): -9, ('tria', (3, 5, 8), 8): -3, ('tria', (3, 8, 8), 8): -1, ('tria', (3, 7, 8), 7): -13, ('tria', (3, 7, 8), 8): -1, ('tria', (3, 4, 5), 4): -4, ('tria', (3, 4, 5), 5): -4, ('tria', (3, 4, 8), 4): -6, ('tria', (3, 4, 8), 8): -3, ('tria', (4, 5, 6), 6): 6, ('tria', (4, 5, 8), 5): -2, ('tria', (4, 5, 8), 8): -2, ('tria', (4, 6, 8), 6): 5, ('tria', (4, 6, 8), 8): -1, ('tria', (5, 5, 7), 7): 2, ('tria', (5, 6, 7), 6): 5, ('tria', (5, 6, 7), 7): -7, ('tria', (5, 6, 8), 6): -1, ('tria', (5, 6, 8), 8): -1, ('tria', (5, 5, 8), 8): -1, ('tria', (6, 7, 8), 7): -17, ('tria', (6, 7, 8), 8): 1, ('tria', (6, 8, 8), 8): 1, ('tria', (7, 8, 8), 8): 2})]
def column(v, L):
 row=Counter({('v',v):1})
 occ=Counter(tuple(sorted((v,a,b))) for a,b in L)
 for t,m in occ.items():
  z=sorted(set(t))
  for j in z[1:]:
   row['tria',t,j]+=(t.count(j) if v==z[0] else -t.count(z[0]) if v==j else 0)*m
 return row,occ.get((8,8,8),0),sum(n for t,n in occ.items() if all(S[x]==-1 for x in t))
def main():
 bank=[[column(v,L) for d in degrees(v) for L in flags(v,d)] for v in ranges]
 print('local star types by central color:',list(map(len,bank)))
 assert sum(map(len,bank))==585
 for w,(den,W) in enumerate(CERTS):
  rhs=sum(W.get(('v',i),0)*n for i,n in enumerate(N))
  assert rhs==den*(8 if w==0 else 14)
  slack=[]
  for stars in bank:
   for col,far,theta in stars:
    d=den*(far+w*theta)-3*sum(val*W.get(key,0) for key,val in col.items())
    assert d>=0
    slack.append(d)
  print('far +',w,'* theta >=',rhs//den,'; integer minimum local slack:',min(slack))
if __name__=='__main__':main()
