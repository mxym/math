from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys
def load_file(n,p):
 sp=spec_from_file_location(n,p);m=module_from_spec(sp);sp.loader.exec_module(m);return m
from itertools import product,combinations_with_replacement
from collections import Counter
V6=[(i,j)for i in range(7)for j in range(7)if (i*i+j*j)%7==6]
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
def mkan(a,F,d):
 ns=[j for j in V6 if dot(a,j)==3];assert len(ns)==2
 for n in range(d+1):
  c=Counter({ns[0]:n,ns[1]:d-n})
  if all((sum(p[i]*j for p,j in c.items())+sum(p[i]for p in F)-3*a[i])%7==0 for i in (0,1)):yield +c
def truepair(B):
 c=Counter({(i,j):n for i,j,n in B});a,b=[v for v in c if dot(v,v)==1 for _ in range(c[v])];y,=[v for v in c if dot(v,v)==3];ans=0
 if dot(a,y)==6==dot(b,y):
  for A in mkan(a,[y],6):
   for D in mkan(b,[y],6):
    for shared in A.keys()&D.keys():
     nf=A+D;nf[shared]-=1
     if nf<=c:ans|=1
 if dot(a,b)==6 and all((x+z)%7==0 for x,z in zip(a,b)):
  for i,j in ((a,b),(b,a)):
   if dot(j,y)!=6:continue
   for u in mkan(i,[j],6):
    for v in mkan(j,[i,y],4):
     if u+v<=c:ans|=2
 return ans

# Both saturated adjacent roots carry zero incident defects. Regenerate all ten deletion endpoints.
ss=(Path(sys.argv[4])/'verify.py').read_text().rsplit("if __name__=='__main__':",1)[0]
z={};exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in [105]:'),z)
R=set((e,m,c)for e,m,c,_ in z['both'](33,6,2,64)if z['walkcut'](33,6,e,2,m,c))
assert not any((105,1344+2*l,c-36+l//2) in R for c in (161,162)for l in (0,2,4,6,8))
print('ten full 33-site/six-mode (e,T,M,c) deletion targets excluded',flush=True)
for c,g in ((161,44),(162,36)):
 assert (1598-2*118-6*2)//2-4*c-g//2==9
assert 2*9+3*2+2==26
v=load_file('actual_radial',Path(sys.argv[3])/'verify.py');B=v.make34((2,0,1,0,0,31),True)
ans=Counter(map(truepair,B));assert len(B)==41275 and ans=={0:40703,1:323,2:249}
print('PASS two tight degree-mixing arrays, 41275 signed radial boards -> 323 nonadjacent + 249 adjacent candidates')