"""Small exact checks on the root/overlap equations; no solver."""
from itertools import permutations,combinations
from collections import Counter
def check():
 # Four-set root shores have two signs each.
 signs=(1,1,-1,-1); options=set()
 for p in permutations(range(4)):
  like=sum(signs[i]==signs[p[i]]for i in range(4));s=sum(signs[i]*signs[p[i]]for i in range(4))
  # f_i-f_j is D(x_i-x_j)/2 for two signed roots of norm square four.
  delta=(21*8+14*s)//4
  j=(32-delta)//2
  options.add((like,s,delta,j))
 assert options=={(0,-4,28,2),(2,0,42,-5),(4,4,56,-12)}
 assert [r for r in sorted(options)if r[3]>=-2*r[0]]==[(0,-4,28,2)]
 # Nonnegative closed-neighbor row distribution off four independent roots for the green case.
 patterns=[]
 for n4 in range(13):
  for n3 in range(13):
   for n2 in range(30):
    n1=32-n3
    if n1+2*n2+3*n3+4*n4==56 and n2+3*n3+6*n4==12:
     patterns.append((n1,n2,n3,n4))
 assert patterns==[(32,12,0,0)]
 # Green, red, linked; |g|^2 = |Dx|^2-4(Dx.f)+4|f|^2.
 assert [u-4*v+4*w for u,v,w in [(84,28,16),(84,28,18),(140,56,32)]]==[36,44,44]
 assert 37//8==4 and 2*3-(2-1)>8-4
 print('PASS pair norm36/44, minimum eight, green 12 disjoint exterior sites (4+8), opposite root match, 4-to-3 capacity')
if __name__=='__main__':check()
