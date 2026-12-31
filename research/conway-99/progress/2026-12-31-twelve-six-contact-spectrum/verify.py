from collections import Counter
from itertools import product
def audit():
 out=[];tests=0
 for e in range(0,17,4):
  for b,j in product(range(10),range(2)):
   s=e-2*b-3*j
   if s<0 or s+b+j>12 or (e==16 and (b,j) not in [(4,0),(2,1)]):continue
   for beta in range(j,4):
    if j and beta!=1:continue
    n4=12-e//4-3*beta
    if n4<b or (n4==0 and e>0):continue
    for k in range(9):
     same=2*k-12+e//2
     if not 0<=same<=e:continue
     for ep in range(same+1):
      em=same-ep
      for z in range(19):
       tests+=1
       dx=em-ep-e//2+12-2*beta-2*b-4*j-2*z
       if dx<0 or dx%2:continue
       out.append((k,e,b,j,beta,ep,em,z,dx//2))
 assert min(x[0] for x in out)==3
 for k,e,b,j,beta,ep,em,z,outside in out:
  if k==3:
   assert e==12 and ep==em==0 and beta<=2 and b+2*j+beta+z<=3
   if j:assert (b,beta,z,outside)==(0,1,0,0)
  if k==4 and e==16:assert (b,j,beta,ep,em,z,outside)==(4,0,0,0,4,0,0)
  if k==5 and e==16 and j:assert (b,beta,ep,em,z,outside)==(2,1,0,6,0,0)
 assert [122-14*k for k in range(6,10)]==[38,24,10,-4]
 A=[4032,192,768,3072,0,0,3,3,5,5,9,9];d=[a.bit_count()for a in A]
 dem=[4-d[i]//2-sum(d[j]//2-1 for j in range(12)if a>>j&1)for i,a in enumerate(A)]
 assert d==[6,2,2,2,0,0]+[2]*6 and dem==[1,3,3,3,4,4]+[1]*6
 assert sum(dem[:6])==18 and sum(dem[6:])==6
 print('PASS',tests,'integer high-touch budgets;',sum(x[0]==3 for x in out),'k=3 rows;hub exterior incidences',dem,'; k=3..6.')
def check_wings(pole):
 import importlib.util
 from pathlib import Path
 sp=importlib.util.spec_from_file_location('pole_source',Path(pole)/'verify.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
 keep={2555,2675,2677,2687,2693,2938,2951,2953,2957,2959,2978}
 prev={3226,4425,4475,4765,4796,4825,4837};hit=set()
 for i,p in enumerate(m.gen(6)):
  if i not in keep|prev:continue
  F=m.board(*p)
  def wing(g):return tuple(sum(n for f,n in F.items()if sum(f[4:])-sum(f[:4])==g and f[j]<0)for j in range(4))
  assert wing(1)==(2,2,1,1)
  assert wing(-1)==((0,0,1,1)if i in keep else (0,0,3,1)if i==3226 else (0,2,1,1))
  hit.add(i)
 assert hit==keep|prev;print('PASS 18 parent wing signatures; exactly the eleven remaining have the claimed tuple.')
if __name__=='__main__':
 import sys
 audit()
 if len(sys.argv)>1:check_wings(sys.argv[1])
