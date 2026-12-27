from itertools import combinations, product
from math import comb

R = (53,77,83,106,154,166,169,212)
D = [[i for i in range(8) if (r>>i)&1] for r in R]
J = [[i for i,q in enumerate(D) if c in q] for c in range(8)]
all_cases = {1:0, 2:0}
for shore in (D,J):
    for i,j in combinations(range(8),2):
        p,q = set(shore[i]),set(shore[j])
        assert len(p)==len(q)==4
        num=len(p&q); assert num in (1,2)
        all_cases[num]+=1
        assert 8-len(p|q)==num
        if num!=1: continue
        A,=p&q; z,=set(range(8))-(p|q)
        good=[]
        for v in set(range(8))-{A}:
            ed=2+(v in p)+(v in q)
            if ed in (1,2,4):good.append(v)
        assert good==[z]
assert all_cases=={1:16,2:40}
def fee(x,s): return comb(x,2)+x*s-(x if s else x//2)
checked=0
for s in range(6):
    for a,b in product(range(6-s),repeat=2):
        v=fee(a,s)+fee(b,s)
        assert v>=0
        if v==0:
            assert (not a or a+s<=2) and (not b or b+s<=2)
        assert 4*s+3*(a+b)<=12+4*max(0,s-3)+2*v
        checked+=1
assert checked==91
assert 4*497==104*259-24948
print('PASS 16 single and 40 double diagonals, all fourth sites, 91 exact local budgets')
