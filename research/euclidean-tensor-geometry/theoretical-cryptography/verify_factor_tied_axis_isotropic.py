"""Exact replay for the correlated versus independent Pauli axes."""
from fractions import Fraction as F


def require(test):
    if not test:
        raise RuntimeError("certificate failed")


# Bit zero and bit one represent the first and second block coordinates.
def C(u):
    a,b=u&1,u>>1
    return (a^b)|(b<<1)


def CT(u):
    a,b=u&1,u>>1
    return a|((a^b)<<1)


def total_x(x,m):
    z=0
    for j in range(m):
        z^=x>>(2*j)&3
    return z


def direct_z(x,l,m):
    s=[]
    for i in range(m):
        a=2*l
        for j in range(m):
            if j==i:
                continue
            c=x>>(2*j)&3
            a^=(C(c) if i<j else CT(c))
        s.append(a)
    return sum(a<<(2*i) for i,a in enumerate(s))


def mat_transfer(m,l):
    T=[[F(0) for v in range(4)] for u in range(4)]
    for u in range(4):
        for v in range(4):
            z=C(v)^CT(u)^(2*l)
            T[u][v]=F(1,1<<z.bit_count()) if not ((u^v)&~z) else F(0)
    V=[F(1),F(0),F(0),F(0)]
    for i in range(m):
        V=[sum(V[u]*T[u][v] for u in range(4)) for v in range(4)]
    return V[0]


def code_checks():
    total=0
    vals=[]
    for m in range(1,8):
        full=(1<<(2*m))-1
        pats=[sum(3<<(2*i) for i in range(m) if t>>i&1) for t in range(1<<m)]
        ds=[0]*(1<<m)
        sum_lambda=[F(0),F(0)]
        hits=0
        for x in range(1<<(2*m)):
            if total_x(x,m):
                continue
            for l in (0,1):
                z=direct_z(x,l,m)
                hits+=1
                if not(x&~z):
                    sum_lambda[l]+=F(1,1<<z.bit_count())
                    for j,A in enumerate(pats):
                        if not ((x & (full^A)) or ((x^z)&A)):
                            ds[j]+=1
        require(hits==1<<(2*m-1))
        require(ds==[2]+[1]*((1<<m)-1))
        require(sum_lambda==[mat_transfer(m,l) for l in (0,1)])
        require(sum(sum_lambda)-1>=F(9,8)**(m//2)-1)
        vals.append(str(sum(sum_lambda)-1))
        total+=hits
    return total,vals


def field_d(d):
    # Formal arithmetic in the basis 1,sqrt(d), enough to check identities
    # for squares d as well, without taking floating point roots.
    one=(F(1),F(0))
    zero=(F(0),F(0))
    invroot=(F(0),F(1,d))
    root=(F(0),F(1))
    def add(u,v):
        return (u[0]+v[0],u[1]+v[1])
    def mul(u,v):
        return (u[0]*v[0]+d*u[1]*v[1],u[0]*v[1]+u[1]*v[0])
    def scale(a,v):
        return (a*v[0],a*v[1])
    def power(x):
        return mul(x,x)
    def sumq(vals):
        o=zero
        for v in vals:
            o=add(o,v)
        return o
    U=[add(one,invroot)]+[invroot]*(d-1)
    V=[mul(invroot,sumq(scale(-1 if (x&y).bit_count()&1 else 1,v)
               for x,v in enumerate(U))) for y in range(d)]
    require(V==U)
    P=list(map(power,U))
    norm=sumq(P)
    require(scale(2,P[0])==mul(add(one,invroot),norm))
    t_top=add(root,scale(2,one))
    t_bottom=scale(2,add(root,one))
    for e in range(1,d):
        a=sumq(scale(-1 if (e&x).bit_count()&1 else 1,p)
               for x,p in enumerate(P))
        require(mul(a,t_bottom)==mul(norm,t_top))
    # Check the specific sharp square-moment margin at d=4.
    if d==4:
        require(t_top[0]+2*t_top[1]==F(2,3)*(t_bottom[0]+2*t_bottom[1]))
        require(F(1,2)-F(2,3)**2==F(1,18))
    return d-1


if __name__=="__main__":
    total,chi=code_checks()
    print("full code word/axis replays:",total,"independent chi-squared:",chi)
    print("exact sharp Pauli moments per basis:",[field_d(1<<r) for r in range(1,7)])
    print("tied-axis and pure-state obstruction: exact checks pass")
