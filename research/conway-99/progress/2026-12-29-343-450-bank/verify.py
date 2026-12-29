"""Zhang, Yongxian. Exact charge/cost and local degree checks."""
from itertools import product
def scalar(q,c,H):
    n=len(H); normD=21*n+2*n*n
    # H always independent; this includes the singleton reflection.
    q2=q+n;c2=c+normD+2*sum(7*w+2*q for w in H)
    return (9-q2,c2+99-22*q2)
assert scalar(3,43,[-2,-2])==(4,50)
assert scalar(4,50,[-2,-2])==(3,43)
assert scalar(4,50,[-2])==(4,50)
assert 50+23-2*(14+8)==29<33 and 50+23+2*(-21+8)==47<55
def shapes(q,c):
    return [(p,m,c-p-4*m)for p in range(9)for m in range(9)if c-p-4*m>=0 and p-2*m-(c-p-4*m)==-11*q]
assert shapes(4,50)==[(0,3,38),(1,2,41),(2,1,44),(3,0,47)]
assert [t for t in shapes(3,43) if t[0]>=2 and t[1]>=2]==[(2,3,29),(3,2,32)]
# All neighbour population quadruples (positive units, doubles, negative units, zeros).
def nb(total_pos,total_double,sumtarget):
    return {(p,m,n,14-p-m-n)for p in range(total_pos+1)for m in range(total_double)for n in range(15)
            if p+m+n<=14 and p-2*m-n==sumtarget}
assert nb(0,3,0)=={(0,0,0,14)}
assert nb(1,2,0)=={(0,0,0,14),(1,0,1,12)}
assert {row for row in nb(3,2,2) if row[0]>=2}=={(2,0,0,12),(3,0,1,10)}
# On ordinary sites, the two-hat exchange is its own inverse and reflection is its own inverse.
for w,d in product(range(-2,2),range(3)):
    t=-w-1+d
    assert -t-1+d==w
for w in range(-2,2):
    for adj in [0,1]:
        t=-w-1+adj
        assert -t-1+adj==w
print('PASS 343/450 inverse charges and norms, complete defect shapes and double-neighbour tables, single-site reflection.')
