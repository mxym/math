from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from itertools import combinations, product
from collections import Counter
import os
os.chdir(Path(__file__).resolve().parent)
def mod(f):
 spec=spec_from_file_location(f,f+'.py');m=module_from_spec(spec);spec.loader.exec_module(m);return m
L=mod('ledger');g=L.g
def deg(U,i):return sum(i in e for e in U)
assert 21*9+2*9**2-14*7+4*36-4*(7*11+2*4)==57
assert 57+23-2*(7+2*5)==46
sig=[(n0,n1,n2,n3) for n2 in range(22) for n3 in [21-n2] for n1 in [82-2*n2-3*n3] for n0 in [76-n1-n2-n3] if min(n0,n1)>=0 and n2+3*n3==33];assert sig==[(21,34,15,6)]
N=[{v for e in g.U if i in e for v in e if v!=i} for i in range(8)]
tails=[12-sum(len(N[j]) for j in nb) for nb in N];D=[7,6,6,5,7,6,6,5]
assert [a-b for a,b in zip(tails,D)]==[0,3,3,3,0,3,3,3]
form=list(g.forms());dom=list(g.domain());assert len(form)==441 and len(dom)==75 and {g.can(e) for l,e in form}=={e for l,e in dom}
for lens,cy in dom:
 for v in range(8):assert deg(cy,v)==2
 for p in list(combinations(L.a,2))+list(combinations(L.b,2)):
  i,j=p;assert 2-int(p in g.U)-len(N[i]&N[j])-int(p in cy)==1
rows=list(L.candidates());assert len(rows)==240
for lens,cy,T,D,s in rows:
 assert len(T)==len(set(T))==6 and len(D)==15 and sum(s)==34
 for i,j in g.V:
  a=2-int((i,j) in g.U)-len(N[i]&N[j])-int((i,j) in cy)
  assert sum(i in v and j in v for v in T+D)==a
 for i in range(8):assert sum(i in v for v in T)==(0 if i in (0,4) else 3)
counts=Counter((ll,(0,4) in cc) for ll,cc,*_ in rows);assert counts=={((8,),False):138,((8,),True):24,((3,5),False):36,((4,4),False):30,((4,4),True):12}
for k in range(1,9):
 for e in range(k*(k-1)//2+1):
  if 2*e>=k and 2*k*(k-1)-2*e>=13*k:assert (k,e)==(8,4)
for dn,e,b in product(range(8),range(8),range(15)):
 if 2*dn+b==8 and 2*e+b==6:assert dn==1+e
n=0
for tr,eh in product(range(29),range(85)):
 eq=84-3*tr-eh
 if eq<0:continue
 n+=1;assert 1344-4*(42+3*tr+2*eh)-2*eq==1008-6*tr-6*eh
print('PASS',sig,tails,'cycles 441 / 75; 2700 ->',len(rows),'cap accounts',n,'per field <=1008')

