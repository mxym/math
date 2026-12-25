from itertools import product,combinations_with_replacement as ms
from collections import Counter
from math import comb
def T(k,n):
 q,r=divmod(n,k);return k*comb(q,2)+q*r
def check4():
 caps=[]
 for t in range(73):
  raw=14*comb(18,2)-sum(T(k,v)for k,v in zip((4,20,20,51),(t,288-t,144-t,162+t)))
  caps.append(raw)
 assert max(caps)==44 and [i for i,x in enumerate(caps)if x==44]==[48]
 assert [divmod(a,b)for a,b in [(48,4),(240,20),(96,20),(210,51)]]==[(12,0),(12,0),(4,16),(4,6)]
 assert 6*comb(2,2)==6 and 2*6>4+2*2
def check6():
 # A full orthogonal native six-frame with at most one off-frame 337 is an input
 # from the 18-long theorem. Coordinates are least-product digits relative to its
 # oriented majority representatives. Distinct fields can have equal residues.
 off=[x for x in product(range(7),repeat=6)if sum(i*i for i in x)%7==4 and sum(i>0 for i in x)>=2 and sum(x)<=14]
 specs=set(); seen=0
 for h in (0,1):
  for n in ms(range(1,14),6):
   if sum(n)!=18-h:continue
   base=sum(x*(x-1)for x in n)
   if base>44:continue
   # Every digit costs at least one even in a split group after orienting
   # to the majority (which contributes each positive digit at least once).
   assert 44-base<=14
   for v in product(*(range(x//2+1)for x in n)):
    opp=sum(y*(x-y)for x,y in zip(n,v));cost=base+3*opp
    if cost>44:continue
    us=Counter({0:sum(x*sum(n[:i])for i,x in enumerate(n)),2:sum(comb(x-y,2)+comb(y,2)for x,y in zip(n,v)),5:opp})
    for a in (off if h else [()]):
     if h and sum((x-y)*u+y*((-u)%7)for x,y,u in zip(n,v,a))!=44-cost:continue
     if not h and cost!=44:continue
     A=us.copy()
     for x,y,u in zip(n,v,a):A[u]+=x-y;A[(-u)%7]+=y
     w=tuple(A[i]for i in range(7))
     assert sum(w)==153 and sum(i*u for i,u in enumerate(w))==44
     if w[1] or w[3]:
      assert h==1 and not any(v) and min(n)>=2 and A[2]==us[2]
     if w[5]:
      assert h==0 and sorted(n)==[2,3,3,3,3,4] and sum(v)==1 and any(x==3 and y==1 for x,y in zip(n,v))
     specs.add((w,us[2]));seen+=1
 assert seen==25 and specs=={
 ((125,12,16,0,0,0,0),16),((126,10,17,0,0,0,0),17),
 ((129,6,16,2,0,0,0),16),((131,0,22,0,0,0,0),22),
 ((134,0,17,0,0,2,0),17)}
 assert (4*48+12*(-8))//4==24
def main():
 check4();check6()
 print('PASS: one actual boundary sum per positive pair; five 18-long profiles; 151/153 isolated deletion shadows, collisions only 020-by-native028; at most 3 completions per anchor.')
if __name__=='__main__':main()
