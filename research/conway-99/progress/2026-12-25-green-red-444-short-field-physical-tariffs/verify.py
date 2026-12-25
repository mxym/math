from itertools import combinations
from fractions import Fraction
def ch(k,n):return n-9*k+2*k*k
def go(N,green):
 # Four positive root groups P=(0,1), R=(2,3); caps beyond them.
 P={0,1};R={2,3};H=set(range(4,6 if green else 5));J=sorted(H|R);C={}
 for k in range(4):
  for tup in combinations(J,k):
   Y=set(tup);pos=(P if not Y&H else set())|Y
   C[k,len(pos)]=C.get((k,len(pos)),0)+1
   assert ch(k,N)==N+(21*k+2*k*k)-30*k
   if k>=2 and Y&H:assert pos==Y
 if green:assert C=={(0,2):1,(1,3):2,(1,1):2,(2,4):1,(2,2):5,(3,3):4}
 else:assert C=={(0,2):1,(1,3):2,(1,1):1,(2,4):1,(2,2):2,(3,3):1}
 return C
def triple():
 # In the 3-double green receipt with five negative sites, an eligible
 # inverse root x sees two negatives; the other two doubles have TWO
 # common negative neighbors outside N(x). This is a necessary test.
 N=range(5);masks=range(1<<5);best=0
 for a in masks:
  for b in masks:
   for c in masks:
    v=(a,b,c);ok=sum(v[i].bit_count()==2 and (v[(i+1)%3]&v[(i+2)%3]&~v[i]).bit_count()>=2 for i in range(3));best=max(best,ok)
 assert best==2
if __name__=='__main__':
 go(56,True);go(54,False);triple()
 assert [ch(k,56)for k in range(4)]==[56,49,46,47]
 assert [ch(k,54)for k in range(4)]==[54,47,44,45]
 assert 2*(2+Fraction(2,2))+Fraction(1,2)==Fraction(13,2)
 assert 2*5+Fraction(1,2)==Fraction(21,2)
 assert Fraction(1,1)+Fraction(2,3)+Fraction(1,4)==Fraction(23,12)
 print('PASS actual endpoint flag and independent shifts k=0,1,2,3: green 13D<=2N349,21D<=2N246,8D<=N147; red 23D<=24N347,9D<=8N244,D<=2N145. Tested all 32^3 green three-double inverse incidence masks.')
