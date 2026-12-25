from functools import cache
from itertools import product
import sys, bisect
from hashlib import sha256
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
assert __debug__
p=Path(sys.argv[1]);a=Path(sys.argv[2]);assert sha256(p.read_bytes()).hexdigest()=='e2a0a1eae1c89fffb902a3e5f5bd1ea428fedd7a7ad454cdfc58aca47f895150'
sys.argv[1:]=[str(a)]
sp=spec_from_file_location('prior',p);src=module_from_spec(sp);sp.loader.exec_module(src)
W,A,roots=src.W,src.A,src.roots
Z=[0,1,2,3,4,5,6,6,6,5,5,5,5,4,4,3,2,2,1]
@cache
def W0(t):return min(t,{15:12,16:8,17:4,18:1}.get(t,t))
def table():
 out=[]; lc=cache(A.L)
 for t in range(19):
  for k in range(W0(t)+1):
   rows={}
   for se,lo,v in (roots(t,k) if t in (14,15,16,17) else [(0,y,0) for y in range(k+1)]):
    for h in range(k+1):
     for c in range(k-h+1):
      if h+c>k-se:continue
      for s0 in range(min(t-k,Z[t]-h-c)+1):
       z=h+c+s0;b=z+h
       if t+b>19 or (t==17 and b>2)or(t==18 and k and b):continue
       if z==6 and h>1:continue
       if h>4 or b>9 or (b==9 and t>7):continue
       if t==12 and z==5 and h:continue
       if t==14 and z==4 and h:continue
       if t in (14,15,16,17) and v>A.hat(t)[b+s0]:continue
       if (t,k,h,c) in rows and rows[t,k,h,c]>=b:continue
       for early in range(max(0,lo-k+h),min(h,lo-se)+1):
        if all(W[t+s]<=lc(t+s,z+j)+7*(s+max(0,j-h+early)+max(0,s-j-k+h+lo-early))for s in range(k+1)for j in range(max(0,s-k+h),min(h,s)+1)):break
       else:continue
       rows[t,k,h,c]=b
   out.extend((*key,b)for key,b in rows.items())
 return out

def main():
 A.hat=cache(A.hat)
 R=table()
 for a,d,c,K in ((1,2,3,31),(1,3,5,44),(1,4,7,58),(2,3,4,50),(3,4,5,69)):
  assert 2*d>=a+c
  v=max(a*(t+k)-d*k+c*b for t,k,h,m,b in R)
  assert v==K,(a,d,c,K,v)
  eh=sorted({(t,k,h,b)for t,k,h,m,b in R if a*(t+k)-d*k+c*b==K})
  print(f'{d}N >= {a}m+{c}b-{K}; necessary equality matching reductions:',eh)
 print('PASS five pure short-edge support rows, all rank38')
if __name__=='__main__':main()
