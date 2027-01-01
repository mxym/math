from fractions import Fraction as F
def caps(m):
 p=[6+s+(F(m,2)-6-s)*s/3 for s in range(4)]
 q=[2*u+(F(m,2)-u)*2*v/3 for v in range(3)for u in [min(m,12+2*v)]]
 return p,q
def main():
 m=13;p,q=caps(m)
 assert max(p)==7 and max(q)==24
 assert 6*max(p)<4*m
 assert [(12-3*b)*max(p)+b*max(q)for b in range(5)]==[84,87,90,93,96]
 for b in [3,4]:
  c=12-3*b
  forms={(x,y)for x in range(b-1,b+1)for y in range(c+1)if 7<=2*x+y}
  assert forms==({(2,3),(3,1),(3,2),(3,3)} if b==3 else {(4,0)})
 assert 3*6+2*3*12<7*m
 print('PASS 13 lines: capacities',p,q,'two final shapes')
if __name__=='__main__':main()

# Distinct angles and the two common-triple refinements.
from itertools import combinations, product
assert all(4*(m-6)>m//2 for m in range(7,13))
assert all(len(set(u)&set(v))>=3 for u,v in product(combinations(range(5),4),repeat=2))
for Y in combinations(list(combinations(range(4),3)),3):
    g=[set() for _ in range(7)]
    for j,neigh in enumerate(Y,4):
        for i in neigh:
            g[i].add(j)
            g[j].add(i)
    c=[5-len(g[i]) for i in range(4)]+[-2]*3
    assert sum(c)==5 and sum(x*x for x in c)==43
    dc=[3*x-sum(c[j] for j in g[i]) for i,x in enumerate(c)]
    dd=21*sum(x*x for x in c)-7*sum(c[i]*c[j] for i in range(7) for j in g[i])+2*sum(c)**2
    assert dd==1625
    s=[1]*4+[-1]*3
    m2=12*18+2*(8*66+2*6)
    z2=dd+m2-14*12*sum(x*t for x,t in zip(c,s))
    z=[x-12*t for x,t in zip(dc,s)]
    assert z2==65 and sum(x*(x+1) for x in z)==12>z2-11*sum(c)
print("PASS b=4 at most six; b=3 fully used, at most eleven")
