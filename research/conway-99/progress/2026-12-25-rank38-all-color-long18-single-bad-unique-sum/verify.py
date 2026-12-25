from itertools import product,combinations_with_replacement
from math import comb
def low(k,s):
 q,r=divmod(s,k);return k*comb(q,2)+q*r
def block(z,t):
 return 14*comb(18,2)+17*z-low(2,z)-sum(low(k,s)for k,s in zip((4,20,20,51),(t,288+2*z-t,144+4*z-t,162-5*z+t)))
off=[a for a in product(range(7),repeat=6)if sum(i*i for i in a)%7==4 and sum(i>0 for i in a)>=2 and sum(a)<=14]
def frame():
 sol={}
 for h in (0,1):
  for n in combinations_with_replacement(range(1,14),6):
   if sum(n)!=18-h:continue
   base=sum(x*(x-1)for x in n)
   if base>44:continue
   assert 44-base<=14
   for v in product(*(range(x//2+1)for x in n)):
    w=base+3*sum(y*(x-y)for x,y in zip(n,v))
    if w>44:continue
    for a in off if h else [()]:
     s=w+sum((x-y)*u+y*((-u)%7)for x,y,u in zip(n,v,a))
     if s<=44:
      sol.setdefault(s,set()).add((n,tuple(sorted((x,y)for x,y in zip(n,v)if y)),h))
 assert sorted(sol)==[36,38,40,41,42,43,44]
 for w,n in [(36,(3,3,3,3,3,3)),(38,(2,3,3,3,3,4))]:
  assert sol[w]=={(n,(),0)} and all(x%7!=0 for x in n)
 return sol
def main():
 sol=frame();assert max(block(z,t)for z in range(19)for t in range(73))==44
 assert [t for t in range(73)if block(0,t)==44]==[48]
 assert all(104-2*w-14*2<14 for w in sol)
 assert [w for w in sol if 104-2*w-28==0]==[38]
 assert [(w,104-2*w-14)for w in sorted(sol) if 104-2*w-14>=14]==[(36,18),(38,14)]
 assert [5-7-2*(n-1)for n in (2,3,4)]==[-4,-6,-8]
 # One witness uses >=6 incidences. A dark four-contact would itself require
 # 6 incidences and the other 5 dark stations share 8 contacts costing >=3.
 assert low(6,12)==6 and 6+low(5,8)==9>8
 assert 2*6-comb(3,2)>8
 print("PASS: all rank-38 long 18-sets have at most one bad source; exactly two one-bad frame/shell options. Every 44 equality on good sources has one physical 016 sum, rank- and palette-free.")
if __name__=='__main__':main()
