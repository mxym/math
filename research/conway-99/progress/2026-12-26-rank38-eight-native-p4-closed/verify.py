"""A rational price on the four-pair N=8 native type. Python >=3.8; default replay is standard-library only."""
import itertools as I
from fractions import Fraction as Q
from collections import defaultdict
def dot(a,b):return sum(x*y for x,y in zip(a,b))
# physical site is either all negative, one choice - per pair, one +- pair and zero others,
# zero everywhere, or one choice + per pair.
Z=[v for v in I.product([-1,0,1],repeat=8)if
 v==(-1,)*8 or all(sorted(v[i:i+2])==[-1,0]for i in [0,2,4,6])or
 (v.count(0)==6 and any(set(v[i:i+2])=={-1,1}for i in [0,2,4,6]))or
 v==(0,)*8 or all(sorted(v[i:i+2])==[0,1]for i in [0,2,4,6])]
assert len(Z)==42
P=[tuple(2*i+(b^s[j])for j,i in enumerate(p)for b in range(2))for p in I.permutations(range(4))for s in I.product(range(2),repeat=4)]
index={v:i for i,v in enumerate(Z)}
A=[tuple(index[tuple(v[i]for i in p)]for v in Z)for p in P]
OR=[];rep={}
for i in range(len(Z)):
 if i not in rep:
  o=sorted({a[i]for a in A});t=len(OR);OR.append(o);rep.update((v,t)for v in o)
C=len(OR);E=[];edges={};by=[[]for t in OR]
for t,o in enumerate(OR):
 u=o[0]
 for v in range(len(Z)):
  if any(x==y==1 for x,y in zip(Z[u],Z[v]))or (u,v)in edges:continue
  orb=set((a[u],a[v])for a in A);j=len(E);E.append((u,v,sorted(w for x,w in orb if x==u)));edges.update({z:j for z in orb});by[t].append(j)
K=len(E); n=2*C+3*K
assert (C,K,n)==(5,40,130)
def ii(j,w=0):return 2*C+w*K+j
def ave(seq):
 seq=list(seq);return Q(sum(seq),len(seq))
def cnt(F):return {t:ave(F(Z[i])for i in o)for t,o in enumerate(OR)}
def inc(t,F,w=0):return {ii(j,w):ave(F(Z[i])for i in E[j][2])for j in by[t]}
def plus(*ds):
 r=defaultdict(Q)
 for d,z in ds:
  for k,v in d.items():r[k]+=v*z
 return dict(r)
eq=[];le=[]
def add(rows,a,b,name):rows.append((a,Q(b),name))
add(eq,{t:1 for t in range(C)},99,'vertices')
for i in range(8):
 add(eq,cnt(lambda v:v[i]==1),6,'positive');add(eq,cnt(lambda v:v[i]==-1),17,'negative')
 for j in range(i):
  g=-5 if i//2==j//2 else 9
  add(eq,cnt(lambda x:x[i]*x[j]),g,'Gram')
  if g==-5:add(le,{},0,'unused zero row for stable certificate numbering')
for j,(u,v,sub)in enumerate(E):
 w=edges[v,u]
 if w>j:
  for a in range(3):add(eq,{ii(j,a):1,ii(w,a):-1},0,'reverse')
 add(le,{ii(j,1):1,ii(j):-20},0,'deficit <=20')
 add(le,{ii(j):4,ii(j,1):-1,ii(j,2):-1},0,'shortfall below four')
for t,o in enumerate(OR):
 u=Z[o[0]]
 add(eq,plus((inc(t,lambda x:1),1),({t:-14},1)),0,'degree')
 add(eq,plus((inc(t,lambda x:1,1),1),({C+t:-4},1)),0,'deficit degree')
 add(le,{C+t:1,t:-70},0,'trivial root deficit') # nonnegative physical coverage
 if 1 in u:add(le,{t:9,C+t:-1},0,'integer positive deficit nine')
 for i in range(8):
  add(eq,plus((inc(t,lambda x:x[i]),1),({t:2+4*u[i]},1)),0,'one-neighbor moment')
  if u[i]==-1:add(le,plus((inc(t,lambda x:x[i]==-1),1),({t:-1},1)),0,'matching at a negative')
  if u[i]==1:add(le,plus((inc(t,lambda x:x[i]==-1,1),-1),({t:25,C+t:1},1)),0,'separating positive pair')
# Number of ordered negative-negative incidences, summed over eight fields
add(eq,{ii(j):sum(a==b==-1 for a,b in zip(Z[u],Z[v]))for j,(u,v,_)in enumerate(E)},16,'eight single negative edges')
# Exceptions to epsilon >=4 on directed positive->negative edges
add(le,{ii(j,2):sum(a==1 and b==-1 for a,b in zip(Z[u],Z[v]))for j,(u,v,_)in enumerate(E)},64,'total shortfall')
objective=[int(C<=j<2*C)for j in range(n)]
def dense(a):return [a.get(i,0)for i in range(n)]
def replay(H,L):
 w=[Q()for j in range(n)];val=Q()
 for triples,price,isle in [(eq,H,False),(le,L,True)]:
  for i,x in price.items():
   z=Q(x);a,b,_=triples[i];assert not isle or z<=0
   val+=z*b
   for j,t in a.items():w[j]+=z*t
 assert all(s<=t for s,t in zip(w,objective))
 assert val>338
 print('PASS',C,'site and',K,'directed edge orbits,',n,'nonnegative variables; minimum total 016 deficit >=',val,'> 338')
if __name__=='__main__':
 replay({1: '-196/15', 5: '-518/15', 7: '16', 45: '-2', 46: '1/4', 48: '1/2', 49: '1/4', 52: '3/10', 54: '-1/2', 55: '1/4', 57: '1/2', 58: '1/4', 61: '1/4', 65: '-1/4', 67: '1/4', 69: '-1', 70: '1/4', 72: '-2', 73: '1/4', 75: '-3', 76: '1/4', 78: '-4', 79: '1/4', 84: '-1', 85: '1/20', 88: '1/4', 90: '-1', 91: '-1/4', 99: '3', 101: '-1/4', 108: '4', 121: '-1/4', 131: '-1/60', 135: '4', 140: '1/2'},{10: '-1/20', 16: '-1/10', 31: '-1/4', 54: '-1/20', 99: '-1', 104: '-6/5', 105: '-4/15', 109: '-1/4'})
