"""Independently anchor the local 84-site names in the published single-ticket generator."""
from pathlib import Path
from itertools import product
from collections import defaultdict,Counter
import os,sys
sys.path.insert(0,os.path.abspath('.'))
import officialticket as pub
def readold(fn):
 with open(fn)as f:
  lab=[tuple(map(int,f.readline().split()))for _ in range(84)]
  forms=[]
  for _ in range(512):
   ln=tuple(map(int,f.readline().split()));assert len(ln)==48
   fields=[ln[:16],ln[16:32]];cores=[ln[32:40],ln[40:]]
   assert all(len(x)==16 for x in fields)and all(len(x)==8 for x in cores)
   F=tuple((sum(1<<j for j in u[:8]),sum(1<<j for j in u[8:]))for u in fields)
   edge=set()
   for ys,g in zip(fields,cores):
    for j in range(8):
     for k in range(8):
      if g[j]>>k&1:edge.add(tuple(sorted([ys[j],ys[k+8]])))
   edge=frozenset((i,j)for i,j in edge if i>=14)
   forms.append((F,edge))
 return lab,forms
def main(td):
 lab,old=readold(td+'/t0.dat');oldd=defaultdict(list);pu=defaultdict(list)
 for i,s in enumerate(lab):oldd[s].append(i)
 for i,s in enumerate(pub.slots):pu[s].append(i)
 assert {s:len(u)for s,u in oldd.items()}=={s:len(u)for s,u in pu.items()}
 LU={x:j for j,x in enumerate(old)};mapping=[];C=pub.core()
 # The two sources use different stabilizer conventions for the named second root.
 for fields,G,M in pub.initial(1,2,C):
  J=[s for s,vs in pu.items()if len(vs)==2 and any(M>>j&1 for j in vs)]
  covered=False
  for line in open('maps168'):
   mp=list(map(int,line.split()));D={r:oldd[mp[a],mp[8+b]][j] for (a,b),vs in pu.items()for j,r in enumerate(vs)}
   for bits in product((0,1),repeat=len(J)):
    P=D.copy()
    for s0,flip in zip(J,bits):
     a,b=pu[s0]
     if flip:P[a],P[b]=P[b],P[a]
    F=tuple((sum(1<<P[j]for j in pub.ones(p)),sum(1<<P[j]for j in pub.ones(n)))for p,n in fields)
    e=frozenset(tuple(sorted((P[i],P[j]))) for i in pub.ones(M)for j in pub.ones(G[i]&M)if i<j)
    if (F,e)in LU or (F[::-1],e)in LU:
     ii=LU.get((F,e),LU.get((F[::-1],e)));mapping.append((ii,bits));covered=True;break
   if covered:break
  if not covered:raise AssertionError((fields,J))
 print('published labelled placements',len(mapping),'distinct raw keys',len({q[0]for q in mapping}),flush=True)
 return mapping
if __name__=='__main__':main(sys.argv[1])
