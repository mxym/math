from math import comb
from itertools import combinations,product
def psi(t,v):
 a,b=divmod(t,v);return (v-b)*comb(a,2)+b*comb(a+1,2)
def cost(m,b):return psi(4*m-b,10)+psi(m,6)+psi(b,4)
rows=[[cost(m,b) for b in range(min(m,3)+1)]for m in range(4,9)]
assert [[b for b,c in enumerate(row) if c<=comb(m,2)] for m,row in zip(range(4,9),rows)]==[[0,1,2,3],[0,1,2,3],[2,3],[3],[]]
assert cost(7,3)==21 and cost(4,0)==6 and cost(5,0)==10
assert [divmod(t,v)for t,v in [(25,10),(7,6),(3,4)]]==[(2,5),(1,1),(0,3)]
N=[{7+(i+d)%7 for d in (0,1,2,4)}for i in range(7)]
assert all(len(a&b)==2 for a,b in combinations(N,2))
assert all(sum(2-(j in N[i]) for j in range(7,14))==10 for i in range(7))
assert sum(2-(j in N[i]) for i,j in product(range(7),range(7,14)))==70
assert 50+56-5-10-1==90
print('m=4..8 lower costs',rows,'; seven => 4 A2 + 3 B; coherent contact cap 10; union 90')
