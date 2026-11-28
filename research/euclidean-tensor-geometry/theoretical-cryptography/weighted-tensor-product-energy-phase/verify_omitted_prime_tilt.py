"""Exact finite changes of measure for selected-prime weight."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb,prod

def val(x,p):
    e=0
    while x%p==0:
        x//=p
        e+=1
    return e

def weight(X,A,order,gamma,selected):
    w=F(1)
    for p,I,ap in A:
        exps=[val(X[i],p) for i in I]
        B=sum(exps)
        if B:
            w*=F(ap)**gamma
        if p in selected:
            w*=comb(B+len(I)-1,len(I)-1)**(order-1)
    return w

def chars(X,A):
    return tuple((p,i,val(X[i],p)) for p,I,_ in A for i in I)

def box(H):
    return product(*(range(1,hi+1) for hi in H))

def main():
    panels=(
          ((10,14),((2,(0,1),2),(3,(1,),2)),(2,)),
          ((5,12,15),((2,(0,1,2),3),(3,(1,2),3),(5,(2,),3)),(2,3)),
          ((1,5,21),((2,(1,2),2),(3,(2,),2)),()),
          ((4,8,11),((2,(0,1,2),3),(3,(1,2),3)),(2,3)))
    checks=tuples=events=0
    for H,A,selected in panels:
        for m,gamma in product((2,3,4),(-3,-1,0)):
            normal=sum(weight(X,A,m,gamma,selected) for X in box(H))/prod(H)
            assert normal>0
            for i,hi in enumerate(H):
                B={p for p,I,_ in A if i in I}
                for p in (2,3,5,7,11):
                    if p in B or p>hi:
                        continue
                    Hp=H[:i]+(hi//p,)+H[i+1:]
                    lhs=F(0); rhs=F(0)
                    for X in box(H):
                        if X[i]%p==0:
                            lhs+=weight(X,A,m,gamma,selected)
                            events+=1
                    for U in box(Hp):
                        V=U[:i]+(p*U[i],)+U[i+1:]
                        assert chars(U,A)==chars(V,A)
                        rhs+=weight(U,A,m,gamma,selected)
                        tuples+=1
                    assert lhs==rhs
                    assert lhs/(prod(H)*normal)==F(hi//p,hi)*(rhs/prod(Hp))/normal
                    checks+=1
    assert (checks,tuples,events)==EXPECTED_WEIGHT,(checks,tuples,events)
    print("exact normalized omitted-prime transforms / shortened-box tuples / conditioned tuples:",
          checks,tuples,events)

EXPECTED_WEIGHT=(216,12240,12240)
if __name__=="__main__":
    main()
