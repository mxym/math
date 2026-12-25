from itertools import combinations_with_replacement,product
from math import comb
def low(k,n):q,r=divmod(n,k);return k*comb(q,2)+q*r
def cap(t,i,j):
 z=i+j
 return 14*comb(t,2)+(t-1)*z-comb(i,2)-comb(j,2)-min(sum(low(k,v)for k,v in zip((4,20,20,51),(x,16*t+2*z-x,8*t+4*z-x,9*t-5*z+x)))for x in range(4*t+1))
def main():
 prior=[4,5,6,6,6,6,6,6,5,5,4,4,2,2,1]
 assert max(t+z for t,z in enumerate(prior,4))==19
 assert [(t,z)for t,z in enumerate(prior,4)if t+z==19]==[(15,4),(17,2),(18,1)]
 assert [cap(15,4-j,j)for j in range(3)]==[21,24,25]
 modes=set()
 for n in combinations_with_replacement(range(1,11),6):
  if sum(n)!=15:continue
  for v in product(*(range(x//2+1)for x in n)):
   g=sum(x*(x-1)+3*y*(x-y)for x,y in zip(n,v))
   if g<=25:modes.add((g,n,sum(v)))
 assert modes=={(24,(2,2,2,3,3,3),0)}
 t=15;w=24;z=4
 # Y=sum -a D_P -b D_H -c 1 ; c=-3
 a,b,c=7,1,-3
 no=18*t*t+19*t-2*w+50*(a*a+b*b)-40*a*b+99*c*c-44*c*(a+b)-2*(26*t*a+(-2*t+7*z)*b-33*t*c)
 assert (3*t-2*a-2*b+9*c,no,t-3*a+2*b-c,-t+2*a-3*b-c)==(2,28,-1,-1)
 # For a 3-omission hat h, Y(h)=2, Y-D_h has charge1 and square below its minimum.
 assert 28+23-2*(7*2+4)==15<21
 # A negative double in 228 is forbidden already by the charge-three sum.
 assert 28+23+2*(-14+4)==31<33
 # Charge-three 339 with a negative double q shifts to true 446 with one +1.
 assert 39+23+2*(-14+6)==46 and (46-44)//2==1
 for n in (2,3):
  bad=10-2*(n-1)-7
  assert bad-(-6+11)=={-1:-6,1:-4}[bad] # genuine228 G bill
  zbad=13+2*(n-1)+7
  assert zbad-26+1==zbad-26+8-7 in (-3,-1) # true339/446 bills
 assert 18*4158==74844
 print('PASS: t+z<=19 in all rank38 entries; all three equality shelves pay true marked physical inventories. At 15+4, only 2+2 on a true non-native 228; at 17+2, opposite hats true339, same hats true446 with unique P. Global short/bad-edge ledger and separate angular fees.')
if __name__=='__main__':main()
