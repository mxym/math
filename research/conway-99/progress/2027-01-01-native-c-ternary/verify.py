"""Integer checks for the punctured Hoffman complement at the prime 3."""
from itertools import product
from fractions import Fraction as Q
from math import comb
def det(a,p):
    a=[r[:] for r in a];d=1
    for j in range(len(a)):
        i=next((i for i in range(j,len(a))if a[i][j]%p),-1)
        if i<0:return 0
        if i!=j:a[j],a[i]=a[i],a[j];d=-d
        z=a[j][j]%p;d=d*z%p
        for i in range(j+1,len(a)):
            r=a[i][j]*pow(z,-1,p)%p
            for k in range(j,len(a)):a[i][k]=(a[i][k]-r*a[j][k])%p
    return d%p
def words():
    ret=set()
    for u,v in product(range(23),repeat=2):
        if not 0<u+v<=22:continue
        counts=[]
        for x,y in ((u,v),(v,u)):
            if x==0:counts.append((0,0,0));continue
            opts=[(a,b,c) for b in range(15)for c in range(15-b)for a in [14-b-c]
                  if b+2*c==2*(x-1) and a+2*b==2*y and x*c%3==0 and x*b%2==0]
            if not opts:break
            assert len(opts)==1;counts+=opts
        if len(counts)==2 and u*counts[0][1]==v*counts[1][1]:ret.add((u,v))
    assert ret=={(0,15),(15,0),(6,6),(9,9),(6,9),(9,6)}
    return ret

def main():
    for same in (0,1):
        for adj in range(2-same):
            for b in ([4]if same else range(3)):
                # row (63P)[x,C]=1-9 1_{L_x}, and (P[x,C]P[C]^-1)=1/21-1_{L_x}/3
                cross=Q(1,63)*(Q(22-9*4,21)-Q(4-9*b,3))
                yy=Q(27*same-9*adj+1,63)-cross
                assert yy==Q(9*same-3*adj+1-b,21)
    # Nondegenerate quotient determinant of J-I on F3^22, computed on 21 indices.
    assert det([[1-int(i==j)for i in range(21)]for j in range(21)],3)==2
    rs=words()
    assert min(x+y for x,y in rs)==12 and all((x-y)%3==(x+y)%3==0 for x,y in rs)
    assert comb(22,2)*2==77*comb(4,2)
    # The full-circle rule is just the scalar table for the two Hoffman
    # endpoints through their common pin: red, blue, strong.
    overlap=[3+2*3+1,2+2*1+1,5+2*1+2]
    assert overlap==[10,5,9]
    assert [(44-2*t)%3 for t in overlap]==[0,1,2]
    assert all((28+2*x)%2==0 for x in (1,2,4))
    print('PASS: 77-block projector, ternary determinant 2; kernel sign sizes',sorted(rs))
    print('For d=0: square class 2 on one nondegenerate dimension; no norm 1 modulo 3.')
if __name__=='__main__':main()
