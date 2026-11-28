"""Q(i) embeddings, full quotient traces, and exact support ranks."""
from fractions import Fraction as Q
from itertools import product
from math import factorial


class Ring:
    # f independent quadratic coordinates i_l^2=-1, n square-zero coordinates.
    def __init__(self, f, n):
        self.order = list(product(range(1<<f),range(1<<n)))
        self.unit = {(0,0):Q(1)}

    def mul(self, a, b):
        p = {}
        for (f,n),x in a.items():
            for (g,m),y in b.items():
                if n&m:
                    continue
                k = f^g, n|m
                sign = (-1)**((f&g).bit_count())
                p[k] = p.get(k,0)+sign*x*y
        return {k:v for k,v in p.items() if v}

    def trace_powers(self, rels, eta, h):
        piv = {}

        def reduce(v):
            row = dict(v)
            for k in sorted(piv):
                c = row.get(k,0)
                if c:
                    for j,d in piv[k].items():
                        a = row.get(j,0)-c*d
                        if a:
                            row[j]=a
                        else:
                            row.pop(j,None)
            return row

        for q in rels:
            for e in self.order:
                row = reduce(self.mul(q,{e:Q(1)}))
                if row:
                    k = min(row)
                    v = row[k]
                    piv[k] = {j:d/v for j,d in row.items()}
        basis = [i for i in self.order if i not in piv]
        p = self.unit
        answer = []
        for j in range(h+1):
            answer.append(sum(reduce(self.mul(p,{e:Q(1)})).get(e,0) for e in basis))
            p = reduce(self.mul(p,eta))
        return answer


def coefficient(c, a, j):
    assert c == 1 or c == -1
    if j%2:
        return 0
    return 2*c*a**j*(-1)**(j//2)


def dot_sum(rows):
    return [sum(row[j] for row in rows) for j in range(len(rows[0]))]


order = 8
ambient = Ring(1,3)
full, predicted = [], []
for b,c in product((0,1),repeat=2):
    rels = [{(0,1):Q(1)}] if b else [{(0,3):Q(1)}]
    rels += [{(0,5 if c else 4):Q(1)}]
    a = 1+b+2*c
    eta = {(1,0):Q(a),(0,1):Q(a),(0,2):Q(1),(0,4):Q(1)}
    full.append(ambient.trace_powers(rels,eta,order))
    left = (1,1) if b else (2,1)
    right = (2,1) if c else (2,)
    count = sum(min(u,v) for u,v in product(left,right))
    predicted.append([count*coefficient(1,a,j) for j in range(order+1)])
assert full==predicted

# Two independent separator fields, with one embedded conjugately by the
# root relation. The oracle uses actual rational tensor ring equations.
ambient = Ring(2,4)
joined = []
for b,c in product((0,1),repeat=2):
    rels = [{(1,0):Q(1),(2,0):Q(1)},{(0,3):Q(1)}]
    rels += [{(0,1 if b else 5):Q(1)}]
    rels += [{(0,10 if c else 8):Q(1)}]
    eta = {(1,0):Q(1+b),(2,0):Q(2*c),
           (0,1):Q(1+b),(0,2):Q(2*c),(0,4):Q(1),(0,8):Q(1)}
    joined.append(ambient.trace_powers(rels,eta,order))
    left = (1,1) if b else (2,1)
    right = (2,1) if c else (2,)
    count = sum(1+(u==2)+(v==2) for u,v in product(left,right))
    assert joined[-1]==[count*coefficient(1,1+b-2*c,j) for j in range(order+1)]
supports = (({-4,-3,-2,-1,1,2,3,4},dot_sum(full),{1:3,2:2,3:5,4:4}),
            ({-2,-1,0,1,2},dot_sum(joined),{0:12,1:13,2:4}))


def rank(mat):
    w = [list(map(Q,row)) for row in mat]
    p = 0
    for j in range(len(w[0])):
        i = next((i for i in range(p,len(w)) if w[i][j]),None)
        if i is None:
            continue
        w[p],w[i]=w[i],w[p]
        for i in range(p+1,len(w)):
            u=w[i][j]/w[p][j]
            if u:
                w[i]=[x-u*y for x,y in zip(w[i],w[p])]
        p+=1
    return p


def moment(k,a):
    return (a**k*(-1)**(k//2)) if k%2==0 else 0


def recover_even_moments(weights, moments):
    keys = list(weights)
    s = len(keys)
    rows = [[Q((1 if k==0 else 2)*(k*k)**j) for k in keys]+[Q((-1)**j*moments[2*j])]
            for j in range(s)]
    for j in range(s):
        i = next(i for i in range(j,s) if rows[i][j])
        rows[j],rows[i]=rows[i],rows[j]
        a=rows[j][j]
        rows[j]=[x/a for x in rows[j]]
        for i in range(s):
            if i!=j:
                u=rows[i][j]
                rows[i]=[x-u*y for x,y in zip(rows[i],rows[j])]
    return dict(zip(keys,(r[-1] for r in rows)))


for sig,p,weights in supports:
    assert recover_even_moments(weights,p)==weights
    # Rational and imaginary coordinates of the reduced configuration vectors.
    tested = []
    h = 0
    while True:
        rows = []
        for a in sorted(sig):
            rows += [[Q(moment(k,a),factorial(k)) for k in range(h+1)],
                     [Q(a**k*(-1)**(k//2),factorial(k)) if k%2 else Q(0)
                      for k in range(h+1)]]
        d = rank(rows)
        tested.append(d)
        if d<h+1:
            assert d==len(sig)
            break
        h = max(1,2*h)
    for j,q in enumerate(p):
        assert q==sum((mw if k==0 else 2*mw)*moment(j,k) for k,mw in weights.items())
    print(f"complex jet ranks: {tested}; exact irreducible multiplicities: {weights}")
print("nonsplit exact rational quotient traces: 8 branches through power 8")
