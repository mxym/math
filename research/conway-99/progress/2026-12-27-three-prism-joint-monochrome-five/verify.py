"""Scalar audit of the geometric proof; no solver, dependencies or graph assumption beyond the stated quotas."""
from itertools import product

def main():
    local=[(e,b,p,q) for e,b,p,q in product(range(9),repeat=4)
           if e+b+p+q==8 and 3*e+b+2*q==9]
    assert all(q==1-2*e+p and b==7+e-2*p for e,b,p,q in local)
    assert {(e,q) for e,b,p,q in local if p==2}=={(0,3),(1,1)}
    nine=[27-2*h for h in range(10) if h%2==0]
    assert min(nine)==11
    b2max=max(q for e,b,p,q in local if b>=2)
    assert b2max==3
    # Whole triangles have at least nine disjoint contacts in their opposite cell,
    # so all are in a single parity sector with cell size 3..6.
    profiles=high=0
    for size in range(3,7):
        for occupancy in product(range(size//3+1),repeat=4):
            profiles+=1
            if sum(occupancy)<6:continue
            high+=1
            full=occupancy.count(2)
            unused=4*size-3*sum(occupancy)
            assert size==6 and full>=2 and 0<=unused<=6
            assert full*min(nine)>unused*b2max
    print("PASS | local",len(local),"| opposite cost",min(nine),
          "| unused cap",b2max,"| profiles",profiles,"| all >=6 rejected",high)
if __name__=='__main__':main()
