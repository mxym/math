"""Exact weighted-output and switched-carry fixtures, independent of the group tester."""
from fractions import Fraction as Q
from itertools import product
from collections import deque

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def rowmove(x,A):return tuple(dot(x,c) for c in zip(*A))
def can(x):
    q=next(t for t in x if t)
    return tuple(Q(t,q) for t in x),q
wc=0
for G,u,v in [
    ((((2,0),(0,3)),((0,5),(1,0))),(1,0),(1,2)),
    ((((0,-2),(2,0)),((3,0),(0,-3))),(1,2),(2,-1)),
    ((((0,2,0),(0,0,2),(2,0,0)),((0,3,0),(3,0,0),(0,0,3))),(1,2,4),(0,0,1)),
]:
    i,initial=can(u);states={i};queue=deque([i]);trans={}
    while queue:
        x=queue.popleft()
        for a,A in enumerate(G):
            z,c=can(rowmove(x,A));trans[x,a]=z,c
            if z not in states:
                states.add(z);queue.append(z)
    for n in range(10):
        for word in product(range(len(G)),repeat=n):
            x=u;q=i;c=initial
            for a in word:
                x=rowmove(x,G[a]);q,b=trans[q,a];c*=b
            assert dot(x,v)==c*dot(q,v)
            wc+=1
print("weighted exact finite projective-state evaluations:",wc)

# Both operator inverses contract the common sup norm by <=1/2.
# W is the vertical axis; its two orbit spaces are the axes.
D=((0,0),(2,0),(-2,0),(0,2),(0,-2))
def ring(x):return x if abs(x)<=2 else None
def realstep(z,i,d):
    x,y=z;a,b=d
    return (-2*y+a,2*x+b) if i==0 else (3*x+a,2*y+b)
def symbolic(z,i,d):
    x,y=z;a,b=d
    def f(v,k,c):return None if v is None else ring(k*v+c)
    return (f(y,-2,a),f(x,2,b)) if i==0 else (f(x,3,a),f(y,2,b))
nc=0
for x,y in product(range(-15,16),repeat=2):
    for i,d in product(range(2),D):
        assert symbolic((ring(x),ring(y)),i,d)==tuple(map(ring,realstep((x,y),i,d)))
        nc+=1
now={(0,0):(0,0)};panels=0
for _ in range(5):
    nex={}
    for z,c in now.items():
        assert (z[0]==0)==(c[0]==0)
        for i,d in product(range(2),D):
            new=realstep(z,i,d);t=symbolic(c,i,d)
            assert new not in nex or nex[new]==t
            nex[new]=t;panels+=1
    now=nex
print("switched quotient-box transitions:",nc,"; reachable transition panels:",panels)

# Two individually projectively involutive expanding operators. Their
# product, up to 9, shears x by y, so the moving kernels do not stabilize.
def G(x,i,a=(0,0)):
    x,y=x
    if i==0:return -3*x+a[0],3*y+a[1]
    return -3*x+3*y+a[0],3*y+a[1]
zc=0;zrows=[]
for m in range(53):
    x,y=m,1;rev=[]
    while x or y:
        r=(x+1)%3-1;s=(y+1)%3-1
        rev.append((r,s));x,y=(x-r)//(-3),(y-s)//3
    z=(0,0)
    for a in rev[::-1]:z=G(z,0,a)
    assert z==(m,1);zrows.append(z)
for j in range(len(zrows)):
    for i,z in enumerate(zrows):
        for _ in range(j):z=G(G(z,1),0)
        assert (z[0]==0)==(i==j)
        zc+=1
print("exact switched moving-kernel residual distinctions:",zc)

# Two-good-prime straight-line certificates on a rank-two rational subspace.
# The code exercises the finite compression lemma, not a general solver.
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def rem(A,p):return tuple(tuple(x%p for x in r) for r in A)
def matrix_mul(A,B,p):
    return tuple(tuple(dot(r,c)%p for c in zip(*B)) for r in A)
def matrix_inv(A,p):
    n=len(A);M=[list(r+s) for r,s in zip(A,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i]%p)
        M[i],M[j]=M[j],M[i]
        k=pow(M[i][i],-1,p)
        M[i]=[x*k%p for x in M[i]]
        for j in range(n):
            if i!=j:M[j]=[(x-M[j][i]*y)%p for x,y in zip(M[j],M[i])]
    return tuple(tuple(r[n:]) for r in M)

def small_certificate(p,q,ss):
    pp=(p,q);n=len(ss[0]);one=(eye(n),eye(n))
    prod2=lambda x,y:tuple(matrix_mul(a,b,m) for a,b,m in zip(x,y,pp))
    inv2=lambda x:tuple(matrix_inv(a,m) for a,m in zip(x,pp))
    seeds=[tuple(rem(A,m) for m in pp) for A in ss]
    # Compute the target by an ordinary mixed word (AB)^p in the paired group.
    z=one;move=prod2(*seeds)
    for _ in range(p):z=prod2(z,move)
    assert z[0]==eye(n) and z[1][0][1]==(-p)%q

    # All indices refer to previously generated matrices. Construct a cube
    # by boundary edges, then solve target membership in C^{-1}C.
    values=[one]+seeds;code=[]
    def app(i,j):
        if j is None:
            g=inv2(values[i]);code.append((i,None))
        else:
            g=prod2(values[i],values[j]);code.append((i,j))
        values.append(g);return len(values)-1
    def word(indices):
        x=0
        for i in indices:x=app(x,i)
        return x
    C={one:()};rounds=0
    while True:
        invC={inv2(x):word for x,word in C.items()}
        cert={prod2(a,b):(wa,wb) for a,wa in invC.items() for b,wb in C.items()}
        if z in cert:
            a,b=cert[z];last=app(app(word(a),None),word(b))
            break
        found=None
        for a,(wa,wb) in cert.items():
            for i,s in enumerate(seeds,1):
                if prod2(a,s) not in cert:
                    found=(wa,wb,i);break
            if found:break
        assert found
        wa,wb,i=found;idx=app(app(app(word(wa),None),word(wb)),i);h=values[idx]
        extra={prod2(c,h):w+(idx,) for c,w in C.items()}
        assert C.keys().isdisjoint(extra);C.update(extra);rounds+=1
    # Re-evaluate the certificate, separately at each prime.
    zz=[]
    for p0 in pp:
        a=[eye(n)]+[rem(g,p0) for g in ss]
        for i,j in code:a.append(matrix_inv(a[i],p0) if j is None else matrix_mul(a[i],a[j],p0))
        zz.append(a[last])
    assert tuple(zz)==z
    return rounds,len(code)

s=(
    ((-1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)),
    ((-1,1,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)),
)
cm=cr=cs=0
for p,q in product((3,5,7,11),(13,17,19)):
    a,b=small_certificate(p,q,s);cm+=1;cr+=a;cs+=b
print("two-prime rank-two fixtures:",cm,"; cube doublings:",cr,"; straight-line operations:",cs)
