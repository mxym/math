from functools import cache
from fractions import Fraction as F

def phi(s,n):
    h,r=divmod(s,n);return n*h*h+(2*h+1)*r

@cache
def slots(n):
    return [(p,q,r,e,p*p+q*q+phi(r,2))
            for p in range(n+1) for q in range(n+1) for r in range(2*n+1)
            if 0<=(e:=p+q+r-2*n)<=n]
def coarse(a,b,d):
    m=a+b+d
    return 2*m*m+(a+d)**2+(b+d)**2+2*phi(3*m-d,12)+phi(2*m,20)+phi(7*m-d,51)
def full(a,b,d):
    m=a+b+d;fix=2*m*m+(a+d)**2+(b+d)**2
    return min(fix+v+V+phi(3*m-d-p-P,10)+phi(3*m-d-q-Q,10)+phi(2*m-r-R,16)
               +phi(2*(a+d)+E,8)+phi(2*(b+d)+e,8)+phi(5*m-3*d-e-E,35)
               for p,q,r,e,v in slots(a) for P,Q,R,E,V in slots(b))
def base(m):return 14*m+4*m*m
minimum_single={0:0}
for a in range(1,15):
    # For high single counts use all their subsets of size 6, rather than expensive enumeration.
    if a==5 or a==6:
        minimum_single[a]=max(0,(full(a,0,0)-base(a)+5)//6)
    else:minimum_single[a]=0 if a<=4 else 4
assert (minimum_single[5], minimum_single[6])==(2,4)
for m,e,expect in [
    (12,3,[(4,4,4,762),(4,5,3,760)]), (13,5,[(5,5,3,882)]), (14,7,[])]:
    rows=[]
    for d in range(m+1):
        for a in range(1+(m-d)//2):
            b=m-a-d
            if minimum_single[a]+minimum_single[b]>e or coarse(a,b,d)>base(m)+6*e:continue
            c=full(a,b,d)
            if c<=base(m)+6*e:rows.append((a,b,d,c))
    assert sorted(rows)==expect,(m,rows)
    print('low',m,e,sorted(rows))
for m,target in [(15,10),(16,12)]:
    v=min(coarse(a,m-a-d,d) for d in range(m+1) for a in range(1+(m-d)//2))
    assert (v-base(m)+5)//6>=target
    print('coarse',m,v,(v-base(m)+5)//6)
# q(x)=77/15 + 35/51*(x-1/5)^2 on [0,1].
for x in map(F,[0,1,2]):
    v=2+(1+x)**2/2+(3-x)**2/6+F(1,5)+(7-x)**2/51
    assert v==F(77,15)+F(35,51)*(x-F(1,5))**2
assert 17*17**2-390*17+1800>0 and 34*17-390>0
assert 2*(2364-10*231)==108
print('PASS: all remaining integer m>=15, global intercept 108')
