"""Exact finite checks of the disjoint-order-core criterion and algorithm."""
from itertools import product
from math import lcm,gcd
from functools import reduce
from fractions import Fraction as F
from random import Random

def rref(A,b=None):
    k=len(A[0]); has_b=b is not None
    R=[list(map(F,row))+([F(b[i])] if has_b else []) for i,row in enumerate(A)]
    p=[]
    for j in range(k):
        r=next((r for r in range(len(p),len(R)) if R[r][j]),None)
        if r is None:continue
        z=len(p);R[z],R[r]=R[r],R[z]
        div=R[z][j];R[z]=[v/div for v in R[z]]
        for i in range(len(R)):
            if i!=z:
                f=R[i][j];R[i]=[v-f*w for v,w in zip(R[i],R[z])]
        p.append(j)
    if has_b and any(not any(row[:k]) and row[-1] for row in R):
        return None,None
    return R,p

def null_rows(A):
    R,p=rref(A)
    k=len(A[0]);free=[j for j in range(k) if j not in p]
    cols=[]
    for j in free:
        v=[F(0)]*k
        v[j]=1
        for i,h in enumerate(p):v[h]=-R[i][j]
        cols.append(v)
    return [[cols[q][j] for q in range(len(free))] for j in range(k)],len(free)

def blocks(A):
    N,d=null_rows(A)
    classes={}
    for i,row in enumerate(N):
        c=next((v for v in row if v),None)
        if c is not None:classes.setdefault(tuple(x/c for x in row),{})[i]=c
    if len(classes)!=d or any(len({v>0 for v in B.values()})>1 for B in classes.values()):
        return None
    certify=[]
    for B in classes.values():
        z={i:int(abs(v)*lcm(*(F(w).denominator for w in B.values()))) for i,v in B.items()}
        g=reduce(gcd,z.values())
        certify.append({i:v//g for i,v in z.items()})
    return certify

def bezout(u,v):
    if v==0:return u,1,0
    d,a,b=bezout(v,u%v)
    return d,b,a-b*(u//v)

def least(A,b,Bs):
    R,p=rref(A,b)
    if R is None:return None
    k=len(A[0]);x=[F(0)]*k
    for i,j in enumerate(p):x[j]=R[i][-1]
    support={i for B in Bs for i in B}
    if any(x[i]<0 or x[i].denominator!=1 for i in range(k) if i not in support):return None
    for B in Bs:
        z=[];dv=0
        for gi in B.values():
            dv,a,b=bezout(dv,gi);z=[a*w for w in z]+[b]
        assert dv==1 and sum(c*g for c,g in zip(z,B.values()))==1
        t=-sum(c*x[i] for i,c in zip(B,z))
        y={i:x[i]+t*g for i,g in B.items()}
        if any(q.denominator!=1 for q in y.values()):return None
        n=max((int(-y[i])+g-1)//g for i,g in B.items())
        for i,g in B.items():x[i]=y[i]+g*n
    return tuple(map(int,x))

def mul(A,x):return tuple(sum(i*j for i,j in zip(row,x)) for row in A)

def main():
    R=Random(19003)
    matrices=[(a,) for k in range(1,5) for a in product(range(-2,3),repeat=k)]
    matrices += [tuple(tuple(R.randrange(-2,3) for _ in range(4)) for _ in range(2)) for _ in range(250)]
    matrices += [((2,-3,0,0),(0,0,2,-4)),((2,3,-7),(2,3,-7)),
                 ((3,-2,5,0),(0,0,2,-3)),((2,-3,6,0),)]
    covered=good=groups=checked=0
    for A in matrices:
        k=len(A[0]);B=blocks(A)
        D={}
        for x in product(range(4),repeat=k):
            D.setdefault(mul(A,x),[]).append(x)
        covered+=1
        if B is None:
            if len(A)==1:
                assert any(tuple(map(min,V)) not in V for V in D.values())
            continue
        good+=1
        for key,V in D.items():
            m=tuple(map(min,zip(*V)))
            assert m in V
            z=least(A,key,B)
            assert z==m
            groups+=1
        if len(A)==1:
            for b in range(-7,8):
                z=least(A,(b,),B)
                if z is not None:
                    assert min(z)>=0 and mul(A,z)==(b,)
                    assert not any(y!=z and mul(A,y)==(b,) for y in product(*(range(zz+1) for zz in z)))
                coeffs=[x for x in A[0] if x]
                if not coeffs: possible=b==0
                elif len(coeffs)==1: possible=b%coeffs[0]==0 and b*coeffs[0]>=0
                else:
                    assert len(coeffs)==2 and coeffs[0]*coeffs[1]<0
                    possible=b%gcd(*coeffs)==0
                assert (z is not None)==possible
                checked+=1
    assert (covered,good,groups,checked)==EXPECTED,(covered,good,groups,checked)
    print("matrices / order-core classes / exhaustive local minima / integral checks:",
          covered,good,groups,checked)

EXPECTED=(1034,140,1619,1860)
if __name__=="__main__":
    main()
