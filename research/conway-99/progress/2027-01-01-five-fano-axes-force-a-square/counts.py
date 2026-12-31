"""All counts are integer necessary conditions. The degree tests only use
unions of the three high-deficit classes, not individual isomorphism types."""
from functools import lru_cache
from itertools import product
if not __debug__:raise RuntimeError("enable assertions")

def populations(m):
    for z in range(m//5+1):
        for d in range((m-5*z)//4+1):
            for c in range((m-5*z-4*d)//3+1):
                left=m-5*z-4*d-3*c
                for b in range(left//2+1):
                    a=left-2*b
                    if a+b+c+d+z<=99:yield a,b,c,d,z

@lru_cache(None)
def lower(F,D,high,L,selected):
    sizes=[v-int(i==D) for i,v in enumerate(high,3)]
    possible=[]
    for row in product(*(range(x+1)for x in sizes)):
        if sum(row)>14:continue
        need=sum(i*x for i,x in enumerate(row,3))
        # Aδ = 2(w+δ+30-F).
        w=max(0,(need+1)//2-D-30+F)
        H=3*D-6
        if w*(2*H-1+w)>L:continue
        used=sum((3*i-7)*x for i,x in enumerate(row,3))
        internal=sum(x for x,t in zip(row,selected) if t)
        possible.append(2*(3*(H+w)+85-3*F-used)+internal)
    return min(possible)

def admissible(F,high,L):
    for pick in product((False,True),repeat=3):
        m=sum(s for b,s in zip(pick,high) if b)
        if not m:continue
        req=sum(s*lower(F,i,high,L,pick)for i,(b,s)in enumerate(zip(pick,high),3) if b and s)
        if req>L+2*m*(m-1):return False
    return True

def audit(F,h0,target_k,target_n):
    m=495-14*F
    u=36-F
    G=F*(135-4*F)-5*m
    a0=7*(2*G+2*(30-F)*m)+2*m*m
    assert a0%4==0
    constant=a0//4-9*(2*u+1)*m+99*u*(u+1)
    exact_k=exact_n=False
    lower.cache_clear()
    for a,b,c,d,z in populations(m):
        k=99-a-b-c-d-z
        n=32*k+16*a+8*b+4*c+2*d+z
        if k>target_k and n>target_n:continue
        h=max(h0,(k+3)//4)
        D=a+4*b+9*c+16*d+25*z
        L=14*(D-h)+constant-6*c-30*d-72*z
        if L<0 or not admissible(F,(c,d,z),L):continue
        assert k>=target_k and n>=target_n,(F,h0,a,b,c,d,z,k,n)
        exact_k |= k==target_k
        exact_n |= n==target_n
    assert exact_k and exact_n
    print('F',F,'h lower input',h0,'fivefold',target_k,'strong',max(h0,(target_k+3)//4),'raw',target_n,flush=True)

for row in [(27,0,1,1523),(28,0,12,1709),(29,0,25,1918),(30,0,38,2130),(30,40,46,2229)]:
    audit(*row)
print("PASS endpoint tests")

