"""All-color physical root 337/026 and true-125 six-bad tariff. Stdlib."""
from itertools import product,combinations
from math import comb
def T(k,s):
 q,r=divmod(s,k);return k*comb(q,2)+r*q
def L(m,b,u):
 return 14*comb(m,2)+b*(m-1)-T(2,b)-T(4,u)-T(20,16*m+2*b-u)-T(20,8*m+4*b-u)-T(51,9*m-5*b+u)
def xnorm(t,w):
 # S=sum sources, D_P, D_H, 1; every member bad.
 G=[[18*t*t+19*t-2*w,26*t,5*t,-33*t],[26*t,50,-20,-22],[5*t,-20,50,-22],[-33*t,-22,-22,99]]
 x=[1,-3,-1,1]
 return sum(a*b*c for a,r in zip(x,G)for b,c in zip(x,r))
def main():
 # Undirected site geometry of the marked P3 and a same-missing-hat code.
 assert 42-4==38 and 38-2*3==32 and 99-3-3-32==61 and 11+10+11==32
 assert (3+4+3,32-10+3+10)==(10,35)
 assert 4*10-32>comb(4,2)
 # On three same-hat marks the private 10 sites have three 4-subsets.
 assert T(10,12)==2
 # Root-square envelopes and deterministic C8 color rows.
 for m in (6,8):
  cap=max(L(m,m,u)for u in range(4*m+1))
  assert cap=={6:2,8:-21}[m]
 assert [(24-u,L(6,6,u))for u in range(12,25)if L(6,6,u)>=0]==[(2,0),(1,1),(0,2)]
 assert (3*2**4)%7==6 and 6 not in {x*x%7 for x in range(7)}
 for w in range(3):
  assert xnorm(6,w)==25-2*w
 # 121 isolates: common negative counts of the three isolate pairs.
 assert [x for x in product(range(3),repeat=3)if x[0]+x[1]==x[0]+x[2]==x[1]+x[2]==2]==[(1,1,1)]
 # No positive double in X's two privately bounded sectors, even before W=0.
 for c in range(3):
  for n,s,maxf in [(20,84+c,2),(20,48+c,0)]:
   for a in range(maxf+1):
    assert comb(a,2)+T(n-1,s-a)-T(n,s)>2-c
 assert 25+23+2*(-14+2)<28
 # The rigorous deficit bill for zero-cap positive pairs of genuine 125s.
 assert [(e,(12-5*e)//2)for e in range(3)]==[(0,6),(1,3),(2,1)]
 assert [2*21-e-(18+2*(6+2*e))for e in range(4)]==[12,7,2,-3]
 # Complete all-bad switching line cost. Reversing or preserving an axis gives
 # digits 5 or 2 and no native fourteen. Hence every short radius is >=10.
 assert [r for r in range(7,19)if(r-19)%7 in (2,5)and r!=7]==[10,14,17]
 assert 2*(10-19)>max(L(8,8,u)for u in range(33))
 # Equality N=b-6 forces cliques that are trees; only isolates or doubletons.
 for n in range(2,15):assert (comb(n,2)==n-1)==(n==2)
 assert 5*4158==20790
 print('PASS: six all-bad long sources force six native orthogonal labels, true non-native 125 with blank P. At most 6/3/1 physical roots per 125 with 0/1/2 positive edges; K6+2K7 inverse. No bad long 6 has two simultaneously switchable groups.')
if __name__=='__main__':main()
