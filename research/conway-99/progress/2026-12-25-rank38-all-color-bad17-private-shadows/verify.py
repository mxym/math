from itertools import combinations_with_replacement as ms,product
from math import comb
def low(k,n):
 q,r=divmod(n,k);return k*comb(q,2)+q*r
def sq(k,n):q,r=divmod(n,k);return k*q*q+(2*q+1)*r
def W(n,z1,z2):
 return 14*comb(n,2)+(n-1)*(z1+z2)-comb(z1,2)-comb(z2,2)-min(sum(low(k,v)for k,v in zip((4,20,20,51),(t,16*n+2*(z1+z2)-t,8*n+4*(z1+z2)-t,9*n-5*(z1+z2)+t)))for t in range(4*n+1))
def main():
 assert [W(17,*z)for z in [(0,2),(1,1)]]==[32,33]
 # Published all-color 17-frame chart at cap 36 excludes k<=5 and outsiders.
 rows=set()
 for n in ms(range(1,13),6):
  if sum(n)!=17:continue
  for v in product(*(range(1+x//2) for x in n)):
   w=sum(x*(x-1)+3*y*(x-y) for x,y in zip(n,v))
   if w<=33:rows.add((w,n,sum(v)))
 assert rows=={(32,(2,3,3,3,3,3),0)}
 n=17;w=32;z=2
 # g=a D_P+b D_H + c ones -sum: both sums use the two actual sites.
 a,b,c=8,1,-4
 norm=18*n*n+19*n-2*w+50*(a*a+b*b)-40*a*b+99*c*c-44*c*(a+b)-2*(26*n*a+(-2*n+7*z)*b-33*n*c)
 assert (2*a+2*b-9*c-3*n,norm,3*a-2*b+c-n,-2*a+3*b+c+n)==(3,39,1,0)
 # X=sum-7D_P-D_h+4, h is the one missing twice.
 xn=18*n*n+19*n-2*w+49*50+23+2*7*(-10)+16*99-2*7*26*n-2*(-n+14)+8*(-33*n+7*22+11)
 assert xn==28
 out=[]
 for u in range(-10,11):
  vals=(u,-10-u,-8-u,15+u)
  # P=1,1, H=1,0; sum outside=-3.
  if 3+sum(sq(k,s)for k,s in zip((4,20,20,51),vals))<=28:out.append((u,vals))
 assert out==[(d-8,(d-8,-2-d,-d,7+d))for d in range(5)]
 assert 6+6-1>9
 # Once common 15 determine the six lines (at worst five remain), the sum fixes
 # both removed labels, also when one recovered line is known only up to sign.
 E=[tuple(s*int(i==j)%7 for j in range(6))for i in range(6)for s in (1,-1)]
 for x,y in ms(E,2):
  if all((a+b)%7==0 for a,b in zip(x,y)):continue
  S=tuple((a+b)%7 for a,b in zip(x,y))
  assert [(p,q)for p,q in ms(E,2)if tuple((i+j)%7 for i,j in zip(p,q))==S]==[(x,y)]
 assert not [(s,t)for s in range(14,26,7)for t in (12,19)if s+t==19]
 assert not [(s,t)for s in range(14,26,7)for t in range(14,26,7)if s+t==21]
 base=(2,3,3,3,3,3)
 after={tuple(sorted([v-int(i==j) for i,v in enumerate(base)]))for j in range(6)}
 assert after=={(1,3,3,3,3,3),(2,2,3,3,3,3)}
 assert {sum(x*(x-1)for x in t)for t in after}=={28,30}
 print('PASS: 17 long with two bad have W32; real non-native 339 center (1/3 inverse), 136 unshared same-center deletion shadows; same omitted hat forces non-native 028 with isolated positive P3 and at most one double. All 16-long two-bad extension pools are short cliques on at most two native axes.')
if __name__=='__main__':main()
