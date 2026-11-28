#!/usr/bin/env python3
"""Independent Sturm/PSD replay for the two eight-point D4 tree certificates."""
from base64 import b85decode
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import isqrt
import json
import sys
import zlib
from pathlib import Path

K=4096
Q=4*K**4
edges=list(combinations(range(8),2))
idx={ij:i for i,ij in enumerate(edges)}
rows=[[idx[j,4+i] for j in range(4)] for i in range(4)]
G0=((2,1,-1,0),(1,2,0,1),(-1,0,2,1),(0,1,1,2))

def ck(f,msg):
    if not f:
        raise ArithmeticError(msg)

def trim(p):
    p=list(p)
    while p and not p[-1]:
        p.pop()
    return p

def value(p,x):
    s=F(0)
    for a in reversed(p):
        s=s*x+a
    return s

def times(p,q):
    z=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            z[i+j]+=a*b
    return trim(z)

def divrem(a,b):
    a=trim(a)
    b=trim(b)
    ck(bool(b),'polynomial zero divisor')
    q=[F(0)]*max(len(a)+1-len(b),0)
    while len(a)>=len(b):
        j=len(a)-len(b)
        c=a[-1]/b[-1]
        q[j]=c
        for i,u in enumerate(b):
            a[i+j]-=c*u
        a=trim(a)
    return trim(q),a

def der(a):
    return trim([i*a[i] for i in range(1,len(a))])

def gcd(a,b):
    while b:
        a,b=b,divrem(a,b)[1]
    return [u/a[-1] for u in a] if a else []

def divide(a,b):
    q,r=divrem(a,b)
    ck(not r,'nonexact polynomial quotient')
    return q

def odd_mult(a):
    # Yun square-free decomposition: z at step j has exactly
    # the roots whose original multiplicity is j, each once.
    c=gcd(a,der(a))
    w=divide(a,c)
    j=1
    odd=[F(1)]
    while len(w)>1:
        y=gcd(w,c)
        z=divide(w,y)
        if j%2:
            odd=times(odd,z)
        w,c=y,divide(c,y)
        j+=1
    return odd

def sturm(a):
    z=[a]
    if len(a)==1:
        return z
    z.append(der(a))
    while True:
        r=[-x for x in divrem(z[-2],z[-1])[1]]
        if not r:
            return z
        z.append(r)

def changes(vals):
    signs=[1 if x>0 else -1 for x in vals if x]
    return sum(x!=y for x,y in zip(signs,signs[1:]))

count_maj=0
def major(l,h,m,b):
    global count_maj
    count_maj+=1
    # Polynomial in x=K*Gram entry: supplied line minus quartic.
    p=list(map(F,[b,m,K*K,0,-4]))
    l,h=F(l),F(h)
    ck(value(p,l)>=0 and value(p,h)>=0,('negative endpoint',l,h,m,b))
    if l==h:
        return
    odd=odd_mult(p)
    for x in (l,h):
        if value(odd,x)==0:
            odd=divide(odd,[-x,F(1)])
    z=sturm(odd)
    ck(changes(value(q,l) for q in z)==changes(value(q,h) for q in z),
       ('sign-changing root',l,h,m,b))
    # The sign is constant away from even roots; five interior points
    # guarantee at least one non-root for this degree-four polynomial.
    samples=[value(p,l+(h-l)*F(i,6)) for i in range(1,6)]
    ck(any(x>0 for x in samples),('negative interior',l,h,m,b))

def psd(A):
    if not A:
        return True
    pivot=A[0][0]
    if pivot<0:
        return False
    if pivot==0:
        return not any(A[0][1:]) and psd([r[1:] for r in A[1:]])
    return psd([[r[j]-r[0]*A[0][j]/pivot for j in range(1,len(A))] for r in A[1:]])

def census():
    slots=((0,2),(0,3),(1,2),(1,3))
    order=[(a,b,c,d) for flip in (False,True)
           for L in ((2,3) if flip else (0,1),)
           for R in ((0,1) if flip else (2,3),)
           for a,b in permutations(L) for c,d in permutations(R)]
    valid=set()
    for c in product((-1,0,1),repeat=4):
        if min(c)>=0:
            continue
        A=[[F(2 if j==i else 1 if {i,j} in ({0,1},{2,3}) else 0) for j in range(4)] for i in range(4)]
        for (i,j),x in zip(slots,c):
            A[i][j]=A[j][i]=F(x)
        if psd(A):
            valid.add(min(tuple(int(A[w[i]][w[j]]) for i,j in slots) for w in order))
    ck(sorted(valid)==[(-1,-1,-1,-1),(-1,-1,-1,0),(-1,-1,0,0),
        (-1,-1,0,1),(-1,0,0,-1),(-1,0,0,0),(-1,0,0,1),(-1,0,1,1)],'Gram classes')

def propagation(box):
    # Signed lower bounds enforced by the spherical angle triangle inequality.
    B={(i,j):K if i==j else -K for i in range(16) for j in range(16)}
    def setb(i,j,n):
        B[i,j]=B[j,i]=n
    for (i,j),(l,h) in zip(edges,box):
        setb(i,j,l);setb(i+8,j+8,l);setb(i,j+8,-h);setb(i+8,j,-h)
    for p in range(16):
        a=[B[p,i] for i in range(16)]
        for i in range(16):
            for j in range(i,16):
                u,v=a[i],a[j]
                if u+v>=0:
                    q=(K*K-u*u)*(K*K-v*v)
                    w=isqrt(q)
                    candidate=(u*v-w-int(w*w!=q))//K
                    if candidate>B[i,j]:
                        setb(i,j,candidate)
    return [(B[i,j],-B[i,j+8]) for i,j in edges]

def start(anchor):
    actual=[]
    strong=({0,1},{2,3},{1,3},{1,3})
    for i,j in edges:
        if j<4:
            q=G0[i][j]*K//2
            actual.append((q,q))
        elif i>=4:
            actual.append((-K,-K//2) if (i,j)==(4,5) else (-K//2,K//2))
        else:
            l=K//2 if i in strong[j-4] else -K//2
            h=K if l>0 or j>=6 else K//2
            if j-4==anchor:
                h=min(h,-((-199*K)//200))
            actual.append((l,h))
    return actual

def verify_tree(anchor,records):
    todo=[start(anchor)]
    leaves=0
    for node in records:
        ck(todo,'excess certificate records')
        box=propagation(todo.pop())
        ck(all(l<=h for l,h in box),'inverted propagated interval')
        if node[0]=='s':
            k,t=node[1:]
            ck(type(k) is int and 0<=k<28 and type(t) is int,'split scalars')
            l,h=box[k]
            ck(l<t<h,'open split')
            left=box[:];right=box[:]
            left[k]=(l,t);right[k]=(t,h)
            todo.extend([left,right])
            continue
        ck(node[0]=='d','unknown node')
        leaves+=1
        constant=F(0)
        coeff=[F(0)]*28
        for r,w,data in node[1]:
            ck(0<=r<4 and type(w) is int and w>=0 and len(data)==4,'row multiplier')
            constant-=F(3*w,4)
            for k,(m,b) in zip(rows[r],data):
                ck(type(m) is int and type(b) is int,'line coefficients')
                major(*box[k],m,b)
                constant+=F(w*b,Q)
                coeff[k]+=F(w*m,Q)
        for a,v in node[2]:
            ck(type(a) is int and a>=0 and len(v)==8 and all(type(x) is int for x in v),'PSD multiplier')
            constant+=a*sum(x*x for x in v)
            for k,(i,j) in enumerate(edges):
                coeff[k]+=F(2*a*v[i]*v[j],K)
        upper=constant+sum(max(c*l,c*h) for c,(l,h) in zip(coeff,box))
        ck(upper<0,('not contradictory',anchor,leaves,upper))
    ck(not todo and leaves==64 and len(records)==127,'tree coverage')
    print('PASS independent tree',anchor,len(records),leaves)

def main(raw):
    census()
    f=lambda x:x**4-x**2/4
    ck(100*(f(F(1))-f(F(199,200)))>F(173,100),'local secant')
    ck(F(173,100)>F(1,4)+F(5,4)+F(1,5)+F(1,100),'local deficit')
    d=json.loads(raw)
    ck(len(d)==2,'chart count')
    for anchor,blob in zip((0,2),d):
        verify_tree(anchor,json.loads(zlib.decompress(b85decode(blob))))
    print('PASS independent full replay and',count_maj,'quartic line majorants')

if __name__=='__main__':
    main(Path(sys.argv[1]).read_text() if len(sys.argv)>1 else sys.stdin.read())
